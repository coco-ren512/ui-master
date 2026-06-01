# Map Trust Requirements

读取 `references/trust-requirements-map.md`。

## 两层叠加

### Layer 1：欧美 iOS 市场基线

所有默认欧美海外 iOS 项目都套用：

- GDPR
- CCPA
- COPPA（有儿童或未成年触达时）
- ATT
- App Store Review Guidelines

若 PRD 明示非欧美 / 非 iOS 市场，按 PRD 覆盖，并标 `market-context: overridden`。

### Layer 2：行业额外要求

- 健康/医疗：健康信息隐私、数据准确性、不替代医疗建议、HIPAA 类风险。
- 金融/支付：KYC、AML、PCI-DSS、资金安全、投资风险声明。
- AI 工具：AI 内容标识、用户控制权、训练数据告知、版权边界。
- 社交/社区：UGC 审核、未成年保护、屏蔽举报、隐私边界。
- 效率 SaaS：数据导出权、协作权限、版本控制、多账户边界。
- 摄影摄像：相册权限、人脸识别同意、EXIF / 元数据处理、肖像隐私。
- 图形/绘画：作品所有权、AI 训练数据出处、商用授权、笔刷/素材 IP。

## 红牌警告

- 健康 / 金融 / AI 工具：如果 PRD 完全没提行业层信任要求，写入 `research-gaps.md` 红牌警告，并在 Review 2 显式放行。
- 社交 / 社区：若 PRD 涉及未成年人、儿童、校园、匿名 UGC，但未提未成年保护或审核机制，也写入红牌警告。这是 COPPA 与社区安全的场景触发。

红牌不中止流程，但不能默认通过。
