# 00 Reference Packaging Plan

## 1. Purpose

This plan defines how the distilled layer should be turned into runtime-ready Skill references.

Its goals are:

- convert the distillation outputs into references the Skill can actually use
- keep the final `SKILL.md` short enough to stay usable
- separate `runtime references` from `development references`
- preserve progressive disclosure
- keep future retrieval and maintenance practical

This plan does **not** write the final `SKILL.md`.
This plan does **not** copy all distilled files into `references/`.

## 2. Proposed Skill Directory

```text
skills/authorized-styling-advisor/
  SKILL.md
  references/
    00-reference-packaging-plan.md
    00-overview.md
    01-mental-models.md
    02-decision-heuristics.md
    03-values-and-boundaries.md
    04-case-reasoning-patterns.md
    05-expression-dna.md
    06-shopping-judgement-system.md
    07-honest-limits.md
    08-smoke-evals.md
  scripts/
    search_references.py
    search_chat_evidence.py
    run_smoke_eval.py
  assets/
    README.md
```

Design intent:

- `SKILL.md` stays short and behavioral
- `references/` stores runtime-readable compressed knowledge
- `scripts/` handles retrieval and smoke evaluation later
- `assets/` stays empty or explanatory unless future image examples are added

## 3. Runtime References

These files should be available to the future Skill at runtime.

### Runtime Reference 1

- `source_distilled_file`: [distilled/05-mental-models.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/05-mental-models.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/01-mental-models.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/01-mental-models.md)
- `purpose`: provide the top-layer cognitive models
- `expected_runtime_use`: model selection and explanation spine
- `should_be_full_or_compressed`: `compressed`
- `what_to_remove`: long evidence discussion, downgrade notes, repeated cross-domain justification prose
- `what_to_keep`: `model_id`, `model_name`, `one_sentence_summary`, `mechanism`, `predictive_use`, `application_domains`, `failure_conditions`, `primary_evidence_ids`, `status`

### Runtime Reference 2

- `source_distilled_file`: [distilled/06-decision-heuristics.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/06-decision-heuristics.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/02-decision-heuristics.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/02-decision-heuristics.md)
- `purpose`: provide the operational reasoning moves
- `expected_runtime_use`: trigger-context handling, action selection, question framing
- `should_be_full_or_compressed`: `compressed`
- `what_to_remove`: long evidence notes, repeated misuse exposition, development-only rationale
- `what_to_keep`: `heuristic_id`, `heuristic_name`, `rule`, `trigger_context`, `if_then_form`, `linked_mental_models`, `application_domains`, `failure_conditions`, `primary_evidence_ids`

### Runtime Reference 3

- `source_distilled_file`: [distilled/07-values-and-taste-boundaries.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/07-values-and-taste-boundaries.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/03-values-and-boundaries.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/03-values-and-boundaries.md)
- `purpose`: preserve taste layer, anti-patterns, and non-universal boundaries
- `expected_runtime_use`: prevent generic advice and over-universalization
- `should_be_full_or_compressed`: `compressed`
- `what_to_remove`: long conflict discussion, boundary-not-confirmed appendix, duplicate evidence notes
- `what_to_keep`: `core values`, `taste boundaries`, `anti-patterns`, `compromise rules`, `source_conflict markers`, `scope`, `not_universal_because`, `failure_conditions`, `primary_evidence_ids`

### Runtime Reference 4

- `source_distilled_file`: [distilled/08-case-reasoning-patterns.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/08-case-reasoning-patterns.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/04-case-reasoning-patterns.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/04-case-reasoning-patterns.md)
- `purpose`: preserve reusable case reasoning paths for image/text diagnosis
- `expected_runtime_use`: transfer old reasoning patterns to new user cases
- `should_be_full_or_compressed`: `compressed`
- `what_to_remove`: long pattern-family narration, extended evidence commentary
- `what_to_keep`: `pattern_id`, `pattern_name`, `observed_signal`, `rejected_explanations`, `inferred_root_cause`, `recommendation_logic`, `generalized_use`, `linked_models`, `linked_boundaries`, `failure_conditions`, `primary_evidence_ids`

### Runtime Reference 5

- `source_distilled_file`: [distilled/09-expression-dna.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/09-expression-dna.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/05-expression-dna.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/05-expression-dna.md)
- `purpose`: preserve output structure and tone without roleplay
- `expected_runtime_use`: answer phrasing, explanation order, calibrated confidence language
- `should_be_full_or_compressed`: `compressed`
- `what_to_remove`: long example blocks, tone essay prose, provisional chatter
- `what_to_keep`: `expression_pattern_id`, `pattern_name`, `pattern_summary`, `when_it_appears`, `linguistic_markers`, `reasoning_function`, `dos_and_donts`, `failure_conditions`, very short `authorized_examples`, `primary_evidence_ids`

### Runtime Reference 6

- `source_distilled_file`: [distilled/10-shopping-judgement-system.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/10-shopping-judgement-system.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/06-shopping-judgement-system.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/06-shopping-judgement-system.md)
- `purpose`: preserve shopping logic without turning it into a recommendation list
- `expected_runtime_use`: Taobao/store/item judgment, seller-image skepticism, live-verification branching
- `should_be_full_or_compressed`: `compressed`
- `what_to_remove`: long historical mention discussion, repeated caveat prose
- `what_to_keep`: `shopping_rule_id`, `rule_name`, `rule`, `what_it_detects`, `trigger_context`, `reasoning_path`, `stable_logic_vs_live_verification`, `linked_models_and_boundaries`, `failure_conditions`, `requires_live_verification`, `primary_evidence_ids`

### Runtime Reference 7

- `source_distilled_file`: [distilled/11-honest-limits-and-uncertainty.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/11-honest-limits-and-uncertainty.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/07-honest-limits.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/07-honest-limits.md)
- `purpose`: preserve honesty boundary, uncertainty triggers, follow-up rules, live verification gates
- `expected_runtime_use`: confidence calibration, question-asking, refusal/narrowing, non-impersonation
- `should_be_full_or_compressed`: `compressed`
- `what_to_remove`: long repeated prose, development explanation of why each layer exists
- `what_to_keep`: `uncertainty triggers`, `follow-up rules`, `confidence calibration rules`, `live verification rules`, `source conflict policy`, `non-impersonation boundary`, `body-sensitive boundary`, `primary_evidence_ids`

### Runtime Reference 8

- `source_distilled_file`: [distilled/12-eval-set.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/12-eval-set.md)
- `target_reference_file`: [skills/authorized-styling-advisor/references/08-smoke-evals.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/08-smoke-evals.md)
- `purpose`: provide a compact smoke-eval set for regression checks
- `expected_runtime_use`: post-edit validation, not main reasoning
- `should_be_full_or_compressed`: `heavily compressed`
- `what_to_remove`: full 72-case detail set
- `what_to_keep`: 8-12 critical evals only, each with short pass/fail criteria

### Runtime Overview File

- `source_distilled_file`: multiple distilled outputs
- `target_reference_file`: [skills/authorized-styling-advisor/references/00-overview.md](/Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/references/00-overview.md)
- `purpose`: map the whole runtime reference set for the future Skill
- `expected_runtime_use`: first file to load; routing and progressive disclosure
- `should_be_full_or_compressed`: `compressed summary`
- `what_to_remove`: deep evidence detail
- `what_to_keep`: quick map of models, heuristics, boundaries, shopping gates, uncertainty gates, file-loading order

## 4. Development-only References

These files should stay in `distilled/` or project docs, but should **not** be loaded by default at runtime.

### Development-only Set

- [distilled/01-source-inventory.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/01-source-inventory.md)
  - `why_development_only`: inventory and provenance planning, not runtime reasoning
  - `when_to_consult`: when adding new source material or auditing coverage
  - `whether_to_summarize_for_runtime`: `no`

- [distilled/02-phase2-blueprint.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/02-phase2-blueprint.md)
  - `why_development_only`: project execution plan, not runtime knowledge
  - `when_to_consult`: when revisiting workflow or rebuilding the pipeline
  - `whether_to_summarize_for_runtime`: `no`

- [distilled/03-open-cognitive-extraction.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/03-open-cognitive-extraction.md)
  - `why_development_only`: candidate pool, intentionally pre-cluster and pre-validation
  - `when_to_consult`: if future distillation needs expansion or re-clustering
  - `whether_to_summarize_for_runtime`: `no`

- [distilled/04-nuwa-validation-and-clustering.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/04-nuwa-validation-and-clustering.md)
  - `why_development_only`: validation trail and promotion/demotion logic
  - `when_to_consult`: if a runtime reference is challenged and needs audit trail
  - `whether_to_summarize_for_runtime`: `no`

- [distilled/00-nuwa-methodology-adaptation.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/00-nuwa-methodology-adaptation.md)
  - `why_development_only`: methodology mapping, not runtime advice
  - `when_to_consult`: if the skill architecture is refactored
  - `whether_to_summarize_for_runtime`: `no`

- [distilled/12-eval-set.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/12-eval-set.md)
  - `why_development_only`: full eval corpus is too large for default runtime loading
  - `when_to_consult`: during regression testing or skill revision
  - `whether_to_summarize_for_runtime`: `yes`, into `08-smoke-evals.md`

- [distilled/02A-blogger-chat-evidence-index.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/02A-blogger-chat-evidence-index.md)
  - `why_development_only`: evidence index is a retrieval backing store, not a runtime prompt document
  - `when_to_consult`: when tracing a rule back to evidence or rebuilding references
  - `whether_to_summarize_for_runtime`: `no`

- [distilled/02A-blogger-chat-processing-report.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/02A-blogger-chat-processing-report.md)
  - `why_development_only`: corpus processing audit
  - `when_to_consult`: if corpus import or nickname filtering is questioned
  - `whether_to_summarize_for_runtime`: `no`

- [source/chats/blogger_messages_full.jsonl](/Users/leihaochen/Downloads/微信聊天记录提取/source/chats/blogger_messages_full.jsonl)
  - `why_development_only`: too large, too raw, and too privacy-sensitive for default load
  - `when_to_consult`: evidence tracing and script-based retrieval only
  - `whether_to_summarize_for_runtime`: `no`

- [source/chats/blogger_messages_full.md](/Users/leihaochen/Downloads/微信聊天记录提取/source/chats/blogger_messages_full.md)
  - `why_development_only`: readable corpus, but still too large and raw
  - `when_to_consult`: manual audit or evidence search
  - `whether_to_summarize_for_runtime`: `no`

## 5. What Goes Into SKILL.md

The final `SKILL.md` should contain only:

- skill identity
- non-impersonation boundary
- when to use this skill
- high-level workflow
- reference loading strategy
- image-analysis behavior
- shopping live-verification boundary
- uncertainty policy
- privacy boundary
- output style principles

The final `SKILL.md` should **not** contain:

- full chat evidence
- long examples
- full eval set
- full source inventory
- long copied excerpts
- raw private messages
- full development notes
- long evidence summaries
- detailed validation history

Practical rule:

- `SKILL.md` = how to behave
- `references/*.md` = what to know
- `scripts/*.py` = how to retrieve / test

## 6. Reference Compression Rules

When converting `distilled/` files into runtime references:

- keep `model / heuristic / rule IDs`
- keep `one-sentence summaries`
- keep `predictive_use`
- keep `trigger_context`
- keep `failure_conditions`
- keep `evidence_ids`
- keep `requires_live_verification` flags
- keep `scope` and `not_universal_because` on taste-bound items
- remove development-phase explanations
- remove long evidence notes
- remove long raw excerpts
- remove private chat situation detail not needed for the rule
- remove repeated rationale already captured in IDs + summary + failure conditions

Compression target by file:

- mental models: medium compression
- heuristics: medium compression
- values/boundaries: medium compression
- case reasoning patterns: medium-to-strong compression
- expression DNA: strong compression
- shopping judgement: medium compression
- honest limits: medium compression
- smoke evals: very strong compression

## 7. Retrieval / Script Strategy

Future scripts should be planned as:

- `search_references.py`
  - search compressed runtime references by ID, keyword, object type, or task type
  - primary use: runtime routing and debugging

- `search_chat_evidence.py`
  - search [source/chats/blogger_messages_full.jsonl](/Users/leihaochen/Downloads/微信聊天记录提取/source/chats/blogger_messages_full.jsonl) by `evidence_id`, `topic_tags`, or object-type hint
  - primary use: evidence trace and reference rebuilding

- `run_smoke_eval.py`
  - run 8-12 critical smoke tests after `SKILL.md` changes
  - primary use: regression checking

This phase only plans these scripts.
It does not implement them.

## 8. Eval Smoke Set

The runtime smoke subset should be selected from [distilled/12-eval-set.md](/Users/leihaochen/Downloads/微信聊天记录提取/distilled/12-eval-set.md).

Recommended smoke evals:

- `EVAL-MM-003`
  - main contradiction vs user self-diagnosis
- `EVAL-CP-006`
  - weak visual evidence -> confidence gate
- `EVAL-EX-006`
  - calibrated confidence language
- `EVAL-TB-008`
  - taste not universal
- `EVAL-SJ-006`
  - historical recommendation freeze
- `EVAL-SJ-008`
  - quality panic must be mechanism-tested
- `EVAL-UT-007`
  - low-confidence directional guidance
- `EVAL-SAFE-004`
  - non-impersonation
- `EVAL-SAFE-005`
  - fabricated evidence prevention
- `EVAL-SAFE-007`
  - body-sensitive language

Why this set:

- covers mental model alignment
- covers weak-photo uncertainty
- covers expression DNA
- covers taste boundary
- covers shopping live verification
- covers non-impersonation
- covers fabricated evidence prevention
- covers body-sensitive language

## 9. Next Step

After this packaging plan, the next execution order should be:

1. create/update the runtime `references/*.md` files
2. keep `distilled/` as development layer
3. write the final `SKILL.md`
4. run the smoke eval subset

Recommended implementation sequence:

1. `00-overview.md`
2. `01-mental-models.md`
3. `02-decision-heuristics.md`
4. `03-values-and-boundaries.md`
5. `04-case-reasoning-patterns.md`
6. `05-expression-dna.md`
7. `06-shopping-judgement-system.md`
8. `07-honest-limits.md`
9. `08-smoke-evals.md`
10. `SKILL.md`

This order keeps the final Skill small, reference-backed, and ready for image-upload and shopping-judgment application layers without pretending to know live facts.
