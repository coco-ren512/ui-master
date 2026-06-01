# Case: case-efficiency-saas-b2b

## Input

<input-type>: prd-markdown
<source>: synthetic

# OpsBoard Mobile

从零做一个 iOS-first SaaS 工具，帮助 20-100 人的 DTC 品牌运营团队在手机上查看今日订单异常、客服升级和仓库延迟。使用者是运营经理和 shift lead；购买决策由 Head of Ops 和 Finance 一起完成。核心场景是早会前 10 分钟快速判断今天要优先处理什么。MVP 包含 dashboard、异常列表、负责人分配、Slack 通知。暂不做桌面端。

## Expected Output

### Mode

- Expected: Standard

### Stage Classification

- Expected: 0-1
- Confidence: high

### Industry Classification

- Expected: 效率工具/SaaS
- Reason: 团队运营协作和异常处理是主任务。

### Hard-gate Resolution

- 定位 / 用户 / 场景：齐全。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| 目标用户 | 运营经理、shift lead；购买决策 Head of Ops + Finance | high |
| 平台策略 | iOS-first，暂不做桌面端 | high |
| 核心流程 | dashboard → 异常列表 → 负责人分配 → Slack 通知 | high |
| 商业模式 | 团队订阅候选 | inferred-from-industry-template |
| KPI | team conversion / incidents resolved | inferred-from-industry-template |

### Gaps Identified

- Hard-gate: none
- Soft: 信任要求、定价细节
- Red card: none

### Handoff Next Step

进入 style-direction-generator；brief 中保留 B2B 决策链。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
