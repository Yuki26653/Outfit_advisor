# 03 Open Cognitive Extraction

This file is an open extraction layer for candidate cognitive material.

It is not a final model set, not a finished cognitive operating system, and not a runnable skill. Its job is to let the materials surface recurring candidate cognition before formal Nuwa-style validation and clustering.

## 1. Purpose

This file exists to capture candidate material with distillation value before we decide what deserves to become:

- `mental_model`
- `decision_heuristic`
- `expression_pattern`
- `value_boundary`
- `anti_pattern`
- `case_reasoning_pattern`
- `shopping_judgement_rule`
- `uncertainty_rule`
- `honest_limit`

The principle here is simple:

- extract first
- validate later
- cluster later
- upgrade later

This file therefore keeps the output deliberately open. It gathers promising fragments, repeated judgment moves, case traces, style signals, and shopping cues without prematurely forcing them into a final ontology.

## 2. Extraction Method

### Open Extraction Rules

- Do not pre-decide the blogger's "core worldview."
- Do not force early material into a fixed explanatory frame.
- Do not upgrade a single case into a principle.
- Do not mistake catchphrases for expression DNA.
- Do not treat historical shop or item references as current facts.
- Do not infer a stable cognitive object unless the material itself suggests recurrence.

### Source Use In This Pass

This pass uses:

- `source/chats/blogger_messages_full.jsonl`
- `source/chats/blogger_messages_full.md`
- `distilled/02A-blogger-chat-evidence-index.md`
- `article_resources/蓝皮书合并版_ocr/蓝皮书合并版.md`
- `article_resources/蓝皮书合并版_ocr/蓝皮书合并版.search_chunks.json`
- theory-dense public account markdown files under `article_resources/`
- `styling_materials_phase1/references/` as navigation and support only

### Working Evidence Map Used In This File

Public account IDs used here:

- `PA-001`: `为什么你看再多穿搭内容，还是学不会？这张思维导图会告诉你真相｜穿搭方法论`
- `PA-002`: `【合并版】为什么卖家秀和买家秀的差别这么大？盘点9个最容易让穿搭小白栽坑的细节｜穿搭方法论`
- `PA-003`: `为什么要把模特的脚裁掉？手机对镜自拍的模特图有什么猫腻？…｜穿搭方法论`
- `PA-004`: `如何让自己看起来更显贵？为什么明明买的衣服不便宜，但却穿不出高级感？｜1000位会员改变计划 vol.3`
- `PA-005`: `说件大事！这是我的第一条视频！学习配色，先从忘记颜色开始｜穿搭方法论`

Support-note IDs used here:

- `SYN-001`: `styling_materials_phase1/references/01-book-structure.md`
- `SYN-004`: `styling_materials_phase1/references/04-style-principles.md`
- `SYN-005`: `styling_materials_phase1/references/05-tone-profile.md`
- `SYN-006`: `styling_materials_phase1/references/06-evidence-index.md`

Book IDs in this file use OCR/PDF page ranges rather than a finished canonical book-page map. They should be treated as traceable but still subject to later evidence cleanup.

### Actual Extraction Procedure

1. Pull high-value candidate lines from the book/OCR:
   - repeated negations
   - recurring anti-mechanical rules
   - statements about experience, judgment, proportion, harmony, contrast, cleanliness, and problem-solving
2. Pull theory-bearing public-account fragments:
   - method explanations
   - anti-marketing claims
   - shopping-photo decoding
   - "expensive but not refined" logic
3. Pull full-corpus chat material:
   - direct blogger responses
   - repeated diagnostic moves
   - refusal / uncertainty behavior
   - live explanation style
   - case-specific reasoning traces
4. Keep support notes only as accelerators:
   - never as terminal proof
   - always secondary to primary evidence
5. Record everything as candidate material:
   - broad enough to preserve signal
   - narrow enough to avoid premature theory-building

## 3. Candidate Cognitive Claims

These are candidate statements or recurring judgments that look cognitively meaningful, but are not yet promoted into final models.

### Claim Candidates

- `candidate_id`: `CC-001`
  `raw_claim_summary`: Fragmented styling tips are treated as inferior to a system that can keep working after the advisor is absent.
  `source_type`: `book + chat + public_account`
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00170`, `PA-001`
  `evidence_count`: `3`
  `possible_scope`: `broad, cross-source recurring`
  `why_it_might_matter`: Suggests that the blogger's default unit of value is not a tip but a transferable operating method.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Strong candidate for later upgrade, but still needs exclusivity testing against generic "system thinking."

- `candidate_id`: `CC-002`
  `raw_claim_summary`: Learning starts from one's own felt judgment; outsourced answers are weaker than self-generated hypotheses.
  `source_type`: `book + public_account + chat`
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `evidence_count`: `3`
  `possible_scope`: `broad, method-level`
  `why_it_might_matter`: Could underlie both aesthetic training and how the blogger expects users to engage with advice.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: May later split into a learning model and a coaching preference.

- `candidate_id`: `CC-003`
  `raw_claim_summary`: Experience is built through repeated choices and trial, not through passive consumption of answers.
  `source_type`: `book + public_account + chat`
  `evidence_ids`: `BOOK-P009-P010`, `BOOK-P016-P017`, `PA-001`, `CHAT-G6-00317`, `CHAT-G6-16685`
  `evidence_count`: `5`
  `possible_scope`: `broad, strongly recurring`
  `why_it_might_matter`: Feels central to how the blogger thinks people become capable of judgment.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Promising, but must still be tested for distinctiveness.

- `candidate_id`: `CC-004`
  `raw_claim_summary`: Style should emerge from real demand and self-consistency rather than costume-like self-invention.
  `source_type`: `book + chat`
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`, `SYN-001`
  `evidence_count`: `3`
  `possible_scope`: `medium to broad`
  `why_it_might_matter`: This may be one of the deepest constraints shaping both style advice and anti-patterns.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Needs separation from mere realism or anti-fantasy rhetoric.

- `candidate_id`: `CC-005`
  `raw_claim_summary`: Whole-body proportion outranks mechanical height tricks and isolated surface rules.
  `source_type`: `book + chat`
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-01430`, `SYN-004`
  `evidence_count`: `5`
  `possible_scope`: `broad, visually operational`
  `why_it_might_matter`: Strong candidate to become part of the eventual high-level diagnostic logic.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Needs later testing to determine whether this is a model or a heavily repeated heuristic family.

- `candidate_id`: `CC-006`
  `raw_claim_summary`: Harmony matters more than any single "good" detail or isolated advantage.
  `source_type`: `book + chat`
  `evidence_ids`: `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`, `CHAT-G6-16988`
  `evidence_count`: `4`
  `possible_scope`: `medium to broad`
  `why_it_might_matter`: Feels like a bridge claim between aesthetics, case diagnosis, and shopping judgment.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: May cluster with style mismatch, material coherence, and anti-overstacking.

- `candidate_id`: `CC-007`
  `raw_claim_summary`: Good diagnosis depends on locating the main contradiction rather than treating the visible complaint as the true cause.
  `source_type`: `book + chat`
  `evidence_ids`: `BOOK-P047-P048`, `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
  `evidence_count`: `4`
  `possible_scope`: `broad diagnostic logic`
  `why_it_might_matter`: Could be central to how the blogger repeatedly reframes user questions.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Strong candidate for later validation as either a model or a root diagnostic move.

- `candidate_id`: `CC-008`
  `raw_claim_summary`: Many color judgments are really judgments about cleanliness, value contrast, and visual clarity rather than hue labels.
  `source_type`: `book + chat + public_account`
  `evidence_ids`: `BOOK-P047-P048`, `BOOK-P094-P095`, `CHAT-G6-16362`, `CHAT-G6-16364`, `CHAT-G6-05330`, `CHAT-G6-05874`, `PA-005`
  `evidence_count`: `7`
  `possible_scope`: `broad, cross-domain`
  `why_it_might_matter`: Could be a major candidate for a color/material model rather than a simple styling tip.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Especially promising because it crosses book, article, and live chat reasoning.

- `candidate_id`: `CC-009`
  `raw_claim_summary`: Clothing effects are relational; garments do not possess fixed slimming or elevating powers on their own.
  `source_type`: `chat + book`
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`, `BOOK-P003-P005`
  `evidence_count`: `4`
  `possible_scope`: `medium to broad`
  `why_it_might_matter`: This candidate would explain why the blogger often resists one-line garment prescriptions.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Could later become a core anti-template claim.

- `candidate_id`: `CC-010`
  `raw_claim_summary`: Refinement or "expensive-looking" effect depends heavily on maintained human signals, not only on garment price.
  `source_type`: `public_account + chat`
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`
  `evidence_count`: `2`
  `possible_scope`: `medium`
  `why_it_might_matter`: This could become an important value boundary around what counts as polished or cheap-looking.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Needs later testing against other "clean / dirty / maintained" evidence.

- `candidate_id`: `CC-011`
  `raw_claim_summary`: Visual evidence quality is part of diagnosis itself; poor images distort what can be responsibly inferred.
  `source_type`: `chat + public_account + synthesis`
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`, `SYN-001`
  `evidence_count`: `4`
  `possible_scope`: `medium, method-level`
  `why_it_might_matter`: This might later become a strong `honest_limit` or even a recurring epistemic rule.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Important because it governs later image-based application behavior.

- `candidate_id`: `CC-012`
  `raw_claim_summary`: Shopping judgment begins from distrust of presentation tricks and image construction.
  `source_type`: `public_account + chat`
  `evidence_ids`: `PA-002`, `PA-003`, `CHAT-G6-16715`, `CHAT-G6-16718`
  `evidence_count`: `4`
  `possible_scope`: `medium to broad`
  `why_it_might_matter`: Looks like a serious candidate for a shopping-specific cognitive object.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: May later split into multiple shopping heuristics rather than one model.

- `candidate_id`: `CC-013`
  `raw_claim_summary`: Advice quality is inseparable from person-specific context; generic recommendation is structurally weak.
  `source_type`: `chat`
  `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00229`, `CHAT-G6-00517`
  `evidence_count`: `3`
  `possible_scope`: `medium`
  `why_it_might_matter`: Could become a limit rule, a personalization heuristic, or both.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Needs later separation between cognitive rule and service posture.

- `candidate_id`: `CC-014`
  `raw_claim_summary`: Cases are used not just to solve a local problem but to generalize reusable judgment logic.
  `source_type`: `public_account + chat`
  `evidence_ids`: `PA-001`, `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`, `CHAT-G6-16159`
  `evidence_count`: `5`
  `possible_scope`: `medium, teaching-system`
  `why_it_might_matter`: Suggests that the blogger's cognition may be deeply example-driven but not example-bound.
  `initial_confidence`: `HIGH`
  `needs_validation`: `true`
  `notes`: Valuable bridge between case handling and model formation.

## 4. Candidate Judgement Moves

These are repeated actions in how the blogger seems to think, not yet final object assignments.

- `move_id`: `JM-001`
  `judgement_move`: Shift from the user's stated problem to a hidden variable or more primary cause.
  `trigger_context`: User names one body trait, one color, or one item as "the problem."
  `reasoning_action`: Reframe away from the stated complaint and search for a more causal variable.
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
  `source_distribution`: `chat-heavy`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `mental_model / decision_heuristic / case_reasoning_pattern`

- `move_id`: `JM-002`
  `judgement_move`: Shift from a single garment to the relation between garment, body, and surrounding pieces.
  `trigger_context`: User asks whether one garment is slimming, suitable, or wrong.
  `reasoning_action`: Convert the question into a relational outfit problem.
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `source_distribution`: `chat-heavy`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `mental_model / decision_heuristic / case_reasoning_pattern`

- `move_id`: `JM-003`
  `judgement_move`: Translate color questions into value contrast, cleanliness, and exposure logic.
  `trigger_context`: User asks about what color is flattering or why an image reads wrong.
  `reasoning_action`: Replace color-label talk with contrast / dirty-clean / image-readability analysis.
  `evidence_ids`: `BOOK-P047-P048`, `CHAT-G6-16362`, `CHAT-G6-16364`, `CHAT-G6-05330`, `PA-005`
  `source_distribution`: `book + chat + public_account`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `mental_model / decision_heuristic`

- `move_id`: `JM-004`
  `judgement_move`: Replace body labels with visible proportion and line analysis.
  `trigger_context`: User relies on broad labels such as pear-shaped, shoulder width, or "short."
  `reasoning_action`: Pull the question back to what is actually visible in proportion, exposure, and structure.
  `evidence_ids`: `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-00924`, `CHAT-G6-01430`
  `source_distribution`: `chat-led`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `mental_model / decision_heuristic / case_reasoning_pattern`

- `move_id`: `JM-005`
  `judgement_move`: Replace buying desire with actual need, wardrobe fit, and long-term usability.
  `trigger_context`: User asks what to buy, what brand to choose, or what should be recommended.
  `reasoning_action`: Ask whether the piece fits the person and existing closet rather than whether it is attractive in isolation.
  `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`, `CHAT-G6-16988`
  `source_distribution`: `chat-led`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `decision_heuristic / shopping_judgement_rule`

- `move_id`: `JM-006`
  `judgement_move`: Replace trend, rule-of-thumb, or folk wisdom with a mechanism test.
  `trigger_context`: User cites a popular styling belief or market panic.
  `reasoning_action`: Ask what physically or visually makes the claim true or false.
  `evidence_ids`: `CHAT-G6-00404`, `CHAT-G6-16715`, `CHAT-G6-16718`
  `source_distribution`: `chat-led`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `mental_model / decision_heuristic / anti_pattern`

- `move_id`: `JM-007`
  `judgement_move`: Replace abstract certainty-seeking with try-on, trial, or verification behavior.
  `trigger_context`: User wants an answer without experimentation.
  `reasoning_action`: Push the user toward trial, comparison, and validation.
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `source_distribution`: `book + public_account + chat`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `mental_model / decision_heuristic`

- `move_id`: `JM-008`
  `judgement_move`: Replace a direct answer with an input-quality check.
  `trigger_context`: User asks for specific advice from poor or incomplete evidence.
  `reasoning_action`: Refuse or narrow the judgment until the evidence improves.
  `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00517`, `CHAT-G6-01783`, `CHAT-G6-16686`
  `source_distribution`: `chat-only but repeated`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `honest_limit / uncertainty_rule`

- `move_id`: `JM-009`
  `judgement_move`: Replace price/status assumptions with maintenance and grooming cues.
  `trigger_context`: User asks why expensive clothes still read low-grade.
  `reasoning_action`: Move attention from garment cost to body-state and care traces.
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`
  `source_distribution`: `public_account + chat`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `value_boundary / decision_heuristic`

- `move_id`: `JM-010`
  `judgement_move`: Replace trust in seller images with suspicion toward how the image was constructed.
  `trigger_context`: Shopping question based on model photos or seller presentation.
  `reasoning_action`: Decode props, cropping, lens distortion, model choice, and pose.
  `evidence_ids`: `PA-002`, `PA-003`, `CHAT-G6-00535`
  `source_distribution`: `public_account + chat`
  `initial_confidence`: `HIGH`
  `possible_future_type`: `shopping_judgement_rule / decision_heuristic`

## 5. Candidate Reasoning Patterns from Cases

These are case-derived traces, not final generalized rules.

- `pattern_id`: `RP-001`
  `observed_signal`: User blames shoulder width for looking bulky.
  `rejected_explanations`: Shoulder width as the main cause.
  `inferred_root_cause`: Line visibility, body fat distribution, neck/shoulder relation, and what parts of the body are exposed.
  `recommendation_logic`: Diagnose visually first; do not remove a silhouette category before locating the actual mechanism.
  `generalized_use`: Useful when users over-attribute outfit failure to a single body label.
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00598`
  `initial_confidence`: `HIGH`
  `notes`: Strong repeated diagnostic move.

- `pattern_id`: `RP-002`
  `observed_signal`: User asks height-based questions as if height alone decides outcome.
  `rejected_explanations`: Literal shortness as the whole problem.
  `inferred_root_cause`: Head-body proportion and total visual ratio.
  `recommendation_logic`: Judge visual proportion first; only then decide whether a common fix actually helps.
  `generalized_use`: Relevant to "short", "head big", "leg short", or "raise waistline" scenarios.
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-01430`
  `initial_confidence`: `HIGH`
  `notes`: Strong candidate for later cross-source validation.

- `pattern_id`: `RP-003`
  `observed_signal`: A floral long dress reads messy, shortens the wearer, or loses focal hierarchy.
  `rejected_explanations`: "The dress is bad because floral is always wrong."
  `inferred_root_cause`: The print disperses attention and fails to establish a clear visual center for a weaker body proportion.
  `recommendation_logic`: Either redirect attention upward or introduce a different focal strategy; otherwise the item keeps dominating the image badly.
  `generalized_use`: Applies to print-heavy garments that overwhelm a person instead of serving them.
  `evidence_ids`: `CHAT-G6-16258`, `CHAT-G6-16261`
  `initial_confidence`: `HIGH`
  `notes`: Strong case-derived pattern, not yet a universal model.

- `pattern_id`: `RP-004`
  `observed_signal`: Outfit looks "off" without one obvious disaster point.
  `rejected_explanations`: Pure color mismatch or single-item ugliness alone.
  `inferred_root_cause`: Material language and style signals do not belong to the same visual family.
  `recommendation_logic`: Diagnose coherence first; fix the layer that breaks the shared style language.
  `generalized_use`: Good for outfits that feel forced or effortful rather than obviously broken.
  `evidence_ids`: `CHAT-G6-00883`, `CHAT-G6-16946`, `CHAT-G6-16988`
  `initial_confidence`: `HIGH`
  `notes`: Very likely to survive later validation as a recurring case pattern.

- `pattern_id`: `RP-005`
  `observed_signal`: User struggles to buy pants because of recurring fit failures.
  `rejected_explanations`: Treat every purchase as a fresh abstract sizing problem.
  `inferred_root_cause`: Store block consistency and measurement family matter more than nominal size alone.
  `recommendation_logic`: Use stable store construction patterns as a practical anchor.
  `generalized_use`: Applies to repeat-purchase strategy and risk reduction.
  `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`, `CHAT-G6-07314`
  `initial_confidence`: `MEDIUM`
  `notes`: More likely a heuristic family than a mental model.

- `pattern_id`: `RP-006`
  `observed_signal`: User sends casual or distorted photos and asks for precise diagnosis.
  `rejected_explanations`: Treating the visual input as clean evidence.
  `inferred_root_cause`: Input geometry is unreliable due to angle, cropping, distortion, or insufficient body exposure.
  `recommendation_logic`: Fix evidence quality before answering.
  `generalized_use`: Critical for all later image-based application use.
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`
  `initial_confidence`: `HIGH`
  `notes`: Strong bridge to future `honest_limit`.

- `pattern_id`: `RP-007`
  `observed_signal`: Body-type case requires many candidate garments before a workable solution emerges.
  `rejected_explanations`: Quick certainty from one glance or one saved product image.
  `inferred_root_cause`: Diagnosis accuracy improves through repeated comparative fitting and case-memory retrieval.
  `recommendation_logic`: Test many candidates, compare with prior cases, retain only what survives actual mapping to the person.
  `generalized_use`: Good candidate for describing the blogger's empirical diagnostic method.
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`, `CHAT-G6-16159`
  `initial_confidence`: `HIGH`
  `notes`: Especially important for later validation because it may reveal how the judgment engine learns.

- `pattern_id`: `RP-008`
  `observed_signal`: One visibly dirty / cheap / messy detail drags down the whole read.
  `rejected_explanations`: "As long as the rest is decent, the flaw won't matter."
  `inferred_root_cause`: Negative signals propagate strongly and require disproportionate compensation.
  `recommendation_logic`: Either remove the bad signal or counterweight it with many cleaner signals.
  `generalized_use`: Useful for diagnosing why some outfits feel low-grade despite decent pieces.
  `evidence_ids`: `CHAT-G6-05330`, `CHAT-G6-05874`, `BOOK-P094-P095`
  `initial_confidence`: `MEDIUM`
  `notes`: May become a value-boundary or anti-pattern rather than a case pattern.

## 6. Candidate Expression Patterns

Short examples here remain short by design.

- `expression_candidate_id`: `EP-001`
  `pattern_summary`: Blunt myth rejection rather than soft hedging.
  `linguistic_markers`: `“没有这个说法”`, `“误导”`, `“别买”`
  `interaction_context`: Correcting popular styling myths or weak shopping claims.
  `effect_on_reader`: Quickly resets the frame and strips borrowed certainty.
  `short_authorized_examples`: `“没有这个说法”`, `“别买”`
  `evidence_ids`: `CHAT-G6-00393`, `CHAT-G6-00404`, `CHAT-G6-00344`
  `initial_confidence`: `HIGH`

- `expression_candidate_id`: `EP-002`
  `pattern_summary`: Contrastive correction pattern: not X, but Y.
  `linguistic_markers`: `“不是…而是…”`, `“问题不在…”`
  `interaction_context`: Diagnostic reframing.
  `effect_on_reader`: Moves the audience from symptom language to mechanism language.
  `short_authorized_examples`: `“问题百分之百不在…”`
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00815`, `SYN-005`
  `initial_confidence`: `HIGH`

- `expression_candidate_id`: `EP-003`
  `pattern_summary`: Explanation rhythm often goes conclusion -> why -> concrete case.
  `linguistic_markers`: repeated `“因为”`, `“所以”`, then example.
  `interaction_context`: Long voice explanations and case walkthroughs.
  `effect_on_reader`: Keeps even strong judgments legible rather than arbitrary.
  `short_authorized_examples`: `“因为…”`, `“所以…”`
  `evidence_ids`: `CHAT-G6-00883`, `CHAT-G6-16156`, `CHAT-G6-16718`, `SYN-005`
  `initial_confidence`: `HIGH`

- `expression_candidate_id`: `EP-004`
  `pattern_summary`: Uses everyday analogies and cross-domain comparisons to explain abstract judgment.
  `linguistic_markers`: medicine, design, schoolwork, software, advertising comparisons.
  `interaction_context`: Teaching or de-mystifying difficult concepts.
  `effect_on_reader`: Lowers abstraction cost without oversimplifying the mechanism.
  `short_authorized_examples`: `“老中医”`, `“做作业刷题”`, `“程序”`
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16159`, `CHAT-G6-16388`, `PA-003`
  `initial_confidence`: `HIGH`

- `expression_candidate_id`: `EP-005`
  `pattern_summary`: Pulls ordinary scenes into aesthetic explanation instead of staying at fashion-industry altitude.
  `linguistic_markers`: references to快递柜, 电梯广告, 评论区, 日常路人观察.
  `interaction_context`: Explaining how to train perception.
  `effect_on_reader`: Makes style judgment feel observable in real life, not elite-only.
  `short_authorized_examples`: `“外卖柜和咖啡袋的黄蓝配色”`
  `evidence_ids`: `CHAT-G6-00314`, `PA-003`, `PA-001`
  `initial_confidence`: `HIGH`

- `expression_candidate_id`: `EP-006`
  `pattern_summary`: High-authority tone coexists with conversational playfulness and wry asides.
  `linguistic_markers`: casual side remarks, mild self-jokes, slightly rude humor.
  `interaction_context`: Group conversation, side comments, light corrections.
  `effect_on_reader`: Keeps authority human rather than sterile.
  `short_authorized_examples`: `“我日常就喜欢去淘宝评论区骂人”`
  `evidence_ids`: `CHAT-G6-00333`, `CHAT-G6-00480`, `CHAT-G6-00406`
  `initial_confidence`: `MEDIUM`

- `expression_candidate_id`: `EP-007`
  `pattern_summary`: Pushes users toward agency and away from passive dependence.
  `linguistic_markers`: `“主动一点”`, `“试一试”`, `“买回来试完再退”`
  `interaction_context`: Learning-method discussions and user passivity.
  `effect_on_reader`: Reframes good advising as user participation, not answer vending.
  `short_authorized_examples`: `“主动一点”`, `“买回来试”`
  `evidence_ids`: `CHAT-G6-00224`, `CHAT-G6-00317`, `PA-001`, `BOOK-P009-P010`
  `initial_confidence`: `HIGH`

- `expression_candidate_id`: `EP-008`
  `pattern_summary`: Asserts strongly when mechanism is clear, but narrows when evidence quality is weak.
  `linguistic_markers`: decisive rejection in one case, conditional refusal in another.
  `interaction_context`: Mixed between myth correction and image-poor diagnosis.
  `effect_on_reader`: Distinguishes confidence from bluffing.
  `short_authorized_examples`: `“没有这个说法”`, `“不方便给出建议”`
  `evidence_ids`: `CHAT-G6-00404`, `CHAT-G6-00517`, `CHAT-G6-01783`
  `initial_confidence`: `HIGH`

## 7. Candidate Taste Boundaries and Anti-patterns

- `boundary_id`: `TB-001`
  `boundary_or_anti_pattern`: System-building is preferred over fragmented hacks.
  `positive_side`: repeatable method, linked concepts
  `rejected_side`: random tips, one-off fixes
  `why_it_matters`: Shapes how the blogger teaches and what advice gets dismissed.
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00170`, `PA-001`
  `initial_confidence`: `HIGH`
  `possible_failure_conditions`: Could partially be a pedagogical brand position rather than a full cognitive boundary.

- `boundary_id`: `TB-002`
  `boundary_or_anti_pattern`: Self-consistency is preferred over costume-like performance.
  `positive_side`: coherent self-presentation
  `rejected_side`: forcing a personality or style one does not embody
  `why_it_matters`: Explains why some style requests are refused at the framing level.
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`
  `initial_confidence`: `HIGH`
  `possible_failure_conditions`: Needs more evidence on where the blogger allows deliberate persona-building.

- `boundary_id`: `TB-003`
  `boundary_or_anti_pattern`: Harmony is preferred over piling up individually good-looking signals.
  `positive_side`: coherence, self-consistency, unified image
  `rejected_side`: mismatch, overstacking, forced styling
  `why_it_matters`: Strong candidate to anchor later style-diagnosis rules.
  `evidence_ids`: `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `initial_confidence`: `HIGH`
  `possible_failure_conditions`: Could become more nuanced in intentionally avant-garde settings.

- `boundary_id`: `TB-004`
  `boundary_or_anti_pattern`: Clean / maintained / handled signals outrank garment price in producing refinement.
  `positive_side`: visible care, grooming traces, cleanliness
  `rejected_side`: expensive clothes on an unprepared base
  `why_it_matters`: Reorients "贵" away from pure spending.
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`
  `initial_confidence`: `HIGH`
  `possible_failure_conditions`: Needs broader confirmation beyond the expensive-looking theme.

- `boundary_id`: `TB-005`
  `boundary_or_anti_pattern`: Real user needs outrank abstract style labels.
  `positive_side`: demand-based style decisions
  `rejected_side`: category fetish, identity by label
  `why_it_matters`: May govern many later heuristics.
  `evidence_ids`: `BOOK-P016-P017`, `SYN-001`, `CHAT-G6-00229`
  `initial_confidence`: `MEDIUM`
  `possible_failure_conditions`: Needs more direct article evidence.

- `boundary_id`: `TB-006`
  `boundary_or_anti_pattern`: Rejects celebrity and Western-body templates as default benchmarks for ordinary users.
  `positive_side`: ordinary-user realism
  `rejected_side`: blind template mimicry
  `why_it_matters`: Important for the project's future application to real users.
  `evidence_ids`: `BOOK-P003-P005`, `PA-003`
  `initial_confidence`: `MEDIUM`
  `possible_failure_conditions`: Could partly be an educational stance rather than a universal boundary.

- `boundary_id`: `TB-007`
  `boundary_or_anti_pattern`: Rejects mystical or over-simplified categorization systems when they block actual judgment.
  `positive_side`: mechanism, observation, re-checking
  `rejected_side`: seasonal-color determinism, ready-made identity slots
  `why_it_matters`: Strong anti-pattern candidate.
  `evidence_ids`: `CHAT-G6-00393`, `CHAT-G6-00404`, `BOOK-P047-P048`
  `initial_confidence`: `HIGH`
  `possible_failure_conditions`: Needs checking for whether any limited categorical use is still allowed.

- `boundary_id`: `TB-008`
  `boundary_or_anti_pattern`: Dislikes forced "effort" that has no coherent supporting structure.
  `positive_side`: deliberate but coherent enhancement
  `rejected_side`: 用力过猛, 胡乱堆砌, 不伦不类
  `why_it_matters`: Likely to recur in both taste and shopping evaluation.
  `evidence_ids`: `BOOK-P094-P095`, `CHAT-G6-00883`
  `initial_confidence`: `HIGH`
  `possible_failure_conditions`: Could be style- or scene-specific rather than universal.

- `boundary_id`: `TB-009`
  `boundary_or_anti_pattern`: Everyday wearability is treated as a real criterion, not an afterthought.
  `positive_side`: usable, repeatable, daily fit
  `rejected_side`: visually strong but practically dead pieces
  `why_it_matters`: Important for future shopping and wardrobe guidance.
  `evidence_ids`: `CHAT-G6-16972`, `CHAT-G6-16988`, `CHAT-G6-00229`
  `initial_confidence`: `MEDIUM`
  `possible_failure_conditions`: Needs more book/article support.

- `boundary_id`: `TB-010`
  `boundary_or_anti_pattern`: Rejects passive certainty-seeking detached from experiment.
  `positive_side`: trying, comparing, validating
  `rejected_side`: asking others to decide everything in advance
  `why_it_matters`: May underlie both teaching and diagnosis.
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `initial_confidence`: `HIGH`
  `possible_failure_conditions`: Could partly reflect pedagogy more than taste.

## 8. Candidate Shopping Judgement Signals

- `shopping_candidate_id`: `SJ-001`
  `judgement_signal`: Props in model photos often compensate for garment weakness.
  `what_it_detects`: seller-side concealment of proportion or design problems
  `why_it_matters`: Shifts the buyer from admiration to diagnosis.
  `evidence_ids`: `PA-002`
  `initial_confidence`: `HIGH`
  `requires_live_verification`: `false`

- `shopping_candidate_id`: `SJ-002`
  `judgement_signal`: Cropped feet on long-dress model photos are a warning signal.
  `what_it_detects`: likelihood that the garment makes people look shorter
  `why_it_matters`: Converts a photo-composition clue into a buying filter.
  `evidence_ids`: `PA-003`
  `initial_confidence`: `HIGH`
  `requires_live_verification`: `false`

- `shopping_candidate_id`: `SJ-003`
  `judgement_signal`: Phone mirror selfie main images are often using lens distortion deliberately.
  `what_it_detects`: leg-length inflation and silhouette deception
  `why_it_matters`: Strong image-trust filter for e-commerce.
  `evidence_ids`: `PA-003`
  `initial_confidence`: `HIGH`
  `requires_live_verification`: `false`

- `shopping_candidate_id`: `SJ-004`
  `judgement_signal`: Repeated size consistency within one store can reduce buying risk.
  `what_it_detects`: construction-family stability rather than absolute quality
  `why_it_matters`: Practical heuristic for users who repeatedly fail on fit.
  `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-03067`, `CHAT-G6-07314`
  `initial_confidence`: `MEDIUM`
  `requires_live_verification`: `true`

- `shopping_candidate_id`: `SJ-005`
  `judgement_signal`: Ask whether the new item can actually connect to the existing wardrobe.
  `what_it_detects`: mismatch between purchase desire and usable wardrobe radius
  `why_it_matters`: Prevents isolated acquisitions that never become outfits.
  `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`
  `initial_confidence`: `HIGH`
  `requires_live_verification`: `false`

- `shopping_candidate_id`: `SJ-006`
  `judgement_signal`: Classic commercial options may be lower-risk than flashy or novelty-driven ones.
  `what_it_detects`: lower error surface rather than maximal uniqueness
  `why_it_matters`: Good fit for users who need fewer mistakes, not peak fashion novelty.
  `evidence_ids`: `CHAT-G6-00476`, `CHAT-G6-00479`
  `initial_confidence`: `LOW`
  `requires_live_verification`: `true`

- `shopping_candidate_id`: `SJ-007`
  `judgement_signal`: Material coherence and visible handling matter more than price branding alone.
  `what_it_detects`: whether a piece will integrate or read as cheap / wrong
  `why_it_matters`: Helps avoid expensive but visually weak purchases.
  `evidence_ids`: `CHAT-G6-16946`, `PA-004`, `CHAT-G6-00883`
  `initial_confidence`: `MEDIUM`
  `requires_live_verification`: `false`

- `shopping_candidate_id`: `SJ-008`
  `judgement_signal`: Raw compliance or panic headlines need mechanism breakdown before affecting purchase behavior.
  `what_it_detects`: false certainty driven by incomplete market information
  `why_it_matters`: Keeps shopping judgment grounded in what the signal actually means.
  `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`
  `initial_confidence`: `MEDIUM`
  `requires_live_verification`: `true`

## 9. Candidate Honest Limits / Uncertainty Behaviors

- `limit_candidate_id`: `UL-001`
  `uncertainty_trigger`: No photo or poor photo quality
  `behavior`: Refuses precise diagnosis or narrows the answer
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-01783`, `CHAT-G6-16686`
  `initial_confidence`: `HIGH`
  `future_use`: `honest_limit / uncertainty_rule`

- `limit_candidate_id`: `UL-002`
  `uncertainty_trigger`: Missing user context such as age, shape, lifestyle, spending level, or even basic identity
  `behavior`: Says specific recommendations cannot be responsibly personalized
  `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00229`
  `initial_confidence`: `HIGH`
  `future_use`: `honest_limit / uncertainty_rule`

- `limit_candidate_id`: `UL-003`
  `uncertainty_trigger`: Shopping guidance becomes time-sensitive or market-sensitive
  `behavior`: Keeps judgment on mechanism but should not freeze historical recommendations into current truth
  `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`, `CHAT-G6-16988`
  `initial_confidence`: `MEDIUM`
  `future_use`: `honest_limit / shopping_judgement_rule`

- `limit_candidate_id`: `UL-004`
  `uncertainty_trigger`: User wants one-shot certainty without trying garments or looks
  `behavior`: Pushes back toward try-on, iteration, or controlled comparison
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `initial_confidence`: `HIGH`
  `future_use`: `uncertainty_rule / decision_heuristic`

- `limit_candidate_id`: `UL-005`
  `uncertainty_trigger`: New case is close to old cases but not identical
  `behavior`: Compares against prior case memory and updates confidence through repeated testing
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`
  `initial_confidence`: `MEDIUM`
  `future_use`: `honest_limit / case_reasoning_pattern`

- `limit_candidate_id`: `UL-006`
  `uncertainty_trigger`: Mechanism is known, but finished recommendation still depends on real-world fitting
  `behavior`: Gives direction, not false precision
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-16685`, `CHAT-G6-16686`
  `initial_confidence`: `MEDIUM`
  `future_use`: `uncertainty_rule / case_reasoning_pattern`

## 10. Raw Cluster Suggestions

These are tentative and non-final. They are suggestions for the next Nuwa-style validation pass.

- `cluster_id`: `CL-001`
  `tentative_name`: `System Over Fragments`
  `included_candidate_ids`: `CC-001`, `CC-002`, `CC-003`, `TB-001`, `TB-010`
  `why_they_cluster_together`: All treat judgment as something built through system, self-observation, and repeated validation rather than answer collection.
  `possible_future_output`: `mental_model / heuristic`
  `validation_needed`: `true`

- `cluster_id`: `CL-002`
  `tentative_name`: `Whole-Relation First`
  `included_candidate_ids`: `CC-005`, `CC-006`, `CC-009`, `JM-001`, `JM-002`, `RP-002`, `RP-004`
  `why_they_cluster_together`: These candidates all resist isolated variables and push toward relational reading.
  `possible_future_output`: `mental_model / decision_heuristic`
  `validation_needed`: `true`

- `cluster_id`: `CL-003`
  `tentative_name`: `Main Contradiction Diagnosis`
  `included_candidate_ids`: `CC-007`, `JM-001`, `RP-001`, `RP-006`
  `why_they_cluster_together`: Each suggests the blogger diagnoses by surfacing the most causal problem rather than answering the surface complaint.
  `possible_future_output`: `mental_model / case_reasoning_pattern`
  `validation_needed`: `true`

- `cluster_id`: `CL-004`
  `tentative_name`: `Color As Contrast / Cleanliness`
  `included_candidate_ids`: `CC-008`, `JM-003`, `RP-008`, `SJ-007`
  `why_they_cluster_together`: These all weaken raw color-label thinking and replace it with contrast, clarity, and dirty-clean logic.
  `possible_future_output`: `mental_model / value_boundary`
  `validation_needed`: `true`

- `cluster_id`: `CL-005`
  `tentative_name`: `Adaptation Beats Template`
  `included_candidate_ids`: `CC-004`, `CC-013`, `JM-005`, `TB-002`, `TB-005`
  `why_they_cluster_together`: They all imply that correctness is person-and-demand-dependent rather than template-dependent.
  `possible_future_output`: `mental_model / honest_limit`
  `validation_needed`: `true`

- `cluster_id`: `CL-006`
  `tentative_name`: `Anti-Mystification`
  `included_candidate_ids`: `CC-012`, `JM-006`, `TB-007`, `SJ-001`, `SJ-002`, `SJ-003`, `SJ-008`
  `why_they_cluster_together`: All of these candidates attack false certainty generated by marketing, folk rules, or manipulated images.
  `possible_future_output`: `anti_pattern / shopping_judgement_rule`
  `validation_needed`: `true`

- `cluster_id`: `CL-007`
  `tentative_name`: `Refinement Comes From Human Signals`
  `included_candidate_ids`: `CC-010`, `JM-009`, `TB-004`
  `why_they_cluster_together`: Each points toward refinement as something carried by visible care, maintenance, and bodily presentation.
  `possible_future_output`: `value_boundary / mental_model`
  `validation_needed`: `true`

- `cluster_id`: `CL-008`
  `tentative_name`: `Evidence Before Precision`
  `included_candidate_ids`: `CC-011`, `JM-008`, `UL-001`, `UL-002`, `UL-005`, `UL-006`
  `why_they_cluster_together`: These candidates all enforce that diagnosis quality is bounded by evidence quality.
  `possible_future_output`: `honest_limit / uncertainty_rule`
  `validation_needed`: `true`

## 11. What Not To Conclude Yet

- Do not conclude yet that there is one single master variable organizing everything.
- Do not conclude yet that "proportion" alone is the dominant mental model rather than one highly repeated judgment family.
- Do not conclude yet that "experience through trial" is unique enough to count as a distinct model rather than a teaching philosophy.
- Do not conclude yet that "clean / dirty" fully explains all color, texture, and refinement judgments.
- Do not conclude yet that all shopping skepticism is one unified model rather than several separate heuristics.
- Do not conclude yet that every strong negation is expression DNA; some may simply be content-domain myth correction.
- Do not conclude yet that every repeated chat pattern is broad enough for `mental_model`; many may stay as `decision_heuristic` or `case_reasoning_pattern`.
- Do not conclude yet that all "style = self-consistency" evidence excludes deliberate persona construction; the boundary may be conditional.
- Do not conclude yet that all historical item or store logic remains live; some of it likely requires fresh verification.
- Do not conclude yet that the book's pedagogical structure maps one-to-one onto the blogger's deepest cognition.

## 12. Next Step

The next file should be:

- `distilled/04-nuwa-validation-and-clustering.md`

That next step should apply Nuwa's three validation tests:

1. cross-context recurrence
2. predictive power on new problems
3. exclusivity relative to generic styling advice

Its purpose will be to decide:

- which candidates can be upgraded toward `mental_model`
- which should be downgraded to `decision_heuristic`
- which should remain `case_reasoning_pattern`
- which are better treated as `value_boundary`, `anti_pattern`, `expression_pattern`, or `honest_limit`

This file intentionally stops before that step.
