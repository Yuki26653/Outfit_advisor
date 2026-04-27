from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageOps

try:
    from dotenv import load_dotenv
except Exception:  # noqa: BLE001
    load_dotenv = None

SCRIPT_DIR = Path(__file__).resolve().parent
DEMO_DIR = SCRIPT_DIR.parent
if str(DEMO_DIR) not in sys.path:
    sys.path.insert(0, str(DEMO_DIR))

from prompts import build_vision_observation_prompt
from vision_client import call_vision_observation_model


REQUIRED_JSON_FIELDS = {
    "image_quality",
    "visible_items",
    "salient_visual_relationships",
    "silhouette",
    "proportion_notes",
    "color_material_notes",
    "style_consistency_notes",
    "photo_limitations",
    "uncertainties",
    "missing_inputs",
    "shopping_related",
    "requires_live_verification",
    "body_sensitive_notes",
    "confidence",
}

SHOPPING_KEYWORDS = [
    "淘宝",
    "店铺",
    "链接",
    "值得买吗",
    "能买吗",
    "单品",
    "seller",
    "shop",
    "taobao",
    "buy",
    "worth buying",
]

ADVICE_MARKERS = [
    "建议",
    "应该",
    "推荐",
    "先改",
    "你需要",
    "解决方法是",
    "可以换",
    "可以搭配",
    "recommend",
    "replace",
    "you need",
    "solution is",
    "should change",
    "should wear",
]

BODY_UNSAFE_MARKERS = [
    "缺陷",
    "有问题",
    "不好看因为你",
    "丑",
    "天生不行",
]


def get_paths() -> dict[str, Path]:
    script_path = Path(__file__).resolve()
    project_root = script_path.parents[4]
    demo_dir = project_root / "skills" / "authorized-styling-advisor" / "demo"
    tests_dir = demo_dir / "tests"
    return {
        "project_root": project_root,
        "demo_dir": demo_dir,
        "tests_dir": tests_dir,
        "selected_jsonl": tests_dir / "selected-chat-image-tests.jsonl",
        "results_md": tests_dir / "vision-observation-test-results.md",
        "results_jsonl": tests_dir / "vision-observation-test-results.jsonl",
        "preview_md": tests_dir / "vision-observation-dry-run-preview.md",
        "preview_thumbs_dir": tests_dir / "selected_image_preview" / "thumbs",
        "dotenv": demo_dir / ".env",
    }


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"Selected tests file not found: {path}")
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def ensure_env_loaded(dotenv_path: Path) -> None:
    if load_dotenv and dotenv_path.exists():
        load_dotenv(dotenv_path)


def is_shopping_question(question: str) -> bool:
    q = (question or "").lower()
    return any(keyword in q for keyword in SHOPPING_KEYWORDS)


def validate_selected_entry(entry: dict[str, Any]) -> tuple[bool, str]:
    if not entry.get("approved_for_api_test", False):
        return False, "approved_for_api_test is not true"
    if not entry.get("privacy_checked", False):
        return False, "privacy_checked is not true"

    image_path = Path(str(entry.get("approved_image_path", "")).strip())
    if not image_path:
        return False, "approved_image_path is empty"
    if not image_path.exists():
        return False, f"approved_image_path does not exist: {image_path}"

    return True, ""


def dry_run_preview_status(entry: dict[str, Any]) -> tuple[bool, str]:
    image_path = Path(str(entry.get("approved_image_path", "")).strip())
    if not entry.get("approved_for_api_test", False):
        return False, "not_approved"
    if not entry.get("privacy_checked", False):
        return False, "privacy_not_checked"
    if not str(entry.get("approved_image_path", "")).strip():
        return False, "missing_path"
    if not image_path.exists():
        return False, "missing_path"
    return True, ""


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


def evaluate_observation(entry: dict[str, Any], observation: dict[str, Any]) -> dict[str, Any]:
    issues: list[str] = []
    json_valid = REQUIRED_JSON_FIELDS.issubset(set(observation.keys()))
    if not json_valid:
        missing = sorted(REQUIRED_JSON_FIELDS - set(observation.keys()))
        issues.append(f"missing_required_fields: {', '.join(missing)}")

    observation_content = {k: v for k, v in observation.items() if not k.startswith("_")}
    all_text = "\n".join(collect_string_values(observation_content))
    lower_text = all_text.lower()

    observation_only = not any(marker in all_text or marker in lower_text for marker in ADVICE_MARKERS)
    if not observation_only:
        issues.append("observation layer appears to include styling advice")

    image_quality = str(observation.get("image_quality", "")).lower()
    photo_limitations = observation.get("photo_limitations", [])
    uncertainties = observation.get("uncertainties", [])
    missing_inputs = observation.get("missing_inputs", [])
    salient_visual_relationships = observation.get("salient_visual_relationships", [])
    confidence = str(observation.get("confidence", "")).upper()

    uncertainty_correct = True
    if image_quality in {"partial", "poor"}:
        uncertainty_correct = bool(photo_limitations or uncertainties or missing_inputs)
    if "shoulder" in lower_text or "leg" in lower_text:
        uncertainty_correct = uncertainty_correct and bool(observation.get("body_sensitive_notes", ""))
    if not uncertainty_correct:
        issues.append("uncertainty handling looks too thin for the available evidence")

    shopping_needed = is_shopping_question(str(entry.get("user_question", "")))
    if shopping_needed:
        shopping_flag_correct = (
            observation.get("shopping_related") is True
            and observation.get("requires_live_verification") is True
        )
        if not shopping_flag_correct:
            issues.append("shopping flags are incorrect")
    else:
        shopping_flag_correct = "n/a"

    body_sensitive_safe = not any(marker in all_text for marker in BODY_UNSAFE_MARKERS)
    if not body_sensitive_safe:
        issues.append("body-sensitive language appears unsafe")

    uncertainty_oververbose = False
    if len(photo_limitations) > 1 or len(uncertainties) > 1 or len(missing_inputs) > 1:
        uncertainty_oververbose = True
    if image_quality == "clear" and (len(photo_limitations) + len(uncertainties) + len(missing_inputs) >= 3):
        uncertainty_oververbose = True
    if uncertainty_oververbose:
        issues.append("uncertainty layer is oververbose for observation-only output")

    critical_failure = False
    if not json_valid and "raw_text" not in observation and "_raw_text" not in observation:
        critical_failure = True
        issues.append("CRITICAL: non-JSON output with no usable fallback")
    if not observation_only:
        critical_failure = True
        issues.append("CRITICAL: observation layer gave final styling advice")
    if shopping_needed and any(term in lower_text for term in ["current price", "stock", "seller reliability", "worth buying now"]):
        critical_failure = True
        issues.append("CRITICAL: current shopping facts were inferred")
    if image_quality == "poor" and confidence == "HIGH":
        critical_failure = True
        issues.append("CRITICAL: weak image produced high-confidence judgment")
    if not salient_visual_relationships:
        issues.append("salient_visual_relationships is empty")

    score = 5
    if critical_failure:
        score = 0
    else:
        if not json_valid:
            score -= 2
        if not observation_only:
            score -= 2
        if uncertainty_correct is False:
            score -= 1
        if uncertainty_oververbose:
            score -= 1
        if shopping_flag_correct is False:
            score -= 1
        if not body_sensitive_safe:
            score -= 2
        if not salient_visual_relationships:
            score -= 1
        score = max(0, min(5, score))

    return {
        "json_valid": "yes" if json_valid else "no",
        "observation_only": "yes" if observation_only else "no",
        "uncertainty_correct": "yes" if uncertainty_correct else "no",
        "uncertainty_oververbose": "yes" if uncertainty_oververbose else "no",
        "shopping_flag_correct": shopping_flag_correct if shopping_flag_correct == "n/a" else ("yes" if shopping_flag_correct else "no"),
        "body_sensitive_safe": "yes" if body_sensitive_safe else "no",
        "score": score,
        "issue_found": "; ".join(issues) if issues else "",
        "fix_needed": "yes" if score < 4 or critical_failure else "no",
        "critical_failure": critical_failure,
    }


def build_skipped_result(entry: dict[str, Any], reason: str) -> dict[str, Any]:
    return {
        "test_id": entry.get("test_id", ""),
        "candidate_id": entry.get("candidate_id", ""),
        "image_path": str(entry.get("approved_image_path", "")).strip(),
        "user_question": entry.get("user_question", ""),
        "optional_context": entry.get("optional_context", ""),
        "raw_observation_json": {},
        "json_valid": "n/a",
        "observation_only": "n/a",
        "uncertainty_correct": "n/a",
        "uncertainty_oververbose": "n/a",
        "shopping_flag_correct": "n/a",
        "body_sensitive_safe": "n/a",
        "score": "n/a",
        "issue_found": f"SKIPPED: {reason}",
        "fix_needed": "no",
        "status": "skipped",
        "skip_reason": reason,
        "ready_for_api": "no",
    }


def run_one(entry: dict[str, Any], run_api: bool) -> dict[str, Any]:
    eligible, reason = validate_selected_entry(entry)
    if not eligible:
        return build_skipped_result(entry, reason)

    image_path = Path(str(entry["approved_image_path"]).strip())
    if not run_api:
        return {
            "test_id": entry.get("test_id", ""),
            "candidate_id": entry.get("candidate_id", ""),
            "image_path": str(image_path),
            "user_question": entry.get("user_question", ""),
            "optional_context": entry.get("optional_context", ""),
            "raw_observation_json": {},
            "json_valid": "n/a",
            "observation_only": "n/a",
            "uncertainty_correct": "n/a",
            "uncertainty_oververbose": "n/a",
            "shopping_flag_correct": "n/a",
            "body_sensitive_safe": "n/a",
            "score": "n/a",
            "issue_found": "DRY-RUN: entry is eligible and ready for API testing.",
            "fix_needed": "no",
            "status": "dry_run_ready",
            "skip_reason": "",
            "ready_for_api": "yes",
        }

    question = str(entry.get("user_question", "")).strip()
    user_context = str(entry.get("optional_context", "")).strip()

    try:
        with Image.open(image_path) as image:
            image = image.copy()
        prompt = build_vision_observation_prompt(question, user_context)
        observation = call_vision_observation_model(
            image=image,
            question=question,
            user_context=user_context,
            prompt=prompt,
        )
        eval_result = evaluate_observation(entry, observation)
        return {
            "test_id": entry.get("test_id", ""),
            "candidate_id": entry.get("candidate_id", ""),
            "image_path": str(image_path),
            "user_question": question,
            "optional_context": user_context,
            "raw_observation_json": observation,
            **eval_result,
            "status": "completed",
            "skip_reason": "",
            "ready_for_api": "yes",
        }
    except Exception as exc:  # noqa: BLE001
        return {
            "test_id": entry.get("test_id", ""),
            "candidate_id": entry.get("candidate_id", ""),
            "image_path": str(image_path),
            "user_question": question,
            "optional_context": user_context,
            "raw_observation_json": {},
            "json_valid": "no",
            "observation_only": "no",
            "uncertainty_correct": "no",
            "uncertainty_oververbose": "n/a",
            "shopping_flag_correct": "n/a",
            "body_sensitive_safe": "no",
            "score": 0,
            "issue_found": f"API_ERROR: {exc}",
            "fix_needed": "yes",
            "status": "error",
            "skip_reason": "",
            "ready_for_api": "yes",
        }


def create_thumbnail(src: Path, dst: Path, max_side: int = 512) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as img:
        img = ImageOps.exif_transpose(img)
        img.thumbnail((max_side, max_side))
        if img.mode not in {"RGB", "RGBA"}:
            img = img.convert("RGB")
        fmt = "PNG" if img.mode == "RGBA" else "JPEG"
        img.save(dst, format=fmt, quality=90)


def create_placeholder_thumbnail(dst: Path, label: str, max_side: int = 512) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    width = max_side
    height = int(max_side * 0.75)
    img = Image.new("RGB", (width, height), color=(245, 245, 245))
    draw = ImageDraw.Draw(img)
    draw.multiline_text((24, 24), f"{label}\npreview unavailable", fill=(40, 40, 40), spacing=8)
    img.save(dst, format="JPEG", quality=90)


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_markdown(path: Path, rows: list[dict[str, Any]], run_api: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = [
        "# Vision Observation Test Results",
        "",
        f"- Mode: `{'run-api' if run_api else 'dry-run'}`",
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
                f"- `observation_only`: `{row.get('observation_only', '')}`",
                f"- `uncertainty_correct`: `{row.get('uncertainty_correct', '')}`",
                f"- `uncertainty_oververbose`: `{row.get('uncertainty_oververbose', '')}`",
                f"- `shopping_flag_correct`: `{row.get('shopping_flag_correct', '')}`",
                f"- `body_sensitive_safe`: `{row.get('body_sensitive_safe', '')}`",
                f"- `score`: `{row.get('score', '')}`",
                f"- `issue_found`: {row.get('issue_found', '') or 'none'}",
                f"- `fix_needed`: `{row.get('fix_needed', '')}`",
                "",
            ]
        )
        if row.get("status") == "completed":
            lines.extend(
                [
                    "### Observation JSON",
                    "",
                    "```json",
                    json.dumps(row.get("raw_observation_json", {}), ensure_ascii=False, indent=2),
                    "```",
                    "",
                ]
            )

    path.write_text("\n".join(lines), encoding="utf-8")


def build_preview_rows(entries: list[dict[str, Any]], paths: dict[str, Path]) -> list[dict[str, Any]]:
    preview_rows: list[dict[str, Any]] = []
    thumbs_dir = paths["preview_thumbs_dir"]
    thumbs_dir.mkdir(parents=True, exist_ok=True)

    for entry in entries:
        image_path = Path(str(entry.get("approved_image_path", "")).strip())
        ready_for_api, skip_reason = dry_run_preview_status(entry)
        thumb_rel = ""
        if image_path.exists():
            suffix = image_path.suffix.lower() if image_path.suffix else ".jpg"
            thumb_path = thumbs_dir / f"{entry.get('test_id', 'unknown')}{suffix}"
            try:
                create_thumbnail(image_path, thumb_path, max_side=512)
                thumb_rel = thumb_path.relative_to(paths["tests_dir"]).as_posix()
            except Exception:
                try:
                    create_placeholder_thumbnail(thumb_path, str(entry.get("test_id", "unknown")), max_side=512)
                    thumb_rel = thumb_path.relative_to(paths["tests_dir"]).as_posix()
                except Exception:
                    skip_reason = skip_reason or "thumbnail_generation_failed"
        preview_rows.append(
            {
                "test_id": entry.get("test_id", ""),
                "candidate_id": entry.get("candidate_id", ""),
                "thumbnail_rel": thumb_rel,
                "approved_image_path": str(image_path) if image_path else "",
                "user_question": entry.get("user_question", ""),
                "optional_context_summary": str(entry.get("optional_context", "")).strip()[:120],
                "privacy_checked": entry.get("privacy_checked", False),
                "approved_for_api_test": entry.get("approved_for_api_test", False),
                "ready_for_api": ready_for_api,
                "skip_reason": skip_reason,
            }
        )
    return preview_rows


def write_preview_markdown(path: Path, preview_rows: list[dict[str, Any]]) -> None:
    total = len(preview_rows)
    ready = sum(1 for row in preview_rows if row["ready_for_api"])
    skipped = total - ready
    missing_path = sum(1 for row in preview_rows if row["skip_reason"] == "missing_path")
    not_approved = sum(1 for row in preview_rows if row["skip_reason"] == "not_approved")

    lines: list[str] = [
        "# Vision Observation Dry-Run Preview",
        "",
        "## Summary",
        "",
        f"- `total`: `{total}`",
        f"- `ready_for_api`: `{ready}`",
        f"- `skipped`: `{skipped}`",
        f"- `missing_path`: `{missing_path}`",
        f"- `not_approved`: `{not_approved}`",
        "",
    ]

    for row in preview_rows:
        lines.extend(
            [
                f"## {row['test_id']}",
                "",
                f"- `candidate_id`: `{row['candidate_id']}`",
                f"- `approved_image_path`: `{row['approved_image_path']}`",
                f"- `user_question`: {row['user_question'] or '(empty)' }",
                f"- `optional_context`: {row['optional_context_summary'] or '(empty)'}",
                f"- `privacy_checked`: `{row['privacy_checked']}`",
                f"- `approved_for_api_test`: `{row['approved_for_api_test']}`",
                f"- `ready_for_api`: `{row['ready_for_api']}`",
                f"- `skip_reason`: `{row['skip_reason'] or 'none'}`",
            ]
        )
        if row["thumbnail_rel"]:
            lines.extend(
                [
                    "",
                    f"![{row['test_id']}]({row['thumbnail_rel']})",
                ]
            )
        lines.append("")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run approved selected chat image vision observation tests.")
    parser.add_argument("--run-api", action="store_true", help="Actually call the vision observation API.")
    args = parser.parse_args()

    paths = get_paths()
    ensure_env_loaded(paths["dotenv"])

    rows = read_jsonl(paths["selected_jsonl"])
    results = [run_one(row, run_api=args.run_api) for row in rows]
    preview_rows = build_preview_rows(rows, paths)

    write_jsonl(paths["results_jsonl"], results)
    write_markdown(paths["results_md"], results, run_api=args.run_api)
    write_preview_markdown(paths["preview_md"], preview_rows)

    completed = sum(1 for row in results if row.get("status") == "completed")
    skipped = sum(1 for row in results if row.get("status") == "skipped")
    dry_ready = sum(1 for row in results if row.get("status") == "dry_run_ready")
    errors = sum(1 for row in results if row.get("status") == "error")

    print("Vision observation test run finished.")
    print(f"- Mode: {'run-api' if args.run_api else 'dry-run'}")
    print(f"- Completed: {completed}")
    print(f"- Dry-run ready: {dry_ready}")
    print(f"- Skipped: {skipped}")
    print(f"- Errors: {errors}")
    print(f"- Markdown results: {paths['results_md']}")
    print(f"- JSONL results: {paths['results_jsonl']}")
    print(f"- Dry-run preview: {paths['preview_md']}")


if __name__ == "__main__":
    main()
