# Distillation Taxonomy

This file defines the allowed knowledge objects for the Nuwa-style distillation layer.

The purpose is to keep the project focused on reconstructing the blogger's cognitive operating system rather than collapsing everything into generic styling advice.

## Taxonomy Structure

The taxonomy has two layers:

1. `object_type`: what kind of distilled knowledge object this is
2. `evidence_scope`: how broad, stable, or constrained the evidence support is

Every distilled entry must declare both.

## Layer 1: `object_type`

### 1. `mental_model`

#### Definition

A durable internal model the blogger appears to use to interpret styling situations, define quality, and predict what will improve or damage an outfit.

#### Entry Criteria

- appears as a recurring hidden logic behind multiple judgments, or
- is explicitly stated as a way of seeing styling problems, or
- explains why multiple heuristics cluster together in a consistent way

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

#### Evidence Requirement

Should usually be supported by multiple primary pieces of evidence. A single strong source can seed a candidate model, but that model must be marked conservatively until reinforced elsewhere.

#### Confidence Rule

- `high`: strongly supported by repeated primary evidence and predictive across multiple settings
- `medium`: clearly present but supported by narrower or less diverse evidence
- `low`: plausible model inferred from thin or partially ambiguous evidence

#### Failure Modes

- confusing a one-off explanation with a durable model
- turning taste language into a full cognitive model without support
- describing the output of the model without explaining its mechanism
- missing `predictive_use`

### 2. `decision_heuristic`

#### Definition

A practical judgment shortcut the blogger uses to decide whether something works, fails, is worth changing, or is worth buying.

#### Entry Criteria

- repeated operational choice rule across examples, or
- explicit judgment shortcut in article, book, or chat evidence, or
- reliable intermediate step that connects a model to an action

#### Required Fields

- `heuristic_id`
- `statement`
- `decision_context`
- `linked_models`
- `evidence_ids`
- `confidence`
- `scope`
- `failure_conditions`

#### Evidence Requirement

Needs at least one direct evidence anchor and should prefer multiple examples showing actual use.

#### Confidence Rule

- `high`: used repeatedly with stable logic across contexts
- `medium`: clear heuristic with moderate support
- `low`: tentative shortcut inferred from limited evidence

#### Failure Modes

- promoting a one-case move into a general decision rule
- ignoring scope and context
- duplicating a `mental_model` instead of describing a usable shortcut

### 3. `expression_pattern`

#### Definition

A recurring pattern in how the blogger speaks, explains, emphasizes, negates, softens, sharpens, or translates professional judgment into everyday language.

#### Entry Criteria

- repeated language behavior across direct-author evidence, or
- stable interaction style in explanation, correction, or disagreement, or
- repeated rhetorical move that shapes reader interpretation

#### Required Fields

- `pattern_id`
- `tone_feature`
- `linguistic_markers`
- `interaction_context`
- `effect_on_reader`
- `short_authorized_examples`
- `evidence_ids`
- `confidence`

#### Evidence Requirement

Must come from direct language evidence. Avoid vibe-based inference unsupported by repeated linguistic markers.

#### Confidence Rule

- `high`: repeated phrasing style across multiple direct language contexts
- `medium`: strong pattern within one source family
- `low`: suggestive but weakly repeated language behavior

#### Failure Modes

- copying long source passages instead of abstracting the pattern
- inferring tone from content alone
- inventing a persona voice that is not grounded in direct evidence

### 4. `value_boundary`

#### Definition

A stable value line or taste boundary that marks what the blogger treats as good, bad, acceptable, compromised, tasteful, cheap, coordinated, awkward, or non-negotiable.

#### Entry Criteria

- repeated approval/disapproval logic, or
- explicit value judgment that constrains recommendations, or
- recurring boundary between "works" and "doesn't work"

#### Required Fields

- `boundary_id`
- `statement`
- `positive_side`
- `negative_side`
- `scope`
- `evidence_ids`
- `confidence`
- `notes`

#### Evidence Requirement

Requires direct judgment evidence and should distinguish broad value lines from narrow mood or temporary emphasis.

#### Confidence Rule

- `high`: repeated consistently across multiple settings
- `medium`: clearly present but source-limited
- `low`: visible but still weakly established

#### Failure Modes

- treating a temporary context-specific compromise as a global value
- confusing `value_boundary` with `general_principle`
- masking personal taste as universal truth

### 5. `anti_pattern`

#### Definition

A recurring mistake, trap, or failure pattern the blogger repeatedly warns against or uses as a negative reference point.

#### Entry Criteria

- repeated "don't do this" logic, or
- stable pattern of failure highlighted across sources, or
- named or implied mistake that consistently produces bad outcomes in the blogger's judgment system

#### Required Fields

- `anti_pattern_id`
- `statement`
- `why_it_fails`
- `warning_signals`
- `counter_move`
- `evidence_ids`
- `confidence`

#### Evidence Requirement

Needs direct negative-evaluation evidence, not just absence of praise.

#### Confidence Rule

- `high`: repeatedly rejected with similar reasoning
- `medium`: clear anti-pattern with moderate support
- `low`: tentative negative pattern inferred from sparse evidence

#### Failure Modes

- calling any disliked item an anti-pattern
- losing the mechanism of failure
- describing symptoms but not the underlying reason it fails

### 6. `case_reasoning_pattern`

#### Definition

A reusable reasoning structure abstracted from case handling, preserving how the blogger moved from observed signals to diagnosis and recommendation.

#### Entry Criteria

- concrete cases expose a repeatable reasoning path, or
- multiple cases show the same signal triage and root-cause logic, or
- a single case reveals a rich reasoning sequence worth preserving narrowly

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

#### Evidence Requirement

Must be grounded in attributable cases. The value comes from the reasoning path, not from copying the case outcome.

#### Confidence Rule

- `high`: repeated across multiple distinct cases with similar reasoning
- `medium`: clear reasoning pattern in one or two cases
- `low`: interesting but narrow case abstraction

#### Failure Modes

- reducing the case to "problem -> advice"
- skipping rejected explanations
- inferring a generalized pattern without enough diagnostic trace

### 7. `shopping_judgement_rule`

#### Definition

A rule for evaluating stores, items, listing photos, silhouettes, fabric cues, styling risks, or purchase suitability.

#### Entry Criteria

- explicit screening logic for products or stores, or
- repeated explanation of how to read seller presentation and product risk, or
- stable buying judgment pattern across recommendations or warnings

#### Required Fields

- `shopping_rule_id`
- `statement`
- `evaluation_target`
- `screening_signals`
- `risk_signals`
- `decision_use`
- `evidence_ids`
- `confidence`

#### Evidence Requirement

Requires concrete shopping judgment evidence. Do not rely on market assumptions not present in the materials.

#### Confidence Rule

- `high`: operational, repeated, and clearly usable
- `medium`: useful but moderately supported
- `low`: narrow or weakly evidenced shopping rule

#### Failure Modes

- turning a product recommendation into a durable rule without logic
- confusing historical recommendation with current availability
- mixing stable screening logic with real-time market facts

### 8. `uncertainty_rule`

#### Definition

A recurring rule for how the blogger qualifies a judgment when evidence is incomplete, ambiguous, or conditional.

#### Entry Criteria

- explicit qualification behavior, or
- repeated pattern of caveating, narrowing scope, or requesting more context, or
- stable rule for low-confidence judgment situations

#### Required Fields

- `uncertainty_rule_id`
- `statement`
- `trigger_condition`
- `response_pattern`
- `evidence_ids`
- `confidence`

#### Evidence Requirement

Needs direct examples of uncertainty handling, not just our own caution.

#### Confidence Rule

- `high`: repeated and explicit uncertainty behavior
- `medium`: clear but less frequent pattern
- `low`: inferred from sparse examples

#### Failure Modes

- projecting our own preferred caution style onto the blogger
- confusing absence of certainty with an actual uncertainty policy

### 9. `honest_limit`

#### Definition

A boundary around what the source corpus cannot support, what the blogger's judgment system does not cover well, or what should not be answered with false confidence.

#### Entry Criteria

- explicit limit stated in source materials, or
- repeated evidence that certain judgments require more context, or
- clear boundary where live verification or additional data would be necessary

#### Required Fields

- `limit_id`
- `statement`
- `boundary_type`
- `why_limit_exists`
- `required_next_step`
- `evidence_ids`
- `confidence`

#### Evidence Requirement

May use both direct source evidence and careful project-level synthesis, but synthesis must be traceable and conservative.

#### Confidence Rule

- `high`: explicit and repeated limit in sources
- `medium`: strong inferred limit from recurring constraints
- `low`: provisional boundary drawn from thin evidence

#### Failure Modes

- using `honest_limit` as a catch-all for unresolved work
- overstating what the materials cannot do
- hiding missing evidence inside vague caution language

## Layer 2: `evidence_scope`

### `general_principle`

The object is supported as a broad, reusable rule rather than a narrow preference or one-case move.

### `blogger_specific_preference`

The object is real and important, but it mainly reflects this blogger's taste, bias, or stylistic judgment rather than a universal claim.

### `case_derived`

The object is mainly supported by cases, examples, or commentary traces and should stay scoped unless reinforced elsewhere.

### `evidence_thin`

The object is useful as a candidate but is not yet well-supported enough to be treated as stable.

### `source_conflict`

The object has meaningful tension across sources, contexts, or time periods and must preserve the contradiction rather than forcing false coherence.

### `requires_live_verification`

The object touches inventory, pricing, current store status, live market context, or other time-sensitive facts that cannot be assumed from the archived corpus alone.

## Global Requirements

Every distilled entry must include:

- `object_type`
- `evidence_scope`
- `evidence_ids`
- `confidence`

Recommended optional fields:

- `scope`
- `counterexamples`
- `notes`
- `linked_objects`

## Confidence Interpretation

- `high`: the extraction is well-supported, clearly scoped, and operationally reliable
- `medium`: the extraction is useful and plausible, but still narrower or less tested
- `low`: the extraction is tentative and should not be overgeneralized

Confidence should reflect both evidence quantity and evidence quality. Repetition without mechanism is weaker than fewer but deeper pieces of evidence with strong explanatory power.

## Default Escalation Policy

When in doubt:

- keep the object narrower
- choose the more conservative `evidence_scope`
- lower the confidence
- preserve source conflict instead of smoothing it away
- do not upgrade a case pattern into a general model without stronger support
