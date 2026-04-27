# Source Inventory

This file inventories the currently available local materials for the authorized styling-advisor distillation project.

This is a planning and intake document only. It does not yet perform formal distillation.

## Project State

The repository currently contains both high-value source materials and tooling / extraction artifacts from earlier local work.

For distillation purposes, the most important task is to separate:

- primary evidence
- secondary synthesized notes
- tooling and pipeline outputs

## Source Families

### 1. Public Account Articles And Article Resource Bundles

#### Current Location

- [article_resources](/Users/leihaochen/Downloads/微信聊天记录提取/article_resources)

#### Current Formats

- Markdown article files: `.md`
- Local article pages: `.html`
- Local article assets: `.jpg`, `.png`, `.gif`, `.webp`, `.css`
- Small amount of structured JSON in OCR subdirectories

#### Current Observed Content Patterns

- `穿搭方法论`
- `1000位会员改变计划`
- `服饰研究院`
- 直播预告 / 线下带逛 / 案例复盘

#### Primary Use

- extract explicit style principles
- extract aesthetic values and judgment language
- extract shopping / anti-pitfall logic
- extract tone profile

#### Knowledge Types Most Likely Available

- `general_principle`
- `blogger_preference`
- `shopping_logic`
- some `case_heuristic`

#### Risk Points

- article bundles contain both content and page assets
- some `.md` files may contain mixed HTML/CSS remnants from export pipelines
- not every asset file is semantically useful for distillation

#### First-Stage Distillation Suitability

- Yes
- This should be one of the main first-stage inputs

#### Suggested Evidence Family

- `PA-*`

### 2. Book / PDF OCR Materials

#### Current Location

- [article_resources/蓝皮书合并版_ocr](/Users/leihaochen/Downloads/微信聊天记录提取/article_resources/蓝皮书合并版_ocr)
- [styling_materials_phase1](/Users/leihaochen/Downloads/微信聊天记录提取/styling_materials_phase1)

#### Current Formats

Inside `蓝皮书合并版_ocr/`:

- OCR markdown: `.md`
- OCR full JSON: `.json`
- search chunks JSON: `.search_chunks.json`

Inside `styling_materials_phase1/`:

- reference markdown notes
- helper scripts

#### Primary Use

- extract diagnosis flow
- extract stable principles and conceptual framework
- build page-level evidence index
- establish book structure for later retrieval

#### Knowledge Types Most Likely Available

- `general_principle`
- `blogger_preference`
- `tone_profile`
- early evidence for `uncertainty_policy`

#### Risk Points

- OCR quality varies by page
- decorative or cover pages may contain noise
- `styling_materials_phase1/` is secondary material and must not become final authority without primary backlinks

#### First-Stage Distillation Suitability

- Yes
- Highest priority alongside public account articles

#### Suggested Evidence Families

- `BOOK-*` for OCR pages and chunks
- `SYN-*` for curated notes under `styling_materials_phase1/`

### 3. Chat Export Materials

#### Current Location

- [bluebook_group6_export_20260425_011535](/Users/leihaochen/Downloads/微信聊天记录提取/bluebook_group6_export_20260425_011535)
- older export snapshot: [bluebook_group6_export_20260425_010818](/Users/leihaochen/Downloads/微信聊天记录提取/bluebook_group6_export_20260425_010818)

#### Current Formats

- structured messages: `.json`
- readable export: `.html`
- voice transcript sidecars: `.txt`, `.json`
- voice media: `.silk`, `.wav`
- images and unresolved raw media

#### Current Observed Coverage

Main export manifest indicates:

- group: `📘｜蓝皮书会员群-6群`
- around `17036` messages
- text, quote, image, voice, sticker, video, forward, link, channels, miniapp
- `612` transcribed voice messages

#### Primary Use

- extract real-world case handling
- extract diagnostic sequence in action
- extract what the blogger notices first
- extract how the blogger responds under partial information
- extract tone under direct consultation conditions

#### Knowledge Types Most Likely Available

- `case_heuristic`
- `tone_profile`
- `uncertainty_policy`
- some `general_principle` and `blogger_preference`

#### Risk Points

- mixed speakers
- must filter blogger messages by authorized nickname rules
- non-blogger messages are context, not authority
- some media-heavy turns may require surrounding context to interpret correctly

#### First-Stage Distillation Suitability

- Yes, but only after source filtering rules are stabilized
- Recommended after book and article principles are mapped

#### Suggested Evidence Family

- `CHAT-G6-*`

### 4. Secondary Curated Reference Materials

#### Current Location

- [styling_materials_phase1/references](/Users/leihaochen/Downloads/微信聊天记录提取/styling_materials_phase1/references)

#### Current Formats

- Markdown notes and reference files

#### Primary Use

- accelerate structure mapping
- preserve intermediate summaries
- support evidence indexing

#### Knowledge Types Most Likely Available

- preliminary structural summaries
- candidate principle lists
- candidate tone notes

#### Risk Points

- secondary synthesis can overstate certainty
- must backlink to primary evidence before elevation

#### First-Stage Distillation Suitability

- Yes, but only as supporting material
- Never as sole authority for strong claims

#### Suggested Evidence Family

- `SYN-*`

### 5. Shops / Item Corpus

#### Current Location

- No clearly separated dedicated shop corpus yet

#### Current Formats

- Not yet normalized

#### Primary Use

- future extraction of store / item screening logic

#### Knowledge Types Most Likely Available

- `shopping_logic`

#### Risk Points

- currently absent as a standalone organized source family
- should not be hallucinated from current market assumptions

#### First-Stage Distillation Suitability

- Not yet as an independent source family

#### Suggested Evidence Family

- `SHOP-*`

## Non-Source Or Tooling Areas

These areas exist locally but should not be treated as first-stage knowledge inputs by default:

- [wechat-decrypt](/Users/leihaochen/Downloads/微信聊天记录提取/wechat-decrypt)
- [decrypted](/Users/leihaochen/Downloads/微信聊天记录提取/decrypted)
- [asr-venv](/Users/leihaochen/Downloads/微信聊天记录提取/asr-venv)

They are tooling, extracted databases, or runtime environments. They may support provenance or additional extraction, but they are not themselves distilled knowledge.

## Recommended First-Stage Input Order

1. book / OCR materials
2. public account articles
3. secondary curated notes with backlink checks
4. filtered chat evidence
5. shop corpus once it exists as an explicit source family

## Evidence ID Rules

Use the following evidence families:

- `PA-xxx`: public account articles
- `BOOK-Pxxx`: book pages or OCR chunks
- `CHAT-G6-xxxxx`: group chat messages from Blue Book Group 6
- `SHOP-xxx`: store or item materials
- `SYN-xxx`: secondary synthesized notes that must backlink to primary evidence

Detailed spec lives in:

- [00-evidence-id-spec.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/00-evidence-id-spec.md)

## Immediate Gaps Before Formal Distillation

- normalize article-level IDs for `article_resources/`
- define a repeatable chat-speaker filter for blogger messages
- decide how to reference OCR pages vs OCR chunks
- create a lightweight metadata map under `source/metadata/` without moving raw material

## Initial Recommendation

The best first formal distillation target is the book / OCR corpus, because it is:

- conceptually dense
- less noisy than chat data
- rich in explicit principles
- already partially structured into markdown and JSON

After that, the next strongest move is public account article indexing, then filtered case-bank extraction from the group chat export.
