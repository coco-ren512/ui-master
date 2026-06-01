# Extract Fields

每个字段用 `value / evidence / confidence` 三元组，避免 hallucinate。`evidence` 优先引用 PRD 原文短句；没有原文则写 `not provided`，等待后续 gap 或 augment。

## 提取字段

| 字段 | 中英关键词 / 提取方法 |
|---|---|
| 产品一句话定位 | “我们做的是”“产品定位”“one-liner” / PRD 首段 |
| 目标市场 | “市场规模”“目标区域”“TAM/SAM”“market”“region” |
| 目标用户 | “用户画像”“目标用户”“核心人群”“target user”“persona” |
| 关键场景 | “用户场景”“使用情境”“典型 use case”“scenario”“when X happens” |
| 高频任务 | “核心功能”“主要任务”“key tasks”“user job”“JTBD” |
| 核心流程 | “用户流程”“user journey”“操作路径”“flow”“onboarding” |
| 信任要求 | “合规”“安全”“隐私”“privacy”“GDPR”“HIPAA”“KYC” |
| 既有约束 | “限制”“不做”“已有技术栈”“时间窗口”“out of scope”“deadline” |
| 商业模式 | “subscription”“免费”“订阅”“freemium”“paywall”“ads”“一次性购买”“IAP” |
| 关键 KPI / 北极星 | “DAU”“留存”“retention”“conversion”“north star”“活跃”“转化”“完成率” |
| 品牌资产现状 | “现有 design system”“已有组件库”“brand guidelines”“IP”“mascot”“visual identity” |
| 平台策略 | “iOS”“Android”“Web”“小程序”“multi-platform”“native”“hybrid” |

## 字段顺序

输出时按 `references/brief-schema.md` 的 14 个字段顺序。

## Evidence Grade

提取完成后判断整体 `evidence-grade`：

- `data-driven`：≥ 50% 字段是 `high`，且 PRD 引用了用户研究、竞品分析、analytics 数据。
- `assumption-driven`：≥ 50% 字段是 `inferred-*` 或 `medium`。
- `mixed`：其他情况。

## 注意

- Fast 模式只做本文件动作。
- Standard 模式也先完成提取，再进入 augment；不能用模板覆盖 PRD 明示事实。
- 品牌资产现状仅迭代产品必填；0-1 直接填 `N/A`。
