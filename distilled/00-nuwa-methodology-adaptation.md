# Nuwa Methodology Adaptation

This note summarizes how the upstream `nuwa-skill` methodology should be adapted for this project.

This is not formal distillation of the styling blogger. It is a protocol note for how to distill the blogger's cognitive operating system from authorized local materials.

## 1. What Nuwa's Original Workflow Is

At a high level, `nuwa-skill` is designed to turn a person or topic into a runnable perspective skill.

Its original workflow has four major moves:

1. Research the subject across multiple source families.
2. Extract the subject's cognitive operating system rather than just collecting quotes.
3. Write that operating system into a usable `SKILL.md`.
4. Validate whether the resulting skill behaves directionally like the source subject.

The core extraction layers emphasized by Nuwa are:

- how the person thinks: mental models
- how the person judges: decision heuristics
- how the person speaks: expression DNA
- what they reject: anti-patterns and value floor
- what the distilled skill cannot honestly do: honest limits

Nuwa's most important methodological move is the distinction between:

- copying what a person said, and
- reconstructing how that person tends to think

For our project, that distinction is exactly the right starting point.

## 2. How Nuwa Defines Key Cognitive Objects

Nuwa treats the target as a cognitive operating system rather than a biography or quote bank.

### Mental Models

Nuwa treats a mental model as a durable way the subject interprets reality. In the repository's framework, a model is stronger than a one-off观点: it should recur across contexts, have predictive power on new problems, and preserve something distinctive about that person rather than generic smartness.

What matters is not just that the subject said something memorable, but that the same underlying lens reappears across different situations.

### Decision Heuristics

Nuwa treats decision heuristics as practical judgment shortcuts. These are narrower than mental models. A heuristic is a reusable rule of thumb for deciding, prioritizing, rejecting, or moving.

In practice, heuristics often sit one layer below models:

- mental model = how the person interprets the problem space
- decision heuristic = how that interpretation turns into action

### Expression DNA

Nuwa treats expression DNA as more than surface mimicry. It includes:

- rhythm
- tone intensity
- sentence habits
- word preferences
- how the person reframes
- how they negate
- how they make abstract ideas legible

The useful part is not theatrical imitation. The useful part is preserving the structure of explanation.

### Anti-Patterns

Nuwa gives explicit weight to what the subject repeatedly rejects. This is important because a person's negative boundaries are often as diagnostic as their positive advice.

Anti-patterns are not random dislikes. They are repeated failure patterns in the subject's judgment system.

### Honest Boundaries

Nuwa explicitly requires honest limits. The repository repeatedly stresses that a distilled system should state what it cannot know or cannot do well.

This matters for our project because fashion judgment is especially vulnerable to false certainty:

- incomplete photos
- missing body/context information
- time-sensitive product availability
- unclear material quality
- source gaps

Nuwa's insistence on uncertainty should be preserved and strengthened here.

## 3. What In Nuwa Should Not Be Directly Copied Into This Project

Several parts of the upstream workflow are useful in spirit but not suitable to copy as-is.

### A. Public-figure web research as the default

Nuwa assumes broad internet research across books, interviews, social media, criticism, and timelines. That is appropriate for public figures, but our project is based on a private authorized corpus.

For this project, the primary rule should be:

- local authorized materials first
- no network by default
- any future external supplementation must be explicitly approved

### B. A direct path into roleplay-style `SKILL.md`

Upstream Nuwa is ultimately optimized to generate a runnable perspective skill that often speaks in first person.

That is not the right output shape for our current stage.

For this project, the present task is:

- not first-person roleplay
- not "the blogger speaking"
- not immersive voice simulation
- but a distilled advisor perspective grounded in authorized materials

### C. A fixed research topology of six public-source streams

Nuwa's six-stream research pattern is helpful as a research instinct, but our corpus is structured differently. We do not need to force our materials into:

- writings
- conversations
- social posts
- critic views
- decision records
- public timeline

Instead, our actual source families are:

- public account articles
- book / OCR materials
- chat records
- shop and item sharing materials
- secondary local synthesis notes

### D. Hard-coding model counts too early

Nuwa often targets a compact number of models and heuristics. That is a good final packaging instinct, but it should not constrain extraction too early.

For this project, we should first discover the true structure of the blogger's thinking, then compress later.

### E. Fixed answer workflow for the final skill

Some Nuwa examples include strong answer protocols and tool-use patterns. That is useful for application-layer skills, but not for our current distillation layer.

Right now we should avoid prematurely freezing:

- response sequence
- answer template
- diagnosis script
- image-analysis protocol

Those belong later, after the cognitive system is well extracted.

## 4. How This Project Should Adapt Nuwa

The adaptation is not cosmetic. The domain, source base, and future product surface are all different.

### From public figure data to private authorized corpus

Nuwa assumes open-world collection. Our project should assume closed-world distillation from an authorized local corpus.

That means:

- stronger provenance discipline
- less emphasis on breadth
- more emphasis on evidence traceability
- more caution about overgeneralizing from limited but high-quality materials

### From books / interviews / social media to articles / books / chats / shop shares

Nuwa's source families must be remapped.

For this project:

- public account articles reveal explicit teaching, principle framing, and polished explanation
- book / OCR materials reveal dense theory and longer-form structure
- chats reveal live judgment, improvisation, uncertainty handling, and interaction style
- shop shares reveal practical screening logic and taste in action
- secondary local notes may accelerate indexing, but must always backlink to primary evidence

### From "distill a famous mind" to "distill a styling judgment system"

The subject here is not a general intellectual or founder. The target is a domain-specific cognition system around aesthetic judgment.

That changes the kinds of cognitive objects we care about:

- visual variables the blogger notices first
- how the blogger defines coordination, cheapness, refinement, awkwardness, proportion, maturity, texture, and fit
- what counts as root cause versus surface symptom in outfits
- what kinds of compromises are acceptable
- when taste overrides general convention and when it does not

### From ordinary perspective skill to image-capable styling advisor cognition system

The future application may accept user photos, but the current distillation should remain pre-application.

So the correct current stance is:

- extract cognition first
- application protocols later
- image input is a future use case, not a current organizing principle

Still, the extraction should preserve predictive utility for future image-based use. In other words, models and heuristics should be written so they can later be applied to unseen visual inputs.

## 5. How `AGENTS.md` Should Be Adjusted

Our current `AGENTS.md` is already much closer to the right direction than a diagnostic-template protocol, but Nuwa suggests a few additional emphases.

Recommended adjustments:

1. Keep the project goal centered on cognitive operating system distillation, not answer generation.
2. Explicitly distinguish between:
   - stable cognition
   - expression behavior
   - case reasoning
   - taste boundaries
   - uncertainty behavior
3. Add stronger language that downstream application format is deferred.
4. Add a reminder that the extracted system should be predictive on new cases, not just archival.
5. Preserve the rule that the system may not impersonate the blogger and may only speak as an authorized distilled advisor perspective.
6. Add a short note that the future image-capable use case does not justify prematurely building a fixed visual-diagnosis script.

In short: `AGENTS.md` should function like a local adaptation of Nuwa's extraction discipline, without inheriting its roleplay-first delivery style.

## 6. How `distilled/00-distillation-taxonomy.md` Should Be Adjusted

Our upgraded taxonomy is already much closer to Nuwa's real center of gravity than the older four-bucket version.

What Nuwa confirms:

- `mental_model` must remain a first-class object
- `decision_heuristic` must remain distinct from `mental_model`
- `expression_pattern`, `anti_pattern`, and `honest_limit` are necessary
- predictive use and honest limits are essential, not optional

What our project needs beyond vanilla Nuwa:

- `case_reasoning_pattern` should stay explicit because chat materials are a major source family
- `shopping_judgement_rule` should stay explicit because shopping judgment is core to this blogger's domain
- `value_boundary` is crucial in aesthetics and should not be collapsed into generic preference
- `uncertainty_rule` matters more here than in many Nuwa examples because fashion evidence is often partial

Recommended taxonomy stance:

- keep the current two-layer design
- preserve `evidence_scope`
- continue requiring strong per-object fields
- eventually add cross-links between objects, for example:
  - which heuristics instantiate which models
  - which value boundaries generate which anti-patterns
  - which expression patterns recur in which interaction contexts

## 7. Recommended Phase 2 File Sequence

Nuwa's sequence suggests we should first identify the system, then its objects, then its validation.

For this project, the most coherent Phase 2 order is:

1. `distilled/02-cognitive-operating-system.md`
   - define the overall judgment architecture
   - identify recurring base variables and default lenses

2. `distilled/03-mental-models.md`
   - extract the 3-10 most meaningful models
   - require mechanism and predictive use

3. `distilled/06-values-and-taste-boundaries.md`
   - clarify what this blogger values, rejects, tolerates, and treats as compromise

4. `distilled/04-decision-heuristics.md`
   - map operational shortcuts and connect them back to models

5. `distilled/07-case-reasoning-patterns.md`
   - abstract reasoning traces from case handling rather than storing case summaries

6. `distilled/05-expression-dna.md`
   - extract how the blogger explains, negates, intensifies, softens, and teaches

7. `distilled/08-shopping-judgement-system.md`
   - capture store/item judgment logic without turning it into a shopping list

8. `distilled/09-honest-limits-and-uncertainty.md`
   - formalize uncertainty behavior, limits, and live-verification boundaries

9. `distilled/10-eval-set.md`
   - validate not just advice quality, but fidelity to this blogger's reasoning system

This order keeps us from prematurely flattening the subject into advice patterns before we know the underlying cognitive machinery.

## 8. What Can Be Reused From Nuwa, and What Must Be Rewritten

### Can Be Reused Directly in Spirit

- the idea that we are extracting a cognitive operating system rather than quotes
- the primacy of mental models
- the distinction between models and heuristics
- the importance of expression DNA
- the importance of anti-patterns
- the insistence on honest limits
- the need for predictive power on new problems
- the requirement that a good extraction be recognizable and not generic
- quality validation based on unseen questions, not just seen examples

### Must Be Rewritten for This Project

- source acquisition workflow
- roleplay-oriented `SKILL.md` generation assumptions
- public internet research default
- six-stream public-figure source map
- answer protocols that depend on live web research
- any direct first-person identity simulation
- any fixed output structure optimized before distillation is complete

### Can Be Partially Adapted

- Nuwa's validation mindset can be reused, but our evals should test:
  - whether the system uses the blogger's bottom-layer variables
  - whether it follows the blogger's reasoning path
  - whether it preserves taste boundaries
  - whether it avoids collapsing into generic styling advice
  - whether it stays honest under incomplete evidence

- Nuwa's model criteria can be reused, but translated into domain-specific terms:
  - cross-context recurrence
  - predictive usefulness
  - distinctiveness relative to generic styling advice

## Practical Conclusion

Nuwa is highly relevant to this project, but mainly as a methodology for extracting cognition, not as a build sheet to copy line by line.

The parts we should inherit are:

- cognition over quotes
- prediction over repetition
- structure over biography
- honesty over false confidence

The parts we should resist are:

- roleplay-first packaging
- internet-first research assumptions
- premature answer templating
- public-figure source expectations

The right adaptation is:

- closed-corpus extraction
- evidence-backed cognitive reconstruction
- domain-specific styling judgment objects
- later application layering only after distillation is stable
