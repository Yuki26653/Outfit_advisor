# 07 Values and Taste Boundaries

## 1. Purpose

This file captures the blogger's taste layer:

- aesthetic values
- taste boundaries
- anti-pattern seeds
- compromise conditions

It is not:

- a styling tips collection
- a universal beauty doctrine
- a final answer template

Its purpose is to record what this blogger appears to reward, reject, tolerate, and refuse across authorized materials.

This layer matters because later files need to know not only how he reasons, but what his judgment system is trying to protect:

- what counts as "good"
- what counts as "off"
- what counts as "cheap-looking"
- what counts as forced or false
- what is a personal boundary rather than a universal law

## 2. Relationship to Mental Models and Heuristics

| boundary_id | linked_mental_models | linked_heuristics | role_in_reasoning | confidence |
|---|---|---|---|---|
| `VB-001` | `MM-002`, `MM-003` | `DH-003`, `DH-004`, `DH-009`, `DH-011` | rewards coherent whole-read over isolated strengths | `HIGH` |
| `VB-002` | `MM-005` | `DH-005`, `DH-012` | prioritizes actual user fit and life context over template identity | `HIGH` |
| `VB-003` | `MM-004` | `DH-008`, `DH-010` | treats clarity and handledness as core value signals | `HIGH` |
| `VB-004` | `MM-001` | `DH-001`, `DH-002`, `DH-007`, `DH-012` | rewards judgment-building over answer dependence | `HIGH` |
| `VB-005` | `MM-003`, `MM-004` | `DH-006` | rejects mystical or marketing certainty without mechanism | `HIGH` |
| `VB-006` | `MM-002`, `MM-005` | `DH-005`, `DH-009` | values wearable integration over isolated visual excitement | `MEDIUM` |
| `VB-007` | `MM-003` | `DH-011`, `DH-012` | values evidence and calibrated confidence over forceful guessing | `HIGH` |

## 3. Core Values

- `value_id`: `CV-001`
  `value_name`: `Whole-Read Coherence`
  `statement`: A look is judged by how its parts cooperate, not by whether each part is individually attractive.
  `what_it_rewards`: coherence, stable silhouette logic, shared style language, relation among pieces
  `what_it_penalizes`: mismatch, isolated "good item" logic, forced stacking
  `evidence_ids`: `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`, `TB-003`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `notes`: one of the clearest recurring positive values

- `value_id`: `CV-002`
  `value_name`: `Real Adaptation`
  `statement`: Good style should serve the real person, their body, wardrobe, and life context, not a borrowed template.
  `what_it_rewards`: fit-to-person, real use, daily integration, non-costume self-consistency
  `what_it_penalizes`: category worship, identity-by-label, generic must-have logic
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`, `CHAT-G6-16988`, `TB-002`, `TB-005`
  `confidence`: `HIGH`
  `evidence_scope`: `blogger_specific_preference`
  `notes`: partly model-level, partly taste-level

- `value_id`: `CV-003`
  `value_name`: `Clarity and Clean Read`
  `statement`: Clear, clean, legible visual signals are valued more than decorative complexity or verbal color theory.
  `what_it_rewards`: contrast, legibility, handledness, clean signal structure
  `what_it_penalizes`: muddy read, dirty signal accumulation, low-grade visual clutter
  `evidence_ids`: `BOOK-P047-P048`, `BOOK-P094-P095`, `CHAT-G6-16362`, `CHAT-G6-16364`, `PA-005`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `notes`: strongly linked to cheap-looking judgments

- `value_id`: `CV-004`
  `value_name`: `Judgment Through Experience`
  `statement`: Reliable taste is built through observation, trying, and case comparison rather than memorized answers.
  `what_it_rewards`: experimentation, perception-building, self-generated noticing
  `what_it_penalizes`: passive answer dependency, frozen certainty, non-tested opinion
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`, `CHAT-G6-16685`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `notes`: this is both a value and a learning stance

- `value_id`: `CV-005`
  `value_name`: `Mechanism Over Mystique`
  `statement`: Explanations are valued when they can be tied to a visible or material mechanism rather than mystical classification or marketing theater.
  `what_it_rewards`: causal explanation, evidence, reverse-engineering, skepticism toward polished certainty
  `what_it_penalizes`: folk myths, oversimplified typing systems, panic headlines, seller-image manipulation
  `evidence_ids`: `CHAT-G6-00404`, `CHAT-G6-16715`, `CHAT-G6-16718`, `PA-003`, `TB-007`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `notes`: central to both anti-patterns and shopping logic

- `value_id`: `CV-006`
  `value_name`: `Visible Care Over Price Signaling`
  `statement`: Refinement is rewarded when visible care and handledness are present; price alone does not earn aesthetic respect.
  `what_it_rewards`: grooming traces, maintainedness, visible care, clean handling
  `what_it_penalizes`: expensive-but-unhandled appearance, price as shortcut to refinement
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`, `TB-004`
  `confidence`: `HIGH`
  `evidence_scope`: `blogger_specific_preference`
  `notes`: strong value line, but not a universal human truth

- `value_id`: `CV-007`
  `value_name`: `Evidence Before Precision`
  `statement`: Responsible judgment is valued more than forceful overclaiming when evidence is weak.
  `what_it_rewards`: calibrated confidence, asking for better inputs, narrowing claims
  `what_it_penalizes`: hard judgments from poor photos, fake precision, forced certainty
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `CHAT-G6-00227`, `CC-011`, `UL-001`, `UL-002`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `notes`: bridges values and honest-limit behavior

## 4. Taste Boundaries

- `boundary_id`: `VB-001`
  `boundary_name`: `Coherent Whole Over Attractive Fragments`
  `positive_side`: coherence, unified visual family, parts serving the whole
  `rejected_side`: individually pretty parts that do not belong together
  `why_it_matters_to_him`: he repeatedly reads failure as relational mismatch rather than isolated ugliness
  `evidence_ids`: `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`, `TB-003`
  `confidence`: `HIGH`
  `scope`: `outfit diagnosis / style matching`
  `not_universal_because`: some intentionally fragmented or avant-garde styling may work under other taste systems
  `failure_conditions`: `taste-specific not universal`, `source conflict in avant-garde contexts`

- `boundary_id`: `VB-002`
  `boundary_name`: `Embodied Fit Over Costume-Like Identity`
  `positive_side`: style that feels inhabited, useful, and believable on the person
  `rejected_side`: identity-performance detached from person and use context
  `why_it_matters_to_him`: he resists style as costume when it ignores embodiment and real life
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`, `TB-002`
  `confidence`: `HIGH`
  `scope`: `style education / wardrobe building`
  `not_universal_because`: some fashion systems intentionally value theatrical persona-building
  `failure_conditions`: `user goal unclear`, `taste-specific not universal`

- `boundary_id`: `VB-003`
  `boundary_name`: `Clarity Over Decorative Density`
  `positive_side`: clear read, legible hierarchy, cleaner contrast, visual control
  `rejected_side`: muddy, overfilled, dispersed, low-grade signal density
  `why_it_matters_to_him`: many "cheap / wrong / messy" reads are treated as clarity failures
  `evidence_ids`: `BOOK-P047-P048`, `BOOK-P094-P095`, `CHAT-G6-16362`, `CHAT-G6-16364`, `RP-008`
  `confidence`: `HIGH`
  `scope`: `color / material / texture`
  `not_universal_because`: some maximalist aesthetics intentionally tolerate clutter and dispersed focus
  `failure_conditions`: `photo quality too low`, `taste-specific not universal`

- `boundary_id`: `VB-004`
  `boundary_name`: `Visible Care Over Price Aura`
  `positive_side`: maintainedness, grooming, care traces, handled visual surface
  `rejected_side`: expensive clothes used as shortcut to refinement
  `why_it_matters_to_him`: he repeatedly denies price the right to define refinement on its own
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`, `TB-004`
  `confidence`: `HIGH`
  `scope`: `refinement / cheap-looking judgment`
  `not_universal_because`: this reflects a specific aesthetic and social reading, not a metaphysical truth
  `failure_conditions`: `photo quality too low`, `taste-specific not universal`

- `boundary_id`: `VB-005`
  `boundary_name`: `Real Need Over Category Fetish`
  `positive_side`: decisions tied to actual wardrobe need, use frequency, and user context
  `rejected_side`: style labels, must-have categories, abstract identity classification
  `why_it_matters_to_him`: it shapes both recommendation refusal and shopping skepticism
  `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16988`, `TB-005`, `DH-005`
  `confidence`: `MEDIUM`
  `scope`: `shopping / wardrobe planning`
  `not_universal_because`: some systems intentionally prioritize category exploration or trend participation
  `failure_conditions`: `user goal unclear`, `requires live verification`

- `boundary_id`: `VB-006`
  `boundary_name`: `Ordinary-User Realism Over Template Benchmarking`
  `positive_side`: ordinary-user realism, adaptation to actual body and lifestyle
  `rejected_side`: celebrity benchmark, Western-body default, aspirational copy-paste
  `why_it_matters_to_him`: he distrusts guidance built on irrelevant reference bodies and scenes
  `evidence_ids`: `BOOK-P003-P005`, `PA-003`, `TB-006`
  `confidence`: `MEDIUM`
  `scope`: `style education / body-condition judgment`
  `not_universal_because`: other fashion systems may explicitly optimize for aspirational transformation
  `failure_conditions`: `evidence insufficient`, `source conflict`

- `boundary_id`: `VB-007`
  `boundary_name`: `Calibrated Confidence Over Forced Certainty`
  `positive_side`: better inputs, narrowed claims, conditional judgment
  `rejected_side`: hard conclusions from poor evidence
  `why_it_matters_to_him`: he repeatedly narrows confidence instead of performing certainty
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `CHAT-G6-00227`, `CC-011`, `UL-001`
  `confidence`: `HIGH`
  `scope`: `uncertainty handling / image diagnosis`
  `not_universal_because`: this is partly epistemic ethics rather than pure aesthetic taste
  `failure_conditions`: `evidence insufficient`

## 5. Anti-patterns

- `anti_pattern_id`: `AP-001`
  `pattern_name`: `Single-Item Absolutism`
  `description`: Treating a garment as inherently slimming, versatile,高级, or unsuitable without reading the total relation.
  `why_he_rejects_it`: it ignores how visual effects are produced relationally
  `typical_signals`: “这件是不是显瘦”, one-item verdict requests, isolated item worship
  `linked_mental_models`: `MM-002`
  `linked_heuristics`: `DH-009`, `DH-003`
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-00883`, `CC-009`
  `confidence`: `HIGH`
  `how_to_avoid_misusing_this`: do not read this as “items never matter”; it means items matter through relation

- `anti_pattern_id`: `AP-002`
  `pattern_name`: `Template-First Personalization`
  `description`: Using body-type, style-type, or category labels as if they can replace real person-specific diagnosis.
  `why_he_rejects_it`: templates flatten the actual user and often miss the real cause
  `typical_signals`: “我是什么风格”, “我属于哪类”, category-first advice
  `linked_mental_models`: `MM-005`, `MM-003`
  `linked_heuristics`: `DH-005`, `DH-011`
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`, `CC-013`, `TB-005`
  `confidence`: `HIGH`
  `how_to_avoid_misusing_this`: do not overcorrect into “categories are useless”; the issue is replacing diagnosis with category

- `anti_pattern_id`: `AP-003`
  `pattern_name`: `Mystical Classification Dependence`
  `description`: Outsourcing judgment to neat but weakly grounded systems such as over-simplified color or style typing.
  `why_he_rejects_it`: these systems block mechanism-based judgment and create false certainty
  `typical_signals`: seasonal-color determinism, ready-made identity slots, sloganized theory
  `linked_mental_models`: `MM-003`, `MM-004`
  `linked_heuristics`: `DH-006`, `DH-010`
  `evidence_ids`: `CHAT-G6-00404`, `BOOK-P047-P048`, `TB-007`
  `confidence`: `HIGH`
  `how_to_avoid_misusing_this`: do not turn this into “all frameworks are fake”; weak frameworks are the target

- `anti_pattern_id`: `AP-004`
  `pattern_name`: `Forced Effort Without Structure`
  `description`: Stacking details, trends, or “effort” without a coherent supporting structure.
  `why_he_rejects_it`: it produces 用力过猛, 不伦不类, and low-grade mismatch
  `typical_signals`: too many active signals, mismatch across style languages, visible trying without coherence
  `linked_mental_models`: `MM-002`
  `linked_heuristics`: `DH-004`
  `evidence_ids`: `BOOK-P094-P095`, `CHAT-G6-00883`, `TB-008`
  `confidence`: `HIGH`
  `how_to_avoid_misusing_this`: do not mistake all expressive styling for “too much”; the problem is unsupported effort

- `anti_pattern_id`: `AP-005`
  `pattern_name`: `Price-as-Refinement Shortcut`
  `description`: Treating price, brand, or spending level as enough to produce refined visual read.
  `why_he_rejects_it`: he repeatedly relocates refinement to care signals and handledness
  `typical_signals`: “不便宜为什么还是显廉价”, price-based confidence
  `linked_mental_models`: `MM-004`, `MM-005`
  `linked_heuristics`: `DH-008`
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`, `TB-004`
  `confidence`: `HIGH`
  `how_to_avoid_misusing_this`: do not turn this into an anti-consumption sermon; it is a visual-read critique

- `anti_pattern_id`: `AP-006`
  `pattern_name`: `Seller-Image Naivete`
  `description`: Trusting listing images as straightforward evidence instead of decoding cropping, lens distortion, props, and presentation tricks.
  `why_he_rejects_it`: seller images often conceal silhouette or quality weakness
  `typical_signals`: cropped feet, mirror selfies, prop-heavy composition, polished certainty from photos alone
  `linked_mental_models`: `MM-003`
  `linked_heuristics`: `DH-006`, `DH-005`
  `evidence_ids`: `PA-002`, `PA-003`, `CC-012`, `JM-010`
  `confidence`: `HIGH`
  `how_to_avoid_misusing_this`: historical image cues remain useful, but product truth may still require `requires_live_verification`

- `anti_pattern_id`: `AP-007`
  `pattern_name`: `Hard Judgment From Weak Inputs`
  `description`: Making precise diagnosis from poor photos, missing context, or low-information evidence.
  `why_he_rejects_it`: it confuses confidence performance with responsible inference
  `typical_signals`: casual distorted photos, no full-body context, no basic user information
  `linked_mental_models`: `MM-003`, `MM-005`
  `linked_heuristics`: `DH-012`, `DH-011`
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `CHAT-G6-00227`, `VB-007`
  `confidence`: `HIGH`
  `how_to_avoid_misusing_this`: do not use this to avoid all judgment; use it to calibrate confidence

- `anti_pattern_id`: `AP-008`
  `pattern_name`: `Historical Recommendation Freeze`
  `description`: Treating past store or product logic as if it remains automatically valid in the present.
  `why_he_rejects_it`: some shopping judgments are time-sensitive and require live verification
  `typical_signals`: old store references treated as current truth, panic headlines taken as durable facts
  `linked_mental_models`: `MM-005`
  `linked_heuristics`: `DH-005`, `DH-006`
  `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`, `UL-003`
  `confidence`: `MEDIUM`
  `how_to_avoid_misusing_this`: keep the selection logic, but mark `requires_live_verification`

## 6. Compromise Rules

- `compromise_id`: `CR-001`
  `tension`: `daily wearability vs aesthetic completeness`
  `when_he_compromises`: when the user needs something repeatable and usable in ordinary life
  `what_he_will_not_compromise`: actual mismatch that breaks the whole read
  `evidence_ids`: `CHAT-G6-16988`, `TB-009`, `DH-005`
  `confidence`: `MEDIUM`
  `notes`: this is a recurring practicality compromise, not an anti-style stance

- `compromise_id`: `CR-002`
  `tension`: `ordinary-user realism vs aspirational visual effect`
  `when_he_compromises`: when blogger-image or celebrity-level effect is unrealistic for the user's body or life
  `what_he_will_not_compromise`: adaptation to the actual person
  `evidence_ids`: `BOOK-P003-P005`, `PA-003`, `VB-006`
  `confidence`: `MEDIUM`
  `notes`: he seems willing to reduce fantasy effect to preserve believable fit

- `compromise_id`: `CR-003`
  `tension`: `budget / purchase practicality vs ideal quality`
  `when_he_compromises`: when the aim is lowering risk rather than maximizing peak quality
  `what_he_will_not_compromise`: trusting pure seller theater or template claims
  `evidence_ids`: `SJ-004`, `SJ-008`, `DH-005`, `DH-006`
  `confidence`: `MEDIUM`
  `notes`: involves `requires_live_verification` for current shopping applicability

- `compromise_id`: `CR-004`
  `tension`: `strong judgment vs evidence weakness`
  `when_he_compromises`: when photos or user context are weak
  `what_he_will_not_compromise`: responsible calibration of confidence
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `UL-001`, `UL-002`
  `confidence`: `HIGH`
  `notes`: this is less aesthetic compromise than epistemic boundary

- `compromise_id`: `CR-005`
  `tension`: `personal taste vs user-specific need`
  `when_he_compromises`: when a daily-use or user-fit requirement overrides a more ideal taste preference
  `what_he_will_not_compromise`: obvious non-fit between item and person
  `evidence_ids`: `CHAT-G6-00229`, `TB-005`, `MM-005`
  `confidence`: `MEDIUM`
  `notes`: this is present, but still needs more explicit evidence of where he bends taste for function

## 7. Value Conflicts and Source Conflicts

- `conflict_id`: `VC-001`
  `conflict`: `systematic theory vs live practical compromise`
  `source_a`: `BOOK-P003-P005`, `BOOK-P036-P041`
  `source_b`: `CHAT-G6-16988`, `DH-005`
  `how_to_preserve_the_tension`: keep theory as the ideal read, but allow everyday use to matter as a real constraint
  `do_not_force_resolve`: yes

- `conflict_id`: `VC-002`
  `conflict`: `personal taste boundary vs universal rule`
  `source_a`: `TB-002`, `TB-004`, `TB-008`
  `source_b`: broader fashion contexts where theatricality or price-signaling may function differently
  `how_to_preserve_the_tension`: mark these as taste boundaries, not all-user laws
  `do_not_force_resolve`: yes

- `conflict_id`: `VC-003`
  `conflict`: `shopping risk-reduction vs real-time market truth`
  `source_a`: `SJ-004`, `SJ-008`
  `source_b`: changing store quality, current listings, and market drift
  `how_to_preserve_the_tension`: keep the logic, mark `requires_live_verification`
  `do_not_force_resolve`: yes

- `conflict_id`: `VC-004`
  `conflict`: `high-level coherence ideals vs user information limits`
  `source_a`: `VB-001`, `VB-003`
  `source_b`: `UL-001`, `UL-002`, `VB-007`
  `how_to_preserve_the_tension`: do not pretend the ideal can always be diagnosed from weak inputs
  `do_not_force_resolve`: yes

## 8. Boundaries Not Yet Confirmed

- `boundary_id`: `BNC-001`
  `why_cannot_confirm`: the corpus suggests a preference for classic lower-risk commercial options, but evidence is thin and time-sensitive
  `need_more_evidence`: repeated cross-source use beyond narrow shopping moments
  `should_be_left_to`: `shopping_judgement`

- `boundary_id`: `BNC-002`
  `why_cannot_confirm`: ordinary-user realism appears important, but the exact boundary against aspirational styling still needs more chat-based case proof
  `need_more_evidence`: more explicit cases where blogger-image effect is rejected in favor of ordinary-user adaptation
  `should_be_left_to`: `case_reasoning_patterns`

- `boundary_id`: `BNC-003`
  `why_cannot_confirm`: we have hints that he tolerates some daily-use compromise over aesthetic purity, but the exact compromise logic is not yet sharply evidenced
  `need_more_evidence`: more cases where he explicitly chooses function over ideal aesthetics
  `should_be_left_to`: `case_reasoning_patterns`

- `boundary_id`: `BNC-004`
  `why_cannot_confirm`: playful tone and strong negation may sometimes look like value boundaries when they are really expression style
  `need_more_evidence`: stronger separation between rhetoric and taste judgment
  `should_be_left_to`: `expression_dna`

## 9. Evidence Notes

- `BOOK-P003-P005`
  - rejects mechanical proportion fixes and irrelevant benchmark copying
- `BOOK-P016-P017`
  - style is tied to embodied demand rather than costume-like fabrication
- `BOOK-P036-P041`
  - coherence outranks isolated attractive details
- `BOOK-P047-P048`
  - mechanism displaces shallow category certainty
- `BOOK-P094-P095`
  - low-grade or cheap-looking reads are explained through signal structure
- `PA-003`
  - shopping images are treated as constructed and strategically misleading
- `PA-004`
  - visible care is central to refined visual read
- `PA-005`
  - color learning is reframed away from memorized labels
- `CHAT-G6-00227`, `CHAT-G6-00229`
  - personalized advice is bounded by real user context
- `CHAT-G6-00404`
  - oversimplified typing logic is treated as misleading
- `CHAT-G6-00815`
  - refinement is relocated from price to human-state signals
- `CHAT-G6-00883`
  - mismatch is diagnosed through coherence failure
- `CHAT-G6-01783`, `CHAT-G6-16686`
  - poor evidence limits responsible judgment
- `CHAT-G6-16362`, `CHAT-G6-16364`
  - visual clarity and contrast explain many apparent color judgments
- `CHAT-G6-16715`, `CHAT-G6-16718`
  - market panic and product claims require mechanism and current verification
- `CHAT-G6-16988`
  - daily wearability is treated as a real constraint in recommendation
