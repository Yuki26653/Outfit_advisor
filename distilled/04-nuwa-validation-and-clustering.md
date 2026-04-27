# 04 Nuwa Validation and Clustering

## 1. Purpose

This file performs Nuwa-style validation, clustering, and routing on the open candidates gathered in [03-open-cognitive-extraction.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/03-open-cognitive-extraction.md).

It is not a final skill, not a fixed answer template, and not a final ontology.

Its job is narrower:

- validate candidate material with Nuwa's three tests
- separate durable cognition from narrower moves
- keep case reasoning at case level when needed
- protect the project from premature model inflation

## 2. Validation Method

This pass uses three validation tests:

1. `cross-domain recurrence`
   - `PASS`: appears across at least two source types or clearly different contexts
   - `PARTIAL`: repeated, but mostly concentrated in one source family
   - `FAIL`: one-off or too narrow
2. `generative power`
   - `PASS`: can plausibly predict how the blogger would approach a new styling problem
   - `PARTIAL`: useful on nearby cases but not clearly portable
   - `FAIL`: only explains the original evidence
3. `exclusivity`
   - `PASS`: meaningfully more specific than generic styling advice
   - `PARTIAL`: partly distinctive, partly generic
   - `FAIL`: too close to common advice or too thinly evidenced

Routing rules used here:

- passes all 3 and is abstract enough: `promote_to_candidate_mental_model`
- passes 1-2 strongly or is action-level rather than model-level: `downgrade_to_decision_heuristic`
- rich but case-bound reasoning trace: `keep_as_case_reasoning_pattern`
- direct language behavior: `keep_as_expression_pattern`
- stable taste line: `keep_as_value_boundary`
- shopping detection logic: `keep_as_shopping_judgement_rule`
- evidence-bounded refusal / narrowing behavior: `keep_as_honest_limit`
- too thin or too unstable: `discard_or_evidence_thin`

Notes:

- A candidate can pass all 3 and still not become a mental model if it is too procedural, too domain-bounded, or better represented as a narrower object type.
- `source_conflict` is reserved for real contradictions. No strong contradiction was found in this pass.
- `requires_live_verification` is mainly relevant to shopping or time-sensitive market claims.

## 3. Candidate Validation Table

### Cognitive Claim Candidates

- `candidate_id`: `CC-001`
  `candidate_summary`: System beats fragmented styling hacks.
  `source_distribution`: `book + chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00170`, `PA-001`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Strong and recurring, but "system over fragments" alone is still too generic without a more specific mechanism.

- `candidate_id`: `CC-002`
  `candidate_summary`: Learning should start from self-generated judgment rather than outsourced answers.
  `source_distribution`: `book + chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Strong teaching logic, but still reads more like a learning heuristic unless paired with the empirical-trial mechanism in `CC-003`.

- `candidate_id`: `CC-003`
  `candidate_summary`: Judgment capacity is built through repeated trial, comparison, and case accumulation.
  `source_distribution`: `book + chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `BOOK-P009-P010`, `BOOK-P016-P017`, `PA-001`, `CHAT-G6-00317`, `CHAT-G6-16685`
  `confidence`: `HIGH`
  `validation_result`: `promote_to_candidate_mental_model`
  `reason`: Cross-source, operational on new cases, and more specific than generic "practice matters."

- `candidate_id`: `CC-004`
  `candidate_summary`: Style should emerge from actual demand and embodied self-consistency, not costume-like fabrication.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`, `SYN-001`
  `confidence`: `MEDIUM`
  `validation_result`: `promote_to_candidate_mental_model`
  `reason`: Distinctive enough to predict future recommendations, though it still needs one more primary-source reinforcement.

- `candidate_id`: `CC-005`
  `candidate_summary`: Whole-body proportion outranks mechanical rules and isolated fixes.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-01430`, `SYN-004`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Very important, but "pay attention to proportion" is still too generic at this granularity; the more distinctive version appears through relational and root-cause logic.

- `candidate_id`: `CC-006`
  `candidate_summary`: Harmony outranks isolated good details.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`, `CHAT-G6-16988`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Important but still too close to generic coherence advice unless specified through this blogger's relational use.

- `candidate_id`: `CC-007`
  `candidate_summary`: Good diagnosis means finding the main contradiction, not obeying the user's surface complaint.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `BOOK-P047-P048`, `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
  `confidence`: `HIGH`
  `validation_result`: `promote_to_candidate_mental_model`
  `reason`: Reappears as a real reasoning engine, not just a slogan.

- `candidate_id`: `CC-008`
  `candidate_summary`: Many color judgments are really about contrast, cleanliness, value distribution, and clarity.
  `source_distribution`: `book + chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `BOOK-P047-P048`, `BOOK-P094-P095`, `CHAT-G6-16362`, `CHAT-G6-16364`, `CHAT-G6-05330`, `CHAT-G6-05874`, `PA-005`
  `confidence`: `HIGH`
  `validation_result`: `promote_to_candidate_mental_model`
  `reason`: Strongly cross-domain and not reducible to generic "choose flattering colors."

- `candidate_id`: `CC-009`
  `candidate_summary`: Garment effects are relational rather than inherent.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`, `BOOK-P003-P005`
  `confidence`: `HIGH`
  `validation_result`: `promote_to_candidate_mental_model`
  `reason`: Distinctive enough to explain why this blogger repeatedly resists one-line item prescriptions.

- `candidate_id`: `CC-010`
  `candidate_summary`: Refinement comes from visible care and maintained human signals, not price alone.
  `source_distribution`: `public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Strong value line, but still better framed as a taste boundary than as a general cognition object.

- `candidate_id`: `CC-011`
  `candidate_summary`: Visual evidence quality constrains what can be responsibly inferred.
  `source_distribution`: `chat + public_account + synthesis`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`, `SYN-001`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Fully validated, but it is epistemic boundary logic, not a mental model to center the later file around.

- `candidate_id`: `CC-012`
  `candidate_summary`: Shopping judgment starts from distrust of presentation tricks.
  `source_distribution`: `public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `PA-002`, `PA-003`, `CHAT-G6-16715`, `CHAT-G6-16718`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Very strong, but still scoped to shopping evidence interpretation.

- `candidate_id`: `CC-013`
  `candidate_summary`: Specific advice is structurally weak without person-specific context.
  `source_distribution`: `chat-only`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00229`, `CHAT-G6-00517`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Important and recurring, but still concentrated in chat-service context.

- `candidate_id`: `CC-014`
  `candidate_summary`: Cases are used to generalize reusable judgment logic.
  `source_distribution`: `public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `PA-001`, `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`, `CHAT-G6-16159`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Important, but better treated as a reasoning method or pedagogical heuristic than a standalone deep model.

### Judgement Move Candidates

- `candidate_id`: `JM-001`
  `candidate_summary`: Reframe user symptom to hidden primary cause.
  `source_distribution`: `chat-heavy`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Strong action pattern, but still an operational move rather than a full model.

- `candidate_id`: `JM-002`
  `candidate_summary`: Convert single-garment questions into relation problems.
  `source_distribution`: `chat-heavy`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Distinctive and generative, but action-level.

- `candidate_id`: `JM-003`
  `candidate_summary`: Translate color questions into contrast / clarity / dirty-clean analysis.
  `source_distribution`: `book + chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `BOOK-P047-P048`, `CHAT-G6-16362`, `CHAT-G6-16364`, `CHAT-G6-05330`, `PA-005`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Highly validated, but better treated as a downstream move of `CC-008`.

- `candidate_id`: `JM-004`
  `candidate_summary`: Replace body labels with visible proportion and line analysis.
  `source_distribution`: `chat-led`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-00924`, `CHAT-G6-01430`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Useful and recurring, but still closer to applied diagnostic practice than to a full model.

- `candidate_id`: `JM-005`
  `candidate_summary`: Convert purchase desire into need, wardrobe fit, and usability.
  `source_distribution`: `chat-led`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`, `CHAT-G6-16988`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Strong practical move, but not sufficiently broad to be a mental model.

- `candidate_id`: `JM-006`
  `candidate_summary`: Replace folk rule or panic claim with mechanism testing.
  `source_distribution`: `chat-led`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00404`, `CHAT-G6-16715`, `CHAT-G6-16718`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Strongly distinctive, but still action-level and often domain-triggered.

- `candidate_id`: `JM-007`
  `candidate_summary`: Replace certainty-seeking with trial and verification.
  `source_distribution`: `book + public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `confidence`: `HIGH`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: High-value learning move, but not distinct enough on its own from `CC-003`.

- `candidate_id`: `JM-008`
  `candidate_summary`: Replace direct answer with input-quality check.
  `source_distribution`: `chat-only but repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00517`, `CHAT-G6-01783`, `CHAT-G6-16686`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_honest_limit`
  `reason`: More naturally belongs to evidence-bounded refusal behavior than to a model.

- `candidate_id`: `JM-009`
  `candidate_summary`: Replace price assumptions with care and grooming cues.
  `source_distribution`: `public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`
  `confidence`: `MEDIUM`
  `validation_result`: `downgrade_to_decision_heuristic`
  `reason`: Best treated as an applied move under the broader boundary represented by `CC-010` and `TB-004`.

- `candidate_id`: `JM-010`
  `candidate_summary`: Decode seller-image construction before trusting a listing.
  `source_distribution`: `public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `PA-002`, `PA-003`, `CHAT-G6-00535`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Strongly validated, but still shopping-scoped.

### Case Reasoning Candidates

- `candidate_id`: `RP-001`
  `candidate_summary`: Reject body-label blame and search for line/exposure/fat-distribution mechanism.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00598`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: Rich and portable, but still anchored in a specific case family.

- `candidate_id`: `RP-002`
  `candidate_summary`: Height complaint becomes head-body-ratio diagnosis.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-01430`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: Important, but better held as a case family until mental-model consolidation is done.

- `candidate_id`: `RP-003`
  `candidate_summary`: Print-heavy dress fails by scattering attention and losing focal hierarchy.
  `source_distribution`: `chat-only narrow`
  `cross_domain_recurrence`: `FAIL`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-16258`, `CHAT-G6-16261`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: Excellent case abstraction, but too narrow to become a higher-order object.

- `candidate_id`: `RP-004`
  `candidate_summary`: Coherence failure is diagnosed as style-language mismatch, not a single ugly item.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00883`, `CHAT-G6-16946`, `CHAT-G6-16988`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: High value, but still best preserved as reusable case logic.

- `candidate_id`: `RP-005`
  `candidate_summary`: Stable store construction patterns can solve recurring pants-fit failures.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`, `CHAT-G6-07314`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: Practical and portable, but better housed as shopping- and fit-case logic.

- `candidate_id`: `RP-006`
  `candidate_summary`: Distorted images must be repaired before diagnosis.
  `source_distribution`: `chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: Strong, but already better captured structurally by the honest-limit lane.

- `candidate_id`: `RP-007`
  `candidate_summary`: Workable diagnosis emerges through repeated comparative fitting and case-memory retrieval.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`, `CHAT-G6-16159`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: Very close to model territory, but still currently evidenced mainly through one case family.

- `candidate_id`: `RP-008`
  `candidate_summary`: One dirty / cheap / messy signal can dominate many decent ones.
  `source_distribution`: `chat + book`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-05330`, `CHAT-G6-05874`, `BOOK-P094-P095`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_case_reasoning_pattern`
  `reason`: Strong and memorable, but still better held at case/value-boundary level until broader evidence appears.

### Expression Candidates

- `candidate_id`: `EP-001`
  `candidate_summary`: Blunt myth rejection.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00393`, `CHAT-G6-00404`, `CHAT-G6-00344`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Clear language behavior, but expression objects are not mental models.

- `candidate_id`: `EP-002`
  `candidate_summary`: "Not X, but Y" reframing syntax.
  `source_distribution`: `chat + synthesis`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00815`, `SYN-005`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Strong explanatory marker, but appropriately stays in expression.

- `candidate_id`: `EP-003`
  `candidate_summary`: Conclusion -> mechanism -> example rhythm.
  `source_distribution`: `chat + synthesis`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00883`, `CHAT-G6-16156`, `CHAT-G6-16718`, `SYN-005`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Valuable for later expression DNA, but not a cognition object.

- `candidate_id`: `EP-004`
  `candidate_summary`: Uses everyday analogies to explain abstract judgment.
  `source_distribution`: `chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16159`, `CHAT-G6-16388`, `PA-003`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Strongly characteristic, but expression-scoped.

- `candidate_id`: `EP-005`
  `candidate_summary`: Pulls everyday scenes into aesthetic teaching.
  `source_distribution`: `chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00314`, `PA-003`, `PA-001`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Distinctive teaching move, but not a mental model.

- `candidate_id`: `EP-006`
  `candidate_summary`: High authority mixed with playful or wry asides.
  `source_distribution`: `chat-only limited`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `FAIL`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00333`, `CHAT-G6-00480`, `CHAT-G6-00406`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Plausible, but should remain a cautious expression candidate rather than a central trait.

- `candidate_id`: `EP-007`
  `candidate_summary`: Pushes users toward agency rather than passive dependence.
  `source_distribution`: `book + public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00224`, `CHAT-G6-00317`, `PA-001`, `BOOK-P009-P010`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Cross-source and meaningful, but still best framed as expression plus pedagogical posture.

- `candidate_id`: `EP-008`
  `candidate_summary`: Strong assertion when mechanism is clear, narrowing when evidence is weak.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00404`, `CHAT-G6-00517`, `CHAT-G6-01783`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_expression_pattern`
  `reason`: Valuable bridge between expression and epistemic style, but still direct language behavior first.

### Taste Boundary Candidates

- `candidate_id`: `TB-001`
  `candidate_summary`: Prefer systems over fragmented hacks.
  `source_distribution`: `book + chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00170`, `PA-001`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Strong boundary, but not yet distinct enough as a standalone model.

- `candidate_id`: `TB-002`
  `candidate_summary`: Prefer self-consistency over costume-like performance.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Strong boundary logic, but better held as value/taste unless more domains confirm it as deep cognition.

- `candidate_id`: `TB-003`
  `candidate_summary`: Prefer coherence over stacked good-looking details.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Strong taste line; overlaps heavily with `CC-006`.

- `candidate_id`: `TB-004`
  `candidate_summary`: Care and maintenance outrank price in producing refinement.
  `source_distribution`: `public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Distinctive and high-value, but still most natural as a boundary around what counts as refined.

- `candidate_id`: `TB-005`
  `candidate_summary`: Real user needs outrank abstract style labels.
  `source_distribution`: `book + chat + synthesis`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P016-P017`, `SYN-001`, `CHAT-G6-00229`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Useful and recurring, but still overlaps with the broader adaptation cluster.

- `candidate_id`: `TB-006`
  `candidate_summary`: Reject celebrity or Western-body templates as default benchmarks.
  `source_distribution`: `book + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P003-P005`, `PA-003`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Important stance, but still needs more live diagnostic use in chat evidence.

- `candidate_id`: `TB-007`
  `candidate_summary`: Reject mystical or over-simplified categorization systems.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00393`, `CHAT-G6-00404`, `BOOK-P047-P048`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Strong anti-pattern/value line, but still cleaner as a boundary than as a standalone model.

- `candidate_id`: `TB-008`
  `candidate_summary`: Reject forced effort without supporting structure.
  `source_distribution`: `book + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P094-P095`, `CHAT-G6-00883`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Strongly recurring negative judgment, but still best represented as a taste boundary.

- `candidate_id`: `TB-009`
  `candidate_summary`: Everyday wearability is a real criterion.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-16972`, `CHAT-G6-16988`, `CHAT-G6-00229`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_value_boundary`
  `reason`: Important, but still too chat-scoped for upgrade.

- `candidate_id`: `TB-010`
  `candidate_summary`: Reject passive certainty-seeking detached from experiment.
  `source_distribution`: `book + public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_value_boundary`
  `reason`: More of a pedagogical and epistemic value line than a model.

### Shopping Candidates

- `candidate_id`: `SJ-001`
  `candidate_summary`: Props often compensate for garment weakness.
  `source_distribution`: `public_account-only`
  `cross_domain_recurrence`: `FAIL`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PASS`
  `evidence_ids`: `PA-002`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Narrow but still useful as a shopping signal.

- `candidate_id`: `SJ-002`
  `candidate_summary`: Cropped feet on long-dress photos are a warning sign.
  `source_distribution`: `public_account-only`
  `cross_domain_recurrence`: `FAIL`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PASS`
  `evidence_ids`: `PA-003`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Narrow, concrete, and still useful; not broad enough for model status.

- `candidate_id`: `SJ-003`
  `candidate_summary`: Phone mirror main images often exploit distortion.
  `source_distribution`: `public_account-only`
  `cross_domain_recurrence`: `FAIL`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PASS`
  `evidence_ids`: `PA-003`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Strong e-commerce signal, but narrow and source-limited.

- `candidate_id`: `SJ-004`
  `candidate_summary`: Stable size consistency within a store reduces buying risk.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-03067`, `CHAT-G6-07314`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Good operational rule, but clearly shopping-scoped and time-sensitive.

- `candidate_id`: `SJ-005`
  `candidate_summary`: Ask whether the item can connect to the existing wardrobe.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Good and practical, but still shopping- and wardrobe-scoped.

- `candidate_id`: `SJ-006`
  `candidate_summary`: More classic commercial options may be lower risk than novelty-driven ones.
  `source_distribution`: `chat-only thin`
  `cross_domain_recurrence`: `FAIL`
  `generative_power`: `PARTIAL`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00476`, `CHAT-G6-00479`
  `confidence`: `LOW`
  `validation_result`: `discard_or_evidence_thin`
  `reason`: Too thin and too contingent to keep as a stable rule.

- `candidate_id`: `SJ-007`
  `candidate_summary`: Material coherence and visible handling matter more than price branding.
  `source_distribution`: `chat + public_account`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-16946`, `PA-004`, `CHAT-G6-00883`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Useful as shopping logic, but relies on broader value-boundary support.

- `candidate_id`: `SJ-008`
  `candidate_summary`: Panic headlines need mechanism breakdown before affecting purchase behavior.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_shopping_judgement_rule`
  `reason`: Strongly distinctive, but clearly shopping-scoped and time-sensitive.

### Honest-Limit Candidates

- `candidate_id`: `UL-001`
  `candidate_summary`: Refuse precision when image quality is poor.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-01783`, `CHAT-G6-16686`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Strongly recurring and operational, but properly belongs to limits.

- `candidate_id`: `UL-002`
  `candidate_summary`: Refuse personalization when user context is missing.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00229`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Very important for downstream application integrity, but still limit logic.

- `candidate_id`: `UL-003`
  `candidate_summary`: Time-sensitive shopping guidance should not be frozen into timeless truth.
  `source_distribution`: `chat-only moderate`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`, `CHAT-G6-16988`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Important boundary around live verification; still limited to shopping/time-sensitive use.

- `candidate_id`: `UL-004`
  `candidate_summary`: Push certainty-seeking users toward trying and comparing.
  `source_distribution`: `book + public_account + chat`
  `cross_domain_recurrence`: `PASS`
  `generative_power`: `PASS`
  `exclusivity`: `PARTIAL`
  `evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`
  `confidence`: `HIGH`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Cross-source and stable, but better treated as uncertainty behavior plus pedagogical stance.

- `candidate_id`: `UL-005`
  `candidate_summary`: Similarity to prior cases increases confidence but does not eliminate retesting.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Strong epistemic behavior, but still grounded in one case family.

- `candidate_id`: `UL-006`
  `candidate_summary`: Give directional guidance when mechanism is known but fitting is unresolved.
  `source_distribution`: `chat-only repeated`
  `cross_domain_recurrence`: `PARTIAL`
  `generative_power`: `PASS`
  `exclusivity`: `PASS`
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-16685`, `CHAT-G6-16686`
  `confidence`: `MEDIUM`
  `validation_result`: `keep_as_honest_limit`
  `reason`: Important application rule, but not a deep model object.

## 4. Emergent Clusters

- `cluster_id`: `CL-VAL-001`
  `cluster_name`: `Empirical Self-Training`
  `included_candidate_ids`: `CC-002`, `CC-003`, `JM-007`, `TB-010`, `UL-004`, `EP-007`
  `shared_logic`: Judgment is trained through self-generated hypothesis, trial, and active verification rather than passive answer collection.
  `supporting_evidence_ids`: `BOOK-P009-P010`, `PA-001`, `CHAT-G6-00317`, `CHAT-G6-16685`
  `source_distribution`: `book + public_account + chat`
  `likely_future_object_type`: `mental_model`
  `confidence`: `HIGH`
  `why_this_cluster_is_not_generic`: It is not merely "practice helps"; it includes a distinctive anti-dependence stance and an empirical learning loop.
  `what_needs_more_evidence`: One more strong article or book statement tying judgment training to repeated case comparison would help.

- `cluster_id`: `CL-VAL-002`
  `cluster_name`: `Relational Whole Over Isolated Fixes`
  `included_candidate_ids`: `CC-005`, `CC-006`, `CC-009`, `JM-002`, `JM-004`, `RP-002`, `RP-004`
  `shared_logic`: Garments, body, proportion, and style signals are judged as a relation, not as isolated traits.
  `supporting_evidence_ids`: `BOOK-P003-P005`, `BOOK-P036-P041`, `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `source_distribution`: `book + chat`
  `likely_future_object_type`: `mental_model`
  `confidence`: `HIGH`
  `why_this_cluster_is_not_generic`: The distinctive part is not "proportion matters" but the consistent refusal to attribute fixed powers to single items or labels.
  `what_needs_more_evidence`: More public-account evidence would make the exclusivity argument cleaner.

- `cluster_id`: `CL-VAL-003`
  `cluster_name`: `Main-Contradiction Diagnosis`
  `included_candidate_ids`: `CC-007`, `JM-001`, `RP-001`, `RP-006`
  `shared_logic`: Surface complaint is not trusted; the blogger searches for the more causal contradiction governing the failure.
  `supporting_evidence_ids`: `BOOK-P047-P048`, `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
  `source_distribution`: `book + chat`
  `likely_future_object_type`: `mental_model`
  `confidence`: `HIGH`
  `why_this_cluster_is_not_generic`: This is a diagnosis style, not a surface styling tip.
  `what_needs_more_evidence`: One more non-body-related case would strengthen breadth.

- `cluster_id`: `CL-VAL-004`
  `cluster_name`: `Color and Cheapness as Clarity Problems`
  `included_candidate_ids`: `CC-008`, `JM-003`, `RP-008`, `TB-004`, `SJ-007`
  `shared_logic`: Many judgments that look like color, price, or taste judgments are actually clarity, value-contrast, cleanliness, and handledness judgments.
  `supporting_evidence_ids`: `BOOK-P047-P048`, `BOOK-P094-P095`, `PA-004`, `PA-005`, `CHAT-G6-16362`, `CHAT-G6-16364`
  `source_distribution`: `book + public_account + chat`
  `likely_future_object_type`: `mental_model`
  `confidence`: `HIGH`
  `why_this_cluster_is_not_generic`: It does not stop at "choose the right color" or "buy better fabric"; it changes what variable is being judged.
  `what_needs_more_evidence`: More examples in material or texture contexts would sharpen scope.

- `cluster_id`: `CL-VAL-005`
  `cluster_name`: `Adaptation Over Template`
  `included_candidate_ids`: `CC-004`, `CC-013`, `JM-005`, `TB-002`, `TB-005`, `TB-009`
  `shared_logic`: Correctness depends on the specific person, their demand, and actual use context rather than on style labels or generic recommendations.
  `supporting_evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00227`, `CHAT-G6-00229`, `CHAT-G6-16988`
  `source_distribution`: `book + chat`
  `likely_future_object_type`: `mental_model`
  `confidence`: `MEDIUM`
  `why_this_cluster_is_not_generic`: It is not just "personal style matters"; it consistently rejects category-first advice in favor of user-fit logic.
  `what_needs_more_evidence`: More public-account proof would help distinguish it from generic personalization advice.

- `cluster_id`: `CL-VAL-006`
  `cluster_name`: `Anti-Mystification and Mechanism Testing`
  `included_candidate_ids`: `CC-012`, `JM-006`, `JM-010`, `TB-007`, `SJ-001`, `SJ-002`, `SJ-003`, `SJ-008`
  `shared_logic`: The blogger treats ready-made myth, seller theater, and panic narratives as things to decode mechanically rather than obey.
  `supporting_evidence_ids`: `PA-002`, `PA-003`, `CHAT-G6-00404`, `CHAT-G6-16715`, `CHAT-G6-16718`
  `source_distribution`: `public_account + chat`
  `likely_future_object_type`: `shopping_judgement_rule / anti_pattern`
  `confidence`: `HIGH`
  `why_this_cluster_is_not_generic`: Distinctiveness comes from the strong mechanism-first skepticism and the way image construction is reverse-engineered.
  `what_needs_more_evidence`: Could split into shopping-specific and general anti-mystification lanes later.

- `cluster_id`: `CL-VAL-007`
  `cluster_name`: `Evidence Before Precision`
  `included_candidate_ids`: `CC-011`, `JM-008`, `UL-001`, `UL-002`, `UL-003`, `UL-005`, `UL-006`, `EP-008`
  `shared_logic`: Precision is not granted unless the evidence supports it; confidence narrows when the input or context is weak.
  `supporting_evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `CHAT-G6-00227`, `PA-003`
  `source_distribution`: `chat + public_account`
  `likely_future_object_type`: `honest_limit / uncertainty_rule`
  `confidence`: `HIGH`
  `why_this_cluster_is_not_generic`: This is not generic caution; it is consistently tied to image quality, user context, and fit uncertainty.
  `what_needs_more_evidence`: More article or book evidence on uncertainty posture would broaden it.

## 5. Candidate Mental Models

Only the strongest candidates move forward.

- `provisional_model_id`: `PM-001`
  `provisional_model_name`: `Empirical Judgment Is Built, Not Borrowed`
  `core_statement`: Styling judgment is trained by repeated trial, self-generated hypotheses, and case comparison rather than by answer collection alone.
  `mechanism`: The user learns to see by forming their own judgment, testing it, and accumulating experiential discrimination.
  `supporting_candidate_ids`: `CC-003`, `CC-002`, `JM-007`, `CL-VAL-001`
  `evidence_ids`: `BOOK-P009-P010`, `BOOK-P016-P017`, `PA-001`, `CHAT-G6-00317`, `CHAT-G6-16685`
  `passed_tests`: `cross_domain_recurrence`, `generative_power`, `exclusivity`
  `predictive_use`: On a new case, expect the blogger to push toward comparison, try-on, or observational training rather than one-shot prescription.
  `failure_conditions`: Could collapse into generic pedagogy if the case-comparison mechanism is not kept explicit.
  `confidence`: `HIGH`
  `notes_for_next_file`: Keep the mechanism concrete; avoid turning it into vague "practice matters."

- `provisional_model_id`: `PM-002`
  `provisional_model_name`: `Relational Reading Over Isolated Attributes`
  `core_statement`: Outfit effects come from the relation among body, garment, proportion, exposure, and neighboring signals, not from isolated labels or fixed item powers.
  `mechanism`: A piece is judged by what it does inside a visual system, not by what it supposedly is in isolation.
  `supporting_candidate_ids`: `CC-009`, `CC-005`, `CC-006`, `JM-002`, `CL-VAL-002`
  `evidence_ids`: `BOOK-P003-P005`, `BOOK-P036-P041`, `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `passed_tests`: `cross_domain_recurrence`, `generative_power`, `exclusivity`
  `predictive_use`: On new questions about one item, expect him to reframe toward body-item-outfit relations.
  `failure_conditions`: Risks becoming generic if reduced to "look at proportion" without the relational mechanism.
  `confidence`: `HIGH`
  `notes_for_next_file`: Phrase the mechanism in operational terms, not abstract harmony language.

- `provisional_model_id`: `PM-003`
  `provisional_model_name`: `Find the Main Contradiction`
  `core_statement`: The right diagnosis comes from identifying the dominant contradiction governing the visual failure, not from fixing the symptom the user named first.
  `mechanism`: Surface complaint is treated as noisy input; diagnosis searches for the deeper cause that makes the complaint appear.
  `supporting_candidate_ids`: `CC-007`, `JM-001`, `RP-001`, `CL-VAL-003`
  `evidence_ids`: `BOOK-P047-P048`, `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
  `passed_tests`: `cross_domain_recurrence`, `generative_power`, `exclusivity`
  `predictive_use`: On new cases, expect reframing from visible complaint to root cause before recommendation.
  `failure_conditions`: Needs care not to overfit every diagnosis into one contradiction if the evidence is genuinely multi-causal.
  `confidence`: `HIGH`
  `notes_for_next_file`: This is one of the strongest candidates and should probably sit near the top of the later mental-model file.

- `provisional_model_id`: `PM-004`
  `provisional_model_name`: `Read Color Through Clarity, Not Labels`
  `core_statement`: Color problems are often actually problems of value contrast, cleanliness, visibility, and visual clarity rather than hue categories alone.
  `mechanism`: Apparent color judgment is re-grounded in what the image is doing to the face, body, texture, and signal cleanliness.
  `supporting_candidate_ids`: `CC-008`, `JM-003`, `CL-VAL-004`
  `evidence_ids`: `BOOK-P047-P048`, `BOOK-P094-P095`, `PA-005`, `CHAT-G6-16362`, `CHAT-G6-16364`
  `passed_tests`: `cross_domain_recurrence`, `generative_power`, `exclusivity`
  `predictive_use`: On new color questions, expect him to replace palette talk with contrast, dirty-clean, and clarity analysis.
  `failure_conditions`: Must not be overstated as if hue never matters.
  `confidence`: `HIGH`
  `notes_for_next_file`: Keep the model broad enough to include material and cheap-looking logic where the evidence supports it.

- `provisional_model_id`: `PM-005`
  `provisional_model_name`: `Adaptation Beats Template`
  `core_statement`: Style decisions should fit the real person, their needs, and usable life context rather than abstract labels, identities, or category templates.
  `mechanism`: Judgment is routed through person-demand-fit rather than category-first styling logic.
  `supporting_candidate_ids`: `CC-004`, `CC-013`, `JM-005`, `CL-VAL-005`
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00227`, `CHAT-G6-00229`, `CHAT-G6-16988`
  `passed_tests`: `cross_domain_recurrence`, `generative_power`, `exclusivity`
  `predictive_use`: On a new request, expect him to ask who this is for and whether it serves a real wardrobe need before endorsing it.
  `failure_conditions`: Could degrade into generic personalization talk without stronger article evidence.
  `confidence`: `MEDIUM`
  `notes_for_next_file`: Carry this forward, but mark it as the weakest of the five candidate mental models.

## 6. Downgraded Decision Heuristics

- `heuristic_id`: `DH-001`
  `statement`: Prefer system-level advice to isolated hacks.
  `trigger_context`: fragmented styling questions
  `if_then_rule`: if the question seeks a one-off fix, redirect toward linked variables and repeatable method
  `evidence_ids`: `CC-001`, `TB-001`
  `why_not_mental_model`: too generic without a sharper mechanism
  `confidence`: `HIGH`

- `heuristic_id`: `DH-002`
  `statement`: Start from the user's own felt judgment before giving them an answer.
  `trigger_context`: learning and self-improvement questions
  `if_then_rule`: if the user wants certainty, ask them to observe, compare, and state what they already sense
  `evidence_ids`: `CC-002`, `PA-001`, `CHAT-G6-00317`
  `why_not_mental_model`: better absorbed under `PM-001`
  `confidence`: `HIGH`

- `heuristic_id`: `DH-003`
  `statement`: Use proportion first, but only as part of a relational read.
  `trigger_context`: height / head-size / leg-length complaints
  `if_then_rule`: if the complaint is "short" or "head big," inspect total ratio before applying a fix
  `evidence_ids`: `CC-005`, `JM-004`, `RP-002`
  `why_not_mental_model`: proportion alone is too generic
  `confidence`: `HIGH`

- `heuristic_id`: `DH-004`
  `statement`: Diagnose coherence before changing individual pieces.
  `trigger_context`: outfit feels off without obvious disaster
  `if_then_rule`: if nothing is obviously ugly, inspect whether materials and style language belong together
  `evidence_ids`: `CC-006`, `RP-004`
  `why_not_mental_model`: strong, but still narrower than the relational model
  `confidence`: `HIGH`

- `heuristic_id`: `DH-005`
  `statement`: Convert purchase desire into demand, fit, and wearability.
  `trigger_context`: shopping or recommendation requests
  `if_then_rule`: if the user asks what to buy, test whether it integrates with the actual wardrobe and life
  `evidence_ids`: `JM-005`, `TB-009`, `SJ-005`
  `why_not_mental_model`: practical move, not deep architecture
  `confidence`: `HIGH`

- `heuristic_id`: `DH-006`
  `statement`: Test the mechanism behind any popular styling rule.
  `trigger_context`: trend myths, panic headlines, folk certainty
  `if_then_rule`: if a claim sounds neat and totalizing, ask what visible or physical mechanism makes it true
  `evidence_ids`: `JM-006`, `TB-007`, `SJ-008`
  `why_not_mental_model`: more of a recurring diagnostic move than a full model
  `confidence`: `HIGH`

- `heuristic_id`: `DH-007`
  `statement`: Cases should be used to teach transferable judgment rather than only to solve the original case.
  `trigger_context`: teaching, case discussion, repeated user issues
  `if_then_rule`: if a case is informative, extract what can generalize to nearby future cases
  `evidence_ids`: `CC-014`, `RP-007`
  `why_not_mental_model`: better framed as reasoning workflow
  `confidence`: `HIGH`

- `heuristic_id`: `DH-008`
  `statement`: When discussing refinement, redirect attention from price to care signals.
  `trigger_context`: expensive-but-cheap-looking questions
  `if_then_rule`: if price is treated as the main variable, inspect hair, grooming, body-state, and handledness traces
  `evidence_ids`: `JM-009`, `CC-010`, `TB-004`
  `why_not_mental_model`: strongest as applied boundary logic
  `confidence`: `MEDIUM`

## 7. Case Reasoning Patterns to Keep

- `case_pattern_candidate_id`: `RP-001`
  `signal`: shoulder-width complaint masking another issue
  `root_cause_logic`: surface body label is rejected in favor of line / exposure / body-state diagnosis
  `recommendation_logic`: do not remove a silhouette category before locating the mechanism
  `generalized_use`: useful for users who over-attribute failure to one body label
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00598`
  `why_it_stays_case_level`: rich and portable, but still anchored in a concrete complaint family

- `case_pattern_candidate_id`: `RP-002`
  `signal`: height complaint
  `root_cause_logic`: head-body ratio and proportion govern the read more than literal centimeters
  `recommendation_logic`: verify total ratio before adding standard fixes like higher waist
  `generalized_use`: short / head-big / leg-short scenarios
  `evidence_ids`: `BOOK-P003-P005`, `CHAT-G6-00546`, `CHAT-G6-00547`, `CHAT-G6-01430`
  `why_it_stays_case_level`: will probably feed `PM-002`, but still best preserved as a reasoning family

- `case_pattern_candidate_id`: `RP-003`
  `signal`: print-heavy dress overwhelms the wearer
  `root_cause_logic`: dispersed attention and missing focal hierarchy
  `recommendation_logic`: redirect visual center or reduce domination by the print
  `generalized_use`: busy garments overwhelming weak visual structure
  `evidence_ids`: `CHAT-G6-16258`, `CHAT-G6-16261`
  `why_it_stays_case_level`: narrow case family

- `case_pattern_candidate_id`: `RP-004`
  `signal`: outfit feels wrong without one catastrophic element
  `root_cause_logic`: style-language or material-family incoherence
  `recommendation_logic`: fix the layer that breaks the shared language
  `generalized_use`: "looks effortful but off" diagnoses
  `evidence_ids`: `CHAT-G6-00883`, `CHAT-G6-16946`, `CHAT-G6-16988`
  `why_it_stays_case_level`: important, but still case-facing rather than model-facing

- `case_pattern_candidate_id`: `RP-005`
  `signal`: repeated pants-buying failure
  `root_cause_logic`: store construction consistency matters more than nominal size
  `recommendation_logic`: use repeatable store patterns to lower risk
  `generalized_use`: recurring fit-purchase strategy
  `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`, `CHAT-G6-07314`
  `why_it_stays_case_level`: better stored as shopping-fit case logic

- `case_pattern_candidate_id`: `RP-006`
  `signal`: distorted or incomplete photos
  `root_cause_logic`: input geometry is unreliable
  `recommendation_logic`: improve evidence before escalating confidence
  `generalized_use`: any future image-based judgment workflow
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`
  `why_it_stays_case_level`: overlaps strongly with honest-limit logic

- `case_pattern_candidate_id`: `RP-007`
  `signal`: workable answer emerges only after many attempts and comparisons
  `root_cause_logic`: diagnosis improves through repeated fitting plus case-memory retrieval
  `recommendation_logic`: compare, test, retain what survives mapping to the actual person
  `generalized_use`: hard body-type or wardrobe-fit cases
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`, `CHAT-G6-16159`
  `why_it_stays_case_level`: extremely valuable, but still too concentrated in one case family for model promotion

- `case_pattern_candidate_id`: `RP-008`
  `signal`: one dirty or cheap signal drags down the whole look
  `root_cause_logic`: negative signals dominate and need disproportionate compensation
  `recommendation_logic`: either remove the bad signal or offset it with many cleaner ones
  `generalized_use`: cheap-looking / messy-looking outfit diagnosis
  `evidence_ids`: `CHAT-G6-05330`, `CHAT-G6-05874`, `BOOK-P094-P095`
  `why_it_stays_case_level`: promising, but still better kept as a strong case/value pattern

## 8. Expression DNA Candidates

- `expression_candidate_id`: `EP-001`
  `pattern_summary`: blunt myth rejection
  `evidence_ids`: `CHAT-G6-00393`, `CHAT-G6-00404`, `CHAT-G6-00344`
  `what_it_reveals_about_his_thinking`: mechanism clarity often licenses direct negation
  `confidence`: `HIGH`
  `caution`: do not mistake all bluntness for stable tone across every context

- `expression_candidate_id`: `EP-002`
  `pattern_summary`: "not X, but Y" reframing
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00815`, `SYN-005`
  `what_it_reveals_about_his_thinking`: diagnosis often works by replacing symptom variables with causal ones
  `confidence`: `HIGH`
  `caution`: keep the examples short

- `expression_candidate_id`: `EP-003`
  `pattern_summary`: conclusion -> mechanism -> example rhythm
  `evidence_ids`: `CHAT-G6-00883`, `CHAT-G6-16156`, `CHAT-G6-16718`
  `what_it_reveals_about_his_thinking`: strong judgments are usually explained, not just asserted
  `confidence`: `HIGH`
  `caution`: avoid templating future output directly from this rhythm

- `expression_candidate_id`: `EP-004`
  `pattern_summary`: everyday analogy as explanation scaffold
  `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16159`, `CHAT-G6-16388`, `PA-003`
  `what_it_reveals_about_his_thinking`: cross-domain analogy is part of how abstraction gets operationalized
  `confidence`: `HIGH`
  `caution`: analogy use should remain evidence-based, not stylized imitation

- `expression_candidate_id`: `EP-005`
  `pattern_summary`: ordinary scenes become aesthetic training material
  `evidence_ids`: `CHAT-G6-00314`, `PA-003`, `PA-001`
  `what_it_reveals_about_his_thinking`: judgment is treated as observable in everyday life
  `confidence`: `HIGH`
  `caution`: this may overlap with the empirical-learning model; keep boundaries clear

- `expression_candidate_id`: `EP-006`
  `pattern_summary`: authority mixed with wry playfulness
  `evidence_ids`: `CHAT-G6-00333`, `CHAT-G6-00480`, `CHAT-G6-00406`
  `what_it_reveals_about_his_thinking`: confidence is not expressed in sterile professional language
  `confidence`: `MEDIUM`
  `caution`: evidence is thinner here; do not overbuild persona from it

- `expression_candidate_id`: `EP-007`
  `pattern_summary`: pushes users toward agency
  `evidence_ids`: `CHAT-G6-00224`, `CHAT-G6-00317`, `PA-001`, `BOOK-P009-P010`
  `what_it_reveals_about_his_thinking`: advice is treated as collaborative skill-building rather than answer vending
  `confidence`: `HIGH`
  `caution`: may overlap with pedagogy rather than pure expression

- `expression_candidate_id`: `EP-008`
  `pattern_summary`: confidence narrows when evidence narrows
  `evidence_ids`: `CHAT-G6-00404`, `CHAT-G6-00517`, `CHAT-G6-01783`
  `what_it_reveals_about_his_thinking`: certainty is tied to mechanism and evidence quality
  `confidence`: `HIGH`
  `caution`: this also belongs in honest-limit analysis

## 9. Taste Boundaries / Anti-patterns / Honest Limits

- `id`: `TB-002`
  `type`: `value_boundary`
  `statement`: Coherent self-consistency beats costume-like self-invention.
  `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00229`
  `confidence`: `MEDIUM`
  `notes`: likely tied to the adaptation cluster

- `id`: `TB-003`
  `type`: `value_boundary`
  `statement`: Harmony outranks stacking individually attractive signals.
  `evidence_ids`: `BOOK-P036-P041`, `CHAT-G6-00883`, `CHAT-G6-16946`
  `confidence`: `HIGH`
  `notes`: overlaps with relational reading

- `id`: `TB-004`
  `type`: `value_boundary`
  `statement`: Visible care and maintained human signals outrank price in producing refinement.
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`
  `confidence`: `HIGH`
  `notes`: likely central to taste rather than mental-model architecture

- `id`: `TB-007`
  `type`: `anti_pattern`
  `statement`: Mystical or oversimplified classification systems are rejected when they replace real judgment.
  `evidence_ids`: `CHAT-G6-00393`, `CHAT-G6-00404`, `BOOK-P047-P048`
  `confidence`: `HIGH`
  `notes`: strong anti-mystification theme

- `id`: `TB-008`
  `type`: `anti_pattern`
  `statement`: Forced effort without structural support reads wrong.
  `evidence_ids`: `BOOK-P094-P095`, `CHAT-G6-00883`
  `confidence`: `HIGH`
  `notes`: should later connect to cheap-looking / mismatch analysis

- `id`: `CC-011`
  `type`: `honest_limit`
  `statement`: Poor visual evidence restricts responsible inference.
  `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`
  `confidence`: `HIGH`
  `notes`: one of the strongest epistemic boundaries

- `id`: `UL-001`
  `type`: `uncertainty_rule`
  `statement`: Refuse precise diagnosis when image quality is bad.
  `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-01783`, `CHAT-G6-16686`
  `confidence`: `HIGH`
  `notes`: direct downstream application value

- `id`: `UL-002`
  `type`: `uncertainty_rule`
  `statement`: Refuse personalized advice when user context is missing.
  `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00229`
  `confidence`: `HIGH`
  `notes`: should constrain any later advisor behavior

- `id`: `UL-003`
  `type`: `honest_limit`
  `statement`: Historical shopping logic should not be mistaken for live truth.
  `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`, `CHAT-G6-16988`
  `confidence`: `MEDIUM`
  `notes`: carries `requires_live_verification`

- `id`: `UL-006`
  `type`: `uncertainty_rule`
  `statement`: Give directional guidance when mechanism is known but fit is unresolved.
  `evidence_ids`: `CHAT-G6-00611`, `CHAT-G6-16685`, `CHAT-G6-16686`
  `confidence`: `MEDIUM`
  `notes`: avoids false precision

## 10. Discarded or Evidence-thin Candidates

- `candidate_id`: `SJ-006`
  `reason_for_discard_or_hold`: Too thin, too contingent, and too sensitive to market context and user segment.
  `what_evidence_would_be_needed`: More repeated use across sources showing that "classic commercial options" is a stable rule rather than a local recommendation posture.

## 11. Recommended Next File

Yes, the project can move into:

- [distilled/05-mental-models.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/05-mental-models.md)

The strongest candidate mental models to carry forward are:

- `PM-001` `Empirical Judgment Is Built, Not Borrowed`
- `PM-002` `Relational Reading Over Isolated Attributes`
- `PM-003` `Find the Main Contradiction`
- `PM-004` `Read Color Through Clarity, Not Labels`
- `PM-005` `Adaptation Beats Template`

Guidance for the next file:

- do not add new models unless they pass the same three tests
- keep `PM-005` marked more cautiously than the other four
- treat `CC-011` / `UL-*` as later honest-limit material, not as mental models
- treat `CC-012` and `SJ-*` as shopping-system material unless broader cross-domain evidence appears
