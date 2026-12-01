"""Provider-independent AI integration layer.

Supports configurable AI providers through backend environment variables.
The application remains functional for core features if the AI provider
is unavailable.
"""

from __future__ import annotations

import json
from typing import Any, Dict, List, Optional

from app.core.config import settings


def get_ai_response(
    message: str,
    language: str = "en",
    scheme_context: Optional[List[Dict[str, Any]]] = None,
) -> Optional[str]:
    """Get a response from the configured AI provider.

    Returns None if no provider is configured or if the request fails.
    All errors are caught to ensure graceful degradation.
    """
    if not settings.AI_PROVIDER or settings.AI_PROVIDER == "none":
        return None

    if not settings.AI_API_KEY:
        return None

    try:
        import httpx

        system_prompt = _build_system_prompt(language, scheme_context)

        if settings.AI_PROVIDER == "openai" or settings.AI_PROVIDER == "openai_compatible":
            return _call_openai_compatible(message, system_prompt)
        elif settings.AI_PROVIDER == "gemini":
            return _call_gemini(message, system_prompt)
        else:
            return None
    except Exception:
        return None


def _build_system_prompt(
    language: str, scheme_context: Optional[List[Dict[str, Any]]] = None
) -> str:
    lang_instruction = (
        "Respond in Telugu (తెలుగు)." if language == "te" else "Respond in English."
    )

    context_text = ""
    if scheme_context:
        context_text = "\n\nUser's tracked schemes:\n" + "\n".join(
            f"- {s['name']} ({s['category']}): {s['description']}"
            for s in scheme_context
        )

    return f"""You are FormSaathi, a helpful voice assistant for Indian government scheme discovery.
You help users understand government welfare schemes, their benefits, eligibility requirements,
and required documents. You guide users through preparation steps.

IMPORTANT RULES:
- Never invent scheme facts or eligibility criteria
- Never guarantee eligibility or approval
- Never claim an application has been submitted
- Always recommend verifying information on official portals
- Be clear when information is unavailable
- Use simple, accessible language
- {lang_instruction}
{context_text}"""


def _call_openai_compatible(message: str, system_prompt: str) -> Optional[str]:
    """Call an OpenAI-compatible API (OpenAI, Azure, local LLM servers)."""
    import httpx

    base_url = settings.AI_BASE_URL or "https://api.openai.com/v1"
    model = settings.AI_MODEL or "gpt-3.5-turbo"

    response = httpx.post(
        f"{base_url}/chat/completions",
        headers={
            "Authorization": f"Bearer {settings.AI_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message},
            ],
            "max_tokens": 500,
            "temperature": 0.7,
        },
        timeout=15.0,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]


def _call_gemini(message: str, system_prompt: str) -> Optional[str]:
    """Call the Gemini API."""
    import httpx

    model = settings.AI_MODEL or "gemini-pro"
    base_url = settings.AI_BASE_URL or "https://generativelanguage.googleapis.com/v1beta"

    response = httpx.post(
        f"{base_url}/models/{model}:generateContent",
        params={"key": settings.AI_API_KEY},
        headers={"Content-Type": "application/json"},
        json={
            "contents": [
                {"parts": [{"text": f"{system_prompt}\n\nUser: {message}"}]}
            ],
            "generationConfig": {"maxOutputTokens": 500, "temperature": 0.7},
        },
        timeout=15.0,
    )
    response.raise_for_status()
    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]
