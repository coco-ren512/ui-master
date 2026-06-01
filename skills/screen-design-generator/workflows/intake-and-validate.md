# Intake And Validate

## Step 1：检查文件存在

默认从当前工作目录读取：

- `./research/product-research-brief.md`：由 `prd-product-research` 产出。
- 当 `stage=0-1` → `./style/style-direction-brief.md`
- 当 `stage=iteration` → `./style/iteration-direction-brief.md`
- 兼容兜底：`./style/DESIGN.md`（早期项目可能用这个名字）
- `./component-library/`：由 `calocare-component-library` 维护。

任一硬输入不存在时，中止并提示用户先跑对应上游 skill 或明确指定路径。不得猜测、补写或自造上游 brief。

`./research/research-gaps.md` 是软输入。存在时必须读取；不存在时记录“未发现 research-gaps.md”并继续。

## Step 2：读 brief frontmatter，做分流

读取 `product-research-brief.md` frontmatter：

- `stage`：`0-1` / `iteration`，决定 0-1 或迭代分支。
- `industry`：`health-wellness` / `fintech-payments` / `ai-productivity` / `social-community` / `efficiency-saas` / `photo-video-tools` / `graphics-drawing` / `other`，决定首页模板倾向和信任门槛。
- `evidence-grade`：`data-driven` / `assumption-driven` / `mixed`，决定生成置信度说明。
- `market-context`：`overseas-ios-default` / `overridden`，决定平台默认，未覆盖时 iOS 优先。

缺少以上任一 metadata 时，中止并提示回 `prd-product-research` 修正 frontmatter。

## Step 3：检查 brief 关键字段完整性

Product Research Brief 必须按 `references/upstream-brief-contract.md` 的 14 个字段顺序渲染，每个字段含：

- `value`
- `evidence`
- `confidence`

本 skill 必读 8 字段：

| 字段 | 用途 |
|---|---|
| 产品阶段 | 决定 workflow 分支 |
| 产品一句话定位 | 给设计提供上下文 |
| 目标用户 | 决定 hero / 文案语气 |
| 关键场景 | 决定 page-template + section 组合 |
| 高频任务 | 决定 CTA 优先级 |
| 信任要求 | 决定合规元素位置 |
| 商业模式 | 决定 paywall 位置 / 转化触点 |
| 平台策略 | 决定平台规范 |

条件读：

- `品牌资产现状`：`stage = iteration` 时必读，用于判断是否严格保持品牌延续。
- `关键 KPI / 北极星指标`：影响页面权重和 A/B 位。

必读 8 字段缺失、`value` 为空、或 `confidence` 不在 6 档枚举内时，中止。条件字段缺失时，警告并继续。

## Step 4：anti-pattern 警告检查

若 `./research/research-gaps.md` 存在，读取其中 L1 / L2 anti-pattern：

- L1 未消解：保守处理相关页面策略，并在 Review 1 明确提示风险。
- L2 未消解：降低相关表达强度，优先用主流组件和显性信任说明。
- L3 或普通 gap：写入 handoff 报告，不阻断生成。

## 缺失字段处置

- 硬输入缺失：提示先跑对应上游 skill 或指定路径。
- 必读 8 字段缺失：提示回上游补字段，不生成页面。
- frontmatter 关键 metadata 缺失：提示回上游修正 metadata。
- 条件字段缺失：警告 + 继续，用保守 fallback。
- style brief 缺 token 或 pack：不补，不猜，提示回 `style-direction-generator`。
- component-library 缺组件：继续时只能标记缺失资产和组件缺口，不得重新设计基础组件。
