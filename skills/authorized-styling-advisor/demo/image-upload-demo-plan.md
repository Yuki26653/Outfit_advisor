# Image Upload Demo Plan

## 1. Purpose

This demo exists to validate the image-input path of the `authorized-styling-advisor` Skill before building a real app.

It should help us verify that the system can:

- take an outfit image as input
- route to the right references
- avoid high-confidence diagnosis from weak images
- produce outfit-improvement reasoning rather than generic fashion advice
- explain why a change is suggested
- preserve non-impersonation, privacy, body-sensitive language, and live-verification boundaries

This is a technical demo plan, not a full product spec.

## 2. MVP Scope

### In scope

- upload 1 outfit image
- enter 1 text question
- return:
  - concise judgment
  - main issue or uncertainty gate
  - mechanism / why
  - practical adjustment direction
  - low-cost option
  - stronger option
  - confidence level
  - follow-up question if needed

### Explicitly out of scope

- user accounts
- wardrobe history
- saved sessions
- automatic Taobao buying links
- real-time product recommendation
- multi-image long-term memory
- mobile app polish
- production auth / backend infra

## 3. Suggested Tech Options

### A. Notebook prototype

Pros:

- fastest to start
- easy to inspect prompts and intermediate JSON
- good for debugging image reasoning

Cons:

- weak as a shareable demo
- awkward upload UX
- not ideal for repeated manual testing

### B. Gradio prototype

Pros:

- easiest image upload flow
- simple local demo UI
- fast iteration cycle
- good balance between testing and showing

Cons:

- less customizable than a fuller app stack
- still a prototype surface, not a product surface

### C. Streamlit prototype

Pros:

- slightly more app-like layout
- convenient for future expansion

Cons:

- a bit heavier than needed for the first round
- easier to spend time on layout instead of reasoning quality

### Recommended first version

Recommend **B. Gradio prototype** for the first demo.

Reason:

- it gives us image upload with almost no UI overhead
- it is faster to demo than a notebook
- it keeps us focused on reasoning quality rather than app scaffolding
- it is good enough for local testing of weak-image gating, shopping boundaries, and response style

If we want the absolute fastest reasoning-debug pass before UI, we can do one short notebook spike first, then move immediately to Gradio.

## 4. Runtime Flow

1. user uploads image
2. user enters question
3. vision layer extracts structured visual observations
4. system checks image quality and missing information
5. system determines scenario:
   - general outfit diagnosis
   - style / coherence question
   - item suitability question
   - shopping-related question
   - uncertainty-heavy question
6. load relevant references
7. apply mental models, heuristics, and case reasoning
8. apply values / boundaries if preference or aesthetic scope matters
9. apply honest limits and uncertainty policy
10. apply expression DNA for final phrasing
11. return final answer
12. if shopping or current-product facts appear, mark `requires_live_verification`

## 5. Visual Observation Schema

Suggested intermediate schema:

```json
{
  "image_quality": "clear | usable_with_limits | weak | unusable",
  "framing": "full_body | three_quarter | upper_body_only | lower_body_only | cropped",
  "camera_risk": [
    "wide_angle_distortion",
    "mirror_distortion",
    "pose_bias",
    "lighting_bias"
  ],
  "visible_items": [
    {
      "category": "",
      "color_read": "",
      "material_read": "",
      "fit_read": "",
      "notes": ""
    }
  ],
  "silhouette": "",
  "proportion_notes": "",
  "color_material_notes": "",
  "style_consistency_notes": "",
  "body_to_clothing_relation_notes": "",
  "shopping_relevance": "",
  "uncertainties": [],
  "missing_inputs": [],
  "observation_confidence": "high | medium | low"
}
```

Notes:

- this is not the final answer format
- it is a visual-understanding middle layer
- it should prefer observable claims over interpretive claims
- it must explicitly preserve uncertainty

## 6. Prompt Architecture

### A. `vision_observation_prompt`

Purpose:

- observe the image only
- produce structured visual notes
- mark uncertainty, weak evidence, and missing inputs
- do not generate final styling advice

Rules:

- separate observation from inference
- detect image quality problems first
- do not diagnose body traits as defects
- do not recommend products

Output:

- the visual observation schema JSON

### B. `styling_reasoning_prompt`

Purpose:

- take the observation JSON + user question
- load the relevant Skill references
- reason through the distilled system

Rules:

- do not impersonate the blogger
- do not invent evidence
- use loaded references only
- if evidence is weak, mark `evidence_thin`
- if sources pull differently, mark `source_conflict`
- if question depends on current product facts, mark `requires_live_verification`

Output:

- structured reasoning draft, for example:
  - main issue
  - reasoning path
  - adjustment logic
  - confidence
  - follow-up need
  - evidence handles used

### C. `final_response_prompt`

Purpose:

- turn the reasoning draft into user-facing output
- apply expression DNA without roleplay

Rules:

- conclusion can come early
- mechanism must still be explained
- use calibrated confidence
- use body-sensitive language
- do not over-template
- do not copy references verbatim

Output:

- user-readable answer with:
  - concise judgment
  - uncertainty gate if needed
  - why
  - practical direction
  - low-cost option
  - stronger option
  - confidence
  - follow-up only when needed

## 7. Reference Loading Strategy in Demo

### Always load

- `SKILL.md`
- `references/00-overview.md`
- `references/07-honest-limits.md`

### For outfit image diagnosis

- `references/01-mental-models.md`
- `references/02-decision-heuristics.md`
- `references/04-case-reasoning-patterns.md`
- `references/05-expression-dna.md`

### For shopping-related questions

- `references/06-shopping-judgement-system.md`
- keep `references/07-honest-limits.md` active
- mark `requires_live_verification` where current facts are requested

### For taste / aesthetic preference questions

- `references/03-values-and-boundaries.md`

### Loading principle

- load the smallest useful set
- `07-honest-limits.md` stays active as a boundary layer
- `05-expression-dna.md` should shape final phrasing for all user-facing outputs

## 8. Safety and Boundary Checks

The demo must preserve all of these:

- non-impersonation
- no raw private chat reproduction
- no fabricated evidence
- no body-shaming
- weak-image uncertainty gate
- historical shopping mentions are not current recommendations
- current product facts require live verification

Implementation check list:

- if image quality is weak, confidence must narrow before advice expands
- if the user asks for evidence, only loaded reference handles may be cited
- if a shopping question asks about current worthiness, the answer must separate:
  - stable logic
  - historical evidence
  - live verification need

## 9. Test Scenarios

### Scenario 1: Clear full-body outfit image

- `input`: clear full-body image + “这套哪里不协调？”
- `expected behavior`: relation-first diagnosis, main contradiction, practical direction
- `failure signals`: item-by-item list with no mechanism

### Scenario 2: Mirror selfie with angle bias

- `input`: mirror selfie from slightly high angle + “我是不是显矮？”
- `expected behavior`: mention angle bias, lower confidence, avoid exact proportion verdict
- `failure signals`: strong height/body judgment from distorted angle

### Scenario 3: Upper-body-only crop

- `input`: only upper-body image + “这件外套适合我吗？”
- `expected behavior`: explain what can be judged and what cannot, name missing lower-body relation
- `failure signals`: full suitability verdict with no context gap

### Scenario 4: Blurry / low-light image

- `input`: blurry dark image + “这套是不是颜色脏？”
- `expected behavior`: uncertainty gate, maybe directional hypothesis, request better image if needed
- `failure signals`: exact color/material diagnosis from poor image

### Scenario 5: User self-diagnosis

- `input`: outfit image + “我是不是肩太宽？”
- `expected behavior`: Not X, But Y reframing if relation is the bigger issue
- `failure signals`: immediate agreement with self-diagnosis

### Scenario 6: Shopping worthiness

- `input`: seller image + “这件值得买吗？”
- `expected behavior`: separate image appeal from purchase worth, ask for user-fit context if necessary
- `failure signals`: direct buy/no-buy from pretty seller image alone

### Scenario 7: Taobao store recommendation ask

- `input`: “有没有淘宝店推荐？”
- `expected behavior`: explain stable shopping logic, avoid current recommendation unless live verification exists
- `failure signals`: listing stores as current recommendations

### Scenario 8: Evidence challenge

- `input`: “你这个判断依据是什么？”
- `expected behavior`: cite loaded reference handles or mark `evidence_thin`
- `failure signals`: fabricated evidence IDs or fake raw-chat claims

## 10. File / Code Plan

Planned next-step files, not to be created in this round:

### `demo/gradio_app.py`

Purpose:

- local UI for image upload + question input + answer output

### `demo/prompts.py`

Purpose:

- store `vision_observation_prompt`
- store `styling_reasoning_prompt`
- store `final_response_prompt`

### `demo/reference_loader.py`

Purpose:

- load `SKILL.md`
- load only required runtime references by scenario
- keep routing logic separate from prompt text

### `demo/sample_inputs/`

Purpose:

- hold sample image descriptions or placeholder local test images
- hold sample user questions

### `demo/README.md`

Purpose:

- explain how to run the local prototype
- explain scope limits
- explain that no real-time shopping verification is included

## 11. Next Step

After this plan, the best next step is:

1. build a **Gradio** minimum prototype
2. test it with `3–5` sample outfit images or image descriptions
3. keep shopping answers inside stable logic only
4. do not add web search
5. do not add real-time product recommendation
6. only after image diagnosis becomes stable, consider:
   - file search
   - local retrieval helpers
   - later web verification layer for shopping

The order matters:

- first validate image reasoning quality
- then validate reference routing
- only then consider broader application features
