# Screen Design Generator Skill 使用说明

## 这个 skill 解决什么问题

用于把上游研究 brief、风格方向和组件库转成具体首页设计稿：

- 3 套首页变体。
- 每套 5 态。
- 单 `.pen` 文件横向对比。
- 自检报告和下游分流建议。

## 适合触发它的请求

常见说法：

- “根据这份研究 brief 和 DESIGN.md 生成首页设计稿”
- “用组件库做 3 套首页方案”
- “把这个页面意图画到 Pencil 里”
- “给这个 App 首页出稳妥、风格化、异维度 3 套”

不适合：

- 还没有 Product Research Brief。
- 还没有 Style Direction Brief / `DESIGN.md`。
- 还没有组件库。
- 要重新做风格定调。
- 要维护基础组件。
- 要做动效、真实图片或 handoff 标注。

## 默认输入路径

- `./research/product-research-brief.md`
- `./research/research-gaps.md`
- `./style/style-direction-brief.md` 或 `./style/DESIGN.md`
- `./component-library/`

缺硬输入时，skill 会提示先跑对应上游，不会自造字段。

## 日常工作流

1. 校验上游 brief 和组件库。
2. Review 1：确认页面意图。
3. 拆首页 section。
4. 规划 3 套变体。
5. Review 2：确认变体策略和 wireframe。
6. 用 Pencil 生成 3 个主画板。
7. 为每套补 5 态。
8. 自检。
9. Review 3：看缩略图，决定终稿。
10. 输出报告和下游分流。

## 首页 MVP section

- hero
- card-grid
- data-card
- cta-block
- nav-bar
- tab-bar
- empty-state

每个 section 都有：

- `recipe.md`
- `batch-operations.json`
- `variants.md`

## 维护建议

更新 section 或变体策略后，执行：

```bash
bash scripts/validate_screen.sh
```

通过后再重新打包 skill。
