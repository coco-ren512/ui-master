# Hero Recipe

## 用途

首页主叙事区，承载 greeting、关键指标和用户下一步判断。

## 类型选择（必读）

按 `references/section-grammar.md` "Hero 视觉规则" 的决策树，hero 区有两种基础类型，
**生成前必须先选定**，影响下面所有 recipe / batch-operations：

### Type A：image-led（品牌 / wellness / 食物 / lifestyle / onboarding）

- image-led：整体背景图 + 暗色 overlay + 文字居中 + 状态栏沉浸
- CTA 暖光晕 + 单一焦点
- 适合 style brief 强调情感氛围 / 视觉表达的场景

### Type B：data-led（fintech / 工具 / 仪表盘 / 进度类）

- data-led：纯色底 + 主数字焦点（按 craft-rules Rule 1 数字分级处理）
- 可选 micro illustration ≤ 25% hero 高度
- 适合 style brief 强调信任 / 效率 / 数据密度的场景

**决策树**：见 `references/section-grammar.md` "Hero 类型选择决策树" 段。
冲突时让 brief 拍板，本 recipe 不擅自选。

类型一旦选定，下面的 A/B/C 变体配方在该类型框架内生效（A 稳妥版 / B 风格化版 / C 异维度版
都是同一类型下的密度 / 层级差异，不跨类型）。

## 输入字段

- 产品一句话定位。
- 目标用户。
- 高频任务。
- 主指标或今日状态。
- 信任要求。

## 组件依赖

- Card
- Metric
- Progress
- Badge

## 生成规则

- A 稳妥版：中等 hero card，指标和说明并重。
- B 风格化版：放大 hero，主指标更突出。
- C 异维度版：hero 可压缩为 summary，给 grid 或 task 留空间。

## 5 态

- 默认：展示真实主指标。
- 空：替换成 `empty-state` 的局部版本。
- 加载：指标和说明使用 skeleton。
- 错误：展示错误说明和重试 CTA。
- 极限：长用户名、长状态说明、最大数字。
