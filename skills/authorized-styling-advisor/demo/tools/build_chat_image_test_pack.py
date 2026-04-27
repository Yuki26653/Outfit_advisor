from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageOps


BLOGGER_NAMES = {
    "eno",
    "eno（闲聊扯淡用这个号）",
    "eno（认真说事用这个号）",
}

PRIORITY_TAGS = {
    "case diagnosis": 30,
    "proportion / silhouette / fit": 25,
    "body-condition-to-clothing relation": 20,
    "color / material / texture": 18,
    "cheap-looking / quality judgement": 12,
    "shopping judgement": 14,
    "Taobao shop / item judgement": 16,
}


@dataclass
class Paths:
    project_root: Path
    export_dir: Path
    messages_json: Path
    manifest_json: Path
    chat_html: Path
    blogger_jsonl: Path
    decoded_images_dir: Path
    tests_dir: Path
    candidates_dir: Path
    thumbs_dir: Path
    candidates_jsonl: Path
    candidates_md: Path


def get_paths() -> Paths:
    script_path = Path(__file__).resolve()
    project_root = script_path.parents[4]
    export_dir = project_root / "bluebook_group6_export_20260425_011535"
    tests_dir = project_root / "skills" / "authorized-styling-advisor" / "demo" / "tests"
    candidates_dir = tests_dir / "chat_image_candidates"
    thumbs_dir = candidates_dir / "thumbs"
    return Paths(
        project_root=project_root,
        export_dir=export_dir,
        messages_json=export_dir / "messages.json",
        manifest_json=export_dir / "manifest.json",
        chat_html=export_dir / "chat.html",
        blogger_jsonl=project_root / "source" / "chats" / "blogger_messages_full.jsonl",
        decoded_images_dir=export_dir / "assets" / "images" / "decoded",
        tests_dir=tests_dir,
        candidates_dir=candidates_dir,
        thumbs_dir=thumbs_dir,
        candidates_jsonl=candidates_dir / "candidates.jsonl",
        candidates_md=candidates_dir / "candidates.md",
    )


def require_file(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"Required file not found: {path}")


def read_json(path: Path) -> Any:
    require_file(path)
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    require_file(path)
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def is_blogger_message(message: dict[str, Any]) -> bool:
    sender = str(message.get("sender_label", "")).strip().lower()
    username = str(message.get("sender_username", "")).strip().lower()
    return sender in {name.lower() for name in BLOGGER_NAMES} or username in {name.lower() for name in BLOGGER_NAMES}


def build_blogger_index(rows: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    index: dict[str, dict[str, Any]] = {}
    for row in rows:
        message_id = str(row.get("message_id", "")).strip()
        if message_id:
            index[message_id] = row
    return index


def nearby_messages(messages: list[dict[str, Any]], idx: int, radius: int = 3) -> list[dict[str, Any]]:
    start = max(0, idx - radius)
    end = min(len(messages), idx + radius + 1)
    return messages[start:end]


def choose_context_type(
    image_message: dict[str, Any],
    window: list[dict[str, Any]],
) -> tuple[str, dict[str, Any] | None]:
    image_local_id = image_message.get("local_id")

    for msg in window:
        if is_blogger_message(msg) and msg.get("reply_to_local_id") == image_local_id:
            return "blogger_reply", msg

    for msg in window:
        if is_blogger_message(msg) and msg.get("local_id") != image_local_id:
            return "near_blogger_message", msg

    if is_blogger_message(image_message):
        return "near_blogger_message", image_message

    return "unknown", None


def merge_topic_tags(
    image_message: dict[str, Any],
    window: list[dict[str, Any]],
    blogger_index: dict[str, dict[str, Any]],
) -> tuple[list[str], str]:
    tags: list[str] = []
    evidence_id = ""

    image_message_id = str(image_message.get("local_id", ""))
    if image_message_id in blogger_index:
        row = blogger_index[image_message_id]
        tags.extend(row.get("topic_tags", []))
        evidence_id = row.get("evidence_id", "")

    for msg in window:
        msg_id = str(msg.get("local_id", ""))
        if msg_id in blogger_index:
            row = blogger_index[msg_id]
            tags.extend(row.get("topic_tags", []))
            if not evidence_id and row.get("evidence_id"):
                evidence_id = row["evidence_id"]

    seen: set[str] = set()
    deduped: list[str] = []
    for tag in tags:
        if tag and tag not in seen:
            seen.add(tag)
            deduped.append(tag)
    return deduped, evidence_id


def infer_test_type(
    tags: list[str],
    image_message: dict[str, Any],
    image_path: Path,
) -> str:
    q_text = f"{image_message.get('text_display', '')} {image_message.get('reply_preview', '')}".lower()
    if any(tag in tags for tag in ("Taobao shop / item judgement", "shopping judgement")) or any(
        key in q_text for key in ("淘宝", "店", "单品", "链接", "买吗")
    ):
        return "shopping_item"
    if "color / material / texture" in tags:
        return "color_material"
    if any(tag in tags for tag in ("proportion / silhouette / fit", "body-condition-to-clothing relation")):
        return "proportion_fit"

    try:
        with Image.open(image_path) as img:
            width, height = img.size
    except Exception:
        width, height = 0, 0

    if width and height and height > width * 1.25:
        return "clear_full_body"
    if width and height and width > height * 1.15:
        return "cropped_body"
    return "weak_photo"


def recommended_question_for(test_type: str) -> str:
    mapping = {
        "clear_full_body": "这套哪里不协调？应该先改哪一层关系？",
        "weak_photo": "这张图哪些地方因为证据不足不能强判断？",
        "cropped_body": "只看这部分，你最多能判断到哪一层？",
        "shopping_item": "这件图上看起来不错，但值不值得买应该先看什么？",
        "color_material": "这里更像是颜色问题，还是材质 / 清晰度问题？",
        "proportion_fit": "这里更像是比例问题、轮廓问题，还是版型关系问题？",
    }
    return mapping.get(test_type, "这张图最值得先观察哪一层关系？")


def infer_privacy_risk(test_type: str) -> str:
    if test_type == "shopping_item":
        return "low"
    if test_type in {"clear_full_body", "cropped_body", "proportion_fit", "color_material"}:
        return "medium"
    return "medium"


def build_why_candidate(context_type: str, tags: list[str], test_type: str) -> str:
    reasons: list[str] = []
    if context_type == "blogger_reply":
        reasons.append("near a blogger reply to the image context")
    elif context_type == "near_blogger_message":
        reasons.append("near a blogger message in the surrounding context")
    if tags:
        reasons.append("topic tags: " + ", ".join(tags[:4]))
    reasons.append(f"suggested test type: {test_type}")
    return "; ".join(reasons)


def score_candidate(
    context_type: str,
    tags: list[str],
    image_message: dict[str, Any],
    image_path: Path,
) -> int:
    score = 0
    if context_type == "blogger_reply":
        score += 50
    elif context_type == "near_blogger_message":
        score += 25

    for tag in tags:
        score += PRIORITY_TAGS.get(tag, 0)

    if image_message.get("image", {}).get("decode_status") == "decoded":
        score += 20

    try:
        with Image.open(image_path) as img:
            width, height = img.size
        if min(width, height) >= 900:
            score += 12
        elif min(width, height) >= 600:
            score += 6
        else:
            score -= 8
    except Exception:
        score -= 20

    text_display = str(image_message.get("text_display", "")).lower()
    if "截图" in text_display or "物流" in text_display:
        score -= 25
    return score


def create_thumbnail(src: Path, dst: Path, max_side: int) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as img:
        img = ImageOps.exif_transpose(img)
        img.thumbnail((max_side, max_side))
        if img.mode not in {"RGB", "RGBA"}:
            img = img.convert("RGB")
        fmt = "PNG" if img.mode == "RGBA" else "JPEG"
        img.save(dst, format=fmt, quality=90)


def create_placeholder_thumbnail(dst: Path, label: str, max_side: int) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    width = max_side
    height = int(max_side * 0.75)
    img = Image.new("RGB", (width, height), color=(245, 245, 245))
    draw = ImageDraw.Draw(img)
    text = f"{label}\npreview unavailable"
    draw.multiline_text((24, 24), text, fill=(40, 40, 40), spacing=8)
    img.save(dst, format="JPEG", quality=90)


def write_candidates_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_candidates_md(path: Path, rows: list[dict[str, Any]], metadata: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = [
        "# Chat Image Candidates",
        "",
        "This file is for **manual review only**.",
        "",
        "Do not send any candidate to a model until it is manually approved.",
        "",
        f"- Generated candidates: `{metadata['candidate_count']}`",
        f"- Source image pool scanned: `{metadata['source_image_count']}`",
        f"- Notes: `{metadata['notes']}`",
        "",
    ]

    for row in rows:
        thumb_path = Path(row["thumbnail_path"])
        lines.extend(
            [
                f"## {row['candidate_id']}",
                "",
                f"![{row['candidate_id']}]({thumb_path})",
                "",
                f"- `suggested_test_type`: `{row['suggested_test_type']}`",
                f"- `recommended_question`: {row['recommended_question']}",
                f"- `privacy_risk`: `{row['privacy_risk']}`",
                f"- `context_type`: `{row['context_type']}`",
                f"- `linked_message_id`: `{row['linked_message_id']}`",
                f"- `linked_evidence_id`: `{row['linked_evidence_id'] or 'n/a'}`",
                f"- `topic_tags`: `{', '.join(row['topic_tags']) if row['topic_tags'] else 'n/a'}`",
                f"- `why_candidate`: {row['why_candidate']}",
                f"- `contains_face`: `{row['contains_face']}`",
                f"- `needs_blur_or_crop`: `{row['needs_blur_or_crop']}`",
                "",
            ]
        )

    path.write_text("\n".join(lines), encoding="utf-8")


def build_candidates(max_candidates: int, thumb_size: int) -> dict[str, Any]:
    paths = get_paths()
    for required in [
        paths.messages_json,
        paths.manifest_json,
        paths.chat_html,
        paths.blogger_jsonl,
        paths.decoded_images_dir,
    ]:
        require_file(required)

    messages = read_json(paths.messages_json)
    manifest = read_json(paths.manifest_json)
    blogger_rows = read_jsonl(paths.blogger_jsonl)
    blogger_index = build_blogger_index(blogger_rows)

    candidates: list[dict[str, Any]] = []
    decoded_count = 0

    for idx, message in enumerate(messages):
        image_block = message.get("image")
        if not image_block:
            continue
        decoded_image = image_block.get("decoded_image")
        if not decoded_image:
            continue
        image_path = paths.export_dir / decoded_image
        if not image_path.exists():
            continue

        decoded_count += 1
        window = nearby_messages(messages, idx, radius=3)
        context_type, context_message = choose_context_type(message, window)
        topic_tags, linked_evidence_id = merge_topic_tags(message, window, blogger_index)
        suggested_test_type = infer_test_type(topic_tags, message, image_path)
        score = score_candidate(context_type, topic_tags, message, image_path)

        if context_message and not linked_evidence_id:
            linked_evidence_id = blogger_index.get(str(context_message.get("local_id", "")), {}).get("evidence_id", "")

        candidate = {
            "candidate_id": "",
            "image_path": str(image_path),
            "thumbnail_path": "",
            "linked_message_id": str(message.get("local_id", "")),
            "linked_evidence_id": linked_evidence_id,
            "timestamp": message.get("timestamp_text", ""),
            "context_type": context_type,
            "topic_tags": topic_tags,
            "why_candidate": build_why_candidate(context_type, topic_tags, suggested_test_type),
            "privacy_risk": infer_privacy_risk(suggested_test_type),
            "contains_face": "unknown",
            "needs_blur_or_crop": "unknown",
            "suggested_test_type": suggested_test_type,
            "recommended_question": recommended_question_for(suggested_test_type),
            "manual_selected": False,
            "notes": f"score={score}",
            "_score": score,
        }
        candidates.append(candidate)

    candidates.sort(key=lambda row: row["_score"], reverse=True)
    selected = candidates[:max_candidates]

    paths.thumbs_dir.mkdir(parents=True, exist_ok=True)
    numbered_selected = selected[:max_candidates]

    for i, row in enumerate(numbered_selected, start=1):
        candidate_id = f"IMGTEST-{i:04d}"
        src = Path(row["image_path"])
        thumb_filename = f"{candidate_id}{src.suffix.lower() if src.suffix else '.jpg'}"
        thumb_path = paths.thumbs_dir / thumb_filename
        try:
            create_thumbnail(src, thumb_path, max_side=thumb_size)
        except Exception:
            create_placeholder_thumbnail(thumb_path, candidate_id, max_side=thumb_size)
        row["candidate_id"] = candidate_id
        row["thumbnail_path"] = str(thumb_path)
        row.pop("_score", None)

    metadata = {
        "candidate_count": len(numbered_selected),
        "source_image_count": decoded_count,
        "notes": "Candidates are prioritized, not auto-approved. Manual privacy review is required before any API testing.",
        "manifest_summary": {
            "message_count": manifest.get("message_count"),
            "image_decode_success": manifest.get("image_decode_success"),
        },
    }

    write_candidates_jsonl(paths.candidates_jsonl, numbered_selected)
    write_candidates_md(paths.candidates_md, numbered_selected, metadata)
    return {
        "paths": paths,
        "metadata": metadata,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a manually reviewable chat image test pack.")
    parser.add_argument("--max-candidates", type=int, default=150, help="Maximum number of candidates to keep.")
    parser.add_argument("--thumb-size", type=int, default=512, help="Maximum thumbnail edge length in pixels.")
    args = parser.parse_args()

    result = build_candidates(max_candidates=args.max_candidates, thumb_size=args.thumb_size)
    paths: Paths = result["paths"]
    metadata = result["metadata"]

    print("Built chat image candidate pack.")
    print(f"- Candidates: {metadata['candidate_count']}")
    print(f"- Source decoded images scanned: {metadata['source_image_count']}")
    print(f"- JSONL: {paths.candidates_jsonl}")
    print(f"- Markdown review file: {paths.candidates_md}")
    print(f"- Thumbnails: {paths.thumbs_dir}")


if __name__ == "__main__":
    main()
