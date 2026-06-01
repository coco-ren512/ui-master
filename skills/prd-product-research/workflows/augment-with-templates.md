# Augment with Templates

## 触发条件

- Fast 模式：跳过本步骤。
- Standard 模式：对未提取到的字段，用行业模板、市场默认上下文和阶段模式做可解释补全。

## 读取顺序

1. `assets/industry-templates/catalog.json`
2. 对应行业模板，如 `assets/industry-templates/health-wellness.md`
3. `assets/market-context/default-overseas-ios.md`
4. `assets/stage-patterns/zero-to-one-checklist.md` 或 `assets/stage-patterns/iteration-checklist.md`

## 补全规则

- 只能补空字段，不覆盖 PRD 明示字段。
- 行业模板补全标 `confidence: inferred-from-industry-template`。
- 团队市场上下文补全标 `confidence: inferred-from-team-context`。
- 阶段模式补全标 `confidence: inferred-from-stage-pattern`。
- 关键场景只有在“行业模板 + 用户画像”足够具体时才允许智能 fallback；用户过宽时不能推断。

## 常见补全

- 未明示目标市场：默认北美 + 欧洲、iOS、英语为主。
- 未明示商业模式：默认订阅制；若行业模板另有主流模式，可列为候选。
- 未明示平台策略：默认 iOS。
- 未明示 KPI：按行业模板给 3-5 个候选北极星。
- 未明示信任要求：叠加 Layer 1 市场基线和 Layer 2 行业要求。
