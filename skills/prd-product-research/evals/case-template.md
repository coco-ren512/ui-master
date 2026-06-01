# Case: [case-name]

## Input

<input-type>: prd-markdown | natural-language | iteration-request
<source>: synthetic | real-sanitized

[PRD 文本或自然语言]

## Expected Output

### Mode

- Expected: Fast / Standard

### Stage Classification

- Expected: 0-1 / 迭代
- Confidence: high / medium / low

### Industry Classification

- Expected: [7 个行业之一 + 其他]
- Reason: [一句话]

### Hard-gate Resolution

- 定位 / 用户 / 场景：是否齐全？缺则期望 halt 还是 infer？

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
|  |  |  |

### Gaps Identified

- Hard-gate: [list / none]
- Soft: [list]
- Red card: [list / none]

### Handoff Next Step

[期望下游 skill 是 style-direction-generator / 还是回 PM 补 / 还是其他]

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
