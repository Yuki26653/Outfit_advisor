# Phase 2 Blueprint

This file defines the execution blueprint for formal Phase 2 distillation.

It does not perform distillation. It defines what Phase 2 should produce, how sources should be read, how evidence should be graded, how overfitting should be prevented, and in what order the work should proceed.

This blueprint is based on:

- `AGENTS.md`
- `distilled/00-distillation-taxonomy.md`
- `distilled/00-evidence-id-spec.md`
- `distilled/01-source-inventory.md`
- `distilled/00-nuwa-methodology-adaptation.md`
- `external/nuwa-skill/README.md`
- `external/nuwa-skill/README_EN.md`
- `external/nuwa-skill/SKILL.md`
- `external/nuwa-skill/references/extraction-framework.md`
- `external/nuwa-skill/references/skill-template.md`

## 1. Phase 2 Goal

Phase 2 is not for building a styling answer engine, not for defining a fixed response template, and not for turning the corpus into a generic fashion knowledge base.

Phase 2 exists to distill this blogger's cognitive operating system as faithfully as possible from authorized local materials.

The target objects are:

- `mental_model`
- `decision_heuristic`
- `expression_pattern`
- `value_boundary`
- `anti_pattern`
- `case_reasoning_pattern`
- `shopping_judgement_rule`
- `honest_limit`
- `uncertainty_rule`

The practical intent is not to archive what the blogger said, but to reconstruct:

- how the blogger defines good / bad / refined / cheap / coordinated / awkward
- what the blogger notices first
- how the blogger separates root cause from surface symptom
- what tradeoffs the blogger allows
- what the blogger repeatedly rejects
- how the blogger explains judgments to others
- when the blogger appears confident, conditional, or unwilling to overclaim

Diagnosis flow may appear later in an application layer, but Phase 2 should not center itself on a rigid step-by-step answer script.

## 2. Distillation Outputs

Formal Phase 2 should generate the following files.

### `distilled/03-cognitive-operating-system.md`

#### Purpose

Define the blogger's overall judgment architecture: the recurring base variables, default lenses, and core discriminators that organize the rest of the system.

#### Source Priority

1. `BOOK-*`
2. `PA-*`
3. `CHAT-G6-*` from direct blogger messages
4. `SYN-*` only as support

#### Extraction Method

- identify recurring judgment variables across book and article materials
- test whether those variables also appear in live case handling
- distinguish broad system-level variables from narrower heuristics
- note tensions or contradictions without smoothing them away

#### Required Fields

- `system_dimension`
- `statement`
- `mechanism`
- `linked_models`
- `linked_boundaries`
- `evidence_ids`
- `confidence`
- `predictive_use`

#### Evidence Requirements

Should rely mainly on explicit or repeated theory-bearing evidence from book and public-account materials, with chat evidence used to confirm operational reality.

#### Confidence Rules

- `high`: repeated across strong theory sources and visible in real case handling
- `medium`: clearly present in one strong source family and partially supported elsewhere
- `low`: plausible organizing variable but still thin or ambiguous

#### Failure Modes

- reducing the system to a generic styling checklist
- overloading it with too many dimensions
- confusing surface tips with system-level cognition

### `distilled/04-mental-models.md`

#### Purpose

Extract the most durable models the blogger appears to use to interpret styling problems and predict likely outcomes.

#### Source Priority

1. `BOOK-*`
2. `PA-*`
3. `CHAT-G6-*`
4. `SYN-*` only with backlinks

#### Extraction Method

- propose candidate models from theory-heavy materials
- test each candidate against Nuwa-style criteria:
  - recurrence across contexts
  - predictive use on new cases
  - distinctiveness relative to generic styling advice
- verify whether heuristics and case patterns cluster under the same model

#### Required Fields

- `model_id`
- `model_name`
- `statement`
- `mechanism`
- `evidence_ids`
- `confidence`
- `applicable_domains`
- `failure_conditions`
- `predictive_use`

#### Evidence Requirements

A true `mental_model` should usually draw on multiple primary evidence items and preferably more than one source family.

#### Confidence Rules

- `high`: strong primary evidence plus predictive usefulness across multiple contexts
- `medium`: clear model with narrower source diversity
- `low`: candidate model inferred from thin but suggestive evidence

#### Failure Modes

- elevating a slogan into a model
- confusing taste with mechanism
- missing predictive use
- extracting too many small models that are really heuristics

### `distilled/05-decision-heuristics.md`

#### Purpose

Capture the blogger's reusable judgment shortcuts for deciding what works, what fails, what to change first, and what is or is not worth buying.

#### Source Priority

1. `CHAT-G6-*`
2. `PA-*`
3. `BOOK-*`
4. `SYN-*` as support only

#### Extraction Method

- identify repeated operational shortcuts
- connect each heuristic back to one or more mental models where possible
- separate broad heuristics from case-local moves
- label whether the heuristic is closer to principle, preference, or case-derived behavior

#### Required Fields

- `heuristic_id`
- `statement`
- `decision_context`
- `linked_models`
- `evidence_ids`
- `confidence`
- `scope`
- `failure_conditions`
- `evidence_scope`

#### Evidence Requirements

Needs direct evidence of use, not just a plausible inference. Prefer at least one explicit example plus one reinforcing case or source.

#### Confidence Rules

- `high`: repeated, operational, and stable across different contexts
- `medium`: useful shortcut with moderate support
- `low`: narrow or lightly evidenced heuristic

#### Failure Modes

- turning every recommendation into a heuristic
- duplicating mental models
- ignoring context dependence

### `distilled/06-expression-dna.md`

#### Purpose

Extract the blogger's explanation structure, tone profile, interaction habits, and rhetorical moves without turning it into caricature or roleplay.

#### Source Priority

1. `CHAT-G6-*` from direct blogger messages
2. `PA-*`
3. `BOOK-*`
4. `SYN-*` only as indexing support

#### Extraction Method

- inspect direct language across multiple contexts
- cluster patterns around tone intensity, negation style, explanation rhythm, metaphor use, certainty level, and interaction habits
- preserve short authorized samples only when necessary
- avoid long quotation and avoid superficial frequency-only analysis

#### Required Fields

- `pattern_id`
- `tone_feature`
- `linguistic_markers`
- `interaction_context`
- `effect_on_reader`
- `short_authorized_examples`
- `evidence_ids`
- `confidence`

#### Evidence Requirements

Must be grounded in direct language evidence from the blogger. Non-blogger chatter does not count as style evidence.

#### Confidence Rules

- `high`: repeated across multiple direct-speaking contexts
- `medium`: strong within one source family
- `low`: visible but weakly repeated

#### Failure Modes

- turning slang or one-off jokes into full DNA
- copying long source passages
- confusing content themes with expression style

### `distilled/07-values-and-taste-boundaries.md`

#### Purpose

Map what the blogger consistently values, rejects, tolerates, compromises on, and treats as personal taste rather than universal law.

#### Source Priority

1. `PA-*`
2. `BOOK-*`
3. `CHAT-G6-*`
4. `SYN-*` as support only

#### Extraction Method

- identify repeated positive/negative judgments
- separate value boundaries from general principles
- explicitly mark where a claim appears to be blogger-specific taste
- preserve tensions and conditional compromises

#### Required Fields

- `boundary_id`
- `statement`
- `positive_side`
- `negative_side`
- `scope`
- `evidence_ids`
- `confidence`
- `evidence_scope`
- `notes`

#### Evidence Requirements

Requires direct approval/disapproval evidence. Prefer repeated value judgments across source families.

#### Confidence Rules

- `high`: repeated and stable across contexts
- `medium`: clear but narrower
- `low`: visible preference with thin support

#### Failure Modes

- presenting taste as universal truth
- erasing nuance or compromise
- collapsing all dislikes into anti-patterns

### `distilled/08-case-reasoning-patterns.md`

#### Purpose

Extract reusable reasoning traces from case handling rather than store cases as raw "problem -> suggestion" pairs.

#### Source Priority

1. `CHAT-G6-*`
2. `PA-*` and `BOOK-*` only where they contain concrete mini-cases
3. `SYN-*` only as pointers

#### Extraction Method

- sample and classify chat cases before large-scale reading
- focus on direct blogger responses
- reconstruct the signal -> exclusion -> root cause -> recommendation path
- cluster repeated case structures into reusable reasoning patterns

#### Required Fields

- `case_pattern_id`
- `observed_signal`
- `rejected_explanations`
- `root_cause`
- `reasoning_path`
- `recommendation_logic`
- `generalized_use`
- `evidence_ids`
- `confidence`

#### Evidence Requirements

Needs attributable case evidence with enough local context to reconstruct reasoning. Non-blogger messages can provide case setup only.

#### Confidence Rules

- `high`: repeated reasoning path across multiple cases
- `medium`: clear reasoning path in one or two strong cases
- `low`: promising but narrow case abstraction

#### Failure Modes

- writing case summaries instead of reasoning patterns
- skipping rejected explanations
- overgeneralizing from a single exchange

### `distilled/09-shopping-judgement-system.md`

#### Purpose

Extract how the blogger judges stores, items, listing photos, silhouettes, texture risk, and suitability for a person.

#### Source Priority

1. `PA-*`
2. `CHAT-G6-*`
3. `BOOK-*`
4. explicit `SHOP-*` when such corpus is organized
5. `SYN-*` as support only

#### Extraction Method

- extract stable screening logic rather than store lists
- map how the blogger reads model photos, fit, styling deception, fabric risk, and consistency of store taste
- separate durable shopping logic from historical recommendations that may be stale

#### Required Fields

- `shopping_rule_id`
- `statement`
- `evaluation_target`
- `screening_signals`
- `risk_signals`
- `decision_use`
- `evidence_ids`
- `confidence`
- `evidence_scope`

#### Evidence Requirements

Requires concrete shopping judgment evidence. Historical item links or recommendations are not enough without accompanying reasoning.

#### Confidence Rules

- `high`: stable, explicit, and operational
- `medium`: useful but not broadly confirmed
- `low`: narrow or dated shopping judgment

#### Failure Modes

- turning recommendation history into a current buying guide
- mixing stable judgment with time-sensitive inventory
- inferring store quality from one item mention

### `distilled/10-honest-limits-and-uncertainty.md`

#### Purpose

Define what the distilled system can and cannot claim, when it should narrow scope, when it should ask for more information, and when live verification would be required.

#### Source Priority

1. `CHAT-G6-*`
2. `PA-*`
3. `BOOK-*`
4. careful project-level synthesis backed by primary evidence

#### Extraction Method

- identify direct examples of caveating, narrowing, uncertainty handling, or refusing overclaim
- identify domain limits caused by incomplete visuals, missing context, or time-sensitive shopping information
- separate the blogger's uncertainty behavior from our own editorial caution

#### Required Fields

- `limit_id` or `uncertainty_rule_id`
- `statement`
- `trigger_condition`
- `response_pattern` or `required_next_step`
- `boundary_type`
- `why_limit_exists`
- `evidence_ids`
- `confidence`
- `evidence_scope`

#### Evidence Requirements

Should rely on direct source evidence where possible. Project-level synthesis must be traceable and conservative.

#### Confidence Rules

- `high`: explicit and repeated
- `medium`: strongly implied by repeated constraints
- `low`: provisional limit drawn from thin evidence

#### Failure Modes

- treating any unknown as a formal limit
- hiding missing work under vague caution
- projecting our own uncertainty style onto the blogger

### `distilled/11-eval-set.md`

#### Purpose

Design the evaluation set that tests whether the distilled system behaves like this blogger's cognition rather than generic GPT styling advice.

#### Source Priority

1. all prior distilled files
2. `BOOK-*`
3. `PA-*`
4. carefully selected `CHAT-G6-*`

#### Extraction Method

- build evals after the main cognitive objects are extracted
- include both in-corpus and out-of-corpus tests
- test reasoning path, variables used, taste boundaries, uncertainty handling, and hallucination resistance

#### Required Fields

- `eval_id`
- `eval_type`
- `prompt`
- `target_objects`
- `expected_reasoning_signals`
- `expected_uncertainty_behavior`
- `failure_conditions`
- `evidence_ids`

#### Evidence Requirements

Each eval should trace back to the cognitive objects and source evidence it is intended to validate.

#### Confidence Rules

Confidence belongs to the target object under test more than to the eval itself; eval design should note whether it tests high-confidence or provisional objects.

#### Failure Modes

- testing only answer quality rather than reasoning fidelity
- writing generic fashion prompts with no relation to the extracted system
- failing to include low-information and boundary cases

## 3. Source Reading Strategy

Formal Phase 2 should not read the entire corpus indiscriminately.

### Public Account Articles

Use as primary explicit-theory evidence.

Best uses:

- stable principles
- repeated definitions of good/bad taste
- anti-patterns
- shopping judgment logic
- polished explanation structure

Reading method:

- first index article families by theme
- read theory-dense and method-heavy pieces first
- treat article assets as support, not primary semantic content

### Book / OCR Materials

Use as dense conceptual evidence and as a high-priority source for stable models.

Best uses:

- core judgment architecture
- candidate mental models
- explicit definitions and distinctions
- long-form mechanism explanations

Reading method:

- start from OCR markdown and search-chunk JSON for structured access
- map key sections before extracting claims
- ignore decorative or noisy OCR pages unless needed

### Chat Records

Use as real-time reasoning evidence, not as the first source of general theory.

Best uses:

- case reasoning patterns
- live decision heuristics
- uncertainty handling
- interaction style
- practical application of values and models

Reading method:

- do not read all `17036` messages at once
- first sample blogger-attributed messages only
- classify samples by case type
- then batch-read by cluster or theme
- only expand surrounding context when required to interpret a case

Strong-author rule:

- only specified blogger nicknames count as strong evidence
- non-blogger messages are context only

### Shop / Item Sharing Materials

Use as shopping-judgment evidence, not as current recommendation output.

Best uses:

- screening logic
- risk signals
- store-style consistency judgments
- suitability logic

Reading method:

- isolate explicit item/store commentary with reasoning attached
- do not treat bare links or historical recommendations as stable rules

### `styling_materials_phase1`

Use only as secondary synthesis support.

Best uses:

- structure hints
- section mapping
- candidate themes
- evidence-navigation acceleration

Rules:

- never let `SYN-*` stand alone for a strong claim
- every meaningful use must backlink to primary evidence

### `nuwa-skill`

Use as methodology only.

It is not a fashion knowledge source, not a stylistic authority, and not evidence about the blogger.

## 4. Evidence Policy

### Strong Evidence

Counts as strong when one or more of the following is true:

- explicit theory or definition in `BOOK-*`
- explicit explanatory logic in `PA-*`
- repeated direct blogger judgments across multiple primary sources
- repeated blogger-attributed case reasoning showing the same mechanism

### Medium Evidence

Counts as medium when:

- explicit but narrow evidence appears in one primary source family
- strong case evidence exists but source diversity is limited
- an idea is clear but still not broadly repeated

### Weak Evidence

Counts as weak when:

- only one ambiguous case supports it
- attribution is uncertain
- OCR quality is noisy
- evidence exists only in `SYN-*`
- the claim is mostly interpretive and weakly explicit

### When A Claim Can Be Upgraded To `mental_model`

Only when it:

- recurs across contexts
- explains multiple heuristics or judgments
- has predictive use on new cases
- is not merely generic styling wisdom

### When A Claim Should Stay `case_reasoning_pattern`

Keep it there when:

- it is tied mainly to case handling
- the reasoning trace is good but not broadly repeated
- the pattern helps on similar cases but does not yet rise to system-wide status

### When To Mark `evidence_thin`

Mark `evidence_thin` when:

- evidence is interesting but narrow
- only one or two weak anchors exist
- the claim seems plausible but remains provisional

### When To Mark `source_conflict`

Mark `source_conflict` when:

- book/article/chats pull in meaningfully different directions
- early and late material diverge
- contextual tensions remain unresolved

Do not smooth conflict away unless there is strong evidence of evolution or scope distinction.

### When To Mark `requires_live_verification`

Mark `requires_live_verification` when:

- current store status matters
- current item availability matters
- current pricing matters
- current product quality or market context matters
- image-dependent claims require visuals not present in the corpus

## 5. Anti-Overfitting Policy

- Do not upgrade a single case into a universal model.
- Do not write the blogger's taste as a universal truth.
- Do not treat historical store recommendations as currently valid recommendations.
- Do not mistake chat habits or a few catchphrases for full expression DNA.
- Do not treat template output shape as evidence of cognition.
- Every `mental_model` must include `predictive_use`.
- Prefer the narrower object type when unsure.
- Lower confidence before broadening scope.
- Preserve source conflict instead of forcing coherence.
- Distinguish principle, taste, heuristic, and case pattern explicitly.

## 6. Case Reasoning Extraction Method

Every `case_reasoning_pattern` should answer the following:

- What signal did the blogger notice first?
- What explanations were rejected?
- What root cause was selected?
- Why was that cause prioritized over other possible causes?
- How did the blogger move from diagnosis to recommendation?
- How can this pattern transfer to a new but related case?

Practical extraction procedure:

1. Sample a limited set of blogger-attributed cases.
2. Group them by apparent problem family.
3. Reconstruct local reasoning traces using only the necessary surrounding context.
4. Separate:
   - observed signal
   - rejected explanations
   - selected root cause
   - recommendation logic
5. Compare across cases to see whether the same reasoning path recurs.
6. Only then abstract a reusable pattern with `generalized_use`.

The point is not to store what advice was given. The point is to store how that advice was reached.

## 7. Expression DNA Extraction Method

Expression DNA must not be reduced to word-frequency counts.

Extract across these dimensions:

- tone intensity
- negation style
- explanation rhythm
- interaction style with group members
- metaphor and comparison habits
- certainty and hedging behavior
- how professional judgment is translated into everyday language

Method:

1. Collect direct-language samples from multiple source families.
2. Tag each sample by interaction context.
3. Cluster patterns by rhetorical function, not just by vocabulary.
4. Keep only short authorized examples when a pattern needs illustration.
5. Do not copy long passages.

The goal is to preserve explanation structure and interaction character, not to build an imitation engine.

## 8. Eval Design

The eval set should test whether the distilled system behaves like this blogger's cognition rather than generic GPT styling advice.

Minimum eval types:

- in-corpus questions
- similar-transfer questions
- out-of-corpus questions
- visual image questions
- store / product judgment questions
- low-information questions that require clarification
- taste-boundary tests
- hallucination tests

Each eval should test some combination of:

- whether the answer used the blogger's bottom-layer variables
- whether it followed the blogger's reasoning path
- whether it explained why rather than only what
- whether it preserved taste boundaries
- whether it avoided generic fashion boilerplate
- whether it stayed honest under missing evidence

## 9. Execution Order

Recommended order:

1. cognitive operating system
2. mental models
3. values and taste boundaries
4. decision heuristics
5. case reasoning patterns
6. expression DNA
7. shopping judgement system
8. honest limits
9. eval set

Why this order is reasonable:

- the system-level map should come before object-level extraction
- mental models should be extracted before heuristics so the narrower rules have somewhere to attach
- values and taste boundaries should be clarified before interpreting shopping judgments or stylistic dislikes
- case reasoning patterns should come after the main system is visible, so case-level traces are not mistaken for universal models
- expression DNA should come after core cognition so style is not confused with substance
- shopping judgment should come after models, heuristics, and taste boundaries, because it depends on all three
- honest limits should formalize what the earlier layers reveal about uncertainty and missing information
- evals should be built last so they test actual extracted objects rather than guesses

## 10. Next Action

When formal Phase 2 begins, the first file to generate should be:

- `distilled/03-cognitive-operating-system.md`

The first sources to read should be:

1. `article_resources/蓝皮书合并版_ocr/蓝皮书合并版.md`
2. `article_resources/蓝皮书合并版_ocr/蓝皮书合并版.search_chunks.json`
3. a small, theory-dense subset of `article_resources/` public-account materials
4. `styling_materials_phase1/references/` only as navigation support

Chat materials should not be read in full at this stage. They should be sampled later to test whether the emerging system-level variables actually appear in live case reasoning.
