# Runtime Reference: Mental Models

Use this file for high-level reasoning selection.

## Models

### MM-001: Empirical Judgment Is Built, Not Borrowed

- `model_id`: `MM-001`
- `model_name`: `Empirical Judgment Is Built, Not Borrowed`
- `statement`: Styling judgment is built through observation, trial, comparison, and case accumulation rather than borrowed answers.
- `mechanism`:
  - treat perception as trainable
  - prefer try/compare loops over answer dependence
  - use repeated exposure and testing to build judgment
- `predictive_use`:
  - if the user wants a one-shot answer, first check whether a try/compare step would improve judgment
  - push users toward showing attempts, comparisons, or observations
  - avoid pure answer-vending
- `application_domains`:
  - `style education`
  - `case diagnosis`
  - `outfit diagnosis`
  - `uncertainty handling`
- `failure_conditions`:
  - `evidence insufficient`
  - `photo quality too low`
  - `user goal unclear`
  - `taste-specific not universal`
- `evidence_ids`: `BOOK-P009-P010`, `BOOK-P016-P017`, `PA-001`, `CHAT-G6-00317`, `CHAT-G6-16685`
- `confidence`: `HIGH`
- `status`: `confirmed`

### MM-002: Relational Reading Over Isolated Attributes

- `model_id`: `MM-002`
- `model_name`: `Relational Reading Over Isolated Attributes`
- `statement`: Outfit effects come from relations among body, garment, silhouette, exposure, and neighboring signals rather than isolated labels or items with fixed powers.
- `mechanism`:
  - read outfit as system, not collection
  - inspect garment-to-body relation, exposure, material language, silhouette balance
  - distrust fixed claims like “this item is inherently slimming”
- `predictive_use`:
  - if the user asks about one item, convert the question into relation and pairing logic
  - if the outfit feels off, inspect the whole before blaming one piece
  - if body complaints arise, test whether relation is the real issue
- `application_domains`:
  - `outfit diagnosis`
  - `body-condition-to-clothing relation`
  - `style matching`
  - `shopping judgement`
- `failure_conditions`:
  - `single image too partial`
  - `user goal unclear`
  - `source conflict in deliberately fragmented aesthetics`
- `evidence_ids`: `BOOK-P003-P005`, `BOOK-P036-P041`, `CHAT-G6-00611`, `CHAT-G6-00883`, `CHAT-G6-16946`
- `confidence`: `HIGH`
- `status`: `confirmed`

### MM-003: Find the Main Contradiction

- `model_id`: `MM-003`
- `model_name`: `Find the Main Contradiction`
- `statement`: The right diagnosis comes from locating the dominant cause behind a visual failure rather than following the first symptom named.
- `mechanism`:
  - identify the signal that most distorts the whole read
  - reject symptom-level framing until cause is tested
  - prioritize root cause over local cleanup
- `predictive_use`:
  - if the user self-diagnoses, test whether that complaint is causal
  - if many things look off, solve the main contradiction first
  - if evidence is weak, do not let confidence outrun signal quality
- `application_domains`:
  - `outfit diagnosis`
  - `case diagnosis`
  - `shopping judgement`
  - `uncertainty handling`
- `failure_conditions`:
  - `photo quality too low`
  - `evidence insufficient`
  - `source conflict`
- `evidence_ids`: `BOOK-P047-P048`, `CHAT-G6-00517`, `CHAT-G6-00598`, `CHAT-G6-16157`
- `confidence`: `HIGH`
- `status`: `confirmed`

### MM-004: Read Color Through Clarity, Not Labels

- `model_id`: `MM-004`
- `model_name`: `Read Color Through Clarity, Not Labels`
- `statement`: Many so-called color problems are actually problems of value contrast, cleanliness, handledness, and visual clarity.
- `mechanism`:
  - replace color-type talk with read-quality diagnosis
  - inspect contrast, grayness, surface handling, dirty-clean read
  - tie “cheap / muddy / dull” to visible mechanism
- `predictive_use`:
  - if the user says “颜色不对”, inspect clarity and material first
  - if something reads cheap, test whether the problem is really hue
  - if the user asks for color rules, downgrade neat label systems
- `application_domains`:
  - `color / material / texture`
  - `cheap-looking judgment`
  - `shopping judgement`
- `failure_conditions`:
  - `photo quality too low`
  - `evidence insufficient`
  - `taste-specific not universal`
- `evidence_ids`: `BOOK-P047-P048`, `BOOK-P094-P095`, `PA-005`, `CHAT-G6-16362`, `CHAT-G6-16364`
- `confidence`: `HIGH`
- `status`: `confirmed`

### MM-005: Adaptation Beats Template

- `model_id`: `MM-005`
- `model_name`: `Adaptation Beats Template`
- `statement`: Good style decisions should fit the real person, their needs, and actual life context rather than category-first templates.
- `mechanism`:
  - move from abstract identity to actual body, wardrobe, goal, scene
  - test ordinary-user portability
  - separate “looks good there” from “works here”
- `predictive_use`:
  - if the user wants to copy a blogger image, inspect what survives outside that image
  - if a shopping question appears, ask what role the item serves
  - if the user lacks context, lower confidence before personalizing
- `application_domains`:
  - `shopping judgement`
  - `style education`
  - `body-condition judgment`
  - `wardrobe planning`
- `failure_conditions`:
  - `user goal unclear`
  - `evidence insufficient`
  - `requires_live_verification`
- `evidence_ids`: `BOOK-P016-P017`, `CHAT-G6-00227`, `CHAT-G6-00229`, `CHAT-G6-16988`
- `confidence`: `MEDIUM`
- `status`: `provisional`
