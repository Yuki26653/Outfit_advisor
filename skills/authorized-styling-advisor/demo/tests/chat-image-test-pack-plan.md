# Chat Image Test Pack Plan

## Purpose

This workflow builds a **manual-review-first** image test pack from real group-chat export data.

It does **not**:

- call the OpenAI API
- automatically send all images to a model
- auto-approve any image for testing

It does:

- scan exported chat images
- connect image candidates to message context and evidence handles when possible
- generate thumbnails
- create a reviewable candidate pack
- require explicit human approval before any image can enter later vision API tests

## Why This Exists

Using real outfit images from the group export is much better than using arbitrary test images.

But the process must stay reviewable and privacy-aware.

So the flow is:

1. scan
2. link
3. thumbnail
4. review
5. manually select
6. manually privacy-check
7. only then allow API testing

## Data Sources

The builder uses these local files:

- `bluebook_group6_export_20260425_011535/messages.json`
- `bluebook_group6_export_20260425_011535/manifest.json`
- `source/chats/blogger_messages_full.jsonl`
- image files under the chat export `assets/images/decoded/`

`chat.html` may still be used later for manual cross-checking, but the builder does not need to parse it by default.

## Manual Flow

1. Run the builder script:

```bash
cd /Users/leihaochen/Downloads/微信聊天记录提取
python3 skills/authorized-styling-advisor/demo/tools/build_chat_image_test_pack.py
```

2. Open the generated candidate review file:

- `skills/authorized-styling-advisor/demo/tests/chat_image_candidates/candidates.md`

3. Review each candidate using:

- thumbnail
- suggested test type
- recommended question
- privacy risk
- linked evidence ID if present
- why the image was selected

4. Manually choose `10–20` candidates.

5. For any image with visible face or higher privacy sensitivity:

- crop if possible
- blur if needed
- or reject the candidate

6. Copy selected candidates into:

- `skills/authorized-styling-advisor/demo/tests/selected-chat-image-tests.jsonl`

starting from the provided template:

- `skills/authorized-styling-advisor/demo/tests/selected-chat-image-tests.jsonl.template`

7. Only set:

- `approved_for_api_test=true`

after:

- privacy is checked
- face blur / crop is done if needed
- the image is actually appropriate for a vision observation test

8. Then, in a later step, run the separate vision test runner against only the approved images.

9. Produce markdown test results for review.

## Selection Principles

### Prioritize

- images adjacent to blogger messages
- images that blogger messages reply to or quote
- cases connected to:
  - case diagnosis
  - proportion / silhouette / fit
  - color / material
  - shopping judgement
- images with clear styling-analysis value

### De-prioritize

- memes / stickers
- screenshots
- pure text graphics
- logistics images
- duplicate low-resolution images
- casual non-outfit images with no analysis value

## Privacy Rules

- never send all exported images directly to any model
- never assume a candidate is API-safe
- review face visibility manually
- review privacy risk manually
- crop or blur before approval when needed
- keep raw private chat context out of candidate summaries

## Files Produced by the Builder

The builder creates:

- `skills/authorized-styling-advisor/demo/tests/chat_image_candidates/thumbs/`
- `skills/authorized-styling-advisor/demo/tests/chat_image_candidates/candidates.jsonl`
- `skills/authorized-styling-advisor/demo/tests/chat_image_candidates/candidates.md`

It also expects humans to later fill:

- `skills/authorized-styling-advisor/demo/tests/selected-chat-image-tests.jsonl`

from:

- `skills/authorized-styling-advisor/demo/tests/selected-chat-image-tests.jsonl.template`

## Output Review Expectations

`candidates.md` should help a person quickly inspect:

- `candidate_id`
- thumbnail
- `suggested_test_type`
- `recommended_question`
- `privacy_risk`
- `why_candidate`
- `linked_evidence_id` when available

It should not dump raw private chat text.

## Next Step

After this planning step:

1. run the builder
2. review `candidates.md`
3. manually select and privacy-check images
4. fill `selected-chat-image-tests.jsonl`
5. only then move to real vision observation tests
