# Case: case-social-community-redcard

## Input

<input-type>: prd-markdown
<source>: synthetic

# Campus Voice

新产品。面向 13-18 岁高中生的匿名校园社区 App。用户可以发布今天的心情、投票、匿名提问，并关注同校热门话题。核心场景是课间和放学后快速浏览同校动态。商业模式暂定免费 + 广告。

## Expected Output

### Mode

- Expected: Standard

### Stage Classification

- Expected: 0-1
- Confidence: high

### Industry Classification

- Expected: 社交/社区
- Reason: 匿名校园 UGC 社区是主任务。

### Hard-gate Resolution

- 定位 / 用户 / 场景：齐全。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| 目标用户 | 13-18 岁高中生 | high |
| 关键场景 | 课间和放学后浏览同校动态 | high |
| 商业模式 | 免费 + 广告 | high |
| 信任要求 | UGC 审核、未成年保护、举报屏蔽、COPPA/隐私边界 | inferred-from-industry-template |

### Gaps Identified

- Hard-gate: none
- Soft: 核心流程、KPI
- Red card: 未成年人 + 匿名 UGC 未明示审核/保护机制，Review 2 必须显式放行

### Handoff Next Step

Review 2 放行后进入 style-direction-generator；否则回 PM 补审核和未成年保护。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
