# 08 Case Reasoning Patterns

## 1. Purpose

This file is not a case archive and not a `problem -> advice` catalog.

Its purpose is to extract recurring reasoning paths from real styling cases:

- what signal the blogger notices first
- what shallow explanations he rejects
- what root cause he selects
- why he chooses one intervention before another
- how a single case becomes a reusable reasoning pattern

This layer connects:

- `mental models` from [05-mental-models.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/05-mental-models.md)
- `decision heuristics` from [06-decision-heuristics.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/06-decision-heuristics.md)
- `values / taste boundaries` from [07-values-and-taste-boundaries.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/07-values-and-taste-boundaries.md)

It is especially important for future image-upload analysis, because it preserves not just what this blogger prefers, but how he actually reasons through messy real-world cases.

## 2. Source Strategy

This pass uses:

- full blogger-only chat corpus in [blogger_messages_full.jsonl](/Users/leihaochen/Downloads/微信聊天记录提取/source/chats/blogger_messages_full.jsonl)
- [02A-blogger-chat-evidence-index.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/02A-blogger-chat-evidence-index.md) as an evidence map
- validated `mental models`
- validated `decision heuristics`
- confirmed `values / taste boundaries`
- selective book / OCR and public-account material where it sharpens transferability

Rules used in this pass:

- group-member messages are context only
- blogger messages are strong evidence
- image descriptions remain redacted context, not reproduced content
- book / article evidence is used to support pattern transfer, not to replace case evidence

The main goal here is not “what was the final recommendation,” but “what was the path from signal to diagnosis to prioritized correction.”

## 3. Pattern Inventory

- `pattern_id`: `CP-001`
  `pattern_name`: `Surface Body Complaint -> Hidden Body/Clothing Mechanism`
  `one_sentence_summary`: When a user blames one body label, he checks whether exposure, line visibility, or body-state is the real cause.
  `primary_signal_type`: `body_condition_relation`
  `linked_mental_models`: `MM-003`, `MM-002`
  `linked_heuristics`: `DH-011`, `DH-003`
  `linked_taste_boundaries`: `VB-001`, `VB-007`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00598`

- `pattern_id`: `CP-002`
  `pattern_name`: `Height Complaint -> Ratio Diagnosis`
  `one_sentence_summary`: When a user frames the issue as height, he shifts to head-body ratio and total proportion.
  `primary_signal_type`: `proportion`
  `linked_mental_models`: `MM-002`, `MM-003`
  `linked_heuristics`: `DH-003`
  `linked_taste_boundaries`: `VB-001`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-01430`

- `pattern_id`: `CP-003`
  `pattern_name`: `No Catastrophic Piece, But the Whole Is Wrong`
  `one_sentence_summary`: When an outfit feels wrong without one obvious culprit, he diagnoses mismatch in material or style language.
  `primary_signal_type`: `style_mismatch`
  `linked_mental_models`: `MM-002`
  `linked_heuristics`: `DH-004`, `DH-009`
  `linked_taste_boundaries`: `VB-001`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-00883`, `CHAT-G6-16946`, `CHAT-G6-16988`

- `pattern_id`: `CP-004`
  `pattern_name`: `Print Dispersion -> Focal Hierarchy Repair`
  `one_sentence_summary`: When a print-heavy piece dominates the whole image, he restores hierarchy by redirecting attention instead of simply banning the item.
  `primary_signal_type`: `color_material`
  `linked_mental_models`: `MM-002`, `MM-004`
  `linked_heuristics`: `DH-004`
  `linked_taste_boundaries`: `VB-003`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-16258`, `CHAT-G6-16261`

- `pattern_id`: `CP-005`
  `pattern_name`: `Cheap/Dirty Signal Dominance`
  `one_sentence_summary`: When one dirty-looking signal dominates the read, he either removes it or forces many cleaner signals to counterweight it.
  `primary_signal_type`: `color_material`
  `linked_mental_models`: `MM-004`
  `linked_heuristics`: `DH-008`, `DH-010`
  `linked_taste_boundaries`: `VB-003`, `VB-004`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-05330`, `CHAT-G6-05874`, `BOOK-P094-P095`

- `pattern_id`: `CP-006`
  `pattern_name`: `Weak Visual Evidence -> Confidence Gate`
  `one_sentence_summary`: When image quality or user context is weak, he stops diagnosis from outrunning the evidence.
  `primary_signal_type`: `photo_quality`
  `linked_mental_models`: `MM-003`, `MM-005`
  `linked_heuristics`: `DH-011`, `DH-012`
  `linked_taste_boundaries`: `VB-007`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`

- `pattern_id`: `CP-007`
  `pattern_name`: `Hard Case -> Iterative Fitting and Case Memory`
  `one_sentence_summary`: In hard cases, he improves diagnosis by comparing many candidate solutions against prior similar cases and real fit feedback.
  `primary_signal_type`: `fit`
  `linked_mental_models`: `MM-001`, `MM-003`
  `linked_heuristics`: `DH-007`, `DH-012`
  `linked_taste_boundaries`: `VB-007`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`, `CHAT-G6-16159`

- `pattern_id`: `CP-008`
  `pattern_name`: `Single Item Seems Fine -> Relation Still Fails`
  `one_sentence_summary`: When a user asks whether one item works, he checks whether the failure comes from the item itself or from what surrounds it.
  `primary_signal_type`: `silhouette`
  `linked_mental_models`: `MM-002`
  `linked_heuristics`: `DH-009`, `DH-004`
  `linked_taste_boundaries`: `VB-001`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`

- `pattern_id`: `CP-009`
  `pattern_name`: `Color Complaint -> Clarity Diagnosis`
  `one_sentence_summary`: When a user thinks the problem is color, he often diagnoses contrast and visual clarity instead.
  `primary_signal_type`: `color_material`
  `linked_mental_models`: `MM-004`
  `linked_heuristics`: `DH-010`, `DH-006`
  `linked_taste_boundaries`: `VB-003`
  `confidence`: `HIGH`
  `primary_evidence_ids`: `CHAT-G6-16362`, `CHAT-G6-16364`, `BOOK-P047-P048`, `PA-005`

- `pattern_id`: `CP-010`
  `pattern_name`: `Repeat Purchase Failure -> Construction-Family Shortcut`
  `one_sentence_summary`: In recurring fit-purchase problems, he uses store or construction consistency as a risk-reduction shortcut rather than treating every buy as a blank slate.
  `primary_signal_type`: `shopping_case`
  `linked_mental_models`: `MM-005`, `MM-001`
  `linked_heuristics`: `DH-005`
  `linked_taste_boundaries`: `VB-005`
  `confidence`: `MEDIUM`
  `primary_evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`, `CHAT-G6-07314`

## 4. Full Case Reasoning Patterns

### CP-001: Surface Body Complaint -> Hidden Body/Clothing Mechanism

#### Observed Signal

The user blames one body label, such as shoulder width, for the whole outfit problem.

#### Rejected Explanations

- it is not automatically “because your shoulders are wide”
- it is not enough to ban one silhouette category immediately
- it is not safe to treat the user's first explanation as causal truth

#### Inferred Root Cause

The actual issue is often a body/clothing relation problem:

- line visibility
- exposure of joints
- neck-shoulder relation
- body-fat distribution
- missing structural contrast

#### Reasoning Path

1. Notice the user's self-diagnosis.
2. Refuse to accept the self-diagnosis as final.
3. Search for a more causal visual variable.
4. Reframe from body label to visible mechanism.
5. Only then decide whether the garment category itself is really the problem.

#### Recommendation Logic

He changes the first layer with the most leverage:

- improve exposure
- change line break or silhouette relation
- inspect body-state variables before banning the item type

He does not start by deleting an entire category unless the mechanism actually points there.

#### Generalized Use

- Suitable for: shoulder-width complaints, “显壮” complaints, upper-body anxiety framed too simply
- Not suitable for: cases where the causal variable is already clearly visible and verified
- Needs inputs: better photo evidence, full-body or at least relevant upper-body relation, garment context
- Triggers uncertainty when: the image is too weak to separate body label from actual cause

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00517`: directly rejects shoulder width as the main cause and asks for better evidence
  - `CHAT-G6-00598`: expands the diagnosis toward line visibility, body-state, and exposure
- `book / OCR evidence`
  - indirectly supported by mechanism-first diagnosis in `BOOK-P047-P048`
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-003`, `MM-002`
- `decision heuristics`: `DH-011`, `DH-003`
- `values / taste boundaries`: `VB-001`, `VB-007`
- `honest limits if relevant`: weak images block clean diagnosis

#### Failure Conditions

- `photo quality too low`
- `user goal unknown`
- `body-condition information insufficient`
- `source conflict`

#### Misuse Risk

Easy misuse:

- applying this to every body complaint automatically
- assuming the user is always wrong about their own body
- turning one case family into a universal anti-shoulder rule

### CP-002: Height Complaint -> Ratio Diagnosis

#### Observed Signal

The user frames the issue as height, shortness, or leg length.

#### Rejected Explanations

- it is not just literal height
- it is not true that higher waistline or standard “显高” tricks will automatically help
- it is not safe to treat centimeters as the main variable

#### Inferred Root Cause

The key variable is visual ratio:

- head-body proportion
- vertical segmentation
- where the eye reads body breaks
- total silhouette relation

#### Reasoning Path

1. Notice the complaint about height or leg length.
2. Shift away from literal height.
3. Inspect total ratio and head-body read.
4. Test whether the usual “fix” actually helps or worsens the ratio.
5. Recommend only the adjustment that improves the whole read.

#### Recommendation Logic

He prioritizes the total visual ratio over popular “显高” tricks. He often changes:

- body segmentation
- silhouette relation
- where visual emphasis lands

rather than mechanically raising a waistline.

#### Generalized Use

- Suitable for: short, head-big, leg-short, raise-waistline scenarios
- Not suitable for: cases where the issue is primarily material or style language, not ratio
- Needs inputs: full-body image, visible knee/waist relation, non-distorted framing
- Triggers uncertainty when: the image frame distorts proportion too heavily

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00546`, `CHAT-G6-00547`: proportion is treated as more decisive than literal height
  - `CHAT-G6-01430`: operational checkpoints for head-body-ratio discussion
- `book / OCR evidence`
  - `BOOK-P003-P005`: warns that standard ratio tricks can backfire
- `public account evidence`
  - indirectly reinforced by the linked article thread on leg-length myths
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-002`, `MM-003`
- `decision heuristics`: `DH-003`
- `values / taste boundaries`: `VB-001`

#### Failure Conditions

- `photo quality too low`
- `evidence insufficient`
- `source conflict`

#### Misuse Risk

Easy misuse:

- reducing every body problem to “比例”
- turning ratio into a rigid formula detached from the whole outfit

### CP-003: No Catastrophic Piece, But the Whole Is Wrong

#### Observed Signal

The outfit looks wrong, but there is no single catastrophic item.

#### Rejected Explanations

- it is not just one ugly item
- it is not only a color problem
- it is not solved by random swapping

#### Inferred Root Cause

The root cause is often style-language or material-family incoherence:

- the pieces are speaking different visual languages
- effort is being applied in scattered directions
- the whole read feels split

#### Reasoning Path

1. Notice the “no obvious disaster, still wrong” feeling.
2. Refuse to diagnose by isolated item blame.
3. Inspect material, style language, and overall read.
4. Identify which layer breaks the shared family.
5. Correct the coherence-breaking layer first.

#### Recommendation Logic

He usually recommends changing:

- material direction
- style family
- the most disruptive layer

He does not start by replacing everything, and he does not assume more detail will fix the problem.

#### Generalized Use

- Suitable for: “没毛病但别扭”, forced styling, mismatch cases
- Not suitable for: cases with one clearly dominant defect already visible
- Needs inputs: enough outfit context to see multiple layers
- Triggers uncertainty when: only one fragment of the outfit is shown

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00883`: explicit diagnosis of “用力过猛” and split style-language
  - `CHAT-G6-16946`: redirects mismatch into material-level solution
  - `CHAT-G6-16988`: distinguishes visual impact from daily integration
- `book / OCR evidence`
  - `BOOK-P036-P041`: whole-read coherence outranks isolated strengths
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-002`
- `decision heuristics`: `DH-004`, `DH-009`
- `values / taste boundaries`: `VB-001`
- `honest limits if relevant`: weak context can hide the actual mismatch layer

#### Failure Conditions

- `photo quality too low`
- `user goal unclear`
- `evidence insufficient`

#### Misuse Risk

Easy misuse:

- turning “coherence” into empty vibe talk
- forcing every unusual outfit into a mismatch diagnosis
- treating personal aversion to novelty as coherence failure

### CP-004: Print Dispersion -> Focal Hierarchy Repair

#### Observed Signal

A print-heavy garment, especially a long floral dress, spreads attention too widely and makes the wearer disappear inside the pattern.

#### Rejected Explanations

- it is not “floral is always bad”
- it is not only that the user is short or not slim enough
- it is not solved by abandoning all print garments

#### Inferred Root Cause

The print creates dispersed attention and weak focal hierarchy, especially when the wearer's proportion already needs help.

#### Reasoning Path

1. Notice that the garment dominates the visual field.
2. Reject the simple “the item is ugly” explanation.
3. Ask where the eye is being pulled.
4. Diagnose the missing visual center.
5. Restore hierarchy by redirecting focus upward or changing balance cues.

#### Recommendation Logic

He prioritizes attention control:

- pull focus upward
- increase the visual weight of the head/shoulder zone
- use a stronger contrasting accessory if needed

He leaves the garment itself in play if hierarchy can be repaired.

#### Generalized Use

- Suitable for: busy prints, large-area pattern, garments that overwhelm the wearer
- Not suitable for: minimal garments where hierarchy is not the main issue
- Needs inputs: full-body or near-full-body image with the dominating print visible
- Triggers uncertainty when: only a cropped detail is shown

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16258`: explains dispersed attention and why some printed long dresses fail
  - `CHAT-G6-16261`: turns that diagnosis into two workable hierarchy repairs
- `book / OCR evidence`
  - indirectly aligned with clarity and cheap-looking sections
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-002`, `MM-004`
- `decision heuristics`: `DH-004`
- `values / taste boundaries`: `VB-003`

#### Failure Conditions

- `evidence insufficient`
- `photo quality too low`
- `just a single narrow case`

#### Misuse Risk

Easy misuse:

- banning all floral dresses
- treating every print as a hierarchy failure
- confusing this with a universal rule against decorative clothing

### CP-005: Cheap/Dirty Signal Dominance

#### Observed Signal

One dirty-, cheap-, or messy-looking signal drags down the whole outfit.

#### Rejected Explanations

- it is not enough that the rest of the outfit is merely “not bad”
- it is not true that one dirty signal will disappear automatically inside a decent outfit
- it is not always a price issue

#### Inferred Root Cause

Negative visual signals propagate strongly. They dominate the read and require disproportionate compensation.

#### Reasoning Path

1. Notice the dirty or low-grade signal.
2. Refuse the assumption that the rest of the look will automatically neutralize it.
3. Estimate how dominant the negative signal is.
4. Decide whether to remove it or overwhelm it with cleaner signals.
5. Rebuild the look around cleanliness and control.

#### Recommendation Logic

He either:

- removes the dirty-looking element
- or forces many surrounding clean signals to do compensatory work

He does not start from price or branding. He starts from the visual read.

#### Generalized Use

- Suitable for: cheap-looking, messy-looking, visually dirty outfit diagnosis
- Not suitable for: intentionally grunge or distressed aesthetics that accept this read
- Needs inputs: enough of the total outfit to see whether the negative signal dominates
- Triggers uncertainty when: image quality is too weak to separate true dirtiness from bad photography

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-05330`: one dirty signal requires many cleaner signals to offset it
  - `CHAT-G6-05874`: same logic is repeated in a compressed form
- `book / OCR evidence`
  - `BOOK-P094-P095`: low-grade and low幼 reads are explained through visible signal structure
- `public account evidence`
  - indirectly supported by `PA-004`
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-004`
- `decision heuristics`: `DH-008`, `DH-010`
- `values / taste boundaries`: `VB-003`, `VB-004`

#### Failure Conditions

- `photo quality too low`
- `taste-specific not universal`
- `source conflict`

#### Misuse Risk

Easy misuse:

- turning this into class-performance policing
- treating all distressed or rough textures as failures
- using the pattern outside this blogger's own taste boundary

### CP-006: Weak Visual Evidence -> Confidence Gate

#### Observed Signal

The user provides weak images, incomplete framing, or insufficient body/context information but still asks for precise diagnosis.

#### Rejected Explanations

- it is not okay to treat distorted photos as clean evidence
- it is not responsible to give high-confidence diagnosis from low-information input
- it is not enough to answer because the question sounds concrete

#### Inferred Root Cause

The root problem is not the outfit yet. It is the evidence quality.

#### Reasoning Path

1. Notice weak input quality.
2. Refuse to let confidence outrun evidence.
3. Identify what is missing: full silhouette, body state, context, or undistorted framing.
4. Ask for better evidence or narrow the claim.
5. Only diagnose what the current input can actually support.

#### Recommendation Logic

He prioritizes:

- better photos
- clearer framing
- more revealing outfit/body context
- directional rather than false-precise advice

He often leaves downstream outfit conclusions untouched until evidence improves.

#### Generalized Use

- Suitable for: image-based analysis, remote styling advice, body-condition diagnosis
- Not suitable for: cases where the evidence is already sufficient and clear
- Needs inputs: full-body or appropriately framed photos, clearer context
- Triggers uncertainty when: image geometry, proportion, or use context cannot be trusted

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-01783`: weak photos are treated as unusable for meaningful ratio judgment
  - `CHAT-G6-16686`: asks for specific photo setup and body exposure before detailed advice
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - `PA-003`: image construction and distortion are explained as non-trivial
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-003`, `MM-005`
- `decision heuristics`: `DH-011`, `DH-012`
- `values / taste boundaries`: `VB-007`
- `honest limits if relevant`: this pattern is very close to the honest-limit layer

#### Failure Conditions

- `evidence insufficient`
- `photo quality too low`
- `user goal unclear`

#### Misuse Risk

Easy misuse:

- using evidence weakness as an excuse to avoid all judgment
- turning calibrated confidence into chronic evasiveness

### CP-007: Hard Case -> Iterative Fitting and Case Memory

#### Observed Signal

A difficult case cannot be solved cleanly by one glance or one saved item.

#### Rejected Explanations

- it is not a one-shot insight problem
- it is not solved by one pretty reference image
- it is not enough to assume a candidate item will work because it “seems right”

#### Inferred Root Cause

Accurate diagnosis emerges through repeated fitting, comparison, and retrieval of prior similar cases.

#### Reasoning Path

1. Notice the case is hard enough that first-pass judgment is unreliable.
2. Retrieve prior similar cases.
3. Compare similarities and differences.
4. Test many candidate garments or solutions.
5. Keep only what survives actual mapping to the person.
6. Improve accuracy over repeated iterations.

#### Recommendation Logic

He prioritizes iterative narrowing rather than grand theory:

- test more candidates
- improve hit rate over time
- compare against case memory
- preserve only the solutions that truly map

#### Generalized Use

- Suitable for: hard body-type cases, difficult wardrobe-fit cases, transformation work
- Not suitable for: simple cases with obvious dominant cause and high-quality evidence
- Needs inputs: multiple candidate tries, enough visual evidence, case memory or comparable references
- Triggers uncertainty when: the case is difficult but the evidence or comparison pool is too small

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16156` to `CHAT-G6-16159`: describes hard-case solving through trial, comparison, and accumulated experience
- `book / OCR evidence`
  - `BOOK-P009-P010`: learning through repeated testing supports transferability
- `public account evidence`
  - `PA-001`: case-like learning is framed as active training
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-001`, `MM-003`
- `decision heuristics`: `DH-007`, `DH-012`
- `values / taste boundaries`: `VB-007`

#### Failure Conditions

- `evidence insufficient`
- `user goal unclear`
- `just a single case with no comparison pool`

#### Misuse Risk

Easy misuse:

- fetishizing long trial cycles when the case is actually simple
- mistaking personal intuition for real iterative validation

### CP-008: Single Item Seems Fine -> Relation Still Fails

#### Observed Signal

The item itself may seem acceptable, but the total outfit relation still reads wrong.

#### Rejected Explanations

- it is not enough that the item is good in isolation
- it is not solved by confirming that the single piece is “not bad”
- it is not always the user's body alone causing the issue

#### Inferred Root Cause

The relation among item, body, and surrounding pieces is producing the failure.

#### Reasoning Path

1. Notice that the user's question is item-framed.
2. Refuse to answer at item level alone.
3. Inspect what the piece does to the whole read.
4. Identify the disruptive relation.
5. Decide whether to modify the item, the surrounding pieces, or the styling logic.

#### Recommendation Logic

He changes the relation first, not the item in isolation. That may mean:

- re-pairing the item
- changing adjacent materials
- moving the visual emphasis elsewhere

#### Generalized Use

- Suitable for: “这件衣服适不适合我”, “这条裤子值不值得留”
- Not suitable for: product-quality-only questions with no outfit context
- Needs inputs: at least partial outfit context
- Triggers uncertainty when: the surrounding look is unknown

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00611`: rejects fixed slimming power in one garment
  - `CHAT-G6-00883`, `CHAT-G6-16946`: item judgment is routed through whole relation
- `book / OCR evidence`
  - `BOOK-P003-P005`: indirectly supports whole-read proportion logic
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-002`
- `decision heuristics`: `DH-009`, `DH-004`
- `values / taste boundaries`: `VB-001`

#### Failure Conditions

- `evidence insufficient`
- `photo quality too low`
- `user goal unclear`

#### Misuse Risk

Easy misuse:

- refusing all item-level answers
- pretending the item itself never matters

### CP-009: Color Complaint -> Clarity Diagnosis

#### Observed Signal

The user thinks the problem is color, or the outfit visually reads wrong in a way that first appears chromatic.

#### Rejected Explanations

- it is not always “this color doesn’t suit you”
- it is not solved by hue naming alone
- it is not necessarily a palette-type problem

#### Inferred Root Cause

The deeper issue is often:

- weak value contrast
- muddy visual legibility
- dirty-clean signal imbalance
- poor cooperation between material and color

#### Reasoning Path

1. Notice that the complaint is framed as color.
2. Refuse to stay at the hue-label level.
3. Inspect contrast and clarity.
4. Check what the image is doing to face, body, and total read.
5. Diagnose the actual variable that is making the color feel wrong.

#### Recommendation Logic

He tends to recommend:

- stronger contrast structure
- cleaner signal hierarchy
- clearer material/color coordination

before he recommends a new color label.

#### Generalized Use

- Suitable for: “这个颜色不对”, muddy-looking outfits, cheap-looking color/material combinations
- Not suitable for: cases where the color issue is already proven by better-controlled evidence
- Needs inputs: enough visual evidence to assess contrast and clarity
- Triggers uncertainty when: lighting or photo quality makes color judgment unreliable

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16362`, `CHAT-G6-16364`: outfit read is explained through value contrast and image clarity
- `book / OCR evidence`
  - `BOOK-P047-P048`: category-first color explanation is challenged
- `public account evidence`
  - `PA-005`: color learning is reframed away from label memorization
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-004`
- `decision heuristics`: `DH-010`, `DH-006`
- `values / taste boundaries`: `VB-003`

#### Failure Conditions

- `photo quality too low`
- `evidence insufficient`
- `source conflict`

#### Misuse Risk

Easy misuse:

- acting as if hue never matters
- forcing every color issue into one clarity variable

### CP-010: Repeat Purchase Failure -> Construction-Family Shortcut

#### Observed Signal

The user repeatedly fails to buy a category of garment successfully, especially pants or fit-sensitive items.

#### Rejected Explanations

- it is not helpful to treat every purchase as a fresh abstract sizing problem
- it is not enough to follow nominal size labels
- it is not realistic to assume all stores behave the same

#### Inferred Root Cause

The hidden variable is often construction-family consistency:

- block consistency
- measurement family
- repeated fit behavior within one store or pattern family

#### Reasoning Path

1. Notice repeated purchase failure.
2. Reject the blank-slate framing.
3. Search for repeated fit behavior across the same store or construction family.
4. Use that consistency as a risk-reduction anchor.
5. Narrow purchase options based on repeatable fit behavior.

#### Recommendation Logic

He prioritizes lowering risk over abstract perfect theory:

- reuse known fit patterns
- exploit store consistency when it exists
- treat this as a pragmatic shortcut, not as timeless truth

#### Generalized Use

- Suitable for: repeat-purchase strategy, pants-fit problems, users with recurring category failure
- Not suitable for: new stores or unstable quality environments
- Needs inputs: repeated purchase history or pattern familiarity
- Triggers uncertainty when: the store, product line, or market conditions may have changed

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00535`, `CHAT-G6-00984`, `CHAT-G6-07314`: repeated fit-purchase logic is handled through store consistency
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`, `MM-001`
- `decision heuristics`: `DH-005`
- `values / taste boundaries`: `VB-005`
- `honest limits if relevant`: requires live verification

#### Failure Conditions

- `requires live verification`
- `source conflict`
- `just a single case`

#### Misuse Risk

Easy misuse:

- turning historical store behavior into real-time truth
- treating a practical shortcut as a universal fit law

## 5. Pattern Families

- `family_id`: `PF-001`
  `family_name`: `From Surface Complaint to Root Cause`
  `included_patterns`: `CP-001`, `CP-002`
  `shared_logic`: the user's first complaint is not trusted until a more causal variable is located
  `linked_mental_models`: `MM-003`
  `notes`: the direct-cause testing move also appears across other confirmed patterns, but these two are the clearest family members

- `family_id`: `PF-002`
  `family_name`: `From Single Piece to Whole Relation`
  `included_patterns`: `CP-003`, `CP-008`
  `shared_logic`: diagnosis is routed through total relation and coherence instead of item-level blame
  `linked_mental_models`: `MM-002`
  `notes`: one of the most important image-analysis families

- `family_id`: `PF-003`
  `family_name`: `From Color Label to Visual Clarity`
  `included_patterns`: `CP-004`, `CP-005`, `CP-009`
  `shared_logic`: apparent color or cheap-looking complaints are reinterpreted through hierarchy, clarity, and signal density
  `linked_mental_models`: `MM-004`
  `notes`: especially relevant for texture, cheap-looking, and print-heavy cases

- `family_id`: `PF-004`
  `family_name`: `From Strong Judgment to Evidence Gate`
  `included_patterns`: `CP-006`, `CP-010`
  `shared_logic`: confidence is constrained by evidence quality, context quality, or current market stability
  `linked_mental_models`: `MM-003`, `MM-005`
  `notes`: mixes visual uncertainty and shopping uncertainty; both require calibration

- `family_id`: `PF-005`
  `family_name`: `From Hard Case to Iterative Solving`
  `included_patterns`: `CP-007`
  `shared_logic`: difficult cases are solved through repeated trial, comparison, and case-memory retrieval
  `linked_mental_models`: `MM-001`, `MM-003`
  `notes`: likely foundational for future image-upload workflows

## 6. Case Patterns Not Confirmed

- `candidate_id`: `CP-K01`
  `why_not_confirmed`: “not daily enough” is clearly useful, but still too close to value boundary and shopping judgment rather than a stable case family
  `evidence_needed`: more repeated cases showing the same reasoning path across different product categories
  `likely_future_use`: `shopping_judgement_system`

- `candidate_id`: `CP-K02`
  `why_not_confirmed`: seller-image deception is strongly evidenced, but more naturally belongs to shopping judgment than to case reasoning
  `evidence_needed`: more direct user case discussions where image credibility becomes the main diagnostic path
  `likely_future_use`: `shopping_judgement_system`

- `candidate_id`: `CP-K03`
  `why_not_confirmed`: some cheap-looking judgments may actually be value-boundary material rather than full case patterns
  `evidence_needed`: more full-case traces showing diagnosis, rejection, and prioritized correction end-to-end
  `likely_future_use`: `values_and_taste_boundaries`

## 7. Evidence Notes

- `CHAT-G6-00517`, `CHAT-G6-00598`
  - rejects surface body complaint and searches for deeper body/clothing cause
- `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-01430`
  - turns height complaint into ratio analysis
- `CHAT-G6-00883`, `CHAT-G6-16946`, `CHAT-G6-16988`
  - mismatch is diagnosed as coherence failure rather than single-item ugliness
- `CHAT-G6-01783`, `CHAT-G6-16686`
  - poor image evidence blocks precise diagnosis
- `CHAT-G6-05330`, `CHAT-G6-05874`
  - one dirty signal can dominate many decent ones
- `CHAT-G6-16156` to `CHAT-G6-16159`
  - hard cases are solved through repeated trial and case-memory retrieval
- `CHAT-G6-16258`, `CHAT-G6-16261`
  - print-heavy garments are diagnosed through attention dispersion and hierarchy failure
- `CHAT-G6-16362`, `CHAT-G6-16364`
  - apparent color problems are explained through value contrast and clarity
- `BOOK-P003-P005`
  - warns against mechanical ratio fixes detached from total relation
- `BOOK-P047-P048`
  - supports mechanism-first diagnosis over shallow categorization
- `BOOK-P094-P095`
  - links low-grade visual read to signal structure
- `PA-003`
  - image distortion and construction affect what can be inferred
- `PA-005`
  - color learning is reframed away from label memorization
