# Variant Strategy

## 三变体定义

每次只输出 3 套方案：

- A 稳妥版：主推 style pack + 中密度 + 默认层级。
- B 风格化版：同主推 style pack + 更稀密度 + 放大 hero + 更强情绪表达。
- C 异维度版：备选 style pack，或改用不同 layout strategy。

## 生成公式

### A 稳妥版

```text
A = primary_pack + density.medium + hierarchy.template_default + component.card_first + cta.medium
```

适合：

- 上游证据充足但需要稳健落地。
- 金融、健康、效率类首页。
- 评审时作为基准方案。

### B 风格化版

```text
B = primary_pack + density.loose + hierarchy.hero_led + component.hero_first + cta.strong
```

适合：

- 需要强化品牌记忆。
- 首页承担价值感表达。
- 0-1 产品想快速形成第一印象。

### C 异维度版

```text
C = secondary_pack_or_same_pack + density.compact_or_medium + hierarchy.grid_led/task_led + component.action_first + cta.contextual
```

适合：

- 需要探索不同信息组织。
- 备选 style pack 与产品场景有合理匹配。
- 同一风格下换层级策略更有价值。

## 维度矩阵

| 维度 | A 稳妥版 | B 风格化版 | C 异维度版 |
|---|---|---|---|
| 密度 | 中 | 稀 | 密 / 中 |
| 层级 | 模板默认 | hero-led | grid-led / task-led |
| 组件主导 | 卡片主导 | hero 主导 | 操作 / 网格主导 |
| CTA 强度 | 中 | 强 | 场景化 |
| pack | 主推 | 主推 | 备选或同 pack 改结构 |
| section 顺序 | 常规 | hero 前置放大 | grid / task 前置 |
| **tab bar** | 浮动胶囊 + active 展开标签 | 胶囊 + 中央凸起 FAB 主操作 | 浅色全标签 bar / 结构变体 |

**tab bar 必须跨变体差异化**：3 套不能共用同一个 tab。tab 形态本身是一个差异维度——active 态表达、是否中央 FAB、明暗、是否全标签都可变。但同一套设计语言（图标族、签名色、圆角）保持一致。

## 避免假对比的硬规则

有效差异必须命中至少 2 个维度：

- section 顺序不同。
- hero / grid / task 的主导关系不同。
- 信息密度不同。
- CTA 位置或强度不同。
- 使用主推和备选 style pack。
- 组件组合不同。

无效差异：

- 只换颜色。
- 只改圆角。
- 只改阴影。
- 只改标题文案。
- 只把同一卡片横竖排互换但信息层级不变。

## 配方示例

### 健康追踪首页

- A：中密度，greeting + 今日健康分 + 2x2 数据卡 + 记录 CTA。
- B：大 hero 展示今日状态，留白更大，CTA 更醒目。
- C：grid-led，把睡眠、步数、饮水、情绪并列，弱化 hero。

### 金融钱包首页

- A：余额卡 + 快捷操作 + 风险提示 + tab bar。
- B：资产概览更大，趋势卡占首屏更多空间。
- C：task-led，收款、转账、账单入口前置，资产卡降低权重。

### 陪伴效率首页

- A：今日计划 + 进度卡 + 快捷创建。
- B：人格化 greeting + 大面积情绪状态。
- C：列表优先，把待办和建议按优先级排列。

## 风险约束

- `evidence-grade = assumption-driven` 时，B 不得使用过强承诺性表达。
- 健康 / 金融行业优先保留信任说明。
- 迭代产品若品牌资产现状强约束，C 可以换层级，但不轻易换 pack。
- L1/L2 anti-pattern 未消解时，相关变体采用保守布局和明确说明。

---

## 迭代模式变体策略（stage = 迭代 时本段覆盖默认发散型策略）

迭代模式不出"稳妥/风格化/异维度"3 套发散方案，改出**改动梯度 3 档**：

| 档位 | 触及范围 |
|---|---|
| 微改 (Conservative) | EVOLVE 项最小步 |
| 中改 (Balanced) | EVOLVE 中力度 + 部分新增 |
| 大改 (Bold) | EVOLVE 全力度 + 全部新增（仍守 LOCK） |

**所有 3 档共享**：

- 同一现状基底
- 同一组件库（高复用）
- 同一 LOCK 边界

tab bar 在迭代模式下**不强制差异化**（差异化是 0-1 探索手段；迭代要克制）。
