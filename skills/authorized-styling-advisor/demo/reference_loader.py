from __future__ import annotations

from pathlib import Path
from typing import Any


DEMO_DIR = Path(__file__).resolve().parent
SKILL_DIR = DEMO_DIR.parent
REFERENCES_DIR = SKILL_DIR / "references"

SKILL_FILE = SKILL_DIR / "SKILL.md"
ALWAYS_LOAD = [
    SKILL_FILE,
    REFERENCES_DIR / "00-overview.md",
    REFERENCES_DIR / "07-honest-limits.md",
]

OUTFIT_LOAD = [
    REFERENCES_DIR / "01-mental-models.md",
    REFERENCES_DIR / "02-decision-heuristics.md",
    REFERENCES_DIR / "04-case-reasoning-patterns.md",
    REFERENCES_DIR / "05-expression-dna.md",
]

SHOPPING_LOAD = [
    REFERENCES_DIR / "06-shopping-judgement-system.md",
    REFERENCES_DIR / "05-expression-dna.md",
]

TASTE_LOAD = [
    REFERENCES_DIR / "03-values-and-boundaries.md",
]


def load_reference(filename: str | Path) -> str:
    path = Path(filename)
    if not path.is_absolute():
        if filename == "SKILL.md":
            path = SKILL_FILE
        else:
            path = REFERENCES_DIR / path
    if not path.exists():
        raise FileNotFoundError(f"Reference file not found: {path}")
    return path.read_text(encoding="utf-8")


def detect_query_type(question: str) -> dict[str, Any]:
    text = (question or "").strip().lower()
    shopping_keywords = [
        "淘宝",
        "店铺",
        "商家",
        "链接",
        "值不值得买",
        "值得买吗",
        "能买吗",
        "能买",
        "买吗",
        "单品",
        "seller",
        "shop",
        "taobao",
        "buy",
        "worth buying",
        "item",
        "link",
    ]
    taste_keywords = [
        "高级",
        "廉价",
        "戏剧化",
        "堆叠",
        "风格",
        "taste",
        "aesthetic",
        "preference",
        "style boundary",
    ]
    image_keywords = [
        "这套",
        "这张图",
        "上传",
        "不协调",
        "怎么改",
        "为什么这样改",
        "适合我吗",
        "图片",
        "look",
        "outfit",
        "photo",
        "image",
    ]

    is_shopping = any(keyword in text for keyword in shopping_keywords)
    is_taste = any(keyword in text for keyword in taste_keywords)
    is_image_or_outfit = any(keyword in text for keyword in image_keywords) or not is_shopping

    return {
        "is_shopping": is_shopping,
        "is_taste": is_taste,
        "is_image_or_outfit": is_image_or_outfit,
        "live_verification_required": is_shopping,
    }


def load_references_for_query(question: str) -> dict[str, Any]:
    query_type = detect_query_type(question)
    paths: list[Path] = []

    def add_paths(items: list[Path]) -> None:
        for item in items:
            if item not in paths:
                paths.append(item)

    add_paths(ALWAYS_LOAD)

    if query_type["is_image_or_outfit"]:
        add_paths(OUTFIT_LOAD)

    if query_type["is_shopping"]:
        add_paths(SHOPPING_LOAD)

    if query_type["is_taste"]:
        add_paths(TASTE_LOAD)

    loaded: dict[str, str] = {}
    loaded_names: list[str] = []
    for path in paths:
        content = load_reference(path)
        key = "SKILL.md" if path == SKILL_FILE else path.name
        loaded[key] = content
        loaded_names.append(key)

    return {
        "query_type": query_type,
        "references": loaded,
        "loaded_names": loaded_names,
        "live_verification_required": query_type["live_verification_required"],
    }
