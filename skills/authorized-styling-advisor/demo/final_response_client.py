from __future__ import annotations

from typing import Any

from config import get_openai_api_key, get_openai_model, use_mock_model


def _extract_response_text(response: Any) -> str:
    output_text = getattr(response, "output_text", None)
    if output_text:
        return output_text.strip()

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
            return "\n".join(parts).strip()
    return ""


def fallback_mock_final_response(reasoning_notes: dict[str, Any], question: str, user_context: str) -> str:
    confidence = reasoning_notes.get("confidence", "LOW")
    uncertainty_gate = reasoning_notes.get("uncertainty_gate", {}) or {}
    shopping_gate = reasoning_notes.get("shopping_gate", {}) or {}
    issue = str(reasoning_notes.get("likely_main_issue", "")).replace("_", " ")
    why = reasoning_notes.get("why_this_matters", reasoning_notes.get("reasoning_summary", ""))

    lines = [
        "基于授权材料提炼出的顾问视角，这里先给你一个直接判断。",
        "",
        f"更主要的问题不完全是表面那一项，而是 **{issue or '整体关系'}**。",
        "",
        why,
        "",
        "可以先从两三步最影响观感的关系下手：",
        "1. 先处理最强的视觉重心或断点，不要一上来抠细节。",
        "2. 再看量感、长度、风格语气是不是在同一层级上。",
        "3. 最后才补颜色、材质或局部完成度。",
        "",
        "低成本做法：先改最容易改变主观感受的一层关系。",
        "更强一点的做法：围绕主问题把整套的轮廓和风格连续性一起重建。",
    ]

    if uncertainty_gate.get("needed"):
        lines.extend(
            [
                "",
                "现在最关键的缺口是：" + str(uncertainty_gate.get("missing_input_that_would_change_answer", "") or uncertainty_gate.get("reason", "")),
            ]
        )

    if shopping_gate.get("requires_live_verification"):
        lines.extend(
            [
                "",
                "如果这已经变成购物判断，那当前商品/店铺事实还是要实时验证，我这里只能给稳定判断逻辑，不能替你下当前购买结论。",
            ]
        )

    lines.extend(
        [
            "",
            f"置信度：{confidence}",
        ]
    )

    return "\n".join(lines)


def call_final_response_model(
    observations: dict[str, Any],
    reasoning_notes: dict[str, Any],
    question: str,
    user_context: str,
    references: dict[str, str],
    prompt: str,
) -> str:
    use_mock = use_mock_model()
    if use_mock:
        raise RuntimeError("USE_MOCK_MODEL=true; real final response call is disabled.")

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

    text = _extract_response_text(response)
    if not text:
        raise RuntimeError("Final response model returned empty text.")
    return text
