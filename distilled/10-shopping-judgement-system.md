# 10 Shopping Judgement System

## 1. Purpose

This file captures the blogger's shopping judgment system.

It is not:

- a shop list
- a product recommendation list
- a real-time buying guide

Its purpose is to extract how this blogger judges:

- store images
- model-photo credibility
- cut and fit risk
- material and texture risk
- style consistency
- user fit
- wardrobe compatibility
- purchase risk

This file is meant to support a later application layer that may include live search or product lookup, but it keeps a strict separation between:

- `stable logic`: judgment logic that can be inherited from the corpus
- `live verification`: current facts that must be checked in real time

## 2. Relationship to Previous Layers

| shopping_rule_id | linked_mental_models | linked_heuristics | linked_boundaries | role_in_purchase_reasoning | confidence |
|---|---|---|---|---|---|
| `SR-001` | `MM-003`, `MM-005` | `DH-006` | `AP-006`, `VB-006` | treats seller images as evidence requiring diagnosis, not admiration | `HIGH` |
| `SR-002` | `MM-003` | `DH-006` | `AP-006` | decodes image tricks such as cropped feet and lens distortion | `HIGH` |
| `SR-003` | `MM-005`, `MM-002` | `DH-005`, `DH-009` | `VB-005`, `VB-006` | separates “looks good” from “fits this user’s life and body” | `HIGH` |
| `SR-004` | `MM-002`, `MM-004` | `DH-004`, `DH-008` | `VB-003`, `VB-004` | checks whether material language and handledness will read right in real use | `HIGH` |
| `SR-005` | `MM-005` | `DH-005` | `VB-005` | tests wardrobe compatibility before purchase endorsement | `HIGH` |
| `SR-006` | `MM-005`, `MM-001` | `DH-005` | `AP-008` | uses repeat-fit/store consistency as a pragmatic shortcut, but marks it time-sensitive | `MEDIUM` |
| `SR-007` | `MM-003`, `MM-004` | `DH-006` | `AP-008`, `VB-007` | breaks panic claims and quality headlines into actual mechanism | `HIGH` |
| `SR-008` | `MM-005` | `DH-005` | `VB-005` | separates daily wearability from image-level impact | `HIGH` |
| `SR-009` | `MM-003`, `MM-005` | `DH-012` | `VB-007` | refuses high-confidence shopping advice when user-fit inputs are too weak | `HIGH` |
| `SR-010` | `MM-005` | `DH-005`, `DH-006` | `AP-008` | historical mentions remain historical unless re-verified live | `HIGH` |

## 3. Shopping Judgement Inventory

- `shopping_rule_id`: `SR-001`
  `rule_name`: `Seller Images Are Constructed Evidence`
  `one_sentence_summary`: Treat seller and model images as designed evidence that may conceal product weakness rather than as neutral truth.
  `judgement_type`: `seller_image_credibility`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `primary_evidence_ids`: `PA-002`, `PA-003`, `CHAT-G6-16715`, `CHAT-G6-16718`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-002`
  `rule_name`: `Specific Image Tricks Signal Specific Risks`
  `one_sentence_summary`: Cropped feet, phone mirror shots, props, and model selection often point to concrete silhouette or credibility risks.
  `judgement_type`: `seller_image_credibility`
  `confidence`: `HIGH`
  `evidence_scope`: `case_derived`
  `primary_evidence_ids`: `PA-003`, `SJ-001`, `SJ-002`, `SJ-003`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-003`
  `rule_name`: `Looks Good Is Not Yet Worth Buying`
  `one_sentence_summary`: A good-looking item is not worth buying until it passes user-fit, wardrobe-fit, and scene-of-use checks.
  `judgement_type`: `user_fit`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `primary_evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`, `SJ-005`, `MM-005`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-004`
  `rule_name`: `Material and Handledness Override Price Aura`
  `one_sentence_summary`: Material coherence, handledness, and visible care matter more than price or branding alone when judging a purchase.
  `judgement_type`: `material_texture_risk`
  `confidence`: `HIGH`
  `evidence_scope`: `blogger_specific_preference`
  `primary_evidence_ids`: `PA-004`, `CHAT-G6-16946`, `CHAT-G6-00815`, `SJ-007`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-005`
  `rule_name`: `Wardrobe Compatibility Beats Isolated Attraction`
  `one_sentence_summary`: Judge a new purchase by how far it can actually connect to the existing wardrobe, not by isolated attractiveness.
  `judgement_type`: `wardrobe_compatibility`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `primary_evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`, `SJ-005`, `DH-005`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-006`
  `rule_name`: `Store Consistency Can Reduce Fit Risk`
  `one_sentence_summary`: Repeated sizing and construction consistency within one store can be used as a risk-reduction shortcut, but it is never timeless truth.
  `judgement_type`: `shop_reliability`
  `confidence`: `MEDIUM`
  `evidence_scope`: `case_derived`
  `primary_evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`, `CHAT-G6-07314`, `SJ-004`
  `status`: `requires_live_verification`

- `shopping_rule_id`: `SR-007`
  `rule_name`: `Quality Panic Must Be Mechanism-Tested`
  `one_sentence_summary`: Headlines, compliance tables, and scary summaries should not drive purchase behavior until their actual mechanism is understood.
  `judgement_type`: `live_verification_needed`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `primary_evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`, `SJ-008`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-008`
  `rule_name`: `Daily Wearability Is A Purchase Variable`
  `one_sentence_summary`: A piece can be visually strong but still not worth buying if it is not truly daily-usable for the user.
  `judgement_type`: `style_consistency`
  `confidence`: `HIGH`
  `evidence_scope`: `blogger_specific_preference`
  `primary_evidence_ids`: `CHAT-G6-16988`, `TB-009`, `VB-005`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-009`
  `rule_name`: `Shopping Advice Needs User Inputs`
  `one_sentence_summary`: High-confidence product judgment is weak when body, budget, scene, and wardrobe inputs are missing.
  `judgement_type`: `user_fit`
  `confidence`: `HIGH`
  `evidence_scope`: `general_principle`
  `primary_evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00229`, `CHAT-G6-01783`, `UL-002`
  `status`: `confirmed`

- `shopping_rule_id`: `SR-010`
  `rule_name`: `Historical Mentions Are Not Current Recommendations`
  `one_sentence_summary`: Past store, brand, or item mentions can be used as logic examples, but current recommendation value always needs live verification.
  `judgement_type`: `live_verification_needed`
  `confidence`: `HIGH`
  `evidence_scope`: `requires_live_verification`
  `primary_evidence_ids`: `UL-003`, `CHAT-G6-16715`, `CHAT-G6-16718`, `CHAT-G6-16988`
  `status`: `requires_live_verification`

- `shopping_rule_id`: `SR-011`
  `rule_name`: `Ordinary-User Realism Beats Blogger-Photo Imitation`
  `one_sentence_summary`: An item that works in a brand or blogger image may still fail for an ordinary user if the reference body, styling labor, or image construction is not portable.
  `judgement_type`: `user_fit`
  `confidence`: `MEDIUM`
  `evidence_scope`: `blogger_specific_preference`
  `primary_evidence_ids`: `BOOK-P003-P005`, `PA-003`, `VB-006`, `AP-006`
  `status`: `confirmed`

## 4. Full Shopping Judgement Rules

### SR-001: Seller Images Are Constructed Evidence

#### Rule

Treat seller and model images as constructed evidence that may conceal product weakness rather than as neutral product truth.

#### What It Detects

- image manipulation
- styling compensation
- credibility risk
- ordinary-user mismatch hidden by presentation

#### Trigger Context

- user asks “这家店怎么样”
- user sends Taobao/store/model images
- user wants to buy based on photos alone

#### Reasoning Path

1. First inspect how the image is made, not just what item it shows.
2. Check what the composition may be trying to hide or compensate for.
3. Ask whether the image effect depends on model traits, props, cropping, or staging.
4. Only then move to user-fit and item-fit reasoning.

#### Stable Logic vs Live Verification

- `stable logic`: seller images are designed and can mislead; image construction itself is diagnostic
- `live verification`: current listing state, actual fabric, actual quality, current reviews, and current store behavior all need real-time checking

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16715`, `CHAT-G6-16718`: breaks scary product claims into actual mechanism instead of image/panic obedience
- `book / OCR evidence`
  - indirectly supported by the image-analysis sections echoed in OCR materials
- `public account evidence`
  - `PA-002`, `PA-003`: seller images are repeatedly decoded as strategic presentation
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-003`, `MM-005`
- `decision heuristics`: `DH-006`
- `values / boundaries`: `VB-006`, `AP-006`
- `case reasoning`: `CP-006`
- `expression DNA`: `EXP-008`

#### Application Scenarios

- 淘宝店铺判断
- 单品购买判断
- 模特图可信度判断
- 用户衣橱适配判断

#### Failure Conditions

- only one highly edited seller image
- platform information insufficient
- no user body/context information
- store status may have changed

#### Misuse Risk

- assuming every seller image is fake
- confusing presentation risk with certain product failure
- turning skepticism into blanket cynicism

### SR-002: Specific Image Tricks Signal Specific Risks

#### Rule

Certain recurring image tricks often correspond to concrete purchase risks, such as silhouette distortion, hidden proportion problems, or ordinary-user mismatch.

#### What It Detects

- cropped-feet proportion concealment
- mirror-selfie lens distortion
- prop-based compensation
- foreign-model substitution for local-body mismatch

#### Trigger Context

- user asks whether a model photo is trustworthy
- user wants to copy a seller or blogger image
- user asks why the item on arrival does not match the photo impression

#### Reasoning Path

1. Check for recurring warning cues.
2. Infer what risk each cue is masking.
3. Ask whether the same visual effect would survive on a normal user without those cues.
4. Downgrade confidence if the image depends too heavily on presentation tricks.

#### Stable Logic vs Live Verification

- `stable logic`: cropped feet, phone shots, props, and model selection can indicate specific risks
- `live verification`: current listing images, actual fit on the user, and seller consistency still need present-time checking

#### Evidence Base

- `chat evidence`
  - shopping skepticism in `CHAT-G6-16715`, `CHAT-G6-16718` supports mechanism-first reading
- `book / OCR evidence`
  - OCR sections echo the same image-analysis logic
- `public account evidence`
  - `PA-003`: `长裙无脚，必有原因`, `手机拍摄，必有原因`, `外籍模特，必有原因`
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-003`
- `decision heuristics`: `DH-006`
- `values / boundaries`: `AP-006`, `VB-006`
- `case reasoning`: `CP-006`
- `expression DNA`: `EXP-008`

#### Application Scenarios

- 模特图可信度判断
- 单品购买判断
- 平替判断

#### Failure Conditions

- only one cue is present without supporting context
- the item may still work despite one warning sign
- requires current listing review

#### Misuse Risk

- turning image cues into automatic condemnation
- forgetting that warning signs indicate risk, not certainty

### SR-003: Looks Good Is Not Yet Worth Buying

#### Rule

A good-looking item is not worth buying until it passes user-fit, wardrobe-fit, and scene-of-use checks.

#### What It Detects

- gap between visual appeal and practical suitability
- mismatch between desire and actual need
- over-purchase driven by isolated attraction

#### Trigger Context

- user asks “这件值得买吗”
- user wants a recommendation from a good-looking product image
- user asks for store or item suggestions

#### Reasoning Path

1. Separate “looks good” from “fits this person.”
2. Check body relation, wardrobe relation, and scene of use.
3. Ask whether the item solves a real need or only triggers desire.
4. Only then consider recommending purchase.

#### Stable Logic vs Live Verification

- `stable logic`: worth buying must pass user-fit and wardrobe-fit
- `live verification`: current product quality, current sizing, current reviews, and current pricing need real-time checking

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00229`: recommendation is tied to the actual person
  - `CHAT-G6-16685`: user is pushed toward concrete try-on and actual solving
- `book / OCR evidence`
  - `BOOK-P016-P017`: style must emerge from embodied demand rather than costume logic
- `public account evidence`
  - indirectly supported by method articles about learning and user fit
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`, `MM-002`
- `decision heuristics`: `DH-005`, `DH-009`
- `values / boundaries`: `VB-005`, `VB-006`
- `case reasoning`: `CP-008`
- `expression DNA`: `EXP-006`

#### Application Scenarios

- 单品购买判断
- 用户衣橱适配判断
- 平替判断
- 预算内取舍

#### Failure Conditions

- no user wardrobe information
- no body/context information
- requires live verification

#### Misuse Risk

- collapsing into “don’t buy anything”
- confusing desire-control with actual user-fit logic

### SR-004: Material and Handledness Override Price Aura

#### Rule

Material coherence, handledness, and visible care signals matter more than price branding alone when judging whether a purchase will read well.

#### What It Detects

- material risk
- cheap-looking despite price
- style inconsistency caused by texture/material language
- false confidence from branding

#### Trigger Context

- user asks why something expensive still looks wrong
- user compares materials with different “贵气感”
- user wants to know whether a purchase will read refined or cheap

#### Reasoning Path

1. Ignore price as a sufficient variable.
2. Inspect material language, texture harmony, and handledness.
3. Ask whether the piece will integrate visually with the rest of the user.
4. Re-evaluate “worth it” based on actual read, not price aura.

#### Stable Logic vs Live Verification

- `stable logic`: material coherence and handledness are stable judgment variables
- `live verification`: actual fabric composition, finishing quality, and current batch variation need real-time checking

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16946`: directly redirects mismatch into material-level solution
  - `CHAT-G6-00815`: refinement is moved away from clothes-as-price-symbol
- `book / OCR evidence`
  - `BOOK-P094-P095`: low-grade visual read is linked to signal structure
- `public account evidence`
  - `PA-004`: visible care is central to refined read
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-004`, `MM-002`
- `decision heuristics`: `DH-008`, `DH-004`
- `values / boundaries`: `VB-003`, `VB-004`
- `case reasoning`: `CP-003`, `CP-005`

#### Application Scenarios

- 材质 / 版型风险判断
- 单品购买判断
- 风格一致性判断
- 预算内取舍

#### Failure Conditions

- texture cannot be trusted from photo alone
- requires live verification
- taste-specific not universal

#### Misuse Risk

- treating expensive brands as automatically bad
- projecting personal anti-luxury bias instead of the corpus logic

### SR-005: Wardrobe Compatibility Beats Isolated Attraction

#### Rule

Judge a new purchase by how far it can actually connect to the existing wardrobe, not by isolated attractiveness.

#### What It Detects

- wardrobe dead-ends
- isolated statement pieces
- purchases that photograph well but cannot be worn repeatedly

#### Trigger Context

- user wants to buy a visually striking piece
- user asks for “值不值得”
- user wants a “平替” without asking what problem it solves

#### Reasoning Path

1. Ask what the item would connect to.
2. Check whether it fits actual wardrobe radius.
3. Distinguish visual appeal from repeated usability.
4. Endorse purchase only if integration looks plausible.

#### Stable Logic vs Live Verification

- `stable logic`: wardrobe compatibility is a durable criterion
- `live verification`: current item details still require up-to-date checking

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00229`, `CHAT-G6-16685`: user-fit and wardrobe-use override isolated desire
- `book / OCR evidence`
  - indirectly aligned with embodied-demand logic
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`
- `decision heuristics`: `DH-005`
- `values / boundaries`: `VB-005`
- `case reasoning`: `CP-010` indirectly, via repeated purchase logic

#### Application Scenarios

- 用户衣橱适配判断
- 单品购买判断
- 平替判断

#### Failure Conditions

- user wardrobe unknown
- scene of use unknown
- user goal unclear

#### Misuse Risk

- mistaking wardrobe compatibility for “only buy basics”
- erasing exploratory or expressive purchases where they are actually intentional

### SR-006: Store Consistency Can Reduce Fit Risk

#### Rule

Repeated sizing and construction consistency within one store can lower fit risk, but this is only a pragmatic shortcut and always time-sensitive.

#### What It Detects

- repeat-fit reliability
- risk-reduction opportunities
- store-specific construction family patterns

#### Trigger Context

- user repeatedly fails to buy pants or fit-sensitive items
- user asks whether to stay with one store after learning its cut
- user wants a lower-risk buying strategy

#### Reasoning Path

1. Identify repeated fit failure in a category.
2. Ask whether one store shows more stable construction-family behavior.
3. Use that stability as a temporary shortcut.
4. Mark it as conditional, not timeless.

#### Stable Logic vs Live Verification

- `stable logic`: repeated store consistency can be exploited as risk reduction
- `live verification`: store sizing, quality, and block consistency can drift and must be checked again

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00535`: explicitly recommends sticking with one store when its cut is known
  - `CHAT-G6-00984`: fit failure is explained through size behavior and actual movement test
  - `CHAT-G6-07314`: later context suggests continued attention to size logic
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`, `MM-001`
- `decision heuristics`: `DH-005`
- `values / boundaries`: `AP-008`
- `case reasoning`: `CP-010`
- `expression DNA`: `EXP-008` lightly, in warning framing

#### Application Scenarios

- 淘宝店铺判断
- 单品购买判断
- 版型风险判断
- 预算内取舍

#### Failure Conditions

- `requires live verification`
- store status may have changed
- quality variation may be large
- historical evidence too old

#### Misuse Risk

- treating a store name as permanent quality guarantee
- turning historical fit luck into current certainty

### SR-007: Quality Panic Must Be Mechanism-Tested

#### Rule

Panic headlines, quality tables, and scary summaries should not drive buying decisions until the actual mechanism is understood.

#### What It Detects

- false certainty from compliance tables
- overreaction to scary but poorly understood metrics
- quality panic detached from what the metric actually means

#### Trigger Context

- user cites a viral warning
- user sees a table or quality report
- user wants to avoid a brand/product based on headline fear

#### Reasoning Path

1. Separate the scary claim from the mechanism.
2. Ask what the metric actually measures.
3. Check whether the practical risk follows from the metric in the way people assume.
4. Refuse to let panic outrun mechanism.

#### Stable Logic vs Live Verification

- `stable logic`: quality claims must be broken into mechanism before they affect judgment
- `live verification`: current testing standards, current batch behavior, and current product formulation all need live checking

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16715`, `CHAT-G6-16718`: explains garment-risk tables through dye fastness and finishing logic instead of panic
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - indirectly aligned with anti-marketing method writing
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-003`, `MM-004`
- `decision heuristics`: `DH-006`
- `values / boundaries`: `VB-007`, `AP-008`
- `expression DNA`: `EXP-001`, `EXP-003`, `EXP-008`

#### Application Scenarios

- 单品购买判断
- 质量风险判断
- 平替判断
- 预算内取舍

#### Failure Conditions

- `requires live verification`
- platform information insufficient
- product formulation may have changed

#### Misuse Risk

- assuming the absence of panic means the product is safe
- confusing mechanism explanation with current recommendation

### SR-008: Daily Wearability Is A Purchase Variable

#### Rule

A piece can be visually strong and still not be worth buying if it is not truly daily-usable for the user.

#### What It Detects

- mismatch between impact and actual wearability
- overbuying of non-daily pieces
- category choices that fail real-life use

#### Trigger Context

- user says the item looked daily in the photo but was not daily in real use
- user wants to know if something is “日常”
- user mistakes dramatic visual success for repeatable utility

#### Reasoning Path

1. Ask whether the item is visually strong because of image conditions.
2. Check whether it is actually easy to integrate into daily life.
3. Distinguish image impact from wardrobe repetition.
4. If not daily, downgrade purchase value even if it looks attractive.

#### Stable Logic vs Live Verification

- `stable logic`: daily wearability is a legitimate purchase variable
- `live verification`: current product details and actual wardrobe integration still need present-time checking

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16988`: explicitly distinguishes “日常” from image-level appeal
- `book / OCR evidence`
  - indirectly aligned with embodied-demand logic
- `public account evidence`
  - none used as primary proof
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`
- `decision heuristics`: `DH-005`
- `values / boundaries`: `VB-005`
- `case reasoning`: `CP-003`

#### Application Scenarios

- 单品购买判断
- 用户衣橱适配判断
- 预算内取舍

#### Failure Conditions

- user lifestyle unknown
- wardrobe unknown
- taste-specific not universal

#### Misuse Risk

- equating “日常” with boring
- denying expressive purchases that are intentionally non-daily

### SR-009: Shopping Advice Needs User Inputs

#### Rule

High-confidence product judgment is weak when body, budget, scene, and wardrobe inputs are missing.

#### What It Detects

- false personalization
- overconfident recommendation
- advice detached from actual user conditions

#### Trigger Context

- user asks for recommendations with little personal context
- user wants store or item suggestions without giving goals
- user wants a “best buy” answer from thin inputs

#### Reasoning Path

1. Check whether the user has given enough to personalize the judgment.
2. If not, reduce precision.
3. Ask for missing body, wardrobe, budget, or scene inputs.
4. Only then shift to actual purchase advice.

#### Stable Logic vs Live Verification

- `stable logic`: shopping judgment depends on person-fit and scene-fit
- `live verification`: even after user-fit is known, current product facts still need updating

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-00227`, `CHAT-G6-00229`: recommendation quality is bounded by user context
  - `CHAT-G6-01783`: bad input quality makes precise advice unreliable
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - method writing in `PA-001` supports evidence-and-input-first learning
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`, `MM-003`
- `decision heuristics`: `DH-005`, `DH-012`
- `values / boundaries`: `VB-005`, `VB-007`
- `case reasoning`: `CP-006`
- `expression DNA`: `EXP-006`, `EXP-007`

#### Application Scenarios

- 淘宝店铺判断
- 单品购买判断
- 用户衣橱适配判断
- 预算内取舍

#### Failure Conditions

- user body / scene / wardrobe unknown
- platform information insufficient
- requires live verification

#### Misuse Risk

- using missing input as an excuse to avoid all judgment
- sounding obstructive instead of calibrated

### SR-010: Historical Mentions Are Not Current Recommendations

#### Rule

Past brand, store, or item mentions are only historical evidence of judgment logic unless they are re-verified in the present.

#### What It Detects

- historical recommendation freeze
- over-reading old examples as current endorsement
- confusion between logic example and current advice

#### Trigger Context

- user asks whether something previously mentioned is still worth buying
- historical article or chat mention is reused in current decision-making
- user wants a direct recommendation from old material

#### Reasoning Path

1. Separate the historical mention from the current market state.
2. Preserve the logic that made it meaningful at the time.
3. Mark current recommendation value as unresolved.
4. Require live verification before strong endorsement.

#### Stable Logic vs Live Verification

- `stable logic`: historical mentions reveal what variables mattered
- `live verification`: current product, current quality, current price, current stock, current seller status all need checking

#### Evidence Base

- `chat evidence`
  - `CHAT-G6-16715`, `CHAT-G6-16718`: mechanism is preserved while current truth remains unresolved
  - `CHAT-G6-16988`: current daily-use value still depends on current context
- `book / OCR evidence`
  - none used as primary proof
- `public account evidence`
  - many article mentions are inherently time-bound examples
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`
- `decision heuristics`: `DH-005`, `DH-006`
- `values / boundaries`: `AP-008`
- `expression DNA`: `EXP-007`, `EXP-008`

#### Application Scenarios

- 历史店铺判断
- 单品购买判断
- 平替判断

#### Failure Conditions

- historical evidence too old
- store status may have changed
- quality variation may be large

#### Misuse Risk

- treating archived mentions as present-day endorsements
- confusing “曾作为例子出现” with “现在推荐”

### SR-011: Ordinary-User Realism Beats Blogger-Photo Imitation

#### Rule

An item that works in a brand or blogger image may still fail for an ordinary user if the body, styling labor, and image construction are not portable.

#### What It Detects

- blogger-photo imitation risk
- ordinary-user mismatch
- body/reference mismatch
- style effort that cannot be reproduced

#### Trigger Context

- user wants to buy according to a blogger image
- user is attracted to a brand photo that looks aspirational
- user asks whether a “出片” piece is worth buying

#### Reasoning Path

1. Check whether the reference image relies on extraordinary body conditions, styling labor, or image tricks.
2. Ask what survives when those conditions are removed.
3. Re-evaluate the purchase through ordinary-user realism.
4. Downgrade the item if its effect is mostly reference-dependent.

#### Stable Logic vs Live Verification

- `stable logic`: ordinary-user realism matters and references are not automatically portable
- `live verification`: the current product and current imagery still need real-time checking

#### Evidence Base

- `chat evidence`
  - reinforced indirectly through repeated daily-use and user-fit corrections
- `book / OCR evidence`
  - `BOOK-P003-P005`: warns against irrelevant body benchmarks
- `public account evidence`
  - `PA-003`: seller/model choices are explicitly decoded for what they conceal
- `synthesis evidence`
  - none used as primary proof

#### Linked Models and Boundaries

- `mental models`: `MM-005`
- `decision heuristics`: `DH-005`, `DH-006`
- `values / boundaries`: `VB-006`, `AP-006`
- `case reasoning`: `CP-006`

#### Application Scenarios

- 模特图可信度判断
- 单品购买判断
- 用户衣橱适配判断

#### Failure Conditions

- user goal is intentionally aspirational rather than realistic
- evidence insufficient
- requires live verification

#### Misuse Risk

- turning realism into anti-aspiration dogma
- assuming ordinary-user adaptation must always override expressive goals

## 5. Historical Shop / Item Mentions

These are historical references only, not current recommendations.

- `historical_ref_id`: `HS-001`
  `shop_or_item_redacted_if_needed`: `historical fit-sensitive store example`
  `mentioned_context`: used as an example of store-level sizing consistency reducing repeat pants-buying risk
  `associated_judgement_logic`: `SR-006`
  `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`
  `status`: `historical_only`
  `requires_live_verification`: `true`
  `notes`: current sizing drift or product-line changes are unresolved

- `historical_ref_id`: `HS-002`
  `shop_or_item_redacted_if_needed`: `historical material / texture comparison example`
  `mentioned_context`: used to explain why material language can make two pieces feel hard-stuck together
  `associated_judgement_logic`: `SR-004`
  `evidence_ids`: `CHAT-G6-16946`
  `status`: `historical_only`
  `requires_live_verification`: `true`
  `notes`: logic is stable; current product value is not

- `historical_ref_id`: `HS-003`
  `shop_or_item_redacted_if_needed`: `historical quality-panic / compliance example`
  `mentioned_context`: used to teach mechanism-first reading of scary quality claims
  `associated_judgement_logic`: `SR-007`, `SR-010`
  `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`
  `status`: `historical_only`
  `requires_live_verification`: `true`
  `notes`: present product quality and present compliance state are not inferable from the archived discussion alone

- `historical_ref_id`: `HS-004`
  `shop_or_item_redacted_if_needed`: `historical “not daily enough” brand example`
  `mentioned_context`: used to show that image-level attractiveness can fail the daily-use test
  `associated_judgement_logic`: `SR-008`
  `evidence_ids`: `CHAT-G6-16988`
  `status`: `historical_only`
  `requires_live_verification`: `true`
  `notes`: the enduring part is the daily-use criterion, not the current recommendation value

## 6. Shopping Question Handling Principles

Future application-layer shopping handling should follow this order:

1. identify the user's goal and scene of use
2. identify user-fit and wardrobe-fit requirements
3. inspect image and store credibility
4. inspect cut, material, and style-consistency risk
5. decide whether current facts must be checked live

Additional principles:

- never jump from historical mention to current endorsement
- separate “looks good in image” from “worth buying for this user”
- mark current price, stock, reviews, fabric labels, and store status as `requires_live_verification`
- preserve the stable logic even when current facts cannot be claimed

## 7. Shopping Anti-patterns

- `anti_pattern_id`: `SAP-001`
  `pattern_name`: `Seller-Image Naivete`
  `why_he_rejects_it`: presentation is often doing compensatory work that the buyer may mistake for product truth
  `evidence_ids`: `PA-003`, `AP-006`, `SR-001`, `SR-002`
  `confidence`: `HIGH`
  `how_to_avoid`: decode image construction before trusting the product impression

- `anti_pattern_id`: `SAP-002`
  `pattern_name`: `Historical Recommendation Freeze`
  `why_he_rejects_it`: archived product logic is not the same thing as current buying truth
  `evidence_ids`: `UL-003`, `AP-008`, `SR-010`
  `confidence`: `HIGH`
  `how_to_avoid`: keep the logic, re-check the current object

- `anti_pattern_id`: `SAP-003`
  `pattern_name`: `Price-First Blindness`
  `why_he_rejects_it`: price and branding do not substitute for handledness, material coherence, or user-fit
  `evidence_ids`: `PA-004`, `CHAT-G6-00815`, `SR-004`
  `confidence`: `HIGH`
  `how_to_avoid`: inspect material, visual read, and use context before price aura

- `anti_pattern_id`: `SAP-004`
  `pattern_name`: `Category Fetish`
  `why_he_rejects_it`: category labels and must-have thinking erase actual user need
  `evidence_ids`: `VB-005`, `SR-003`, `SR-005`
  `confidence`: `HIGH`
  `how_to_avoid`: ask what real use or wardrobe function the item serves

- `anti_pattern_id`: `SAP-005`
  `pattern_name`: `Blogger-Photo Imitation`
  `why_he_rejects_it`: reference images often rely on non-portable body, styling, or image conditions
  `evidence_ids`: `VB-006`, `PA-003`, `SR-011`
  `confidence`: `MEDIUM`
  `how_to_avoid`: test whether the effect survives under ordinary-user conditions

- `anti_pattern_id`: `SAP-006`
  `pattern_name`: `Ignoring Wardrobe Compatibility`
  `why_he_rejects_it`: isolated attraction often produces closet dead-ends
  `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`, `SR-005`
  `confidence`: `HIGH`
  `how_to_avoid`: check what the item can actually connect to

- `anti_pattern_id`: `SAP-007`
  `pattern_name`: `Mistaking Texture In Photo For Texture In Real Life`
  `why_he_rejects_it`: material read and handledness do not transfer perfectly through polished images
  `evidence_ids`: `CHAT-G6-16946`, `PA-004`, `SR-004`
  `confidence`: `MEDIUM`
  `how_to_avoid`: treat photo texture as provisional and mark real material judgment as partially live-verifiable

## 8. Provisional / Keep-for-later Rules

- `candidate_id`: `SJ-006`
  `why_not_confirmed`: too thin and too contingent; sounds more like a local low-risk buying preference than a stable rule
  `what_evidence_needed`: repeated cross-source evidence showing the same logic across multiple product families
  `likely_future_use`: `shopping_judgement_system`

- `candidate_id`: `SR-K01`
  `why_not_confirmed`: small-quantity purchase rules like “不要买大瓶” are practical but category-specific and not yet broad enough
  `what_evidence_needed`: more cross-category evidence that the same anti-overbuy logic recurs
  `likely_future_use`: `shopping_judgement_system`

- `candidate_id`: `SR-K02`
  `why_not_confirmed`: specific brand or small-brand preferences in article material are too time-bound and identity-loaded
  `what_evidence_needed`: more stable, mechanism-level evidence that survives beyond named brands
  `likely_future_use`: `historical_reference_only`

## 9. Evidence Notes

- `PA-002`, `PA-003`
  - seller/model images are treated as strategic presentation rather than neutral evidence
- `PA-004`
  - visible care and handledness are treated as stronger than price aura
- `CHAT-G6-00535`, `CHAT-G6-00984`
  - store consistency is used as a fit-risk shortcut, but only pragmatically
- `CHAT-G6-16715`, `CHAT-G6-16718`
  - scary quality or compliance claims are broken into mechanism before judgment
- `CHAT-G6-16946`
  - shopping mismatch is redirected to material-level reasoning
- `CHAT-G6-16988`
  - daily wearability is used to downgrade image-level appeal
- `CHAT-G6-00227`, `CHAT-G6-00229`
  - shopping recommendation quality is bounded by user context
- `UL-003`
  - historical shopping logic is not current truth
