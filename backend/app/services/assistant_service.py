"""Voice assistant service — rule-based with optional AI provider fallback."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.scheme import Scheme
from app.models.tracked_scheme import TrackedScheme
from app.schemas.assistant import (
    AssistantRequest,
    AssistantResponse,
    SchemeReference,
    SuggestedAction,
)

# ── Keyword → category mapping ──────────────────────────────────────────────
_KEYWORD_MAP = {
    "Education": ["scholarship", "student", "college", "engineering", "school", "education", "study", "university", "exam", "degree"],
    "Agriculture": ["farmer", "farm", "agriculture", "crop", "kisan", "rythu", "land", "irrigation"],
    "Housing": ["house", "housing", "home", "awas", "pmay", "shelter", "dwelling"],
    "Health": ["health", "hospital", "medical", "doctor", "ayushman", "medicine", "treatment", "insurance"],
    "Women & Child Welfare": ["woman", "women", "girl", "child", "marriage", "sukanya", "maternity", "widow"],
    "Employment": ["job", "employment", "business", "loan", "mudra", "enterprise", "startup", "skill"],
    "Financial Assistance": ["money", "financial", "vendor", "street", "svanidhi", "pension", "assistance"],
    "Social Welfare": ["pension", "disability", "widow", "old", "senior", "welfare", "social"],
}

_DOC_KEYWORDS = ["document", "certificate", "aadhaar", "paper", "proof", "identity", "income certificate", "bank"]
_READINESS_KEYWORDS = ["readiness", "progress", "status", "ready", "how much", "percentage"]
_PREPARE_KEYWORDS = ["prepare", "apply", "application", "next step", "how to", "start", "begin"]
_HELP_KEYWORDS = ["help", "what can", "how do", "guide", "assist", "explain"]

_EN_RESPONSES = {
    "Education": "I can help with education support. The Post Matric Scholarship may be worth exploring. I can also help you prepare its document checklist.",
    "Agriculture": "Let's explore farmer support. PM-KISAN and Rythu Bima are useful starting points. We should verify your land and residence information.",
    "Housing": "PMAY Urban may be relevant for housing support. Open its details to review the requirements before using the official portal.",
    "Health": "Ayushman Bharat PM-JAY may help eligible families with hospital care. I can guide you through a preparation check, but eligibility must be verified officially.",
    "Women & Child Welfare": "Sukanya Samriddhi or Kalyana Lakshmi may be relevant. Check the scheme details to understand the current requirements.",
    "Employment": "Pradhan Mantri MUDRA Yojana supports micro enterprises. Prepare a business plan and compare participating lenders.",
    "Financial Assistance": "PM SVANidhi supports eligible street vendors. Check vendor recognition records and prepare identity and bank details.",
    "Social Welfare": "The National Social Assistance Programme provides pensions for eligible individuals. Identify the relevant component for your situation.",
    "documents": "Your checklist depends on the scheme. Common examples include identity, income, residence and bank records. Never share sensitive numbers in this app.",
    "readiness": "You can check your preparation readiness on the My Readiness page. It tracks documents and preparation steps for each tracked scheme.",
    "prepare": "To start preparing, track a scheme from Discover, then follow the step-by-step roadmap on the Preparation page.",
    "help": "I'm here to help you prepare. Try asking about education, farming, health, housing, or the documents you may need.",
}

_TE_RESPONSES = {
    "Education": "విద్యా సహాయం కోసం నేను సహాయపడగలను. పోస్ట్ మెట్రిక్ స్కాలర్‌షిప్‌ను పరిశీలించండి.",
    "Agriculture": "రైతు సహాయ పథకాలను చూద్దాం. పీఎం-కిసాన్ మరియు రైతు బీమా మంచి ప్రారంభ ఎంపికలు.",
    "Housing": "గృహ సహాయం కోసం PMAY అర్బన్ ఉపయోగకరంగా ఉండవచ్చు.",
    "Health": "ఆయుష్మాన్ భారత్ PM-JAY అర్హులైన కుటుంబాలకు వైద్య సహాయం అందించవచ్చు.",
    "Women & Child Welfare": "సుకన్య సమృద్ధి లేదా కల్యాణ లక్ష్మి పథకాలు మీకు ఉపయోగకరంగా ఉండవచ్చు.",
    "Employment": "ప్రధాన్ మంత్రి ముద్ర యోజన సూక్ష్మ పరిశ్రమలకు మద్దతు ఇస్తుంది.",
    "Financial Assistance": "PM SVANidhi వీధి విక్రేతలకు రుణాలు అందిస్తుంది.",
    "Social Welfare": "జాతీయ సామాజిక సహాయ కార్యక్రమం అర్హులైన వ్యక్తులకు పెన్షన్ అందిస్తుంది.",
    "documents": "పత్రాల జాబితా పథకాన్ని బట్టి మారుతుంది. గుర్తింపు, ఆదాయం, నివాసం మరియు బ్యాంకు పత్రాలు సాధారణ ఉదాహరణలు.",
    "readiness": "మీ సన్నద్ధత పురోగతిని My Readiness పేజీలో చూడవచ్చు.",
    "prepare": "సిద్ధం చేయడం ప్రారంభించడానికి, Discover నుండి పథకాన్ని ట్రాక్ చేయండి.",
    "help": "మీ అవసరాన్ని అర్థం చేసుకుంటున్నాను. విద్య, వ్యవసాయం, ఆరోగ్యం, గృహం లేదా పత్రాల గురించి అడగండి.",
}


def process_message(
    db: Session, user_id: str, request: AssistantRequest
) -> AssistantResponse:
    """Process an assistant message using rule-based matching with AI fallback."""
    message_lower = request.message.lower()
    lang = request.language or "en"
    responses = _EN_RESPONSES if lang == "en" else _TE_RESPONSES

    # If a specific scheme context is provided
    if request.scheme_id:
        return _scheme_specific_response(db, request.scheme_id, lang)

    # Check for document questions
    if any(kw in message_lower for kw in _DOC_KEYWORDS):
        return AssistantResponse(
            response=responses["documents"],
            language=lang,
            suggested_actions=[
                SuggestedAction(label="View documents", action_type="navigate", target="/documents"),
            ],
            source="rule_based",
        )

    # Check for readiness questions
    if any(kw in message_lower for kw in _READINESS_KEYWORDS):
        return AssistantResponse(
            response=responses["readiness"],
            language=lang,
            suggested_actions=[
                SuggestedAction(label="Check readiness", action_type="navigate", target="/readiness"),
            ],
            source="rule_based",
        )

    # Check for preparation questions
    if any(kw in message_lower for kw in _PREPARE_KEYWORDS):
        return AssistantResponse(
            response=responses["prepare"],
            language=lang,
            suggested_actions=[
                SuggestedAction(label="View preparation", action_type="navigate", target="/preparation"),
                SuggestedAction(label="Discover schemes", action_type="navigate", target="/discover"),
            ],
            source="rule_based",
        )

    # Check for category matches
    for category, keywords in _KEYWORD_MAP.items():
        if any(kw in message_lower for kw in keywords):
            # Find relevant schemes
            schemes = (
                db.query(Scheme)
                .filter(Scheme.category == category)
                .limit(3)
                .all()
            )
            refs = [
                SchemeReference(id=s.id, name=s.name, relevance=f"Related to {category}")
                for s in schemes
            ]
            actions = [
                SuggestedAction(label=f"View {s.name}", action_type="navigate", target=f"/schemes/{s.id}")
                for s in schemes[:2]
            ]
            actions.append(SuggestedAction(label="Discover more", action_type="navigate", target="/discover"))

            return AssistantResponse(
                response=responses.get(category, responses["help"]),
                language=lang,
                scheme_references=refs,
                suggested_actions=actions,
                source="rule_based",
            )

    # Check for general help
    if any(kw in message_lower for kw in _HELP_KEYWORDS):
        return AssistantResponse(
            response=responses["help"],
            language=lang,
            suggested_actions=[
                SuggestedAction(label="Discover schemes", action_type="navigate", target="/discover"),
                SuggestedAction(label="Check readiness", action_type="navigate", target="/readiness"),
            ],
            source="rule_based",
        )

    # Try AI provider if configured
    if settings.AI_PROVIDER and settings.AI_PROVIDER != "none":
        ai_response = _try_ai_provider(request, db, user_id)
        if ai_response:
            return ai_response

    # Default fallback
    fallback = (
        "I'm here to help you prepare. Try asking about education, farming, health, housing, or the documents you may need."
        if lang == "en"
        else "మీ అవసరాన్ని అర్థం చేసుకుంటున్నాను. మీరు విద్య, వ్యవసాయం, ఆరోగ్యం, గృహం లేదా పత్రాల గురించి అడగవచ్చు."
    )
    return AssistantResponse(
        response=fallback,
        language=lang,
        suggested_actions=[
            SuggestedAction(label="Discover schemes", action_type="navigate", target="/discover"),
        ],
        source="fallback",
    )


def _scheme_specific_response(db: Session, scheme_id: str, lang: str) -> AssistantResponse:
    """Generate a response about a specific scheme."""
    scheme = db.query(Scheme).filter(Scheme.id == scheme_id).first()
    if not scheme:
        msg = "I couldn't find that scheme." if lang == "en" else "ఆ పథకం కనుగొనబడలేదు."
        return AssistantResponse(response=msg, language=lang, source="rule_based")

    if lang == "en":
        response = (
            f"{scheme.name} is a {scheme.scope} {scheme.category.lower()} scheme. "
            f"{scheme.description} "
            f"Benefits: {scheme.benefits or 'See scheme details'}. "
            f"You'll need {len(scheme.documents_required or [])} documents. "
            f"Track it and check the Preparation page to get started."
        )
    else:
        response = (
            f"{scheme.name} ఒక {scheme.scope} {scheme.category} పథకం. "
            f"{scheme.description} "
            f"మీకు {len(scheme.documents_required or [])} పత్రాలు అవసరం. "
            f"దాన్ని ట్రాక్ చేసి, Preparation పేజీని చూడండి."
        )

    return AssistantResponse(
        response=response,
        language=lang,
        scheme_references=[
            SchemeReference(id=scheme.id, name=scheme.name, relevance="Requested scheme")
        ],
        suggested_actions=[
            SuggestedAction(label="View details", action_type="navigate", target=f"/schemes/{scheme.id}"),
            SuggestedAction(label="Track scheme", action_type="track", target=scheme.id),
        ],
        source="rule_based",
    )


def _try_ai_provider(
    request: AssistantRequest, db: Session, user_id: str
) -> Optional[AssistantResponse]:
    """Attempt to use configured AI provider. Returns None on failure."""
    try:
        from app.integrations.ai_provider import get_ai_response

        # Gather context from tracked schemes
        tracked = db.query(TrackedScheme).filter(TrackedScheme.user_id == user_id).all()
        scheme_ids = [t.scheme_id for t in tracked]
        schemes = db.query(Scheme).filter(Scheme.id.in_(scheme_ids)).all() if scheme_ids else []
        context_data = [{"name": s.name, "category": s.category, "description": s.description} for s in schemes[:5]]

        ai_text = get_ai_response(request.message, request.language, context_data)
        if ai_text:
            return AssistantResponse(
                response=ai_text,
                language=request.language,
                source="ai_provider",
            )
    except Exception:
        pass
    return None
