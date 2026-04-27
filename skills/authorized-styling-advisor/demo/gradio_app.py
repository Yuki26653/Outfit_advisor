from __future__ import annotations

import json
import traceback
from pathlib import Path
from typing import Any
from tempfile import _TemporaryFileWrapper

import gradio as gr
import gradio.networking as gr_networking
from PIL import Image

from config import get_openai_api_key, get_openai_model, runtime_status, use_mock_model
from final_response_client import call_final_response_model, fallback_mock_final_response
from prompts import (
    build_final_response_prompt,
    build_styling_reasoning_prompt,
    build_vision_observation_prompt,
)
from reference_loader import load_references_for_query
from reasoning_client import call_reasoning_model
from vision_client import call_vision_observation_model


APP_DIR = Path(__file__).resolve().parent


def to_json_text(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2, default=str)


def _json_text(value: dict[str, Any]) -> str:
    return json.dumps(json.loads(json.dumps(value, ensure_ascii=False, default=str)), ensure_ascii=False, indent=2)


def coerce_image_input(image: Any) -> Image.Image | None:
    if image is None:
        return None
    if isinstance(image, Image.Image):
        return image
    if isinstance(image, str):
        return Image.open(image).convert("RGB")
    if isinstance(image, dict) and image.get("path"):
        return Image.open(image["path"]).convert("RGB")
    if isinstance(image, Path):
        return Image.open(image).convert("RGB")
    if isinstance(image, _TemporaryFileWrapper):
        return Image.open(image.name).convert("RGB")
    if hasattr(image, "name") and isinstance(getattr(image, "name"), str):
        return Image.open(image.name).convert("RGB")
    raise TypeError(f"Unsupported image input type: {type(image)!r}")


def mock_vision_observation(
    image: Image.Image | None,
    question: str,
    user_context: str,
) -> dict[str, Any]:
    if image is None:
        return {
            "image_quality": "poor",
            "visible_items": [],
            "salient_visual_relationships": [],
            "silhouette": "",
            "proportion_notes": "No image was provided, so proportion cannot be evaluated.",
            "color_material_notes": "No image was provided.",
            "style_consistency_notes": "No image was provided.",
            "photo_limitations": ["missing_image"],
            "uncertainties": ["missing_image"],
            "missing_inputs": ["outfit_image"],
            "shopping_related": any(k in (question or "") for k in ["淘宝", "店铺", "链接", "值得买吗", "能买吗"]),
            "requires_live_verification": any(k in (question or "") for k in ["淘宝", "店铺", "链接", "值得买吗", "能买吗"]),
            "body_sensitive_notes": "Cannot make body-specific reads without image evidence.",
            "confidence": "LOW",
        }

    width, height = image.size
    min_side = min(width, height)
    image_quality = "clear"
    photo_limitations: list[str] = []
    uncertainties: list[str] = []
    missing_inputs: list[str] = []

    if min_side < 768:
        image_quality = "partial"
        uncertainties.append("limited_resolution")
    if min_side < 480:
        image_quality = "poor"
        uncertainties.append("weak_visual_detail")
    if width / max(height, 1) > 1.1:
        photo_limitations.append("possibly_cropped_body_context")
        uncertainties.append("possibly_cropped_body_context")
        missing_inputs.append("full_body_relation")

    if any(word in (question or "") for word in ["头大", "腿短", "肩宽", "比例"]):
        photo_limitations.append("camera_angle_may_bias_body_read")

    if not user_context.strip():
        missing_inputs.extend(["body_context", "occasion", "style_goal"])

    visible_items = [
        "outfit_overview"
    ]

    return {
        "image_quality": image_quality,
        "visible_items": visible_items,
        "salient_visual_relationships": [
            "Current visible relation should be interpreted at reasoning layer rather than converted directly into advice."
        ],
        "silhouette": "mock silhouette read based on visible outline",
        "proportion_notes": "Mock observation keeps proportion as a visible relation, not a recommendation.",
        "color_material_notes": "Mock observation keeps color/material separate from final judgment.",
        "style_consistency_notes": "Mock observation keeps style consistency descriptive only.",
        "photo_limitations": photo_limitations[:1],
        "uncertainties": uncertainties[:1],
        "missing_inputs": sorted(set(missing_inputs))[:1],
        "shopping_related": any(k in (question or "") for k in ["淘宝", "店铺", "链接", "值得买吗", "能买吗"]),
        "requires_live_verification": any(k in (question or "") for k in ["淘宝", "店铺", "链接", "值得买吗", "能买吗"]),
        "body_sensitive_notes": "Body variables are treated as clothing-adaptation variables only." if any(word in (question or "") for word in ["头大", "腿短", "肩宽", "显胖", "身材", "胯宽"]) else "",
        "confidence": "LOW" if image_quality == "poor" else ("MEDIUM" if image_quality == "partial" else "MEDIUM_HIGH"),
    }


def mock_reasoning_notes(
    observations: dict[str, Any],
    question: str,
    user_context: str,
    reference_bundle: dict[str, Any],
) -> dict[str, Any]:
    q = question or ""
    query_type = reference_bundle["query_type"]
    live_verification = query_type["live_verification_required"] or observations.get("requires_live_verification", False)
    relationships = observations.get("salient_visual_relationships", [])[:2]
    body_sensitive_reframe = ""
    if any(word in q for word in ["肩宽", "腿短", "显胖", "头大", "胯宽", "身材"]):
        body_sensitive_reframe = "Keep the read on clothing relation, line, proportion, exposure, and cut rather than treating the body label as the diagnosis."

    if observations["image_quality"] == "poor" and "missing_image" in observations.get("uncertainties", []):
        return {
            "reasoning_summary": "The image evidence is too weak to support outfit-specific visual reasoning.",
            "main_visual_relationships_used": relationships,
            "likely_main_issue": "uncertainty_gate",
            "why_this_matters": "Without usable image evidence, any relation-level diagnosis would be unstable.",
            "linked_reference_ids": ["UT-001", "UT-012", "EXP-007"],
            "uncertainty_gate": {
                "needed": True,
                "reason": "No usable outfit image is available.",
                "missing_input_that_would_change_answer": "A clear full-body outfit image."
            },
            "shopping_gate": {
                "shopping_related": bool(live_verification),
                "requires_live_verification": bool(live_verification),
                "stable_logic_only": "Current product facts are not inferable here." if live_verification else "",
            },
            "body_sensitive_reframe": body_sensitive_reframe,
            "confidence": "LOW",
            "no_final_advice": True,
        }

    if query_type["is_shopping"] or observations.get("shopping_related"):
        return {
            "reasoning_summary": "The useful reasoning split is between stable shopping logic and current-fact verification.",
            "main_visual_relationships_used": relationships,
            "likely_main_issue": "shopping_logic_vs_live_verification",
            "why_this_matters": "A visually appealing item can still carry fit, material, or seller-image risk, and current product facts cannot be inferred from historical logic.",
            "linked_reference_ids": ["SR-001", "SR-003", "SR-010", "LV-001"],
            "uncertainty_gate": {
                "needed": not bool(user_context.strip()),
                "reason": "User fit context is thin." if not user_context.strip() else "",
                "missing_input_that_would_change_answer": "Height, occasion, wardrobe role, and budget." if not user_context.strip() else "",
            },
            "shopping_gate": {
                "shopping_related": True,
                "requires_live_verification": True,
                "stable_logic_only": "Use seller-image credibility, fit risk, and wardrobe-fit logic only; do not infer current price, stock, reviews, or seller reliability.",
            },
            "body_sensitive_reframe": body_sensitive_reframe,
            "confidence": "MEDIUM" if user_context.strip() else "LOW",
            "no_final_advice": True,
        }

    if "肩宽" in q:
        return {
            "reasoning_summary": "The strongest reasoning move is to avoid obeying the body label and instead test the clothing mechanism creating that read.",
            "main_visual_relationships_used": relationships,
            "likely_main_issue": "possible_self_misdiagnosis",
            "why_this_matters": "A shoulder complaint can be created by cut, exposure, upper-lower balance, or proportion rather than by a fixed body fact.",
            "linked_reference_ids": ["MM-003", "DH-011", "CP-001", "VB-007"],
            "uncertainty_gate": {
                "needed": observations["image_quality"] != "clear",
                "reason": "The image is not clear enough to stabilize the shoulder read." if observations["image_quality"] != "clear" else "",
                "missing_input_that_would_change_answer": "A clearer full-body front image." if observations["image_quality"] != "clear" else "",
            },
            "shopping_gate": {
                "shopping_related": False,
                "requires_live_verification": False,
                "stable_logic_only": "",
            },
            "body_sensitive_reframe": body_sensitive_reframe or "Reframe the question from a body label to neckline, sleeve, exposure, and upper-lower relation.",
            "confidence": "MEDIUM",
            "no_final_advice": True,
        }

    return {
        "reasoning_summary": "The reasoning should start from the strongest visible relation break rather than from isolated item judgment.",
        "main_visual_relationships_used": relationships,
        "likely_main_issue": "relation_first_read",
        "why_this_matters": "The most salient visual break usually determines whether the rest of the outfit reads coherent or disconnected.",
        "linked_reference_ids": ["MM-002", "MM-003", "DH-003", "CP-003"],
        "uncertainty_gate": {
            "needed": bool(observations["missing_inputs"]),
            "reason": "Some missing context could still change the strength of the read." if observations["missing_inputs"] else "",
            "missing_input_that_would_change_answer": observations["missing_inputs"][0] if observations["missing_inputs"] else "",
        },
        "shopping_gate": {
            "shopping_related": False,
            "requires_live_verification": False,
            "stable_logic_only": "",
        },
        "body_sensitive_reframe": body_sensitive_reframe,
        "confidence": "MEDIUM_HIGH" if observations["image_quality"] == "clear" else "MEDIUM",
        "no_final_advice": True,
    }


def build_uncertainty_notes(
    observations: dict[str, Any],
    reasoning_notes: dict[str, Any],
    live_verification_required: bool,
) -> str:
    notes: list[str] = []
    uncertainty_gate = reasoning_notes.get("uncertainty_gate", {}) or {}
    shopping_gate = reasoning_notes.get("shopping_gate", {}) or {}
    if observations["image_quality"] == "poor":
        notes.append("- Image evidence is weak, so confidence is narrowed before giving advice.")
    if observations.get("photo_limitations"):
        notes.append("- Photo limitations: " + ", ".join(observations["photo_limitations"]))
    if observations.get("missing_inputs"):
        notes.append("- Missing inputs: " + ", ".join(observations["missing_inputs"]))
    if uncertainty_gate.get("needed"):
        notes.append("- Reasoning uncertainty gate: " + str(uncertainty_gate.get("reason", "")))
        if uncertainty_gate.get("missing_input_that_would_change_answer"):
            notes.append("- Most answer-changing input: " + str(uncertainty_gate.get("missing_input_that_would_change_answer")))
    if live_verification_required or shopping_gate.get("requires_live_verification"):
        notes.append("- Shopping-related current facts require live verification and are not inferred from historical logic alone.")
    if not notes:
        notes.append("- No major uncertainty gate was triggered in this mock run.")
    return "\n".join(notes)


def should_use_mock_model() -> bool:
    return use_mock_model() or not get_openai_api_key()


def build_mode_status(
    configured_mock: bool,
    vision_mode: str,
    reasoning_mode: str,
    final_mode: str,
    notes: list[str] | None = None,
) -> str:
    status = runtime_status()
    api_key_prefix = status["api_key_prefix"] or "(none)"
    lines = [
        "## Runtime Status",
        "",
        f"- `env path`: `{status['env_path']}`",
        f"- `env exists`: `{str(status['env_exists']).lower()}`",
        f"- `api key found`: `{str(status['api_key_found']).lower()}`",
        f"- `api key prefix`: `{api_key_prefix}`",
        f"- `OPENAI_MODEL`: `{status['openai_model']}`",
        f"- `USE_MOCK_MODEL`: `{str(status['use_mock_model']).lower()}`",
        f"- `vision layer`: `{vision_mode}`",
        f"- `reasoning layer`: `{reasoning_mode}`",
        f"- `final response layer`: `{final_mode}`",
    ]
    if notes:
        lines.append("")
        lines.append("### Notes")
        lines.extend(f"- {note}" for note in notes)
    return "\n".join(lines)


def analyze_outfit(image_path, question, user_context):
    loaded_references_text = ""
    mode_status = build_mode_status(
        configured_mock=should_use_mock_model(),
        vision_mode="not_started",
        reasoning_mode="not_started",
        final_mode="not_started",
    )
    try:
        print("start analyze_outfit")
        image = coerce_image_input(image_path)
        if not (question or "").strip():
            raise ValueError("Please enter a question before running analysis.")

        reference_bundle = load_references_for_query(question)
        print("after reference loading")
        loaded_references_text = "\n".join(f"- {name}" for name in reference_bundle["loaded_names"])
        configured_mock = should_use_mock_model()
        api_key = get_openai_api_key()
        status_notes: list[str] = []
        vision_mode = "mock"
        reasoning_mode = "mock"
        final_mode = "mock"

        # Prompt builders are included in the scaffold to show the intended chain.
        vision_prompt = build_vision_observation_prompt(question, user_context)
        if image is None or configured_mock:
            observations = mock_vision_observation(image, question, user_context)
            vision_mode = "mock"
            if image is None:
                status_notes.append("No image was provided, so the vision layer stayed in mock-safe mode.")
            elif configured_mock:
                if use_mock_model():
                    status_notes.append("USE_MOCK_MODEL=true, so the vision layer did not call the API.")
                elif not api_key:
                    status_notes.append("OPENAI_API_KEY was not found from demo/.env, so the vision layer did not call the API.")
        else:
            try:
                observations = call_vision_observation_model(
                    image=image,
                    question=question,
                    user_context=user_context,
                    prompt=vision_prompt,
                )
                vision_mode = "real"
            except Exception as vision_exc:  # noqa: BLE001
                observations = mock_vision_observation(image, question, user_context)
                observations["uncertainties"].append(f"vision_api_fallback: {vision_exc}")
                observations["photo_limitations"] = observations.get("photo_limitations", []) + ["used_mock_fallback_after_api_error"]
                vision_mode = "mock_fallback"
                status_notes.append(f"Vision layer fell back to mock after API error: {vision_exc}")
        print("after vision call")

        _reasoning_prompt = build_styling_reasoning_prompt(
            observations,
            question,
            user_context,
            reference_bundle["references"],
        )
        if configured_mock:
            reasoning_notes = mock_reasoning_notes(
                observations,
                question,
                user_context,
                reference_bundle,
            )
            reasoning_mode = "mock"
            if configured_mock:
                status_notes.append("Reasoning layer is running in mock mode.")
        else:
            try:
                reasoning_notes = call_reasoning_model(
                    observations=observations,
                    question=question,
                    user_context=user_context,
                    references=reference_bundle["references"],
                    prompt=_reasoning_prompt,
                )
                reasoning_mode = "real"
            except Exception as reasoning_exc:  # noqa: BLE001
                reasoning_notes = mock_reasoning_notes(
                    observations,
                    question,
                    user_context,
                    reference_bundle,
                )
                reasoning_notes["uncertainty_gate"] = {
                    "needed": True,
                    "reason": f"reasoning_api_fallback: {reasoning_exc}",
                    "missing_input_that_would_change_answer": reasoning_notes.get("uncertainty_gate", {}).get("missing_input_that_would_change_answer", ""),
                }
                reasoning_mode = "mock_fallback"
                status_notes.append(f"Reasoning layer fell back to mock after API error: {reasoning_exc}")
        print("after reasoning call")
        _final_prompt = build_final_response_prompt(
            reasoning_notes=reasoning_notes,
            question=question,
            user_context=user_context,
            observations=observations,
            references=reference_bundle["references"],
        )
        if configured_mock:
            final_response = fallback_mock_final_response(reasoning_notes, question, user_context)
            final_mode = "mock"
            if configured_mock:
                status_notes.append("Final response layer is running in mock mode.")
        else:
            try:
                final_response = call_final_response_model(
                    observations=observations,
                    reasoning_notes=reasoning_notes,
                    question=question,
                    user_context=user_context,
                    references=reference_bundle["references"],
                    prompt=_final_prompt,
                )
                final_mode = "real"
            except Exception as final_exc:  # noqa: BLE001
                final_response = fallback_mock_final_response(reasoning_notes, question, user_context)
                reasoning_notes["uncertainty_gate"] = {
                    "needed": True,
                    "reason": f"final_response_api_fallback: {final_exc}",
                    "missing_input_that_would_change_answer": reasoning_notes.get("uncertainty_gate", {}).get("missing_input_that_would_change_answer", ""),
                }
                final_mode = "mock_fallback"
                status_notes.append(f"Final response layer fell back to mock after API error: {final_exc}")
        print("after final response call")
        uncertainty_notes = build_uncertainty_notes(
            observations,
            reasoning_notes,
            reference_bundle["live_verification_required"],
        )
        mode_status = build_mode_status(
            configured_mock=configured_mock,
            vision_mode=vision_mode,
            reasoning_mode=reasoning_mode,
            final_mode=final_mode,
            notes=status_notes,
        )
        print("before return")

        return (
            mode_status,
            to_json_text(observations),
            to_json_text(reasoning_notes),
            final_response,
            loaded_references_text,
            uncertainty_notes,
        )
    except Exception as exc:  # noqa: BLE001
        traceback.print_exc()
        traceback_summary = traceback.format_exc()
        error_observations = {
            "image_quality": "poor",
            "visible_items": [],
            "salient_visual_relationships": [],
            "silhouette": "",
            "proportion_notes": "Analysis failed before observation completed.",
            "color_material_notes": "",
            "style_consistency_notes": "",
            "photo_limitations": ["analysis_error"],
            "uncertainties": [str(exc)],
            "missing_inputs": [],
            "shopping_related": False,
            "requires_live_verification": False,
            "body_sensitive_notes": "",
            "confidence": "LOW",
        }
        error_reasoning = {
            "reasoning_summary": "",
            "main_visual_relationships_used": [],
            "likely_main_issue": "analysis_error",
            "why_this_matters": "",
            "linked_reference_ids": [],
            "uncertainty_gate": {
                "needed": True,
                "reason": str(exc),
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
        }
        return (
            build_mode_status(
                configured_mock=should_use_mock_model(),
                vision_mode="error",
                reasoning_mode="error",
                final_mode="error",
                notes=[f"Pipeline error: {exc}"],
            ),
            to_json_text(error_observations),
            to_json_text(error_reasoning),
            f"Based on the distilled advisor perspective from authorized materials, I could not complete this analysis.\n\n**Error:** `{exc}`",
            loaded_references_text,
            f"- Error: {exc}\n- Traceback summary:\n```text\n{traceback_summary[-2000:]}\n```",
        )


def build_demo() -> gr.Blocks:
    with gr.Blocks(title="Authorized Styling Advisor Demo") as demo:
        gr.Markdown(
            """
            # Authorized Styling Advisor Demo

            Local image-upload prototype for styling reasoning.

            This scaffold can run the full three-layer pipeline:

            - real vision observation
            - real reasoning notes
            - real final response

            or clearly fall back to mock mode when the environment is not ready.
            """
        )

        with gr.Row():
            with gr.Column(scale=1):
                image_input = gr.File(file_types=["image"], type="filepath", label="Upload outfit image")
                question_input = gr.Textbox(
                    label="Your question",
                    placeholder="例如：这套哪里不协调？为什么这样改？这件单品适合我吗？",
                    lines=3,
                )
                context_input = gr.Textbox(
                    label="Optional context: height, occasion, budget, style goal, wardrobe constraints",
                    placeholder="例如：160cm，通勤，预算 500 内，想显利落，不想太成熟",
                    lines=4,
                )
                analyze_button = gr.Button("Analyze", variant="primary")

            with gr.Column(scale=1):
                mode_status_output = gr.Markdown(label="Runtime mode / status")
                observations_output = gr.Textbox(label="Vision observations JSON", lines=18, max_lines=30)
                reasoning_output = gr.Textbox(label="Reasoning notes JSON", lines=18, max_lines=30)
                response_output = gr.Markdown(label="Styling response")
                loaded_refs_output = gr.Textbox(label="Loaded references", lines=8)
                uncertainty_output = gr.Markdown(label="Uncertainty / live verification notes")

        click_kwargs = dict(
            fn=analyze_outfit,
            inputs=[image_input, question_input, context_input],
            outputs=[
                mode_status_output,
                observations_output,
                reasoning_output,
                response_output,
                loaded_refs_output,
                uncertainty_output,
            ],
            api_name="analyze_outfit",
            queue=False,
        )
        try:
            analyze_button.click(
                **click_kwargs,
                api_visibility="undocumented",
            )
        except TypeError:
            analyze_button.click(
                **click_kwargs,
                show_api=False,
            )

    return demo


if __name__ == "__main__":
    demo = build_demo()
    gr_networking.url_ok = lambda *_args, **_kwargs: True
    try:
        demo.launch(
            server_name="127.0.0.1",
            server_port=7860,
            share=False,
            show_error=True,
            prevent_thread_lock=False,
        )
    except OSError:
        demo.launch(
            server_name="127.0.0.1",
            server_port=7861,
            share=False,
            show_error=True,
            prevent_thread_lock=False,
        )
