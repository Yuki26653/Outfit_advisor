# Evidence ID Specification

This file defines the evidence ID scheme for all later distillation outputs.

## Purpose

Every extracted rule, preference, heuristic, or shopping judgment must be traceable back to source material.

Evidence IDs are required so that later outputs can:

- cite where a claim came from
- separate primary evidence from synthesized notes
- support confidence scoring
- make it possible to audit overreach

## Evidence Families

### `PA-xxx`

Use for public account article evidence.

Examples:

- `PA-001`
- `PA-014`
- `PA-021`

Recommended metadata to store alongside the ID:

- article title
- local file path
- original publish date if known
- section or paragraph locator when practical

### `BOOK-Pxxx`

Use for book / PDF / OCR evidence.

This can refer to either:

- a page number from the OCR book, or
- a page-centered OCR chunk derived from that page range

Examples:

- `BOOK-P003`
- `BOOK-P031`
- `BOOK-P122`

If chunked references are later needed, use a suffix while keeping page traceability clear.

Examples:

- `BOOK-P031-C01`
- `BOOK-P031-P033`

### `CHAT-G6-xxxxx`

Use for group-chat evidence from the Blue Book Group 6 export.

Examples:

- `CHAT-G6-00023`
- `CHAT-G6-10482`
- `CHAT-G6-17036`

Recommended metadata:

- message local ID or stable exported ID
- sender label
- timestamp
- reply linkage if relevant
- whether the message is direct blogger evidence or only context

Important:

- only blogger-attributed messages should be treated as direct reasoning evidence
- non-blogger messages may still be cited as case context, not as authority

### `SHOP-xxx`

Use for store / item / shopping-selection evidence.

Examples:

- `SHOP-001`
- `SHOP-010`

This family should only be used when the project contains explicit shop or item materials, not inferred recommendations.

Recommended metadata:

- item/store label
- source file path
- evidence type: store, item, screening example, anti-pattern

### `SYN-xxx`

Use for secondary synthesized materials.

Examples:

- `SYN-001`
- `SYN-006`

This includes:

- intermediate reference notes
- manually curated summaries
- phase-one extraction notes

Critical rule:

- every `SYN-xxx` item must backlink to at least one primary evidence item such as `PA-*`, `BOOK-*`, `CHAT-*`, or `SHOP-*`
- `SYN-*` cannot be the terminal authority for a strong claim

## Citation Rules

Every distilled claim should cite one or more evidence IDs.

Preferred pattern:

```yaml
evidence_ids:
  - BOOK-P031
  - PA-014
confidence: high
```

If a claim is only lightly supported:

```yaml
evidence_ids:
  - CHAT-G6-01284
confidence: low
notes: single-case observation only
```

## Confidence Guidance

- `high`: repeated or strongly explicit evidence across multiple primary sources
- `medium`: solid evidence, but narrower scope or fewer repetitions
- `low`: tentative pattern, one-off case, weak OCR, or ambiguous attribution

## Current Mapping Guidance For This Project

- Public account articles under `article_resources/` should receive `PA-*`
- OCR book pages and book-derived chunks under `article_resources/蓝皮书合并版_ocr/` should receive `BOOK-*`
- Group 6 exported messages under `bluebook_group6_export_20260425_011535/` should receive `CHAT-G6-*`
- Any future shop or item corpus should receive `SHOP-*`
- Existing intermediate notes under `styling_materials_phase1/` should receive `SYN-*`, but must link back to primary evidence
