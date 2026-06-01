# Decompose Page

## 输入

先读取 `references/page-type-taxonomy.md`。MVP 只允许 `home`，其它页面类型只做扩展提示，不进入生成。

- 用户页面意图。
- Product Research Brief 的目标用户、关键场景、高频任务、信任要求、商业模式、平台策略。
- Style Direction Brief / `DESIGN.md` 的 token、主推 style pack、备选 style pack、资产风格。
- `component-library/` 的可用组件 inventory。

## 输出

输出有序 section 列表。每个 section 必须包含：

- section id。
- 承载信息。
- 依赖组件。
- token 使用。
- 是否参与 5 态变化。
- 风险和缺口。

## 决策树

1. 页面意图是“让用户快速理解今天状态”：
   - 使用 `[nav-bar] + [hero] + [data-card] + [card-grid] + [cta-block] + [tab-bar]`
   - hero 承载 greeting + key metric。
   - data-card 承载今日核心数据。
2. 页面意图是“让用户开始记录或完成任务”：
   - 使用 `[nav-bar] + [hero] + [cta-block] + [card-grid] + [data-card] + [tab-bar]`
   - CTA 提前到首屏。
3. 页面意图是“让用户比较多项状态或资产”：
   - 使用 `[nav-bar] + [hero] + [card-grid] + [data-card] + [cta-block] + [tab-bar]`
   - card-grid 使用 2x2 或 3x2。
4. 页面意图是“首次使用或数据不足”：
   - 使用 `[nav-bar] + [hero] + [empty-state] + [cta-block] + [tab-bar]`
   - empty-state 必须保留明确下一步。
5. 页面意图不清：
   - 进入 Review 1 追问，不生成。

## 首页默认 section

| section | 是否必备 | 说明 |
|---|---:|---|
| nav-bar | 是 | 顶部身份、日期、入口 |
| hero | 是 | 首页主叙事和关键指标 |
| data-card | 是 | 最核心状态或资产 |
| card-grid | 可选 | 次级指标或快捷入口 |
| cta-block | 是 | 主行动 |
| empty-state | 条件 | 空态、首次使用、权限缺失 |
| tab-bar | 是 | iOS 默认底部导航 |

## 组件复用要求

- 优先引用 `component-library/` 已有 Button、Card、List、Tabs、Tab Bar、Input、Progress、Empty State。
- section 内的新节点只作为 layout 容器或文本，不得把新样式伪装成基础组件。
- 若复用率无法达到 80%，在 self-check 中列 required revisions。
