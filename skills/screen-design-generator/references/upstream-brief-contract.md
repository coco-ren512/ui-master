# Upstream Brief Contract

本文件定义 `screen-design-generator` 只读的上游契约。本 skill 不重新解释产品事实、不补写缺失字段、不发明 style token 或组件。

## 默认文件路径

基于当前工作目录读取：

| Brief | 默认路径 | 产出 skill | 找不到怎么办 |
|---|---|---|---|
| Product Research Brief | `./research/product-research-brief.md` | `prd-product-research` | 提示用户先跑该 skill |
| Research Gaps | `./research/research-gaps.md` | `prd-product-research` | 软门槛，缺则跳过 |
| Style Direction Brief | `./style/style-direction-brief.md` 或 `./style/DESIGN.md` | `style-direction-generator` | 提示用户先跑该 skill |
| Component Library | `./component-library/` | `calocare-component-library` | 提示用户初始化 |

用户可以指定绝对路径覆盖默认路径；若未指定，必须使用上表路径。

## Product Research Brief Metadata

frontmatter 必须包含：

```yaml
---
project-id: <user-provided-or-prompted>
stage: 0-1 / iteration
industry: health-wellness / fintech-payments / ai-productivity / social-community / efficiency-saas / photo-video-tools / graphics-drawing / other
evidence-grade: data-driven / assumption-driven / mixed
mode: Fast / Standard
created-at: <ISO-8601>
market-context: overseas-ios-default / overridden
---
```

本 skill 必读：

- `stage`
- `industry`
- `evidence-grade`
- `market-context`

缺任一字段时中止，提示回 `prd-product-research` 修正 frontmatter。

## Product Research Brief 14 个 Content 字段

字段顺序必须固定：

1. 产品阶段
2. 产品一句话定位
3. 目标市场
4. 目标用户
5. 关键场景
6. 高频任务
7. 核心流程
8. 信任要求
9. 既有约束
10. 商业模式
11. 关键 KPI / 北极星指标
12. 品牌资产现状
13. 平台策略
14. 研究缺口

每个字段必须包含三元组：

```yaml
value: <string | list | N/A>
evidence: <PRD 原文短引用 | inferred source | not provided>
confidence: high / medium / low / inferred-from-industry-template / inferred-from-team-context / inferred-from-stage-pattern
```

## Confidence 枚举

- `high`：PRD 原文明示。
- `medium`：PRD 隐含但需要合理推断。
- `low`：弱信号，不太确定。
- `inferred-from-industry-template`：行业模板补全。
- `inferred-from-team-context`：欧美海外 iOS 团队上下文补全。
- `inferred-from-stage-pattern`：0-1 / 迭代阶段模式补全。

出现其它 confidence 值时，中止并提示回上游修正。

## 本 skill 必读 8 字段

缺任一字段时中止：

- 产品阶段
- 产品一句话定位
- 目标用户
- 关键场景
- 高频任务
- 信任要求
- 商业模式
- 平台策略

## 条件读字段

- `品牌资产现状`：`stage = iteration` 时必读；缺失时记录 gap，并提醒下游读取现有组件库和品牌规范。
- `关键 KPI / 北极星指标`：影响首页权重、CTA 顺序和 A/B 位；缺失时用保守布局继续。

## 不强读字段

- `目标市场`：由 `market-context` frontmatter 兜底。
- `核心流程`：单页首页只做信息入口；多页流程由后续 skill 消费。
- `既有约束` / `研究缺口`：读到时写入风险说明和 handoff。

## Style Direction Brief 契约

读取以下内容：

- token 清单：颜色、字号、间距、圆角、阴影。
- 主推 style pack id。
- 备选 style pack id。
- icon / 插图 / 照片资产风格。
- motion mood。
- 风险 / 反向风格命中。

若实际 Style Direction Brief 字段少于上述内容，本 skill 不补、不猜；只消费已有字段，并提示回 `style-direction-generator` 补齐。

## Component Library 契约

读取：

- `component-library/DESIGN.md`
- `component-library/design-tokens.json` 或同等 token 文件。
- `component-library/references/` 下的组件说明。
- 可视化组件预览或 inventory。

若缺组件，不在本 skill 内新建基础组件；在报告里列组件缺口，并建议回 `calocare-component-library`。

## Research Gaps 和 Anti-Pattern

若 `./research/research-gaps.md` 存在：

- L1 anti-pattern：保守生成，Review 1 明示。
- L2 anti-pattern：降低表达强度，handoff 透传。
- L3 / 普通 gap：记录，不阻断。

找不到该文件时继续，但报告中注明“未读取 research-gaps.md”。
