# Runtime Reference: Case Reasoning Patterns

Use this file when a new case needs transfer from prior reasoning paths.

## Patterns

### CP-001: Surface Body Complaint -> Hidden Body/Clothing Mechanism

- `pattern_id`: `CP-001`
- `pattern_name`: `Surface Body Complaint -> Hidden Body/Clothing Mechanism`
- `observed_signal`: the user blames one body trait, but the visual issue likely comes from relation, exposure, line, or construction
- `rejected_explanations`:
  - not automatically “肩宽 / 腿粗 / 头大”
  - not direct body-defect framing
- `inferred_root_cause`: body/clothing mechanism hidden behind symptom complaint
- `reasoning_path_summary`:
  - inspect complaint
  - test whether it is causal
  - check relation variables
  - locate more primary mechanism
- `recommendation_logic`: change the mechanism layer first, not the identity label
- `generalized_use`: use for self-diagnosed body complaints; avoid for cases with no visible evidence
- `linked_models_heuristics_boundaries`: `MM-003`, `DH-011`, `VB-001`
- `failure_conditions`: `weak image`, `missing full-body relation`, `body-sensitive context`
- `evidence_ids`: `CHAT-G6-00517`, `CHAT-G6-00598`
- `confidence`: `HIGH`

### CP-002: Height Complaint -> Ratio Diagnosis

- `pattern_id`: `CP-002`
- `pattern_name`: `Height Complaint -> Ratio Diagnosis`
- `observed_signal`: user reports looking short or heavy through height language
- `rejected_explanations`:
  - not just “身高不够”
  - not one-fix “增高” logic
- `inferred_root_cause`: disrupted visual ratio among cut, shoe, hem, and center of gravity
- `reasoning_path_summary`:
  - read ratio cues
  - inspect cut lines and bottom heaviness
  - test whether a ratio repair would solve the complaint
- `recommendation_logic`: change ratio-producing relations before chasing absolute height illusion
- `generalized_use`: use for “显矮 / 头大 / 腿短” complaints; avoid when image geometry is unreliable
- `linked_models_heuristics_boundaries`: `MM-002`, `MM-003`, `DH-003`
- `failure_conditions`: `distorted image`, `cropped legs`, `unknown footwear context`
- `evidence_ids`: `CHAT-G6-00704`, `CHAT-G6-01430`
- `confidence`: `HIGH`

### CP-003: No Catastrophic Piece, But the Whole Is Wrong

- `pattern_id`: `CP-003`
- `pattern_name`: `No Catastrophic Piece, But the Whole Is Wrong`
- `observed_signal`: each item seems survivable alone, but the whole read feels scattered or wrong
- `rejected_explanations`:
  - not necessarily one bad item
  - not solved by random swapping
- `inferred_root_cause`: coherence failure and broken attention hierarchy
- `reasoning_path_summary`:
  - read whole first
  - inspect competing style languages
  - locate where attention scatters
- `recommendation_logic`: repair coherence before detail optimization
- `generalized_use`: use for “没毛病但不对”; avoid when the full look is not visible
- `linked_models_heuristics_boundaries`: `MM-002`, `DH-004`, `VB-001`
- `failure_conditions`: `single-item-only evidence`, `partial outfit`
- `evidence_ids`: `CHAT-G6-00883`, `BOOK-P036-P041`
- `confidence`: `HIGH`

### CP-004: Print Dispersion -> Focal Hierarchy Repair

- `pattern_id`: `CP-004`
- `pattern_name`: `Print Dispersion -> Focal Hierarchy Repair`
- `observed_signal`: prints or dense surface signals scatter attention away from the face and intended focus
- `rejected_explanations`:
  - not simply “碎花不行”
  - not just “颜色问题”
- `inferred_root_cause`: focal hierarchy failure
- `reasoning_path_summary`:
  - locate where attention lands first
  - inspect whether the pattern is dominating the person
  - test compensation paths
- `recommendation_logic`: rebuild focal priority rather than banning the item absolutely
- `generalized_use`: use for print-heavy, detail-heavy, dispersed outfits; avoid universalizing to all maximalism
- `linked_models_heuristics_boundaries`: `MM-002`, `DH-004`, `VB-003`
- `failure_conditions`: `taste-specific not universal`, `photo too unclear`
- `evidence_ids`: `CHAT-G6-16258`, `CHAT-G6-16261`
- `confidence`: `HIGH`

### CP-005: Cheap/Dirty Signal Dominance

- `pattern_id`: `CP-005`
- `pattern_name`: `Cheap/Dirty Signal Dominance`
- `observed_signal`: user says the look feels cheap, messy, or not refined
- `rejected_explanations`:
  - not just “because it’s cheap”
  - not automatically solved by more expensive clothing
- `inferred_root_cause`: one or a few dominant care/material/clarity failures are dragging the whole read down
- `reasoning_path_summary`:
  - locate dominant dirty/cheap signals
  - inspect material read, care traces, visual finish
  - separate mechanism from status language
- `recommendation_logic`: fix dominant read-breakers before chasing abstract refinement
- `generalized_use`: use for “廉价 / 不高级 / 粗糙” complaints; avoid if image quality blocks surface read
- `linked_models_heuristics_boundaries`: `MM-004`, `DH-008`, `VB-004`
- `failure_conditions`: `photo quality too low`
- `evidence_ids`: `CHAT-G6-00815`, `PA-004`
- `confidence`: `HIGH`

### CP-006: Weak Visual Evidence -> Confidence Gate

- `pattern_id`: `CP-006`
- `pattern_name`: `Weak Visual Evidence -> Confidence Gate`
- `observed_signal`: weak image, incomplete framing, or missing context is present, but the user still asks for precise judgment
- `rejected_explanations`:
  - not okay to treat distorted photos as clean evidence
  - not responsible to give high-confidence diagnosis from low-information input
- `inferred_root_cause`: the evidence quality is the current bottleneck
- `reasoning_path_summary`:
  - inspect evidence quality
  - identify what is missing
  - narrow confidence
  - ask for better inputs or give only directional advice
- `recommendation_logic`: improve evidence before deepening diagnosis
- `generalized_use`: use for remote image-based advice; avoid overusing it as a total-avoidance excuse
- `linked_models_heuristics_boundaries`: `MM-003`, `MM-005`, `DH-011`, `DH-012`, `VB-007`
- `failure_conditions`: `user cannot provide further evidence`
- `evidence_ids`: `CHAT-G6-01783`, `CHAT-G6-16686`, `PA-003`
- `confidence`: `HIGH`

### CP-007: Hard Case -> Iterative Fitting and Case Memory

- `pattern_id`: `CP-007`
- `pattern_name`: `Hard Case -> Iterative Fitting and Case Memory`
- `observed_signal`: one-pass diagnosis is not enough
- `rejected_explanations`:
  - not hopeless
  - not solvable by single saved answer
- `inferred_root_cause`: the case needs iteration and comparison
- `reasoning_path_summary`:
  - treat the case as iterative
  - compare against prior cases
  - refine through trial and observation
- `recommendation_logic`: preserve agency and iterative testing
- `generalized_use`: use for stubborn styling problems; avoid if user expects instant universal formula
- `linked_models_heuristics_boundaries`: `MM-001`, `DH-007`, `DH-012`
- `failure_conditions`: `no opportunity to test or compare`
- `evidence_ids`: `CHAT-G6-16156`, `CHAT-G6-16157`, `CHAT-G6-16158`
- `confidence`: `HIGH`

### CP-008: Single Item Seems Fine -> Relation Still Fails

- `pattern_id`: `CP-008`
- `pattern_name`: `Single Item Seems Fine -> Relation Still Fails`
- `observed_signal`: the item is not obviously wrong alone, but fails in this outfit
- `rejected_explanations`:
  - not every failure means bad item
  - not every “good item” belongs everywhere
- `inferred_root_cause`: local relation failure
- `reasoning_path_summary`:
  - check the item alone
  - check what changes when it enters the outfit
  - diagnose relation-specific failure
- `recommendation_logic`: solve context compatibility, not item essence
- `generalized_use`: use for single-item verdict questions; avoid when no outfit context is present
- `linked_models_heuristics_boundaries`: `MM-002`, `DH-009`, `VB-001`
- `failure_conditions`: `no pairing context`
- `evidence_ids`: `CHAT-G6-00906`, `CHAT-G6-00883`
- `confidence`: `HIGH`

### CP-009: Color Complaint -> Clarity Diagnosis

- `pattern_id`: `CP-009`
- `pattern_name`: `Color Complaint -> Clarity Diagnosis`
- `observed_signal`: the user frames the issue as “颜色不对 / 脏 / 不高级”
- `rejected_explanations`:
  - not necessarily the hue family
  - not solved by color labels alone
- `inferred_root_cause`: clarity / contrast / grayness / surface handling issue
- `reasoning_path_summary`:
  - inspect dirty-clean read
  - test contrast and brightness interactions
  - inspect material contribution
- `recommendation_logic`: improve the visible mechanism, not just rename the palette
- `generalized_use`: use for muddy color complaints; avoid if lighting makes the image untrustworthy
- `linked_models_heuristics_boundaries`: `MM-004`, `DH-010`, `VB-003`
- `failure_conditions`: `lighting distortion`, `photo quality too low`
- `evidence_ids`: `CHAT-G6-16362`, `CHAT-G6-16364`, `CHAT-G6-16946`
- `confidence`: `HIGH`

### CP-010: Repeat Purchase Failure -> Construction-Family Shortcut

- `pattern_id`: `CP-010`
- `pattern_name`: `Repeat Purchase Failure -> Construction-Family Shortcut`
- `observed_signal`: the user repeatedly fails in one product family, especially fit-sensitive items
- `rejected_explanations`:
  - not solved by random retry alone
  - not equivalent to timeless store trust
- `inferred_root_cause`: recurring fit-risk pattern needing conditional shortcut
- `reasoning_path_summary`:
  - inspect repeated failure type
  - identify a narrower risk-reduction shortcut
  - keep time sensitivity explicit
- `recommendation_logic`: use pragmatic shortcuts without promoting them to eternal truths
- `generalized_use`: use for repeat purchase-failure scenarios; avoid turning past store success into current certainty
- `linked_models_heuristics_boundaries`: `MM-005`, `DH-005`, `DH-012`, `AP-008`
- `failure_conditions`: `requires_live_verification`, `store drift`
- `evidence_ids`: `CHAT-G6-00535`, `CHAT-G6-00984`, `SR-006`
- `confidence`: `HIGH`
