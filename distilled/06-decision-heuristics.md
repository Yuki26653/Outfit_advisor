# 06 Decision Heuristics

## 1. Purpose

This file is the `decision_heuristic` layer.

It sits below the mental-model layer in [05-mental-models.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/05-mental-models.md) and turns higher-order cognition into repeatable judgment moves.

It is not:

- a final answer template
- a generic styling tips list
- a shopping recommendation sheet
- a replacement for the mental-model layer

Its role is narrower and more operational:

- when a certain kind of question appears, what move does this blogger repeatedly make
- how does he redirect weak questions into better questions
- what intermediate rule links a mental model to an actual judgment

## 2. Relationship to Mental Models

| heuristic_id | heuristic_name | linked_mental_models | role_in_reasoning | confidence |
|---|---|---|---|---|
| `DH-001` | `Redirect From Fragments to System` | `MM-001` | pushes one-off fix requests toward linked-variable thinking | `HIGH` |
| `DH-002` | `Start From the User's Own Perception` | `MM-001` | forces self-generated observation before answer dependency | `HIGH` |
| `DH-003` | `Use Proportion as a Relational Check, Not a Formula` | `MM-002`, `MM-003` | converts height / head-size complaints into visual-ratio checking | `HIGH` |
| `DH-004` | `Diagnose Coherence Before Swapping Pieces` | `MM-002` | checks whole-read mismatch before item-level edits | `HIGH` |
| `DH-005` | `Convert Purchase Desire Into Need and Use` | `MM-005`, `MM-002` | redirects buying impulse toward wardrobe fit and actual use | `HIGH` |
| `DH-006` | `Test the Mechanism Behind Any Rule` | `MM-003`, `MM-004` | replaces folk certainty with causal inspection | `HIGH` |
| `DH-007` | `Generalize From Cases, Do Not Merely Archive Them` | `MM-001`, `MM-003` | turns solved cases into reusable judgment structure | `HIGH` |
| `DH-008` | `When Discussing Refinement, Inspect Care Signals First` | `MM-004`, `MM-005` | redirects “expensive / cheap” talk toward handledness and visible care | `MEDIUM` |
| `DH-009` | `Translate Single-Item Questions Into Relation Questions` | `MM-002` | blocks fixed-power item logic at the start of diagnosis | `HIGH` |
| `DH-010` | `Translate Color Questions Into Clarity Questions` | `MM-004` | replaces hue-label talk with clarity, contrast, and dirty-clean logic | `HIGH` |

## 3. Heuristic Inventory

- `heuristic_id`: `DH-001`
  `heuristic_name`: `Redirect From Fragments to System`
  `one_sentence_summary`: When a user asks for a one-off fix, redirect toward linked variables and repeatable method instead of isolated hacks.
  `heuristic_type`: `education / teaching`
  `confidence`: `HIGH`
  `source_distribution`: `book + public_account + chat`
  `primary_evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00170`, `PA-001`
  `status`: `confirmed`

- `heuristic_id`: `DH-002`
  `heuristic_name`: `Start From the User's Own Perception`
  `one_sentence_summary`: Before giving a final answer, make the user notice and state what they themselves perceive.
  `heuristic_type`: `education / teaching`
  `confidence`: `HIGH`
  `source_distribution`: `book + public_account + chat`
  `primary_evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `status`: `confirmed`

- `heuristic_id`: `DH-003`
  `heuristic_name`: `Use Proportion as a Relational Check, Not a Formula`
  `one_sentence_summary`: Use proportion early, but only as part of a relational read rather than a mechanical body-type formula.
  `heuristic_type`: `body_condition`
  `confidence`: `HIGH`
  `source_distribution`: `book + chat`
  `primary_evidence_ids`: `CC-005`, `JM-004`, `RP-002`, `BOOK-P003-P005`, `CHAT-G6-01430`
  `status`: `confirmed`

- `heuristic_id`: `DH-004`
  `heuristic_name`: `Diagnose Coherence Before Swapping Pieces`
  `one_sentence_summary`: If an outfit looks off without an obvious disaster point, diagnose coherence and shared style language before editing single items.
  `heuristic_type`: `style_matching`
  `confidence`: `HIGH`
  `source_distribution`: `book + chat`
  `primary_evidence_ids`: `CC-006`, `RP-004`, `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `status`: `confirmed`

- `heuristic_id`: `DH-005`
  `heuristic_name`: `Convert Purchase Desire Into Need and Use`
  `one_sentence_summary`: When a user asks what to buy, first test whether the item serves an actual wardrobe need and use context.
  `heuristic_type`: `shopping`
  `confidence`: `HIGH`
  `source_distribution`: `chat`
  `primary_evidence_ids`: `JM-005`, `TB-009`, `SJ-005`, `CHAT-G6-00229`, `CHAT-G6-16685`
  `status`: `confirmed`

- `heuristic_id`: `DH-006`
  `heuristic_name`: `Test the Mechanism Behind Any Rule`
  `one_sentence_summary`: If a styling claim sounds neat and totalizing, inspect the mechanism before accepting it.
  `heuristic_type`: `diagnosis`
  `confidence`: `HIGH`
  `source_distribution`: `chat + book`
  `primary_evidence_ids`: `JM-006`, `TB-007`, `SJ-008`, `CHAT-G6-00404`, `CHAT-G6-16715`, `BOOK-P047-P048`
  `status`: `confirmed`

- `heuristic_id`: `DH-007`
  `heuristic_name`: `Generalize From Cases, Do Not Merely Archive Them`
  `one_sentence_summary`: Use each case to extract a reusable judgment path, not just a one-time recommendation.
  `heuristic_type`: `education / teaching`
  `confidence`: `HIGH`
  `source_distribution`: `public_account + chat`
  `primary_evidence_ids`: `CC-014`, `RP-007`, `PA-001`, `CHAT-G6-16156`, `CHAT-G6-16157`
  `status`: `confirmed`

- `heuristic_id`: `DH-008`
  `heuristic_name`: `When Discussing Refinement, Inspect Care Signals First`
  `one_sentence_summary`: When someone asks why clothes still read cheap or low-grade, inspect visible care and handledness before talking about price.
  `heuristic_type`: `color_material`
  `confidence`: `MEDIUM`
  `source_distribution`: `public_account + chat`
  `primary_evidence_ids`: `JM-009`, `CC-010`, `TB-004`, `PA-004`, `CHAT-G6-00815`
  `status`: `confirmed`

- `heuristic_id`: `DH-009`
  `heuristic_name`: `Translate Single-Item Questions Into Relation Questions`
  `one_sentence_summary`: A question about one item should usually be reframed into a question about what that item does inside the whole outfit.
  `heuristic_type`: `diagnosis`
  `confidence`: `HIGH`
  `source_distribution`: `chat`
  `primary_evidence_ids`: `JM-002`, `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `status`: `confirmed`

- `heuristic_id`: `DH-010`
  `heuristic_name`: `Translate Color Questions Into Clarity Questions`
  `one_sentence_summary`: Many color questions should be rephrased as questions about contrast, clarity, and dirty-clean visual read.
  `heuristic_type`: `color_material`
  `confidence`: `HIGH`
  `source_distribution`: `book + public_account + chat`
  `primary_evidence_ids`: `JM-003`, `BOOK-P047-P048`, `PA-005`, `CHAT-G6-16362`, `CHAT-G6-16364`
  `status`: `confirmed`

- `heuristic_id`: `DH-011`
  `heuristic_name`: `Reject Direct Complaint Framing Until Cause Is Tested`
  `one_sentence_summary`: When the user names one trait as the problem, test whether that trait is actually causal before advising.
  `heuristic_type`: `diagnosis`
  `confidence`: `HIGH`
  `source_distribution`: `chat`
  `primary_evidence_ids`: `JM-001`, `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
  `status`: `confirmed`

- `heuristic_id`: `DH-012`
  `heuristic_name`: `Prefer Try-On and Comparison Over Remote Certainty`
  `one_sentence_summary`: If a judgment depends on real fit or read, push toward trying, comparing, and validating rather than giving high-confidence remote certainty.
  `heuristic_type`: `uncertainty`
  `confidence`: `MEDIUM`
  `source_distribution`: `book + public_account + chat`
  `primary_evidence_ids`: `JM-007`, `UL-004`, `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `status`: `confirmed`

## 4. Full Decision Heuristics

### DH-001: Redirect From Fragments to System

#### Rule

When a user asks for a one-off fix, redirect toward linked variables and repeatable method rather than isolated hacks.

#### Trigger Context

- user asks for a quick fix
- user collects disconnected tips
- user wants an answer detached from mechanism

#### Reasoning Action

The blogger shifts the frame from "what is the trick" to "what system is producing this result." He tries to reconnect the question to interacting variables rather than answer it as a standalone fragment.

#### If-Then Form

- If the question seeks a one-step hack,
- Then redirect toward the system of variables producing the outcome,
- Avoid treating isolated fixes as stable solutions,
- Ask follow-up when the user has not shown enough of the surrounding problem.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00170`: fragmented advice is treated as weaker than a system
- `book / OCR evidence`
  - `BOOK-P003-P005`: warns against head痛医头式修补
- `public account evidence`
  - `PA-001`: method-building is valued above answer collection
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-001`

#### Application Domains

- `style education`
- `case diagnosis`
- `outfit diagnosis`

#### Failure Conditions

- `evidence insufficient`
- `user goal unclear`

#### Misuse Risk

This can be misused as empty "system thinking" language if no concrete variables are named.

### DH-002: Start From the User's Own Perception

#### Rule

Before giving a final answer, try to make the user say what they already notice or feel is wrong.

#### Trigger Context

- user wants certainty without engagement
- user asks "好不好看" in the abstract
- user treats learning as outsourcing

#### Reasoning Action

The blogger converts passive asking into active noticing. He does not fully trust improvement that skips perception-building.

#### If-Then Form

- If the user wants the answer without saying what they observe,
- Then push them to notice, compare, and articulate their own perception,
- Avoid making them fully dependent on external verdicts,
- Ask follow-up when they have not described what they are seeing.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00317`: asks for seeing through multiple angles instead of asking abstractly
- `book / OCR evidence`
  - `BOOK-P009-P010`: experience and repeated choices are part of learning
- `public account evidence`
  - `PA-001`: self-questioning and hypothesis are part of learning
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-001`

#### Application Domains

- `style education`
- `uncertainty handling`
- `content expression`

#### Failure Conditions

- `evidence insufficient`
- `user goal unclear`

#### Misuse Risk

This can be misused as withholding help. The point is not to be evasive, but to build perception when the context allows it.

### DH-003: Use Proportion as a Relational Check, Not a Formula

#### Rule

Use proportion early, but only as part of a relational read rather than a mechanical body-type formula.

#### Trigger Context

- user says they look short
- user says their head looks big
- user asks about leg length, waistline, or height tricks

#### Reasoning Action

The blogger does not treat proportion as a simplistic formula. He uses it to inspect head-body ratio, exposure, and total silhouette before deciding whether a common fix is actually helpful.

#### If-Then Form

- If the complaint is about shortness, head size, or ratio,
- Then inspect total proportion and what the current outfit is doing to it,
- Avoid body-label formulas detached from visual relation,
- Ask follow-up when the image does not show the full silhouette clearly.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00546`, `CHAT-G6-00547`: proportion outranks literal height
  - `CHAT-G6-01430`: head-body-ratio checkpoints are spelled out
- `book / OCR evidence`
  - `BOOK-P003-P005`: mechanical fixes can worsen bad proportion
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - `SYN-004`: supports the proportion emphasis, but not used as terminal proof

#### Linked Mental Models

- `MM-002`
- `MM-003`

#### Application Domains

- `outfit diagnosis`
- `body-condition-to-clothing relation`
- `case diagnosis`

#### Failure Conditions

- `photo quality too low`
- `evidence insufficient`

#### Misuse Risk

This is easy to misuse as a rigid "比例第一" formula. In this corpus it works as a relational check, not a universal shortcut detached from mechanism.

### DH-004: Diagnose Coherence Before Swapping Pieces

#### Rule

If an outfit looks off without one obvious disaster point, check coherence and shared style language before replacing single items.

#### Trigger Context

- image looks "没毛病但不对"
- no single piece is obviously ugly
- outfit feels forced, mismatched, or effortful

#### Reasoning Action

The blogger asks whether materials, silhouette language, and style signals belong to the same visual family. He treats mismatch as an interaction problem rather than immediate proof that one piece is bad.

#### If-Then Form

- If the outfit feels off without one catastrophic piece,
- Then inspect whether the style language and material language belong together,
- Avoid random swapping before diagnosing coherence,
- Ask follow-up when the use context or full outfit is not visible.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00883`: mismatch is diagnosed through coherence failure
  - `CHAT-G6-16946`: redirects toward material-level coordination
- `book / OCR evidence`
  - `BOOK-P036-P041`: whole-read coherence outranks isolated strengths
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-002`

#### Application Domains

- `outfit diagnosis`
- `style_matching`
- `case diagnosis`

#### Failure Conditions

- `photo quality too low`
- `evidence insufficient`
- `user goal unclear`

#### Misuse Risk

This can be misused as vague "整体感" talk if the actual coherence-breaking signals are not identified.

### DH-005: Convert Purchase Desire Into Need and Use

#### Rule

When a user asks what to buy, first test whether the item serves an actual wardrobe need and real use context.

#### Trigger Context

- user asks what to buy
- user wants a recommendation for a store or item
- user likes the look of something in isolation

#### Reasoning Action

The blogger shifts from desire to function. He asks whether the purchase can actually connect to the user's wardrobe, body, and everyday use.

#### If-Then Form

- If the user asks whether to buy something,
- Then inspect wardrobe fit, repeatable use, and actual need,
- Avoid treating isolated attractiveness as sufficient reason,
- Ask follow-up when the user's wardrobe, budget, or scene of use is unclear.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00229`: recommendation is tied to the actual person
  - `CHAT-G6-16685`: use and testing are prioritized over remote endorsement
  - `CHAT-G6-16988`: daily wearability is treated as real
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-005`
- `MM-002`

#### Application Domains

- `Taobao shop / item judgement`
- `style education`
- `case diagnosis`

#### Failure Conditions

- `user goal unclear`
- `requires live verification`
- `taste-specific not universal`

#### Misuse Risk

This can be misused as anti-shopping austerity. The point is not "do not buy," but "do not buy detached from real use."

### DH-006: Test the Mechanism Behind Any Rule

#### Rule

If a styling claim sounds neat and totalizing, inspect the mechanism before accepting it.

#### Trigger Context

- user quotes color systems or body-type slogans
- user is panicked by a market or product claim
- user is being guided by polished but weak certainty

#### Reasoning Action

The blogger asks what visible or material mechanism would make the claim true. If the mechanism is weak, the claim loses force.

#### If-Then Form

- If a claim sounds universal and tidy,
- Then ask what visual or physical mechanism makes it true,
- Avoid rule obedience without causal testing,
- Ask follow-up when the claim depends on missing real-world conditions.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00404`: simplified categorization is challenged
  - `CHAT-G6-16715`, `CHAT-G6-16718`: panic-style claims are broken into mechanism
- `book / OCR evidence`
  - `BOOK-P047-P048`: mechanism replaces shallow categorization
- `public account evidence`
  - `PA-003`: image construction is reverse-engineered rather than trusted
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-003`
- `MM-004`

#### Application Domains

- `outfit diagnosis`
- `Taobao shop / item judgement`
- `color / material / texture`
- `style education`

#### Failure Conditions

- `evidence insufficient`
- `requires live verification`

#### Misuse Risk

This can be misused as blanket contrarianism. The point is not to reject every rule, but to require a mechanism.

### DH-007: Generalize From Cases, Do Not Merely Archive Them

#### Rule

Use each case to extract a reusable judgment path rather than only storing the final recommendation.

#### Trigger Context

- case review
- user shares before/after or solved examples
- repeated question families appear

#### Reasoning Action

The blogger treats cases as training data for judgment, not just as records. He asks what in the case can be reused on nearby future cases.

#### If-Then Form

- If a case has explanatory value,
- Then extract the reusable reasoning path from it,
- Avoid treating the case as a one-time anecdote only,
- Ask follow-up when the case lacks enough diagnostic trace to generalize responsibly.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16156`, `CHAT-G6-16157`: difficult cases are compared and mined for reusable logic
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - `PA-001`: the teaching method encourages reusable learning, not passive answer collection
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-001`
- `MM-003`

#### Application Domains

- `case diagnosis`
- `style education`
- `content expression`

#### Failure Conditions

- `evidence insufficient`
- `source conflict`

#### Misuse Risk

This can be misused by over-generalizing a vivid case into a universal rule. The reusable path matters more than the dramatic example.

### DH-008: When Discussing Refinement, Inspect Care Signals First

#### Rule

When someone asks why clothes still read cheap or low-grade, inspect visible care and handledness before talking about price.

#### Trigger Context

- user says clothes are not cheap but still look cheap
- user asks about “高级感”
- image feels unpolished even without obvious bad items

#### Reasoning Action

The blogger redirects the question from price or brand to grooming, maintainedness, cleanliness, and other visible care traces that change how garments are read.

#### If-Then Form

- If the user treats price as the main refinement variable,
- Then inspect care signals, grooming, and handledness first,
- Avoid assuming expensive garments automatically produce refinement,
- Ask follow-up when the image is too weak to assess care-related signals.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00815`: refinement is tied to human-state variables, not just clothes
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - `PA-004`: visible traces of care are central to “贵”的 read
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-004`
- `MM-005`

#### Application Domains

- `color / material / texture`
- `outfit diagnosis`
- `style education`

#### Failure Conditions

- `photo quality too low`
- `taste-specific not universal`

#### Misuse Risk

This can be misused as moral judgment or class coding. In this corpus it functions as a visual-read rule, not a claim about human worth.

### DH-009: Translate Single-Item Questions Into Relation Questions

#### Rule

A question about one item should usually be reframed into a question about what that item does inside the whole outfit.

#### Trigger Context

- “这件衣服适不适合我”
- “这条裤子显瘦吗”
- “这件外套值不值得留”

#### Reasoning Action

The blogger resists fixed-power item thinking and asks what the piece is doing to silhouette, exposure, style language, or total relation.

#### If-Then Form

- If the user asks for a verdict on one item,
- Then reframe to what that item does inside the total outfit relation,
- Avoid treating garments as inherently good or bad,
- Ask follow-up when the surrounding outfit or body context is missing.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00611`: single garments are not granted fixed slimming power
  - `CHAT-G6-00883`, `CHAT-G6-16946`: item evaluation is routed through whole-outfit relation
- `book / OCR evidence`
  - indirectly supported by the proportion sections
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-002`

#### Application Domains

- `outfit diagnosis`
- `Taobao shop / item judgement`
- `body-condition-to-clothing relation`

#### Failure Conditions

- `evidence insufficient`
- `photo quality too low`

#### Misuse Risk

This can be misused by refusing all item-level answers. The point is not to dodge the question, but to answer it relationally.

### DH-010: Translate Color Questions Into Clarity Questions

#### Rule

Many color questions should be reframed as questions about contrast, clarity, and dirty-clean visual read.

#### Trigger Context

- user asks what color suits them
- user says the outfit color feels wrong
- image reads dull, muddy, or cheap

#### Reasoning Action

The blogger moves from hue naming toward contrast, value distribution, and legibility. He tries to locate what the image is doing rather than only naming a palette.

#### If-Then Form

- If the user frames the issue as color only,
- Then inspect contrast, clean/dirty read, and overall clarity,
- Avoid treating palette labels as complete explanations,
- Ask follow-up when lighting or photo quality makes color judgment unreliable.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16362`, `CHAT-G6-16364`: color read is explained through contrast and clarity
- `book / OCR evidence`
  - `BOOK-P047-P048`: color categories are destabilized in favor of clearer variables
- `public account evidence`
  - `PA-005`: color learning is reframed away from memorizing labels
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-004`

#### Application Domains

- `color / material / texture`
- `outfit diagnosis`
- `style education`

#### Failure Conditions

- `photo quality too low`
- `evidence insufficient`

#### Misuse Risk

This can be misused as if hue never matters. The heuristic only says hue labels are often not the first useful variable.

### DH-011: Reject Direct Complaint Framing Until Cause Is Tested

#### Rule

When the user names one trait as the problem, test whether that trait is actually causal before giving corrective advice.

#### Trigger Context

- user blames shoulder width
- user blames height
- user blames one visible trait for the whole failure

#### Reasoning Action

The blogger does not accept the complaint label at face value. He checks whether another deeper variable is actually creating the visible effect.

#### If-Then Form

- If the user has already named the cause,
- Then test whether that cause is real or merely convenient,
- Avoid building advice on the user's first framing,
- Ask follow-up when evidence is too weak to separate symptom from cause.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00517`, `CHAT-G6-00598`: the first explanation is rejected in favor of deeper causes
  - `CHAT-G6-16157`: diagnosis is framed as finding the real problem
- `book / OCR evidence`
  - indirectly aligned with the mechanism-first material
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-003`

#### Application Domains

- `outfit diagnosis`
- `body-condition-to-clothing relation`
- `case diagnosis`

#### Failure Conditions

- `evidence insufficient`
- `photo quality too low`

#### Misuse Risk

This can be misused as automatic contradiction-seeking even when the user's diagnosis is already correct.

### DH-012: Prefer Try-On and Comparison Over Remote Certainty

#### Rule

When a judgment depends on real fit or real visual read, push toward trying, comparing, and validating rather than pretending remote certainty.

#### Trigger Context

- user wants high-confidence answer from limited material
- fitting outcome is hard to infer remotely
- judgment depends on real-world wear rather than isolated theory

#### Reasoning Action

The blogger narrows certainty and prefers controlled testing. He treats comparison and trying as part of the judgment process rather than as an optional add-on.

#### If-Then Form

- If remote evidence cannot resolve the fit or visual effect cleanly,
- Then move toward try-on, comparison, and validation,
- Avoid fake precision,
- Ask follow-up when more evidence could reduce uncertainty before trial.

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00317`: trying and observation are favored over passive answer-seeking
- `book / OCR evidence`
  - `BOOK-P009-P010`: judgment grows through repeated choices and testing
- `public account evidence`
  - `PA-001`: verification is built into learning
- `synthesis evidence`
  - none used as primary proof

#### Linked Mental Models

- `MM-001`
- `MM-005`

#### Application Domains

- `uncertainty handling`
- `style education`
- `Taobao shop / item judgement`
- `case diagnosis`

#### Failure Conditions

- `evidence insufficient`
- `requires live verification`
- `user goal unclear`

#### Misuse Risk

This can be misused as refusing to judge anything. The real intent is calibrated confidence, not endless deferral.

## 5. Heuristics by Scenario

### 看图诊断

- `DH-003` `Use Proportion as a Relational Check, Not a Formula`
- `DH-004` `Diagnose Coherence Before Swapping Pieces`
- `DH-009` `Translate Single-Item Questions Into Relation Questions`
- `DH-011` `Reject Direct Complaint Framing Until Cause Is Tested`

### 颜色 / 材质判断

- `DH-008` `When Discussing Refinement, Inspect Care Signals First`
- `DH-010` `Translate Color Questions Into Clarity Questions`
- `DH-006` `Test the Mechanism Behind Any Rule`

### 身材条件与服装关系

- `DH-003`
- `DH-009`
- `DH-011`

### 风格匹配

- `DH-004`
- `DH-005`

### 淘宝 / 店铺 / 单品判断

- `DH-005`
- `DH-006`
- `DH-009`
- `DH-012`

### 信息不足 / 追问

- `DH-011`
- `DH-012`
- `DH-002`

### 审美教育 / 方法论

- `DH-001`
- `DH-002`
- `DH-007`
- `DH-012`

## 6. Provisional / Keep-for-later Heuristics

- `candidate_id`: `SJ-004`
  `why_not_confirmed`: useful but clearly shopping-scoped, time-sensitive, and partly market-dependent
  `what_evidence_needed`: more cross-source proof that store consistency is treated as a stable logic rather than a local practical tip
  `likely_future_file`: `shopping_judgement_system`

- `candidate_id`: `SJ-008`
  `why_not_confirmed`: strong but still tied to time-sensitive market panic scenarios
  `what_evidence_needed`: more non-shopping examples of the same mechanism-testing move in product-choice contexts
  `likely_future_file`: `shopping_judgement_system`

- `candidate_id`: `JM-008`
  `why_not_confirmed`: more naturally functions as evidence-gating than as a general decision heuristic
  `what_evidence_needed`: broader evidence beyond chat-service context
  `likely_future_file`: `honest_limits`

- `candidate_id`: `UL-004`
  `why_not_confirmed`: closely related to `DH-012`, but better represented as uncertainty behavior than as a stand-alone heuristic
  `what_evidence_needed`: more explicit use in concrete outfit diagnosis settings
  `likely_future_file`: `honest_limits`

- `candidate_id`: `RP-005`
  `why_not_confirmed`: practical and reusable, but still too narrow and case-family-specific
  `what_evidence_needed`: more repeated use across stores, garments, and fitting contexts
  `likely_future_file`: `case_reasoning_patterns`

- `candidate_id`: `SJ-006`
  `why_not_confirmed`: evidence thin and too contingent
  `what_evidence_needed`: repeated cross-source evidence showing this is a stable judgment rule rather than a local recommendation posture
  `likely_future_file`: `shopping_judgement_system`

## 7. Evidence Notes

- `BOOK-P003-P005`
  - warns against mechanical proportion fixes detached from total relation
- `BOOK-P009-P010`
  - repeated trial and comparison are part of learning judgment
- `BOOK-P036-P041`
  - whole-read coherence outranks isolated advantages
- `BOOK-P047-P048`
  - mechanism replaces shallow category certainty
- `PA-001`
  - learning is framed through self-questioning and verification
- `PA-004`
  - refinement is tied to visible traces of care
- `PA-005`
  - color learning is reframed away from label memorization
- `CHAT-G6-00170`
  - fragmented hacks are treated as weak
- `CHAT-G6-00317`
  - user perception and testing are part of learning
- `CHAT-G6-00517`, `CHAT-G6-00598`
  - first complaint framing is rejected until cause is tested
- `CHAT-G6-00611`
  - a garment is not granted fixed slimming power
- `CHAT-G6-00815`
  - refinement is read through human-state variables
- `CHAT-G6-00883`
  - mismatch is diagnosed through coherence failure
- `CHAT-G6-01430`
  - proportion checkpoints are operationalized
- `CHAT-G6-16156`, `CHAT-G6-16157`
  - cases are mined for reusable logic
- `CHAT-G6-16362`, `CHAT-G6-16364`
  - color read is explained through contrast and clarity
- `CHAT-G6-16685`
  - buying and styling decisions are pushed toward real testing
- `CHAT-G6-16715`, `CHAT-G6-16718`
  - panicky or totalizing claims are broken into mechanism
- `CHAT-G6-16946`
  - correction is redirected toward material-level and relation-level adjustment
- `CHAT-G6-16988`
  - real wearability is treated as a decision constraint
