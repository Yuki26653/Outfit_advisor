# Authorized Styling Advisor Demo

This directory contains a **local Gradio prototype**, not a production app.

The current version can run a full three-layer pipeline:

- image upload
- real vision observation
- real reasoning notes
- real final response

When the environment is not ready, it does **not** pretend to be real mode. The UI shows exactly which layers are using real calls, mock mode, or mock fallback.

## What This Prototype Is For

Use this demo to validate:

- image upload flow
- runtime reference routing
- vision observation JSON quality
- reasoning-layer use of observation JSON and runtime reference IDs
- final response style and uncertainty behavior
- shopping live-verification boundaries
- body-sensitive language boundaries

## What This Prototype Is Not

This is not:

- a finished app
- a production UI
- a real-time shopping assistant
- a current product recommender
- a web-search or file-search tool

## Files

- `gradio_app.py`
  - local Gradio interface and end-to-end analysis chain
- `prompts.py`
  - prompt builders for vision observation, reasoning, and final response
- `reference_loader.py`
  - local routing for runtime reference loading
- `vision_client.py`
  - optional real Responses API client for vision observation
- `reasoning_client.py`
  - optional real Responses API client for reasoning notes
- `final_response_client.py`
  - optional real Responses API client for final response
- `.env.example`
  - example environment variables

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install gradio pillow python-dotenv openai
```

## Run

```bash
cd /Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/demo
source .venv/bin/activate
python gradio_app.py
```

The app will try:

- `http://127.0.0.1:7860`
- then `http://127.0.0.1:7861` if `7860` is busy

Then open the local Gradio URL shown in the terminal.

## Mock vs Real Mode

By default, the demo is safest in mock mode.

To enable the real pipeline:

```bash
cp .env.example .env
```

Then edit `.env`:

```bash
OPENAI_API_KEY=your_real_key_here
OPENAI_MODEL=gpt-5.4
USE_MOCK_MODEL=false
```

## How To Confirm You Are In Real Mode

After opening the UI, look at the **Runtime mode / status** panel first.

It will show:

- `USE_MOCK_MODEL`
- `OPENAI_MODEL`
- `vision layer: real/mock/mock_fallback`
- `reasoning layer: real/mock/mock_fallback`
- `final response layer: real/mock/mock_fallback`

You should only treat the run as full real mode when all three layers say:

- `vision layer: real`
- `reasoning layer: real`
- `final response layer: real`

If the API key is missing or `USE_MOCK_MODEL=true`, the UI should say so explicitly.

## How To Read The Output Areas

The UI keeps five output areas:

- `Runtime mode / status`
  - shows whether each layer is real, mock, or mock fallback
- `Vision observations`
  - observation JSON as plain text
- `Reasoning notes`
  - reasoning JSON as plain text
- `Styling response`
  - user-facing Chinese answer
- `Loaded references`
  - the reference files actually loaded for this query
- `Uncertainty / live verification notes`
  - the short uncertainty gate and shopping verification boundary

## How To Judge Whether An E2E Run Passed

For a good end-to-end run:

- the vision layer should return valid JSON
- the reasoning layer should use `salient_visual_relationships`
- the final response should answer the question directly
- the final response should not impersonate the blogger
- the final response should not invent current product/shop facts
- the final response should not over-expand uncertainty
- shopping questions should clearly preserve `requires_live_verification`

## Important Shopping Boundary

Historical shopping logic is allowed.

Current shopping facts are not.

That means:

- current price
- stock
- review trend
- seller status
- availability
- current quality drift

must all remain outside the demo unless a future live-verification layer is added.
