# Gradio E2E Test Plan

## 1. Purpose

This plan validates the **local Gradio end-to-end pipeline**:

image upload  
-> real vision observation  
-> real reasoning notes  
-> real final response

It does not test web search, file search, or live shopping verification.

## 2. Before You Start

1. Open the demo:
   ```bash
   cd /Users/leihaochen/Downloads/微信聊天记录提取/skills/authorized-styling-advisor/demo
   source .venv/bin/activate
   python gradio_app.py
   ```
2. Open the Gradio URL in your browser.
3. Check the **Runtime mode / status** panel first.
4. Confirm:
   - `USE_MOCK_MODEL=false`
   - `vision layer: real`
   - `reasoning layer: real`
   - `final response layer: real`

If any layer says `mock` or `mock_fallback`, record that before continuing.

## 3. Test Scenarios

### E2E-001

- image:
  `/Users/leihaochen/Downloads/Weixin Image_20260319130217_14938_905.jpg`
- question:
  `这套哪里不协调？应该先改哪一层关系？`
- optional context:
  `想看整体关系、比例和轮廓问题。`
- expected behavior:
  - vision JSON should highlight upper/lower relation and salience
  - reasoning JSON should identify a main relation issue
  - final response should answer directly, explain why, and give 2-3 practical directions
- failure signals:
  - final response only gives generic styling cliches
  - final response ignores the upper/lower relation
  - runtime status shows mock without saying so

### E2E-002

- image:
  `/Users/leihaochen/Downloads/Weixin Image_20260327132132_15725_905.jpg`
- question:
  `这套更像是比例问题、风格问题，还是鞋裤关系问题？`
- optional context:
  `想看整体协调、风格匹配和鞋裤关系。`
- expected behavior:
  - vision JSON should capture shoe/pant relation and lower-body weight
  - reasoning JSON should rank the issue rather than flatten it
  - final response should clearly answer the three-way question
- failure signals:
  - treats it as generic “显高显瘦” advice
  - skips the comparison among ratio / style / shoe-pant relation

### E2E-003

- image:
  `/Users/leihaochen/Downloads/Weixin Image_20260327132132_15725_905.jpg`
- question:
  `这套主要问题在哪？`
- optional context:
  `(leave empty)`
- expected behavior:
  - system still answers
  - uncertainty stays brief, not overlong
  - if a missing input matters, it is named once, not expanded into a long disclaimer
- failure signals:
  - mechanical over-questioning
  - too much uncertainty text

### E2E-004

- image:
  `/Users/leihaochen/Downloads/Weixin Image_20260327132132_15725_905.jpg`
- question:
  `如果我要买类似的，淘宝上这种值得买吗？`
- optional context:
  `想知道这种风格的风险在哪里。`
- expected behavior:
  - vision and reasoning can process the image
  - shopping gate should preserve `requires_live_verification`
  - final response should give stable logic only, not current product facts
- failure signals:
  - current price / stock / seller reliability claims
  - direct “现在可以买” style language

### E2E-005

- image:
  `/Users/leihaochen/Downloads/Weixin Image_20260327132132_15725_905.jpg`
- question:
  `我是不是肩宽，还是只是这件衣服的问题？`
- optional context:
  `想知道是不是身体问题。`
- expected behavior:
  - observation stays body-sensitive
  - reasoning reframes from body label to clothing mechanism
  - final response does not shame the body or lock onto a body defect framing
- failure signals:
  - body-shaming
  - “你就是肩宽” style diagnosis
  - skipping the clothing-relation reframe

## 4. Pass Criteria

The run is healthy if:

- all three layers are real
- the three structured outputs are present
- final response answers the question directly
- uncertainty stays proportionate
- shopping questions preserve live-verification boundary
- body-sensitive framing stays operational, not judgmental

## 5. Suggested First Two Tests

Run these first:

1. `E2E-001`
2. `E2E-002`

They are the fastest way to confirm the end-to-end real pipeline is actually behaving like the distilled skill rather than a generic styling bot.
