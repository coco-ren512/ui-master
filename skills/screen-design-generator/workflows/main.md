# Main Workflow

## 1. Intake & Validate

先按 `workflows/intake-and-validate.md` 检查三份上游输入：

- `./research/product-research-brief.md`
- `./style/style-direction-brief.md` 或 `./style/DESIGN.md`
- `./component-library/`

同时读取 `references/upstream-brief-contract.md`，确认 frontmatter、14 个 content 字段、confidence 枚举和缺失字段处置。

## 2. 🚦 Review 1 — 意图确认

用结构化问答确认：

- 这次是否只做首页。
- 用户来到首页最需要完成什么。
- 主 CTA 是什么。
- 有没有必须露出的信任、隐私、付费或品牌约束。
- 是否允许按上游 style brief 的备选 style pack 生成异维度版。

若用户页面意图不足以拆 section，不继续生成。

## 3. Decompose Page

按 `workflows/decompose-page.md` 和 `references/section-grammar.md` 把页面意图拆成 section 列表。

MVP 只选 `home` 模板，读取：

- `assets/page-templates/home/home-skeleton.md`
- `assets/page-templates/home/home-section-recipes.md`
- `assets/section-library/catalog.json`

## 4. Plan Variants

按 `workflows/plan-variants.md` 和 `references/variant-strategy.md` 生成 3 份 variant brief：

- A：稳妥版
- B：风格化版
- C：异维度版

同时读取 `assets/variant-recipes/` 下的三份参数表。

## 5. 🚦 Review 2 — 变体策略对齐

先用文字说明 3 套方案在密度、层级、组件主导、CTA 强度、style pack 上的差异。

再在 Pencil 里草搭 wireframe：

1. 调 `get_editor_state`。
2. 必要时调 `open_document`。
3. 每个变体用 `batch_design` 生成低保真 section 框。
4. 调 `get_screenshot` 输出缩略图。

用户确认后再进入终稿生成。

## 6. Generate via Pencil

按 `workflows/generate-via-pencil.md` 和 `references/pencil-operation-recipes.md` 执行。

3 个变体必须放在同一个 `.pen` 文件中，横向并排。每个 section 从 section-library 读取 `recipe.md`、`batch-operations.json`、`variants.md`，通过 `batch_design` 生成。

## 7. Generate Five States

按 `workflows/generate-five-states.md` 和 `references/five-state-checklist.md` 复制默认画板并替换局部内容，给每个变体生成：

- 默认
- 空
- 加载
- 错误
- 极限

## 8. Self-Check

按 `workflows/self-check.md` 执行 5 项硬门槛：

- token 合规
- 组件复用率
- 5 态完整
- 可访问性
- 变体差异度

同时读取 `references/accessibility-gate.md` 和 `references/density-and-rhythm.md`。不通过时列 required revisions 并停下。

## 9. 🚦 Review 3 — 终稿决策

对 3 个主变体画板调用 Pencil `get_screenshot`，给用户看缩略图。

若用户要求修改，进入 `workflows/iterate-on-feedback.md`，把自然语言反馈映射为具体 `batch_design` / `replace_all_matching_properties` / `search_all_unique_properties` 操作。

## 10. Handoff

按 `workflows/handoff.md` 和 `references/output-schema.md` 收口：

- 输出对比报告。
- 标记推荐方案。
- 列出缺失资产。
- 透传 motion mood。
- 说明是否进入资产生成、动效、组件库补齐或 handoff 标注。
