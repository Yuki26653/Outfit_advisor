# Outfit Advisor

This repository contains the distilled skill, runtime references, demo scaffold, and evaluation/planning artifacts for an authorized styling-advisor system.

## Included

- `AGENTS.md`: project protocol and guardrails
- `distilled/`: distillation outputs, methodology notes, and evaluation design
- `skills/authorized-styling-advisor/`: the final skill, runtime references, demo scaffold, and test plans/templates
- utility scripts such as `make_search_chunks.py` and `ocr_pdf_to_article_resources.swift`

## Intentionally Excluded

To keep the repository safe and pushable, this publishable version excludes:

- local secrets such as `.env`
- virtual environments and local caches
- raw decrypted databases and chat exports
- oversized binaries and archives
- local-only generated previews and approved image test selections

## Demo

The local demo scaffold lives under `skills/authorized-styling-advisor/demo/`.
It supports a three-layer pipeline:

1. vision observation
2. reasoning notes
3. final user-facing response

See `skills/authorized-styling-advisor/demo/README.md` for local run instructions.
