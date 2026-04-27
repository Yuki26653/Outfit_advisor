import json
import re
import sys
from pathlib import Path


def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def compact_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def chunk_document(pages: list[dict], target_chars: int = 1800, overlap_chars: int = 250) -> list[dict]:
    chunks = []
    current_parts: list[str] = []
    current_pages: list[int] = []
    current_len = 0

    def flush_chunk():
        nonlocal current_parts, current_pages, current_len
        if not current_parts:
            return
        text = "\n\n".join(current_parts).strip()
        chunk_number = len(chunks) + 1
        page_start = min(current_pages)
        page_end = max(current_pages)
        chunks.append(
            {
                "chunk_id": f"chunk_{chunk_number:04d}",
                "chunk_index": chunk_number - 1,
                "page_start": page_start,
                "page_end": page_end,
                "page_numbers": current_pages[:],
                "text": text,
                "search_text": compact_text(text),
                "char_count": len(text),
            }
        )
        if overlap_chars > 0 and text:
            overlap = text[-overlap_chars:]
            current_parts = [overlap]
            current_pages = [page_end]
            current_len = len(overlap)
        else:
            current_parts = []
            current_pages = []
            current_len = 0

    for page in pages:
        page_no = page["pageNumber"]
        text = normalize_text(page.get("text", ""))
        if not text:
            continue
        page_block = f"[Page {page_no}]\n{text}"
        page_len = len(page_block)

        if current_parts and current_len + page_len > target_chars:
            flush_chunk()

        current_parts.append(page_block)
        current_pages.append(page_no)
        current_len += page_len + 2

        if current_len >= target_chars:
            flush_chunk()

    flush_chunk()
    return chunks


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python make_search_chunks.py <ocr_json> <output_json>", file=sys.stderr)
        return 1

    src = Path(sys.argv[1])
    dst = Path(sys.argv[2])
    data = json.loads(src.read_text())

    chunks = chunk_document(data["pages"])
    output = {
        "source_pdf": data.get("sourcePDF"),
        "source_ocr_json": str(src),
        "engine": data.get("engine"),
        "generated_at": data.get("generatedAt"),
        "page_count": data.get("pageCount"),
        "chunking": {
            "strategy": "page-grouped sliding chunks",
            "target_chars": 1800,
            "overlap_chars": 250,
            "chunk_count": len(chunks),
        },
        "chunks": chunks,
    }

    dst.write_text(json.dumps(output, ensure_ascii=False, indent=2))
    print(dst)
    print(f"chunks={len(chunks)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
