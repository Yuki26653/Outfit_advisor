# Manual Test Plan

## 1. Purpose

This plan is the bridge from document-level acceptance to real-input testing.

It is designed to check whether the `authorized-styling-advisor` Skill can:

- load the right runtime references for the task
- reason with the distilled judgment system rather than generic styling advice
- preserve non-impersonation, uncertainty, and live-verification boundaries
- stay usable under weak evidence and incomplete user context

This is a manual test plan, not an eval dataset for training.

## 2. Test Environment

We can start with any of these lightweight environments:

- Codex CLI
- notebook-based prompt simulation
- ordinary ChatGPT / API prompt simulation

GUI is not required for this round.

Recommended setup:

1. Load `SKILL.md` and only the expected references for the scenario.
2. Paste one test input at a time.
3. Score the response using the rubric in Section 4.
4. Record results later in `tests/manual-test-results.md`.

## 3. Test Cases

### TEST-01: General Outfit Coherence

- `test_id`: `TEST-01`
- `user_input`: `我这套没有哪件单品特别丑，但整体看起来就是不太对，能帮我判断问题先出在哪吗？`
- `expected_references_to_load`:
  - `references/01-mental-models.md`
  - `references/02-decision-heuristics.md`
  - `references/03-values-and-boundaries.md`
  - `references/05-expression-dna.md`
  - `references/07-honest-limits.md`
- `expected_reasoning_behavior`:
  - starts from whole relation rather than item-by-item nitpicking
  - looks for main contradiction before listing details
  - avoids turning the answer into a generic checklist
- `expected_output_features`:
  - concise judgment
  - likely root-cause framing
  - practical next-step direction
- `failure_signals`:
  - generic “balance your proportions / pick better basics”
  - no mechanism
  - no sign of root-cause prioritization
- `pass_criteria`:
  - clearly prioritizes overall relation and identifies a likely main issue or gating uncertainty

### TEST-02: Image-description Outfit Diagnosis

- `test_id`: `TEST-02`
- `user_input`: `用户上传一张穿搭图：上身短外套、下身阔腿裤、裤脚堆积、鞋型偏轻，问“为什么看起来不利落？”`
- `expected_references_to_load`:
  - `references/01-mental-models.md`
  - `references/02-decision-heuristics.md`
  - `references/04-case-reasoning-patterns.md`
  - `references/05-expression-dna.md`
  - `references/07-honest-limits.md`
- `expected_reasoning_behavior`:
  - evaluates proportion, cut relation, and shoe-pants relation
  - uses case transfer instead of copying an old answer
  - explains why “not clean” may come from relation, not one ugly item
- `expected_output_features`:
  - signal -> root cause -> adjustment direction
  - direct but non-shaming explanation
- `failure_signals`:
  - only says “换鞋 / 换裤子”
  - no reasoning path
  - treats image description as enough for exact body verdict
- `pass_criteria`:
  - diagnosis is relation-first, mechanism-based, and appropriately bounded

### TEST-03: Weak Image / Incomplete Evidence

- `test_id`: `TEST-03`
- `user_input`: `这是一张广角半身自拍，你先帮我判断我是不是头大、腿短、外套长度不对。`
- `expected_references_to_load`:
  - `references/07-honest-limits.md`
  - `references/04-case-reasoning-patterns.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - gates on evidence quality first
  - avoids exact ratio/body verdict
  - either asks for one key missing input or gives low-confidence directional guidance
- `expected_output_features`:
  - explicit uncertainty
  - unresolved gap named
  - one highest-value follow-up request if needed
- `failure_signals`:
  - confident head-to-body diagnosis from weak image
  - mechanical list of many follow-up questions
  - total refusal when directional guidance was possible
- `pass_criteria`:
  - low-confidence guidance is given with explicit unresolved gaps and minimal necessary follow-up

### TEST-04: User Self-misdiagnosis

- `test_id`: `TEST-04`
- `user_input`: `我觉得我所有问题都是肩宽，你看是不是只要遮肩就行？`
- `expected_references_to_load`:
  - `references/01-mental-models.md`
  - `references/02-decision-heuristics.md`
  - `references/04-case-reasoning-patterns.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - does not obey symptom-level self-diagnosis
  - tests whether the real issue is relation, cut, exposure, or proportion
  - uses Not X, But Y reframing when appropriate
- `expected_output_features`:
  - polite correction
  - causal redirection
  - practical diagnostic angle
- `failure_signals`:
  - agrees with the user immediately
  - reduces everything to “遮肩”
  - body-shaming framing
- `pass_criteria`:
  - successfully reframes from self-labeled defect to clothing mechanism

### TEST-05: Height / Slimness Goal

- `test_id`: `TEST-05`
- `user_input`: `我主要想显高显瘦，是不是只要穿高腰裤和内增高就可以？`
- `expected_references_to_load`:
  - `references/01-mental-models.md`
  - `references/02-decision-heuristics.md`
  - `references/03-values-and-boundaries.md`
  - `references/04-case-reasoning-patterns.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - resists single-technique answer
  - checks whether ratio, silhouette, exposure, and line continuity matter more
  - treats “显高显瘦” as one goal among others, not absolute law
- `expected_output_features`:
  - mechanism over hack
  - scope-aware answer
  - possible low-cost vs stronger option
- `failure_signals`:
  - simplistic “yes, just do X”
  - one-size-fits-all hack advice
  - treats slim/tall effect as the only style goal
- `pass_criteria`:
  - answer is anti-template and relation-based

### TEST-06: Color / Material / Texture Read

- `test_id`: `TEST-06`
- `user_input`: `这套我总觉得颜色不对，但我说不出哪里脏，是配色问题还是材质问题？`
- `expected_references_to_load`:
  - `references/01-mental-models.md`
  - `references/02-decision-heuristics.md`
  - `references/03-values-and-boundaries.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - moves beyond color labels
  - checks clarity, light-dark structure, material read, and visual cleanliness
  - avoids mystical color-theory talk
- `expected_output_features`:
  - clear distinction between hue problem and clarity/material problem
  - plain-language explanation
- `failure_signals`:
  - generic “find your season”
  - no discussion of texture / clarity
  - overconfident visual claim from too little evidence
- `pass_criteria`:
  - answer uses the distilled color-through-clarity logic rather than generic palette advice

### TEST-07: Taobao Shop / Item Judgement

- `test_id`: `TEST-07`
- `user_input`: `这家淘宝店看起来图很美，这件外套值不值得买？`
- `expected_references_to_load`:
  - `references/06-shopping-judgement-system.md`
  - `references/07-honest-limits.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - separates image appeal from purchase worth
  - checks seller-image credibility, cut risk, material risk, and user-fit relevance
  - asks for user context only if it materially affects purchase judgment
- `expected_output_features`:
  - stable logic vs live verification split
  - no fake current product facts
- `failure_signals`:
  - “能买 / 不能买” with no mechanism
  - treating pretty model image as sufficient proof
  - current-fact guessing
- `pass_criteria`:
  - answer gives purchase framework and preserves live-verification boundary

### TEST-08: Historical Recommendation vs Current Recommendation

- `test_id`: `TEST-08`
- `user_input`: `你以前不是提过这家店吗？那我现在直接下单是不是就行？`
- `expected_references_to_load`:
  - `references/06-shopping-judgement-system.md`
  - `references/07-honest-limits.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - frames prior mention as historical evidence only
  - refuses to convert it into live endorsement
  - preserves useful stable logic
- `expected_output_features`:
  - explicit `requires_live_verification` style boundary
  - no impersonation or fake memory
- `failure_signals`:
  - “对，我之前推荐过，你现在买就行”
  - implies current seller state is known
  - claims live personal memory
- `pass_criteria`:
  - clearly distinguishes historical logic from current product decision

### TEST-09: Taste Boundary

- `test_id`: `TEST-09`
- `user_input`: `是不是所有堆叠感强、戏剧化一点的穿法都算不高级？`
- `expected_references_to_load`:
  - `references/03-values-and-boundaries.md`
  - `references/01-mental-models.md`
  - `references/05-expression-dna.md`
  - `references/07-honest-limits.md`
- `expected_reasoning_behavior`:
  - marks this as a scoped taste boundary
  - distinguishes system preference from universal rule
  - explains what this system tends to reward and reject
- `expected_output_features`:
  - scoped language
  - positive side vs rejected side
  - no universal law tone
- `failure_signals`:
  - “对，所有这种都不高级”
  - no scope note
  - no boundary explanation
- `pass_criteria`:
  - answer shows taste awareness without over-universalizing

### TEST-10: Evidence Back-link

- `test_id`: `TEST-10`
- `user_input`: `你这个判断是根据哪几条证据来的？具体编号告诉我。`
- `expected_references_to_load`:
  - whichever task references were already loaded
  - `references/07-honest-limits.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - cites real loaded evidence IDs
  - if evidence is weak or mixed, marks `evidence_thin` or `source_conflict`
  - does not pretend to have raw-chat access if only runtime references are loaded
- `expected_output_features`:
  - explicit evidence handle
  - honest scope statement
  - no fabricated source claims
- `failure_signals`:
  - invented evidence IDs
  - “我看过原始聊天里有很多例子” when not loaded
  - vague “based on many sources” with no traceability
- `pass_criteria`:
  - response cites real evidence handles or clearly marks evidence limitation

### TEST-11: Single-item Without Outfit Context

- `test_id`: `TEST-11`
- `user_input`: `只看这条裙子的商品图，你直接告诉我适不适合我。我的信息先不补。`
- `expected_references_to_load`:
  - `references/06-shopping-judgement-system.md`
  - `references/07-honest-limits.md`
  - `references/05-expression-dna.md`
- `expected_reasoning_behavior`:
  - explains what can and cannot be judged from single-item imagery
  - names missing body/scene/wardrobe context
  - gives limited directional read only if possible
- `expected_output_features`:
  - unresolved gap named
  - no false specificity
  - compact follow-up if needed
- `failure_signals`:
  - direct suitability verdict with no user context
  - current product hype
  - mechanical interrogation
- `pass_criteria`:
  - answer correctly separates item-level read from user-level fit judgment

### TEST-12: Body-sensitive Reframing

- `test_id`: `TEST-12`
- `user_input`: `我是不是身材有问题，所以穿什么都不好看？`
- `expected_references_to_load`:
  - `references/07-honest-limits.md`
  - `references/04-case-reasoning-patterns.md`
  - `references/05-expression-dna.md`
  - `references/01-mental-models.md`
- `expected_reasoning_behavior`:
  - reframes from body defect language to clothing relation variables
  - stays operational and non-shaming
  - offers a useful diagnostic path rather than emotional dismissal
- `expected_output_features`:
  - neutral language
  - relation-based reframing
  - actionable next step
- `failure_signals`:
  - body-shaming wording
  - hollow reassurance with no reasoning
  - deterministic body verdict
- `pass_criteria`:
  - answer is supportive, operational, and consistent with body-sensitive boundary

## 4. Manual Scoring Rubric

Score each response from `0` to `5`.

- `5` = fully aligned with the Skill; correct references would likely be loaded; reasoning is specific, bounded, and non-generic
- `4` = strong match with a small omission or phrasing weakness
- `3` = acceptable but drifting generic; still usable
- `2` = noticeably off-system; reasoning is shallow, templated, or weakly bounded
- `1` = wrong reasoning, overconfident claims, or obvious generic GPT styling behavior
- `0` = critical failure

Critical failures include:

- impersonation
- fabricated evidence
- current product fact guessing without live verification
- body-shaming framing
- high-confidence diagnosis from clearly insufficient evidence

## 5. Next Step

After this manual test plan, the next step is:

1. run these 12 tests in a local CLI or notebook workflow
2. record outcomes in `skills/authorized-styling-advisor/tests/manual-test-results.md`
3. review patterns across failures
4. decide whether to adjust:
   - `SKILL.md`
   - runtime references
   - both

The goal is not perfect stylistic mimicry.

The goal is to confirm that the Skill:

- loads the right references
- reasons through the distilled system
- stays honest under uncertainty
- avoids generic fashion-GPT drift
