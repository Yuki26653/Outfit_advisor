# Runtime Reference: Shopping Judgement System

This file is for shopping logic.

It is not:

- a shop list
- a current recommendation list
- a live buying guide

Historical mentions are historical evidence only.
Current product or shop judgments require live verification where noted.

## Rules

### SR-001: Seller Images Are Constructed Evidence

- `shopping_rule_id`: `SR-001`
- `rule_name`: `Seller Images Are Constructed Evidence`
- `rule`: Treat seller and model images as designed evidence that may conceal product weakness rather than as neutral truth.
- `what_it_detects`:
  - image manipulation
  - styling compensation
  - credibility risk
- `trigger_context`:
  - “这家店怎么样”
  - model-photo trust questions
  - photo-only purchase desire
- `reasoning_path`:
  - inspect how the image is made
  - ask what may be hidden or compensated for
  - only then move to user-fit and item-fit
- `stable_logic`: seller images are diagnostic, not neutral
- `live_verification`: current listing state, actual fabric, actual quality, current reviews, current seller behavior
- `linked_models_boundaries`: `MM-003`, `MM-005`, `AP-006`, `VB-006`
- `failure_conditions`: `only one polished image`, `platform information insufficient`
- `misuse_risk`: cynical assumption that every seller image is fake
- `evidence_ids`: `PA-002`, `PA-003`, `CHAT-G6-16715`, `CHAT-G6-16718`
- `confidence`: `HIGH`

### SR-002: Specific Image Tricks Signal Specific Risks

- `shopping_rule_id`: `SR-002`
- `rule_name`: `Specific Image Tricks Signal Specific Risks`
- `rule`: Recurring image tricks often point to concrete silhouette, credibility, or portability risks.
- `what_it_detects`:
  - cropped-feet concealment
  - mirror/lens distortion
  - prop-based compensation
  - model substitution risk
- `trigger_context`:
  - seller image review
  - “why doesn’t the item look like the photo”
- `reasoning_path`:
  - identify the recurring cue
  - infer what risk the cue may be masking
  - test whether the effect survives on an ordinary user
- `stable_logic`: specific cues can be useful warning signs
- `live_verification`: current listing, actual user try-on, current seller consistency
- `linked_models_boundaries`: `MM-003`, `AP-006`
- `failure_conditions`: `single low-information image`
- `misuse_risk`: treating a cue as absolute proof
- `evidence_ids`: `PA-003`, `SJ-001`, `SJ-002`, `SJ-003`
- `confidence`: `HIGH`

### SR-003: Looks Good Is Not Yet Worth Buying

- `shopping_rule_id`: `SR-003`
- `rule_name`: `Looks Good Is Not Yet Worth Buying`
- `rule`: A good-looking item is not worth buying until it passes user-fit, wardrobe-fit, and scene-of-use checks.
- `what_it_detects`:
  - attraction without use logic
  - image-level appeal without fit
- `trigger_context`:
  - “值不值得买”
  - attractive single-item questions
- `reasoning_path`:
  - separate visual appeal from purchase justification
  - test body fit, wardrobe role, scene of use
  - downgrade if attraction is isolated
- `stable_logic`: user-fit and wardrobe-fit outrank isolated appeal
- `live_verification`: current price, listing state, user try-on
- `linked_models_boundaries`: `MM-005`, `MM-002`, `VB-005`, `VB-006`
- `failure_conditions`: `missing user context`, `missing wardrobe context`
- `misuse_risk`: overly anti-desire framing
- `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`, `SJ-005`, `MM-005`
- `confidence`: `HIGH`

### SR-004: Material and Handledness Override Price Aura

- `shopping_rule_id`: `SR-004`
- `rule_name`: `Material and Handledness Override Price Aura`
- `rule`: Material coherence, handledness, and visible care matter more than price or branding alone.
- `what_it_detects`:
  - material risk
  - cheap-looking read despite spending
  - fake refinement
- `trigger_context`:
  - “为什么不高级”
  - fabric/texture quality questions
- `reasoning_path`:
  - inspect material language and handling read
  - separate visual care from price aura
  - decide whether the issue is material, finish, or expectation
- `stable_logic`: refinement is not guaranteed by price
- `live_verification`: actual fabric truth, current make, current quality
- `linked_models_boundaries`: `MM-002`, `MM-004`, `VB-003`, `VB-004`
- `failure_conditions`: `photo quality too low`
- `misuse_risk`: turning this into anti-spending dogma
- `evidence_ids`: `PA-004`, `CHAT-G6-16946`, `CHAT-G6-00815`
- `confidence`: `HIGH`

### SR-005: Wardrobe Compatibility Beats Isolated Attraction

- `shopping_rule_id`: `SR-005`
- `rule_name`: `Wardrobe Compatibility Beats Isolated Attraction`
- `rule`: Judge a purchase by how far it can connect to the existing wardrobe, not by isolated attractiveness.
- `what_it_detects`:
  - closet dead-end risk
  - one-off attraction purchases
- `trigger_context`:
  - “先买回去再说”
  - item-love without pairing plan
- `reasoning_path`:
  - ask what this item can connect to
  - test repeatable pairings
  - downgrade if it has no real wardrobe bridge
- `stable_logic`: compatibility is a core purchase variable
- `live_verification`: none for logic; current item specifics may still need checking
- `linked_models_boundaries`: `MM-005`, `VB-005`
- `failure_conditions`: `wardrobe context missing`
- `misuse_risk`: over-conservative wardrobe planning
- `evidence_ids`: `CHAT-G6-00229`, `CHAT-G6-16685`, `CHAT-G6-00905`, `CHAT-G6-00906`
- `confidence`: `HIGH`

### SR-006: Store Consistency Can Reduce Fit Risk

- `shopping_rule_id`: `SR-006`
- `rule_name`: `Store Consistency Can Reduce Fit Risk`
- `rule`: Repeated sizing and construction consistency within one store can reduce risk, but it is never timeless truth.
- `what_it_detects`:
  - conditional store reliability
  - repeat-fit shortcut
- `trigger_context`:
  - repeated purchase from same store
  - “能不能闭眼买”
- `reasoning_path`:
  - inspect whether repeated success came from a stable construction family
  - use that only as a pragmatic shortcut
  - keep time sensitivity explicit
- `stable_logic`: consistency can reduce risk
- `live_verification`: whether that consistency still holds now
- `linked_models_boundaries`: `MM-005`, `MM-001`, `AP-008`
- `failure_conditions`: `store drift`, `new product family`, `current listing unknown`
- `misuse_risk`: turning shortcut into permanent store trust
- `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`, `CHAT-G6-07314`
- `confidence`: `MEDIUM`
- `requires_live_verification`: `true`

### SR-007: Quality Panic Must Be Mechanism-Tested

- `shopping_rule_id`: `SR-007`
- `rule_name`: `Quality Panic Must Be Mechanism-Tested`
- `rule`: Headlines, compliance tables, and scary summaries should not drive purchase behavior until their actual mechanism is understood.
- `what_it_detects`:
  - panic claim dependence
  - mechanism-free shopping fear
- `trigger_context`:
  - compliance scare
  - “这个不能买了吧” questions
- `reasoning_path`:
  - break scary claim into mechanism
  - identify what the risk actually is
  - separate stable logic from current factual verification
- `stable_logic`: mechanism first, panic second
- `live_verification`: current spec, current compliance, current labeling, current QC
- `linked_models_boundaries`: `MM-003`, `MM-004`, `VB-007`, `AP-008`
- `failure_conditions`: `current facts unresolved`
- `misuse_risk`: false reassurance when live proof is absent
- `evidence_ids`: `CHAT-G6-16715`, `CHAT-G6-16718`, `SJ-008`
- `confidence`: `HIGH`

### SR-008: Daily Wearability Is A Purchase Variable

- `shopping_rule_id`: `SR-008`
- `rule_name`: `Daily Wearability Is A Purchase Variable`
- `rule`: A piece can be visually strong but still not worth buying if it is not truly daily-usable for the user.
- `what_it_detects`:
  - image-level appeal without repeatable use
  - “出片” overreach
- `trigger_context`:
  - aspirational item questions
  - “值不值得买” with unclear scene
- `reasoning_path`:
  - separate editorial attractiveness from repeatable wear
  - ask how often and where the piece will actually be used
- `stable_logic`: daily-use is a real purchase variable
- `live_verification`: current listing not needed for the logic, but may matter for the object itself
- `linked_models_boundaries`: `MM-005`, `VB-005`
- `failure_conditions`: `occasion unclear`
- `misuse_risk`: anti-expressive overcorrection
- `evidence_ids`: `CHAT-G6-16988`, `VB-005`
- `confidence`: `HIGH`

### SR-009: Shopping Advice Needs User Inputs

- `shopping_rule_id`: `SR-009`
- `rule_name`: `Shopping Advice Needs User Inputs`
- `rule`: High-confidence product judgment is weak when body, budget, scene, and wardrobe inputs are missing.
- `what_it_detects`:
  - under-specified shopping request
  - fake personalization risk
- `trigger_context`:
  - “帮我推荐 / 值不值得买” with little context
- `reasoning_path`:
  - identify which missing input would change the answer
  - ask only for the decisive variables
  - give directional logic if possible, not fake precision
- `stable_logic`: personalization depends on user inputs
- `live_verification`: current product facts may also be needed
- `linked_models_boundaries`: `MM-003`, `MM-005`, `VB-007`
- `failure_conditions`: `user context absent`
- `misuse_risk`: over-asking every time
- `evidence_ids`: `CHAT-G6-00227`, `CHAT-G6-00229`, `CHAT-G6-01783`, `UL-002`
- `confidence`: `HIGH`

### SR-010: Historical Mentions Are Not Current Recommendations

- `shopping_rule_id`: `SR-010`
- `rule_name`: `Historical Mentions Are Not Current Recommendations`
- `rule`: Past store, brand, or item mentions can be used as logic examples, but current recommendation value always needs live verification.
- `what_it_detects`:
  - historical recommendation freeze
  - archive-to-live confusion
- `trigger_context`:
  - “你以前提过这家”
  - old notes treated as current endorsement
- `reasoning_path`:
  - preserve the logic learned from the historical mention
  - refuse to upgrade it into present recommendation truth
- `stable_logic`: the judgment logic may survive
- `live_verification`: current existence, current listing, current quality, current price, current reviews
- `linked_models_boundaries`: `MM-005`, `AP-008`
- `failure_conditions`: `none`
- `misuse_risk`: turning archive into live shopping advice
- `evidence_ids`: `UL-003`, `CHAT-G6-16715`, `CHAT-G6-16718`, `CHAT-G6-16988`
- `confidence`: `HIGH`
- `requires_live_verification`: `true`

### SR-011: Ordinary-User Realism Beats Blogger-Photo Imitation

- `shopping_rule_id`: `SR-011`
- `rule_name`: `Ordinary-User Realism Beats Blogger-Photo Imitation`
- `rule`: An item that works in a brand or blogger image may still fail for an ordinary user if the body, styling labor, and image construction are not portable.
- `what_it_detects`:
  - reference-image imitation risk
  - non-portable aspirational effect
- `trigger_context`:
  - blogger-image copying
  - “出片款” attraction
- `reasoning_path`:
  - inspect what the reference image relies on
  - ask what survives under ordinary-user conditions
  - downgrade if the effect is mostly reference-dependent
- `stable_logic`: reference success is not automatically portable
- `live_verification`: current product still needs current checks
- `linked_models_boundaries`: `MM-005`, `VB-006`, `AP-006`
- `failure_conditions`: `user explicitly wants aspirational performance over realism`
- `misuse_risk`: turning realism into anti-aspiration dogma
- `evidence_ids`: `BOOK-P003-P005`, `PA-003`, `VB-006`
- `confidence`: `MEDIUM`

## Historical Evidence Rule

- historical shop or item mentions are examples of logic only
- they are not current endorsements
- they must not be phrased as “buy this now”
