from __future__ import annotations

import base64
import io
import json
from typing import Any

from PIL import Image
from config import get_openai_api_key, get_openai_model, use_mock_model


def pil_image_to_data_url(image: Image.Image) -> str:
    buffer = io.BytesIO()
    if image.mode not in {"RGB", "RGBA"}:
        image = image.convert("RGB")

    mime_type = "image/png" if image.mode == "RGBA" else "image/jpeg"
    save_format = "PNG" if image.mode == "RGBA" else "JPEG"
    image.save(buffer, format=save_format, quality=95)
    encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded}"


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
                    "image_quality": "poor",
                    "visible_items": [],
                    "salient_visual_relationships": [],
                    "silhouette": "",
                    "proportion_notes": "",
                    "color_material_notes": "",
                    "style_consistency_notes": "",
                    "photo_limitations": ["json_parse_failure"],
                    "uncertainties": ["vision_response_not_strict_json"],
                    "missing_inputs": [],
                    "shopping_related": False,
                    "requires_live_verification": False,
                    "body_sensitive_notes": "",
                    "confidence": "LOW",
                    "raw_text": text,
                    "error": f"JSON parse failed: {exc}",
                }
        return {
            "image_quality": "poor",
            "visible_items": [],
            "salient_visual_relationships": [],
            "silhouette": "",
            "proportion_notes": "",
            "color_material_notes": "",
            "style_consistency_notes": "",
            "photo_limitations": ["json_parse_failure"],
            "uncertainties": ["vision_response_not_json"],
            "missing_inputs": [],
            "shopping_related": False,
            "requires_live_verification": False,
            "body_sensitive_notes": "",
            "confidence": "LOW",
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


def call_vision_observation_model(
    image: Image.Image,
    question: str,
    user_context: str,
    prompt: str,
) -> dict[str, Any]:
    use_mock = use_mock_model()
    if use_mock:
        raise RuntimeError("USE_MOCK_MODEL=true; real vision observation call is disabled.")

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
    image_data_url = pil_image_to_data_url(image)

    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                    {"type": "input_image", "image_url": image_data_url},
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
    return parsed
