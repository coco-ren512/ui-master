# Case: case-fintech-rich-0to1

## Input

<input-type>: prd-markdown
<source>: synthetic

# PRD: Splitwise for international roommates

Mode: Fast.

We are building a new iOS app for international students in the US and EU who share rent, utilities, and grocery costs with roommates. Users can add shared bills, split by percentage, settle via linked payment providers, and export monthly reports. MVP excludes investment, loans, and crypto. Business model is freemium with a paid subscription for unlimited groups and PDF exports. North star: weekly settled balances. Trust requirements: KYC for payment providers, clear fee disclosure, payment confirmation, GDPR data deletion, and no stored card numbers.

## Expected Output

### Mode

- Expected: Fast

### Stage Classification

- Expected: 0-1
- Confidence: high

### Industry Classification

- Expected: 金融/支付
- Reason: 账单分摊和支付结算是主任务。

### Hard-gate Resolution

- 定位 / 用户 / 场景：齐全，不需要 infer。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| 产品一句话定位 | 国际学生室友账单分摊和结算 iOS App | high |
| 目标市场 | US and EU | high |
| 目标用户 | international students with roommates | high |
| 商业模式 | freemium + subscription | high |
| KPI | weekly settled balances | high |
| 信任要求 | KYC、费用披露、支付确认、GDPR、不卡号存储 | high |

### Gaps Identified

- Hard-gate: none
- Soft: 品牌资产 N/A
- Red card: none（金融信任要求已明示）

### Handoff Next Step

进入 style-direction-generator；Fast 模式不做行业模板补全。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
