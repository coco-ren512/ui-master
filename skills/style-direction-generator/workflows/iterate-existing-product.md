# Iterate Existing Product

迭代项目的主 workflow。前置已跑过 `capture-current-product.md`。

## 0. 前置校验

- ✅ `./current-product/dna.md` 存在
- ✅ `./current-product/locked-tokens.json` 存在
- ✅ `./research/product-research-brief.md` 存在且 `stage = 迭代`，「既有约束」+「要优化的需求」已填

任一缺失 → 不进入本流程，先补。

## 1. 圈定改动范围

读 PRD「要优化的需求」+「关键场景变化」，把每个要改的设计维度分类，落到 `./style/change-scope.md`：

| 维度 | LOCK / EVOLVE / FREE | 力度（微/中/大） | 改动理由（trace PRD） |
|---|---|---|---|

## 2. 主锚点：现有 DNA

- 主色板 / 字体家族 / 圆角阶 / 阴影 — 默认沿用 `current-product/dna.md`
- LOCK 项**绝不可**被覆盖

## 3. 次级灵感：黄金库（仅限改动范围）

仅对 EVOLVE / FREE 维度，从 `assets/gold-reference-library/catalog.json` 匹配 1 个参考：

- 匹配范围限于"要优化的需求"相关的工艺维度（如要改卡片层级 → 找黄金参考的卡片处理）
- 只提取**该维度的 DNA**（非全套），作为该维度的演进灵感
- brief 里显式标：「黄金库参考：<id>，仅用于 <维度>」

## 4. 反向校验

- 任何提议改动 → 对照 `locked-tokens.json` 检查未触碰 LOCK
- 提议的色值/字体/圆角必须能映射回：① 现有 token 沿用，或 ② 现有 token 演进（给演进路径），或 ③ 新增 token（限 FREE 维度）
- 不允许凭空引入与现有 token 体系不一致的值

## 5. 输出 diff brief（`./style/iteration-direction-brief.md`）

### 保留（Keep）

- LOCK 项原样列
- EVOLVE 但本次不动的项

### 演进（Evolve）

- 每条：维度 / 现状 / 演进后 / 理由 / 黄金参考引用 / 风险
- **必须 before/after 描述**

### 新增（Add）

- 每条：新维度 / 取值 / 理由（必须 trace PRD「要优化的需求」）

### 兼容性检查

- 与现有组件库兼容性
- 与 LOCK 项的边界

## 6. 收口

- 推荐方向 = 一份 diff brief（**不是 3 套新方向**）
- 备选可给 1 个"激进版"（改动力度提一档），同样基于现有 DNA
- 下游 → `screen-design-generator` 走 `workflows/iterate-screens.md`（改动梯度 3 档：微/中/大）
