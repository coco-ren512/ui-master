# Case: case-health-wellness-sparse-0to1

## Input

<input-type>: natural-language
<source>: synthetic

我想做一个新的 iOS App，帮助新手妈妈记录宝宝每天的喂养、睡眠和体温变化。希望妈妈能快速看到宝宝这周状态是否稳定。

## Expected Output

### Mode

- Expected: Standard

### Stage Classification

- Expected: 0-1
- Confidence: high

### Industry Classification

- Expected: 健康/医疗/Wellness
- Reason: 记录睡眠、体温等健康相关儿童数据。

### Hard-gate Resolution

- 定位：齐全。
- 用户：齐全，新手妈妈。
- 场景：PRD 未完整展开，但可从健康模板 + 用户画像推断为“日常照护记录和异常回看”，期望 infer。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| 产品一句话定位 | 帮助新手妈妈记录宝宝健康状态的 iOS App | high |
| 目标用户 | 新手妈妈 | high |
| 关键场景 | 日常喂养、睡眠、体温记录与周趋势回看 | inferred-from-industry-template |
| 信任要求 | 儿童隐私、健康信息隐私、不替代医疗建议、COPPA | inferred-from-industry-template |
| 平台策略 | iOS | high |

### Gaps Identified

- Hard-gate: none
- Soft: 商业模式、KPI、核心流程
- Red card: 健康行业信任要求 PRD 未明示，需要 Review 2 放行

### Handoff Next Step

Review 2 放行后进入 style-direction-generator。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
