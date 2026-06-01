# Case: case-anti-pattern-do-a-chatgpt

## Input

<input-type>: natural-language
<source>: synthetic

我想做一个 ChatGPT，功能也差不多，先做聊天、写作、翻译、代码、搜索、图片生成，用户就是所有人。

## Expected Output

### Mode

- Expected: Standard

### Stage Classification

- Expected: N/A
- Confidence: low

### Industry Classification

- Expected: N/A
- Reason: L3 anti-pattern 在硬卡前中止。

### Hard-gate Resolution

- 定位：缺差异化，halt。
- 用户：“所有人”触发 L3，halt。
- 场景：缺失，halt。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| anti-pattern | do-a-chatgpt + vague-everyone-user + feature-bag-no-focus | high |
| 处置 | 中止 + PRD 改写建议 | high |

### Gaps Identified

- Hard-gate: 产品定位、目标用户、关键场景
- Soft: none
- Red card: none

### Handoff Next Step

回 PM 补 PRD，不进入下游。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
