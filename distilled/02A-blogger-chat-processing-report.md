# Blogger Chat Processing Report

This report documents how the full blogger-only chat corpus was imported and indexed for Phase 2A.

## Raw Counts

- Raw export messages: `17036`
- Manifest-declared message count: `17036`
- Manifest voice transcribed count: `612`
- Blogger messages imported into corpus: `5618`
- Non-blogger messages excluded from standalone corpus: `11418`

## Blogger Matching Rules

- Primary match by approved speaker labels: `eno（闲聊扯淡用这个号）`, `eno（认真说事用这个号）`, `eno`
- Confirmed technical account variants matched by `sender_username`: `eno-one`, `wxid_lwe1yy64b8bj11`
- In this export, the visible blogger label is overwhelmingly `eno`; the technical usernames capture the two known underlying accounts

## Voice Transcript Inclusion Rules

- All blogger turns carrying a `voice` payload were imported and classified as `voice_transcript`
- Voice turns with transcript text retain that text in `raw_text_redacted`
- Voice turns lacking transcript text would still remain in the corpus as voice records with preserved context

## How Context Was Retained

- Each blogger turn keeps up to three preceding and three following redacted context summaries when available
- Reply previews and quote summaries are preserved in `reply_or_quote_summary`
- Image, forward, and link presence are preserved through `source_type`, `notes`, and context summaries
- Group member content is not treated as evidence; it is retained only as redacted context

## Messages Excluded Or De-Prioritized

- All non-blogger member turns were excluded from the standalone blogger corpus
- System / join / wrapper messages were not promoted into standalone blogger evidence unless part of a blogger turn context window
- No qualifying blogger message was intentionally dropped from the full corpus
- Some blogger turns are tagged only as `administrative / logistics`; they remain for completeness but should be low priority during formal distillation

## Possible Error Sources

- Speaker attribution depends on export fields; unseen nickname variants would require a later patch pass
- Topic tags are heuristic keyword labels and may over-tag or under-tag some messages
- `possible_object_types` are retrieval hints, not final ontology decisions
- Context windows are proximity-based and may include loosely related neighboring turns
- `chat.html` was used as a sanity-check source for export metadata and rendering structure; `messages.json` remained the primary structured source

## How Formal Distillation Should Use This Corpus

- Use the full JSONL as the canonical Phase 2A blogger-only chat evidence pool
- Use the Markdown file for fast human scanning and manual batching
- Use topic tags to batch-read by theme instead of raw chronology alone
- Use `reply_or_quote_summary` and context arrays to reconstruct local diagnostic situations when extracting `case_reasoning_pattern` and `uncertainty_rule`
- Cross-check strong chat evidence against book / article materials before upgrading any claim into `mental_model` or system-level conclusion

## Relationship To The Earlier 90-Item Preview

- The earlier 90-item file was only a preview / seed set
- The current rebuild upgrades Phase 2A into a complete blogger-only chat corpus and complete evidence index
- Future distillation work should treat the preview as superseded by this full import