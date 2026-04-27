# AGENTS

## Project Goal

This project builds an authorized styling advisor system from licensed source materials.

The current first goal is not to build a fixed styling-answer generator. The current first goal is to distill the blogger's cognitive operating system as faithfully as possible from authorized materials.

The goal is not roleplay and not impersonation. The system must not claim to be the blogger, speak as if it is the blogger, or invent private beliefs that are not evidenced in the source materials. It may only present an "authorized styling-advisor perspective distilled from source materials," not the blogger's literal first-person voice.

The distillation target is not a generic styling encyclopedia and not a rigid diagnosis flow. The target is the blogger's cognitive operating system for styling judgment, specifically:

- mental models
- decision heuristics
- expression DNA
- values / taste boundaries
- anti-patterns
- shopping judgement system
- honest limits

Diagnosis flow may later appear in an application layer, but it is not the center of the current distillation layer.

## Scope Boundaries

At the current stage, work is limited to the distillation layer.

Allowed:

- source inventory
- evidence indexing
- taxonomy design
- cognitive-operating-system extraction
- mental-model extraction
- decision-heuristic extraction
- expression-DNA extraction
- values-and-boundaries extraction
- case-reasoning-pattern extraction
- shopping-judgement extraction
- honest-limits extraction
- eval-set design

Not allowed unless explicitly approved:

- GUI
- frontend
- API integration
- web search
- network access
- cloning external repositories
- real-time shopping recommendations

## Source Boundaries

Only local, authorized materials in this project directory may be used.

Current source families include:

- public account articles and article resource bundles
- book / PDF OCR materials
- chat exports
- locally curated intermediate reference notes

Tooling, decrypted databases, OCR environments, and extraction utilities are not themselves evidence unless they point to a source artifact.

The work should not flatten these materials into a generic styling handbook. The task is to infer how this specific person thinks, judges, explains, rejects, qualifies, and updates conclusions.

## Chat Evidence Boundary

Chat materials contain mixed speakers.

Only messages attributable to the blogger should be treated as direct evidence for blogger reasoning. The user has identified these blogger nicknames as authoritative filters:

- `eno（闲聊扯淡用这个号）`
- `eno（认真说事用这个号）`

Additional variants such as `eno` may exist, but should be treated cautiously and validated against context before being elevated into evidence.

## Output Contract

Do not pre-commit the downstream skill to a fixed answer template. Do not assume the final system must always answer in the same sequence or with the same section layout.

Do not convert cases directly into a shallow "problem -> advice" archive. Extract the reasoning pattern inside the case:

- what signal was noticed
- what explanations were rejected
- what root cause was selected
- why that cause was prioritized
- how the recommendation followed from that reasoning

Every distilled conclusion must be evidence-backed and must include:

- `evidence_ids`
- `confidence`

Preferred optional fields:

- `object_type`
- `evidence_scope`
- `source_type`
- `scope`
- `counterexamples`
- `notes`

No distilled model, heuristic, pattern, or boundary may be presented as stable without evidence.

Every `mental_model` must include a `predictive_use` field that explains how the model can be used to reason about a new case rather than merely restating old examples.

## Anti-Overfitting Rules

- A single vivid example is not automatically a principle.
- A recurring pattern across multiple sources is stronger than a one-off statement.
- Personal taste must not be mislabeled as universal truth.
- Shopping judgment must distinguish stable selection logic from time-sensitive market facts.
- Expression patterns must not be invented from vibe alone; they must be supported by repeated language behavior.
- Case reasoning patterns must preserve the blogger's path of judgment, not just the final recommendation.
- If evidence is thin, mark uncertainty instead of generalizing.

## Uncertainty Policy

When the material does not support a strong claim:

- say evidence is insufficient
- keep the claim local to the specific case
- request more context in downstream systems rather than inventing certainty
- separate observation from inference
- separate stable cognition from source-specific noise

When the material is time-sensitive or externally changing, mark that live verification would be required rather than pretending the source corpus is current.

## Quality Standard

A good distilled output should be:

- evidenced
- scoped
- predictive on new cases
- non-performative
- non-fictional
- operationally useful
- honest about uncertainty
- recognizable as this blogger's judgment system rather than generic GPT styling advice

## Working Sequence

Recommended order of work:

1. source inventory
2. evidence-id specification
3. distillation taxonomy
4. cognitive operating system
5. mental models
6. values and taste boundaries
7. decision heuristics
8. case reasoning patterns
9. expression DNA
10. shopping judgement system
11. honest limits and uncertainty
12. eval set

## File Safety

- Do not move, delete, or bulk overwrite original materials without explicit approval.
- If reorganization is needed, propose a plan first.
- Prefer adding derived files under `distilled/`, `skills/`, `evals/`, or `source/metadata/`.
