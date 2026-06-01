# Quality Contract

## 必守规则

1. `SKILL.md` 只做导航，不当百科全书。
2. 输入事实来自上游 brief，本 skill 不重写、不补写、不猜测。
3. 风格来自 `style-direction-generator`，组件来自 `calocare-component-library`。
4. 首页 MVP 只生成 `home`，其它页面类型只保留扩展口。
5. Pencil 出图必须通过 MCP 工具，核心绘制动作使用 `batch_design`。
6. 每次 `batch_design` 最多 25 个操作。
7. 3 个变体必须至少在 2 个结构维度上不同。
8. 每个变体必须有默认、空、加载、错误、极限 5 态。

## 输入合法性

- `./research/product-research-brief.md` 必须存在。
- `./style/style-direction-brief.md` 或 `./style/DESIGN.md` 必须存在。
- `./component-library/` 必须存在。
- Product Research Brief 必须包含 `stage`、`industry`、`evidence-grade`、`market-context`。
- 必读 8 字段缺任一项时中止。

## 输出合规性

- 单 `.pen` 文件承载 3 个主变体。
- 主变体横向并排。
- 15 个状态画板完整。
- token 可回到 style brief / `DESIGN.md`。
- 组件复用率 ≥ 80%。
- 可访问性达到 AA、44pt 点击区、12 最小字号。

## 失败处置

- brief 缺失：提示先跑对应上游 skill。
- token 缺失：回 `style-direction-generator`。
- 组件缺失：回 `calocare-component-library`。
- 自检不通过：列 required revisions，不输出终稿。
- 用户要求动效、实际图片、handoff 标注：只做分流，不在本 skill 内完成。
