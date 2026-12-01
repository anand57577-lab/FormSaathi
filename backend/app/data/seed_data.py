"""Database seed data — government schemes for Telangana and Central.

Each scheme record includes structured eligibility, documents, and application steps.
Verification status is set to 'demo_data' — these are illustrative summaries,
not official information. Users must verify on official portals.
"""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.models.scheme import Scheme

COMMON_ELIGIBILITY = [
    {"label": "Identity and residency", "detail": "Identity and residence records may be requested by the official portal.", "status": "verify"},
    {"label": "Applicant profile", "detail": "Basic profile information appears relevant based on this demo.", "status": "match"},
    {"label": "Income or category criteria", "detail": "Limits vary and must be checked on the official source.", "status": "missing"},
]

DOCS = {
    "aadhaar": {"id": "aadhaar", "name": "Aadhaar card", "description": "Identity document; do not enter or upload its number here."},
    "income": {"id": "income", "name": "Income certificate", "description": "Current income proof from the relevant authority."},
    "residence": {"id": "residence", "name": "Residence certificate", "description": "Proof of residence or domicile, if requested."},
    "bank": {"id": "bank", "name": "Bank account details", "description": "Account proof for eligible benefit transfers."},
    "student": {"id": "student", "name": "Student ID", "description": "Current institution-issued identity card."},
    "photo": {"id": "photo", "name": "Passport-size photograph", "description": "A recent photograph in the requested format."},
    "caste": {"id": "caste", "name": "Caste certificate", "description": "Only where the scheme category requires it."},
}

SCHEMES = [
    {
        "id": "post-matric-scholarship",
        "name": "Post Matric Scholarship",
        "slug": "post-matric-scholarship",
        "category": "Education",
        "scope": "Telangana",
        "description": "Financial support for eligible students continuing education after Class 10.",
        "benefits": "Tuition fee reimbursement and maintenance support may be available.",
        "purpose": "Help eligible students continue post-matric education with reduced financial barriers.",
        "intended_for": "Students enrolled in recognised post-matric courses who meet notified conditions.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["income"], DOCS["student"], DOCS["bank"], DOCS["caste"]],
        "application_steps": ["Review the current notification", "Create or access the student portal account", "Complete the application", "Submit documents for verification"],
        "official_url": "https://telanganaepass.cgg.gov.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — verify on the official Telangana ePASS portal",
        "state_applicability": ["Telangana"],
    },
    {
        "id": "pm-kisan",
        "name": "PM-KISAN",
        "slug": "pm-kisan",
        "category": "Agriculture",
        "scope": "Central",
        "description": "Income support programme for eligible landholding farmer families.",
        "benefits": "Eligible beneficiaries may receive periodic direct benefit transfers.",
        "purpose": "Supplement financial needs for agricultural inputs and household expenses.",
        "intended_for": "Eligible landholding farmer families, subject to exclusions.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["bank"], DOCS["residence"]],
        "application_steps": ["Review eligibility and exclusions", "Prepare land and identity records", "Register through an authorised channel", "Track verification status"],
        "official_url": "https://pmkisan.gov.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — verify on the official PM-KISAN portal",
        "state_applicability": ["All"],
    },
    {
        "id": "pmay-urban",
        "name": "Pradhan Mantri Awas Yojana — Urban",
        "slug": "pmay-urban",
        "category": "Housing",
        "scope": "Central",
        "description": "Housing support for eligible urban households under current programme rules.",
        "benefits": "Housing assistance may be available based on the applicable vertical.",
        "purpose": "Support access to pucca housing for eligible urban households.",
        "intended_for": "Urban households meeting current programme criteria.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["income"], DOCS["residence"], DOCS["bank"]],
        "application_steps": ["Check current programme guidelines", "Confirm household and property details", "Apply through the official channel", "Complete local verification"],
        "official_url": "https://pmay-urban.gov.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — verify on the official PMAY-U portal",
        "state_applicability": ["All"],
    },
    {
        "id": "ayushman-bharat",
        "name": "Ayushman Bharat PM-JAY",
        "slug": "ayushman-bharat",
        "category": "Health",
        "scope": "Central",
        "description": "Health assurance support for eligible families at empanelled hospitals.",
        "benefits": "Cashless hospitalisation cover may be available for eligible families.",
        "purpose": "Reduce catastrophic healthcare expenditure for eligible households.",
        "intended_for": "Families included under current PM-JAY eligibility databases.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["residence"]],
        "application_steps": ["Check beneficiary status", "Locate an empanelled hospital or help desk", "Complete identity verification", "Use the issued health card if eligible"],
        "official_url": "https://pmjay.gov.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — verify on the official PM-JAY portal",
        "state_applicability": ["All"],
    },
    {
        "id": "sukanya-samriddhi",
        "name": "Sukanya Samriddhi Account",
        "slug": "sukanya-samriddhi",
        "category": "Women & Child Welfare",
        "scope": "Central",
        "description": "Small savings scheme intended to support the future needs of a girl child.",
        "benefits": "Government-backed savings with notified interest and tax treatment.",
        "purpose": "Encourage long-term savings for education and future needs.",
        "intended_for": "Guardians opening an account for an eligible girl child.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["residence"], DOCS["photo"]],
        "application_steps": ["Review current account rules", "Prepare guardian and child records", "Visit an authorised bank or post office", "Fund and maintain the account"],
        "official_url": "https://www.indiapost.gov.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — verify through India Post or an authorised bank",
        "state_applicability": ["All"],
    },
    {
        "id": "mudra",
        "name": "Pradhan Mantri MUDRA Yojana",
        "slug": "mudra",
        "category": "Employment",
        "scope": "Central",
        "description": "Credit support for eligible micro and small non-corporate enterprises.",
        "benefits": "Collateral-free business loans may be offered by participating lenders.",
        "purpose": "Support micro-enterprise creation and expansion.",
        "intended_for": "Eligible non-corporate, non-farm micro enterprises.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["bank"], DOCS["photo"], DOCS["residence"]],
        "application_steps": ["Prepare a simple business plan", "Compare participating lenders", "Submit the lender application", "Respond to lender verification"],
        "official_url": "https://www.mudra.org.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — lending decisions remain with participating institutions",
        "state_applicability": ["All"],
    },
    {
        "id": "pm-svanidhi",
        "name": "PM SVANidhi",
        "slug": "pm-svanidhi",
        "category": "Financial Assistance",
        "scope": "Central",
        "description": "Working capital support programme for eligible street vendors.",
        "benefits": "Collateral-free working capital loans and incentives may be available.",
        "purpose": "Help eligible street vendors restart and grow their livelihoods.",
        "intended_for": "Street vendors recognised under the current programme rules.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["bank"], DOCS["photo"]],
        "application_steps": ["Check vendor recognition records", "Prepare identity and bank details", "Apply through the official portal or local body", "Complete lender verification"],
        "official_url": "https://pmsvanidhi.mohua.gov.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — verify on the official PM SVANidhi portal",
        "state_applicability": ["All"],
    },
    {
        "id": "national-social-assistance",
        "name": "National Social Assistance Programme",
        "slug": "national-social-assistance",
        "category": "Social Welfare",
        "scope": "Central",
        "description": "Social assistance framework supporting eligible older persons, widows and persons with disabilities.",
        "benefits": "Pension or family assistance may apply under specific components.",
        "purpose": "Provide basic social assistance to eligible vulnerable households.",
        "intended_for": "People who meet the conditions of a notified NSAP component.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["income"], DOCS["bank"], DOCS["residence"]],
        "application_steps": ["Identify the relevant component", "Confirm local eligibility rules", "Apply through the state or local channel", "Complete verification"],
        "official_url": "https://nsap.nic.in/",
        "verification_status": "demo_data",
        "verification_note": "Demo summary — implementation details vary by state",
        "state_applicability": ["All"],
    },
    {
        "id": "rythu-bima",
        "name": "Rythu Bima",
        "slug": "rythu-bima",
        "category": "Agriculture",
        "scope": "Telangana",
        "description": "Group life insurance support for enrolled eligible farmers in Telangana.",
        "benefits": "Insurance support may be paid to a nominee under programme conditions.",
        "purpose": "Provide financial relief to the families of enrolled farmers.",
        "intended_for": "Eligible Telangana farmers enrolled under current rules.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["bank"], DOCS["residence"]],
        "application_steps": ["Check enrolment conditions locally", "Prepare farmer and nominee records", "Contact the agriculture office", "Complete nomination verification"],
        "verification_status": "demo_data",
        "verification_note": "Demo summary — confirm with the Telangana Agriculture Department",
        "state_applicability": ["Telangana"],
    },
    {
        "id": "kalyana-lakshmi",
        "name": "Kalyana Lakshmi / Shaadi Mubarak",
        "slug": "kalyana-lakshmi",
        "category": "Women & Child Welfare",
        "scope": "Telangana",
        "description": "Marriage assistance programme for eligible women from notified households.",
        "benefits": "One-time financial assistance may be available under current rules.",
        "purpose": "Offer financial support to eligible families at the time of marriage.",
        "intended_for": "Eligible Telangana residents meeting age, income and category conditions.",
        "eligibility": COMMON_ELIGIBILITY,
        "documents_required": [DOCS["aadhaar"], DOCS["income"], DOCS["residence"], DOCS["bank"], DOCS["photo"]],
        "application_steps": ["Review current age and income criteria", "Gather applicant and marriage records", "Apply through the official state channel", "Complete local verification"],
        "verification_status": "demo_data",
        "verification_note": "Demo summary — confirm on the Telangana ePASS portal",
        "state_applicability": ["Telangana"],
    },
]


def seed_schemes(db: Session) -> int:
    """Insert seed schemes. Skips existing records (upsert by id). Returns count inserted."""
    inserted = 0
    for scheme_data in SCHEMES:
        existing = db.query(Scheme).filter(Scheme.id == scheme_data["id"]).first()
        if existing:
            # Update existing record
            for key, value in scheme_data.items():
                setattr(existing, key, value)
        else:
            scheme = Scheme(**scheme_data)
            db.add(scheme)
            inserted += 1
    db.commit()
    return inserted


def run_seed(db: Session) -> dict:
    """Run all seed operations. Safe to call multiple times."""
    count = seed_schemes(db)
    return {"schemes_inserted": count, "total_schemes": len(SCHEMES)}
