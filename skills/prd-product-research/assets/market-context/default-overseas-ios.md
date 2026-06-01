# Default Overseas iOS Market Context

团队默认服务欧美海外 iOS 市场。PRD 未明示市场/平台时，按本文件补全。

## 默认值

- 区域：北美 + 欧洲（NA / EU）
- 平台：iOS
- 语言：英语为主
- 商业模式偏向：订阅制（subscription-dominant）
- 竞品参考偏向：欧美 App Store 头部产品

## 适用规则

- PRD 未明示：使用默认值，标 `confidence: inferred-from-team-context`。
- PRD 明示不同市场、平台或语言：用 PRD 覆盖，frontmatter 标 `market-context: overridden`，字段标 `confidence: explicit-override` 或 `high`。

## 影响字段

- 目标市场
- 平台策略
- 信任要求
- 商业模式
- 推荐竞品
