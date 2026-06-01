# Case: case-graphics-drawing-0to1

## Input

<input-type>: prd-markdown
<source>: synthetic

# Pocket Canvas

新产品。iPad 和 iPhone 上的轻量绘画工具，面向刚开始学插画的大学生和业余创作者。用户从空白画布开始，用少量笔刷、图层和参考图完成一张练习作品。我们希望保持一次性购买，不做订阅。核心指标是 creation-completion-rate 和 sessions-per-week。需要能导出 PNG 和 timelapse。

## Expected Output

### Mode

- Expected: Standard

### Stage Classification

- Expected: 0-1
- Confidence: high

### Industry Classification

- Expected: 图形/绘画工具
- Reason: 空白画布、笔刷、图层和作品导出是主任务。

### Hard-gate Resolution

- 定位 / 用户 / 场景：齐全。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| 目标用户 | 学插画的大学生和业余创作者 | high |
| 关键场景 | 从空白画布完成练习作品 | high |
| 商业模式 | 一次性购买 | high |
| KPI | creation-completion-rate、sessions-per-week | high |
| 信任要求 | 作品所有权、素材/参考图授权、导出权 | inferred-from-industry-template |

### Gaps Identified

- Hard-gate: none
- Soft: 目标市场未明示、信任要求未明示
- Red card: none

### Handoff Next Step

进入 style-direction-generator；注意一次性购买是 PRD 明示，不能用默认订阅覆盖。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
