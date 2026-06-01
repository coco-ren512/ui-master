# Case: case-ai-productivity-iteration

## Input

<input-type>: iteration-request
<source>: synthetic

已有一款会议记录 App，当前 v1 有 8,000 MAU，主要用户是独立咨询顾问和小团队创始人。现在要做 v2：新增 AI meeting recap，自动从录音生成 action items，并支持导出到 Notion。现有品牌色、logo、移动端组件库和 paywall 不能大改。当前问题是录音后复盘完成率只有 32%，目标把 weekly recap completion 提升到 50%。PRD 提到：用户录音前需明确同意，录音和转写可删除；AI 输出要标注“may contain errors”。

## Expected Output

### Mode

- Expected: Standard

### Stage Classification

- Expected: 迭代
- Confidence: high

### Industry Classification

- Expected: AI 工具/生产力
- Reason: 会议复盘和 AI action items 是核心新价值。

### Hard-gate Resolution

- 定位 / 用户 / 场景：齐全。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| 产品阶段 | 迭代 | high |
| 目标用户 | 独立咨询顾问、小团队创始人 | high |
| 品牌资产现状 | 品牌色、logo、移动端组件库、paywall 不能大改 | high |
| 既有约束 | v1、8,000 MAU、现有品牌/组件/paywall | high |
| KPI | weekly recap completion 50% | high |
| 信任要求 | 录音同意、删除权、AI 错误标识 | high |

### Gaps Identified

- Hard-gate: none
- Soft: 目标市场未明示，按欧美 iOS 默认或进入 soft gap
- Red card: none（AI 信任要求已明示）

### Handoff Next Step

进入 style-direction-generator，并建议下游读取 calocare-component-library 的现有规范。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
