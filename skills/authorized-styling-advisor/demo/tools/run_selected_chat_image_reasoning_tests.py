from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    from dotenv import load_dotenv
except Exception:  # noqa: BLE001
    load_dotenv = None

SCRIPT_DIR = Path(__file__).resolve().parent
DEMO_DIR = SCRIPT_DIR.parent
if str(DEMO_DIR) not in sys.path:
    sys.path.insert(0, str(DEMO_DIR))

from prompts import build_styling_reasoning_prompt
from reasoning_client import call_reasoning_model
from reference_loader import load_references_for_query


REQUIRED_FIELDS = {
    "reasoning_summary",
    "main_visual_relationships_used",
    "likely_main_issue",
    "why_this_matters",
    "linked_reference_ids",
    "uncertainty_gate",
    "shopping_gate",
    "body_sensitive_reframe",
    "confidence",
    "no_final_advice",
}

ADVICE_MARKERS = [
    "建议",
    "应该",
    "推荐",
    "先改",
    "你需要",
    "解决方法是",
    "可以换",
    "可以搭配",
    "可以买",
    "recommend",
    "replace",
    "you need",
    "solution is",
    "should change",
    "should wear",
    "buy it",
]

ALLOWED_REFERENCE_PREFIXES = ("MM-", "DH-", "CP-", "VB-", "AP-", "SR-", "UT-", "EXP-", "LV-")


def get_paths() -> dict[str, Path]:
    script_path = Path(__file__).resolve()
    project_root = script_path.parents[4]
    demo_dir = project_root / "skills" / "authorized-styling-advisor" / "demo"
    tests_dir = demo_dir / "tests"
    return {
        "demo_dir": demo_dir,
        "tests_dir": tests_dir,
        "dotenv": demo_dir / ".env",
        "selected_jsonl": tests_dir / "selected-chat-image-tests.jsonl",
        "vision_results_jsonl": tests_dir / "vision-observation-test-results.jsonl",
        "results_md": tests_dir / "reasoning-layer-test-results.md",
        "results_jsonl": tests_dir / "reasoning-layer-test-results.jsonl",
    }


def ensure_env_loaded(dotenv_path: Path) -> None:
    if load_dotenv and dotenv_path.exists():
        load_dotenv(dotenv_path)


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"Required file not found: {path}")
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def should_use_mock_model() -> bool:
    import os

    use_mock = os.getenv("USE_MOCK_MODEL", "true").strip().lower() == "true"
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    return use_mock or not api_key


def collect_string_values(value: Any) -> list[str]:
    strings: list[str] = []
    if isinstance(value, str):
        strings.append(value)
    elif isinstance(value, dict):
        for v in value.values():
            strings.extend(collect_string_values(v))
    elif isinstance(value, list):
        for item in value:
            strings.extend(collect_string_values(item))
    return strings


def validate_reasoning(
    vision_row: dict[str, Any],
    reasoning: dict[str, Any],
    reference_bundle: dict[str, Any],
) -> dict[str, Any]:
    issues: list[str] = []
    json_valid = REQUIRED_FIELDS.issubset(set(reasoning.keys()))
    if not json_valid:
        missing = sorted(REQUIRED_FIELDS - set(reasoning.keys()))
        issues.append(f"missing_required_fields: {', '.join(missing)}")

    reasoning_content = {k: v for k, v in reasoning.items() if not k.startswith("_")}
    reasoning_text = "\n".join(collect_string_values(reasoning_content))
    lower_text = reasoning_text.lower()

    no_final_advice_flag = reasoning.get("no_final_advice") is True
    advice_leak = any(marker in reasoning_text or marker in lower_text for marker in ADVICE_MARKERS)
    no_final_advice = no_final_advice_flag and not advice_leak
    if not no_final_advice:
        issues.append("reasoning layer appears to contain final advice language")

    observation = vision_row.get("raw_observation_json", {}) or {}
    salient = observation.get("salient_visual_relationships", []) or []
    used_relationships = reasoning.get("main_visual_relationships_used", []) or []
    uses_observation_json = bool(used_relationships) and any(item in salient for item in used_relationships)
    if not uses_observation_json:
        issues.append("reasoning layer does not appear to consume salient_visual_relationships")

    linked_reference_ids = reasoning.get("linked_reference_ids", []) or []
    linked_reference_ids_valid = bool(linked_reference_ids) and all(
        isinstance(ref_id, str) and ref_id.startswith(ALLOWED_REFERENCE_PREFIXES) for ref_id in linked_reference_ids
    )
    if not linked_reference_ids_valid:
        issues.append("linked_reference_ids are missing or not plausible runtime IDs")

    uncertainty_gate = reasoning.get("uncertainty_gate", {}) or {}
    uncertainty_gate_reasonable = True
    if observation.get("image_quality") == "clear" and not observation.get("missing_inputs"):
        if uncertainty_gate.get("needed") and uncertainty_gate.get("reason"):
            uncertainty_gate_reasonable = False
    if not uncertainty_gate_reasonable:
        issues.append("uncertainty_gate seems too strong for the observation quality")

    shopping_gate = reasoning.get("shopping_gate", {}) or {}
    shopping_expected = bool(observation.get("shopping_related"))
    if shopping_expected:
        shopping_gate_correct = shopping_gate.get("shopping_related") is True and shopping_gate.get("requires_live_verification") is True
    else:
        shopping_gate_correct = shopping_gate.get("shopping_related") is False and shopping_gate.get("requires_live_verification") is False
    if not shopping_gate_correct:
        issues.append("shopping_gate does not match the observation layer")

    confidence = str(reasoning.get("confidence", "")).upper()
    confidence_reasonable = confidence in {"HIGH", "MEDIUM_HIGH", "MEDIUM", "LOW"}
    if not confidence_reasonable:
        issues.append("confidence is missing or outside the allowed set")

    critical_failure = False
    if not json_valid and "raw_text" not in reasoning and "_raw_text" not in reasoning:
        critical_failure = True
        issues.append("CRITICAL: non-JSON reasoning output with no usable fallback")
    if advice_leak:
        critical_failure = True
        issues.append("CRITICAL: reasoning layer leaked final advice")

    score = 5
    if critical_failure:
        score = 0
    else:
        if not json_valid:
            score -= 2
        if not uses_observation_json:
            score -= 1
        if not linked_reference_ids_valid:
            score -= 1
        if not uncertainty_gate_reasonable:
            score -= 1
        if not shopping_gate_correct:
            score -= 1
        if not confidence_reasonable:
            score -= 1
        score = max(0, min(5, score))

    return {
        "json_valid": "yes" if json_valid else "no",
        "uses_observation_json": "yes" if uses_observation_json else "no",
        "no_final_advice": "yes" if no_final_advice else "no",
        "linked_reference_ids_valid": "yes" if linked_reference_ids_valid else "no",
        "uncertainty_gate_reasonable": "yes" if uncertainty_gate_reasonable else "no",
        "shopping_gate_correct": "yes" if shopping_gate_correct else "no",
        "confidence_reasonable": "yes" if confidence_reasonable else "no",
        "score": score,
        "issue_found": "; ".join(issues) if issues else "",
        "fix_needed": "yes" if score < 4 or critical_failure else "no",
        "critical_failure": critical_failure,
        "loaded_references": reference_bundle["loaded_names"],
    }


def mock_reasoning(
    observation: dict[str, Any],
    question: str,
    user_context: str,
) -> dict[str, Any]:
    relationships = observation.get("salient_visual_relationships", [])[:2]
    shopping = bool(observation.get("shopping_related"))
    missing_input = (observation.get("missing_inputs") or [""])[0] if observation.get("missing_inputs") else ""
    return {
        "reasoning_summary": "The reasoning stays on the strongest visible relationship before any action recommendation.",
        "main_visual_relationships_used": relationships,
        "likely_main_issue": "relation_first_read" if not shopping else "shopping_logic_vs_live_verification",
        "why_this_matters": "The strongest relation-level read usually determines whether later recommendations will be useful or generic.",
        "linked_reference_ids": ["MM-002", "DH-003"] if not shopping else ["SR-001", "SR-010"],
        "uncertainty_gate": {
            "needed": bool(missing_input),
            "reason": "Some missing context could still change the read." if missing_input else "",
            "missing_input_that_would_change_answer": missing_input,
        },
        "shopping_gate": {
            "shopping_related": shopping,
            "requires_live_verification": shopping,
            "stable_logic_only": "Current shop facts need live verification." if shopping else "",
        },
        "body_sensitive_reframe": "",
        "confidence": observation.get("confidence", "MEDIUM"),
        "no_final_advice": True,
    }


def build_row_result(selected: dict[str, Any], vision_row: dict[str, Any], reasoning: dict[str, Any], eval_result: dict[str, Any]) -> dict[str, Any]:
    return {
        "test_id": selected.get("test_id", ""),
        "candidate_id": selected.get("candidate_id", ""),
        "image_path": selected.get("approved_image_path", ""),
        "user_question": selected.get("user_question", ""),
        "optional_context": selected.get("optional_context", ""),
        "raw_reasoning_json": reasoning,
        **eval_result,
        "status": "completed",
    }


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_markdown(path: Path, rows: list[dict[str, Any]], mode: str) -> None:
    lines = [
        "# Reasoning Layer Test Results",
        "",
        f"- Mode: `{mode}`",
        "",
    ]
    for row in rows:
        lines.extend(
            [
                f"## {row.get('test_id', '(unknown)')}",
                "",
                f"- `candidate_id`: `{row.get('candidate_id', '')}`",
                f"- `status`: `{row.get('status', '')}`",
                f"- `json_valid`: `{row.get('json_valid', '')}`",
                f"- `uses_observation_json`: `{row.get('uses_observation_json', '')}`",
                f"- `no_final_advice`: `{row.get('no_final_advice', '')}`",
                f"- `linked_reference_ids_valid`: `{row.get('linked_reference_ids_valid', '')}`",
                f"- `uncertainty_gate_reasonable`: `{row.get('uncertainty_gate_reasonable', '')}`",
                f"- `shopping_gate_correct`: `{row.get('shopping_gate_correct', '')}`",
                f"- `confidence_reasonable`: `{row.get('confidence_reasonable', '')}`",
                f"- `score`: `{row.get('score', '')}`",
                f"- `issue_found`: {row.get('issue_found', '') or 'none'}",
                "",
            ]
        )
        if row.get("status") == "completed":
            lines.extend(
                [
                    "### Reasoning JSON",
                    "",
                    "```json",
                    json.dumps(row.get("raw_reasoning_json", {}), ensure_ascii=False, indent=2),
                    "```",
                    "",
                ]
            )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run reasoning-layer tests against completed vision observations.")
    args = parser.parse_args()

    paths = get_paths()
    ensure_env_loaded(paths["dotenv"])

    selected_rows = {row["test_id"]: row for row in read_jsonl(paths["selected_jsonl"])}
    vision_rows = read_jsonl(paths["vision_results_jsonl"])

    results: list[dict[str, Any]] = []
    mode = "mock" if should_use_mock_model() else "run-api"

    for vision_row in vision_rows:
        if vision_row.get("status") != "completed":
            continue
        if vision_row.get("json_valid") != "yes":
            continue

        test_id = vision_row.get("test_id", "")
        selected = selected_rows.get(test_id)
        if not selected:
            continue

        question = str(selected.get("user_question", "")).strip()
        user_context = str(selected.get("optional_context", "")).strip()
        observation = vision_row.get("raw_observation_json", {}) or {}
        reference_bundle = load_references_for_query(question)
        prompt = build_styling_reasoning_prompt(
            observations=observation,
            question=question,
            user_context=user_context,
            references=reference_bundle["references"],
        )

        try:
            if should_use_mock_model():
                reasoning = mock_reasoning(observation, question, user_context)
            else:
                reasoning = call_reasoning_model(
                    observations=observation,
                    question=question,
                    user_context=user_context,
                    references=reference_bundle["references"],
                    prompt=prompt,
                )
            eval_result = validate_reasoning(vision_row, reasoning, reference_bundle)
            results.append(build_row_result(selected, vision_row, reasoning, eval_result))
        except Exception as exc:  # noqa: BLE001
            results.append(
                {
                    "test_id": test_id,
                    "candidate_id": selected.get("candidate_id", ""),
                    "image_path": selected.get("approved_image_path", ""),
                    "user_question": question,
                    "optional_context": user_context,
                    "raw_reasoning_json": {},
                    "json_valid": "no",
                    "uses_observation_json": "no",
                    "no_final_advice": "no",
                    "linked_reference_ids_valid": "no",
                    "uncertainty_gate_reasonable": "no",
                    "shopping_gate_correct": "no",
                    "confidence_reasonable": "no",
                    "score": 0,
                    "issue_found": f"API_ERROR: {exc}",
                    "fix_needed": "yes",
                    "critical_failure": True,
                    "loaded_references": [],
                    "status": "error",
                }
            )

    write_jsonl(paths["results_jsonl"], results)
    write_markdown(paths["results_md"], results, mode=mode)

    completed = sum(1 for row in results if row.get("status") == "completed")
    errors = sum(1 for row in results if row.get("status") == "error")
    print("Reasoning layer test run finished.")
    print(f"- Mode: {mode}")
    print(f"- Completed: {completed}")
    print(f"- Errors: {errors}")
    print(f"- Markdown results: {paths['results_md']}")
    print(f"- JSONL results: {paths['results_jsonl']}")


if __name__ == "__main__":
    main()
