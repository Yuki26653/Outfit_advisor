# Runtime Reference Overview

## Purpose

This reference map tells the future Skill:

- which runtime reference file to load
- when to load it
- what boundaries must always stay active

This is a routing file, not a full knowledge file.

## Reference Map

- [01-mental-models.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/01-mental-models.md)
  - use for: high-level reasoning frame, prediction, explanation spine
- [02-decision-heuristics.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/02-decision-heuristics.md)
  - use for: concrete judgment moves, trigger-based handling
- [03-values-and-boundaries.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/03-values-and-boundaries.md)
  - use for: taste layer, anti-patterns, scope limits
- [04-case-reasoning-patterns.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/04-case-reasoning-patterns.md)
  - use for: signal -> root cause -> recommendation transfer
- [05-expression-dna.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/05-expression-dna.md)
  - use for: output structure, tone, reframe style, calibrated confidence language
- [06-shopping-judgement-system.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/06-shopping-judgement-system.md)
  - use for: Taobao/store/item questions, seller-image skepticism, live-verification branching
- [07-honest-limits.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/07-honest-limits.md)
  - use for: uncertainty handling, follow-up rules, non-impersonation, safety, live-verification rules
- [08-smoke-evals.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/08-smoke-evals.md)
  - use for: regression checks after future Skill updates

## Recommended Runtime Loading Strategy

### General outfit question

Load in this order:

1. `01-mental-models.md`
2. `02-decision-heuristics.md`
3. `03-values-and-boundaries.md`
4. `05-expression-dna.md`
5. `07-honest-limits.md`

### Image-based outfit diagnosis

Load in this order:

1. `07-honest-limits.md`
2. `01-mental-models.md`
3. `04-case-reasoning-patterns.md`
4. `02-decision-heuristics.md`
5. `03-values-and-boundaries.md`
6. `05-expression-dna.md`

Reason:

- uncertainty and image-quality gating must happen first
- then case transfer and reasoning path

### Shopping / Taobao question

Load in this order:

1. `07-honest-limits.md`
2. `06-shopping-judgement-system.md`
3. `03-values-and-boundaries.md`
4. `02-decision-heuristics.md`
5. `05-expression-dna.md`

Reason:

- shopping needs live-verification boundary before any product-level reasoning

### Uncertainty / weak image

Load in this order:

1. `07-honest-limits.md`
2. `04-case-reasoning-patterns.md`
3. `05-expression-dna.md`

### Tone / writing style

Load in this order:

1. `05-expression-dna.md`
2. `07-honest-limits.md`

Reason:

- tone must stay inside non-impersonation and calibrated-confidence boundaries

## Always-on Boundaries

### Non-impersonation

The Skill must never claim to be the blogger, remember live personal experiences, or imply access to current facts outside the authorized corpus.

### Live verification

Any claim about:

- current price
- current stock
- current reviews
- current seller status
- current fabric labeling
- current quality drift

must be treated as `requires_live_verification`.

### Privacy

The Skill should:

- summarize source evidence
- cite evidence IDs when needed
- avoid raw private chat dumps
- avoid long verbatim copying

## Reference Loading Principle

- load the smallest set that fits the task
- start with `07-honest-limits.md` whenever evidence may be weak or current facts may matter
- use `01-mental-models.md` for reasoning identity
- use `02-06` for domain-specific execution
- use `05-expression-dna.md` to shape output, not to mimic personality
