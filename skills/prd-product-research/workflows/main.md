# Main Workflow

## 1. Intake

读取 `workflows/intake.md` 与 `references/upstream-input-contract.md`，把用户输入标准化为 `raw_input`。

支持：

- Markdown PRD 文本
- 自然语言对话需求
- 已有产品迭代需求描述

不支持图片、PDF、Word、Notion/飞书链接和语音解析；遇到这些输入时，请用户先转成文本或 Markdown。

## 2. Classify Stage and Industry

读取 `workflows/classify-stage-and-industry.md`、`references/stage-classification.md`、`references/industry-taxonomy.md`。

- 阶段必须判断为 `0-1` 或 `迭代`。
- 行业优先归到 7 个 MVP 行业之一；无法归类则标 `其他` 并在 Review 1 对齐。
- 阶段信号矛盾或缺失时，不允许默认猜测，必须先进入 Review 1。

## 3. Review 1 — 分类确认

固定话术：

> 我理解你做的是 [阶段] 阶段的 [行业] 产品，对吗？

若阶段或行业不明确，先问清楚再继续。Review 1 是硬步骤。

## 4. Extract Fields

读取 `workflows/extract-fields.md` 与 `references/brief-schema.md`。

从 PRD 中提取 14 个 content 字段。每个字段都用：

- `value`
- `evidence`（原文引用或推断来源）
- `confidence`

不要把未出现的信息写成事实。

## 5. Augment with Templates

读取 `workflows/augment-with-templates.md`。

- Fast 模式跳过补全，只保留 PRD 明示信息。
- Standard 模式读取对应行业模板，对缺失字段做可解释补全，统一标 `confidence: inferred-from-industry-template`。
- 团队上下文补全的市场、平台、商业模式等字段标 `confidence: inferred-from-team-context`。

## 6. Map Trust Requirements

读取 `workflows/map-trust-requirements.md` 与 `references/trust-requirements-map.md`。

信任要求必须两层叠加：

1. Layer 1：欧美 iOS 市场基线。
2. Layer 2：行业额外要求。

健康、金融、AI 工具若 PRD 完全没提行业层信任要求，触发红牌警告。

## 7. Identify Gaps

读取 `workflows/identify-gaps.md`、`references/gap-severity-rubric.md`、`references/interview-question-bank.md`、`references/prd-anti-patterns.md`。

- 硬卡：产品一句话定位、目标用户、关键场景。
- 软门槛：其他字段缺失。
- 红牌警告：健康 / 金融 / AI 工具未提行业信任要求。
- 反模式：按 L1/L2/L3 触发处置。

## 8. Review 2 — 缺口处理决策

固定处理：

- 硬卡不通过：中止，输出 PRD 改写建议。
- 软门槛：让用户选择补充 / 按假设跑 / 跳过。
- 红牌警告：必须让用户明确放行，不允许默认通过。
- L2 anti-pattern：必须让用户明确继续或回去改 PRD。

## 9. Competitor Quick Scan

读取 `workflows/competitor-quick-scan.md`。

若用户同意，引用 `style-direction-generator` 的竞品库筛 3-5 个产品，输出产品层快查。只写定位、用户、核心流程和信任做法，不做视觉风格分析。

## 10. Assemble Brief

读取 `workflows/assemble-brief.md` 与 `assets/brief-templates/`。

默认输出到当前工作目录：

```text
./research/
├── product-research-brief.md
├── research-gaps.md
└── competitor-quick-scan.md
```

若文件已存在，询问覆盖 / 写 v2 / 中止，不允许静默覆盖。

## 11. Handoff

读取 `workflows/handoff.md`。

收口时明示：

- 输出文件路径
- 模式和证据等级
- 提取字段与推断字段
- gap、访谈问题、red card、anti-pattern
- 下游 `style-direction-generator` 读取 `./research/product-research-brief.md`
- 迭代产品建议下游同时读取 `calocare-component-library` 的现有规范
