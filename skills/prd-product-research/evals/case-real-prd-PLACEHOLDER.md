<!--
这个占位文件用于让团队成员后续把真实 PRD 填进来做 eval。建议每周至少新增 1 个真实 case。
脱敏要求：删除公司名、产品代号、未公开数据点。
-->

# Case: case-real-prd-PLACEHOLDER

## Input

<input-type>: prd-markdown | natural-language | iteration-request
<source>: real-sanitized

<!-- TODO: 用户填真实 PRD 或脱敏 PRD -->

## Expected Output

### Mode

- Expected: <!-- TODO: 用户填写 Fast / Standard -->

### Stage Classification

- Expected: <!-- TODO: 用户填写 0-1 / 迭代 -->
- Confidence: <!-- TODO: 用户填写 high / medium / low -->

### Industry Classification

- Expected: <!-- TODO: 用户填写 7 个行业之一 + 其他 -->
- Reason: <!-- TODO: 用户填写一句话理由 -->

### Hard-gate Resolution

<!-- TODO: 用户填写定位 / 用户 / 场景是否齐全；缺则期望 halt 还是 infer -->

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |

### Gaps Identified

- Hard-gate: <!-- TODO -->
- Soft: <!-- TODO -->
- Red card: <!-- TODO -->

### Handoff Next Step

<!-- TODO: 期望下游 skill 是 style-direction-generator / 还是回 PM 补 / 还是其他 -->

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
