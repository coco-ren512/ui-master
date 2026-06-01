# Plan Variants

## 目标

为同一个首页意图生成 3 套结构性不同的方案：

- A：稳妥版。
- B：风格化版。
- C：异维度版。

3 套方案必须至少在 2 个维度上不同，不允许只改颜色、圆角或文案。

## 读取资产

- `references/variant-strategy.md`
- `assets/page-templates/home/home-variant-presets.json`
- `assets/variant-recipes/density-variants.json`
- `assets/variant-recipes/hierarchy-variants.json`
- `assets/variant-recipes/component-led-variants.json`

## 变体 A：稳妥版

公式：

- 主推 style pack。
- 中密度。
- page-template 默认层级。
- CTA 强度中等。
- 优先复用 component-library 的主流组件。

输出用途：安全保底、适合评审基准。

## 变体 B：风格化版

公式：

- 同主推 style pack。
- 密度降一档。
- hero 区域放大。
- motion mood 在 handoff 中加强表达。
- CTA 更明确，但不压过信任说明。

输出用途：强化情绪、品牌和首屏记忆点。

## 变体 C：异维度版

公式二选一：

- 使用 score 第二高的备选 style pack。
- 或保持 pack 不变，但把 layout strategy 从 hero-led 改为 grid-led / task-led。

输出用途：探索不同信息组织，不做换皮。

## Variant Brief 固定字段

每个变体输出：

- 变体名。
- 使用 style pack。
- 密度。
- 层级策略。
- 组件主导策略。
- CTA 强度。
- section 顺序。
- 与另外两套的差异。
- 为什么这样做。
- 风险点。
- Pencil 生成注意事项。

## 风险处理

- 若 Product Research Brief 的 `evidence-grade = assumption-driven`，三套方案都降低高风险承诺性文案。
- 若 `research-gaps.md` 有 L1/L2 anti-pattern，相关变体不得用激进表达。
- 若组件库缺少关键组件，优先用最接近的现有组件；仍缺时列入组件缺口，不新增基础组件。
