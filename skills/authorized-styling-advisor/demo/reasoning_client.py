from __future__ import annotations

import json
from typing import Any

from config import get_openai_api_key, get_openai_model, use_mock_model


def safe_parse_json(text: str) -> dict[str, Any]:
    cleaned = (text or "").strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            try:
                return json.loads(cleaned[start : end + 1])
            except json.JSONDecodeError as exc:
                return {
                    "reasoning_summary": "",
                    "main_visual_relationships_used": [],
                    "likely_main_issue": "",
                    "why_this_matters": "",
                    "linked_reference_ids": [],
                    "uncertainty_gate": {
                        "needed": True,
                        "reason": "reasoning_response_not_strict_json",
                        "missing_input_that_would_change_answer": "",
                    },
                    "shopping_gate": {
                        "shopping_related": False,
                        "requires_live_verification": False,
                        "stable_logic_only": "",
                    },
                    "body_sensitive_reframe": "",
                    "confidence": "LOW",
                    "no_final_advice": True,
                    "raw_text": text,
                    "error": f"JSON parse failed: {exc}",
                }
        return {
            "reasoning_summary": "",
            "main_visual_relationships_used": [],
            "likely_main_issue": "",
            "why_this_matters": "",
            "linked_reference_ids": [],
            "uncertainty_gate": {
                "needed": True,
                "reason": "reasoning_response_not_json",
                "missing_input_that_would_change_answer": "",
            },
            "shopping_gate": {
                "shopping_related": False,
                "requires_live_verification": False,
                "stable_logic_only": "",
            },
            "body_sensitive_reframe": "",
            "confidence": "LOW",
            "no_final_advice": True,
            "raw_text": text,
            "error": "JSON parse failed: no valid JSON object found",
        }


def _extract_response_text(response: Any) -> str:
    output_text = getattr(response, "output_text", None)
    if output_text:
        return output_text

    output = getattr(response, "output", None)
    if output:
        parts: list[str] = []
        for item in output:
            content = getattr(item, "content", None) or item.get("content", [])
            for chunk in content:
                chunk_type = getattr(chunk, "type", None) or chunk.get("type")
                if chunk_type in {"output_text", "text"}:
                    text_value = getattr(chunk, "text", None) or chunk.get("text", "")
                    if isinstance(text_value, dict):
                        text_value = text_value.get("value", "")
                    parts.append(str(text_value))
        if parts:
            return "\n".join(parts)
    return ""


def call_reasoning_model(
    observations: dict[str, Any],
    question: str,
    user_context: str,
    references: dict[str, str],
    prompt: str,
) -> dict[str, Any]:
    use_mock = use_mock_model()
    if use_mock:
        raise RuntimeError("USE_MOCK_MODEL=true; real reasoning call is disabled.")

    api_key = get_openai_api_key()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Set USE_MOCK_MODEL=true to use mock mode.")

    model = get_openai_model()

    try:
        from openai import OpenAI
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(
            "The openai package is not installed. Install it with `pip install openai` or enable mock mode."
        ) from exc

    client = OpenAI(api_key=api_key)
    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                ],
            }
        ],
    )

    raw_text = _extract_response_text(response)
    parsed = safe_parse_json(raw_text)
    if "raw_text" not in parsed:
        parsed["_raw_text"] = raw_text
    parsed["_model"] = model
    parsed["_question"] = question
    parsed["_user_context_present"] = bool(user_context.strip())
    parsed["_observation_keys"] = sorted(observations.keys())
    parsed["_loaded_reference_names"] = sorted(references.keys())
    return parsed
