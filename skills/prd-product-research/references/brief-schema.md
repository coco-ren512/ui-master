# Product Research Brief Schema

下游所有 skill 按本 schema 消费 brief，不允许新增非 schema 字段。

## Metadata Frontmatter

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

说明：

- `stage`：用户展示可写 `0-1 / 迭代`，frontmatter 允许 `0-1 / iteration`。
- `market-context`：PRD 未明示则 `overseas-ios-default`；PRD 明示不同市场/平台则 `overridden`。
- `evidence-grade`：给下游判断事实可靠性。

## Field Tuple

每个 content 字段都渲染为三元组：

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

## Evidence Grade

- `data-driven`：≥ 50% 字段为 `high`，且 PRD 引用了用户研究、竞品分析、analytics 或业务数据。
- `assumption-driven`：≥ 50% 字段为 `inferred-*` 或 `medium`。
- `mixed`：介于两者之间。

## 14 个 Content 字段

### 1. 产品阶段

- 类型：enum，`0-1` / `迭代`
- 必填：always required
- fallback：信号矛盾或缺失时进入 Review 1，不允许默认猜测。

### 2. 产品一句话定位

- 类型：string
- 必填：always required，硬卡字段
- fallback：无定位时中止并要求 PM 补。
- 示例：`帮助新手父母记录和理解孩子健康趋势的 iOS App`

### 3. 目标市场

- 类型：object / string
- 必填：optional
- fallback：未明示时使用欧美海外 iOS 默认市场上下文。

### 4. 目标用户

- 类型：list
- 必填：always required，硬卡字段
- fallback：缺失或写成“所有人”时中止并要求 PM 补。

### 5. 关键场景

- 类型：list
- 必填：always required，硬卡字段
- fallback：若能从行业模板 + 用户画像高置信度推断，继续并标 `inferred-from-industry-template`；否则中止。

### 6. 高频任务

- 类型：list
- 必填：optional
- fallback：Standard 模式按行业模板补，Fast 模式留 gap。

### 7. 核心流程

- 类型：list
- 必填：optional
- fallback：缺失时进入 `research-gaps.md`。

### 8. 信任要求

- 类型：list
- 必填：soft required
- fallback：叠加 Layer 1 市场基线；Standard 模式按行业补 Layer 2。健康 / 金融 / AI 工具若 PRD 未提行业层信任要求，触发红牌警告。

### 9. 既有约束

- 类型：list
- 必填：迭代建议填；0-1 可为空
- fallback：缺失时进入 soft gap。

### 10. 商业模式

- 类型：enum / list，`免费` / `freemium` / `订阅` / `一次性购买` / `广告` / `混合`
- 必填：optional
- fallback：欧美 iOS 默认订阅制；行业模板可覆盖为行业常见模式。

### 11. 关键 KPI / 北极星指标

- 类型：list
- 必填：optional
- fallback：按行业模板补 3-5 个候选指标，并标推断。

### 12. 品牌资产现状

- 类型：string / list
- 必填：仅 `stage = 迭代` 必填；0-1 填 `N/A`
- fallback：迭代缺失时进入 gap，并建议下游读取 `calocare-component-library` 现有规范。

### 13. 平台策略

- 类型：list / string
- 必填：optional
- fallback：未明示时默认 iOS；明示 Android / Web / 跨端时覆盖。

### 14. 研究缺口

- 类型：list
- 必填：always required
- fallback：没有缺口时写 `none`，但仍保留字段。

## Markdown 渲染规则

字段顺序必须固定为 1-14。每个字段用同样格式：

```markdown
## 1. 产品阶段

- value:
- evidence:
- confidence:
```
