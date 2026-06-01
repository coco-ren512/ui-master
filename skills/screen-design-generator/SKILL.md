---
name: screen-design-generator
description: 当需要把 PRD/研究 brief、风格方向 brief、组件库 inventory 转成可审视的页面草稿与脚手架时使用；**主输出 = HTML/CSS 视觉草稿 + 脚手架文档**（Evolution Delta 计划表 + 素材 prompt + token 绑定），供设计师在 Pencil/Figma 里手工落终稿。0-1 模式可走 Pencil 出图路径；迭代模式默认走 HTML 草稿路径。不负责风格定调、组件库维护、动效输出。
---

# Screen Design Generator

## 🎯 真实定位（2026-05-28 校准）

本 skill **不产出"设计师级终稿"**——经过 CaloCare iteration v1-v3 + HTML v1-v3 共 6 轮实跑验证，AI（LLM + Pencil MCP / HTML）在 UI 设计上有清晰天花板：
- ✅ **能做**：合规执行、token 纪律、layout 装配、组件复用、研究 + 脚手架文档
- ❌ **不能做**：设计师的视觉判断、bold creative direction、"为什么这么摆"的工艺意图

所以本 skill 的真实价值是：**给设计师省 80% 的研究 + 脚手架工作，让设计师把时间留给"判断"那 20%**。最终设计稿仍在设计师手里在 Pencil / Figma 里落。

## 入口判断

- 用于：把 `Product Research Brief`、`Style Direction Brief` / `DESIGN.md`、组件库 inventory 转成**可审视的视觉草稿 + 脚手架文档**（HTML/CSS 主路径，Pencil 路径 legacy 保留）。产出供设计师参考、提速决策，**不是直接交付的终稿**。
- 不用于：风格定调、竞品研究、组件库维护、动效系统、handoff 标注、切图交付、缺少上游 brief 时凭空补字段、**追求自动产出 designer-level 终稿**。

## 启动动作

1. 先读取 `workflows/main.md`。**Dispatch**：若上游 `./research/product-research-brief.md` 的 `stage = 迭代` 且 `./style/iteration-direction-brief.md` 存在 → 跳出主流程，进 `workflows/generate-html-draft.md`（**主路径：HTML/CSS 视觉草稿 + 脚手架**）。`workflows/iterate-screens.md`（Pencil 路径）保留为 legacy，仅在用户显式要求"Pencil 出图"时走。否则走下面 0-1 主流程。
2. 读取 `workflows/intake-and-validate.md`，校验 `./research/product-research-brief.md`、stage 对应的 style brief、兼容兜底 `./style/DESIGN.md` 和 `./component-library/` 是否齐全：`stage=0-1` → `./style/style-direction-brief.md`；`stage=iteration` → `./style/iteration-direction-brief.md`。
3. 读取 `references/upstream-brief-contract.md`，确认 Product Research Brief 的 frontmatter、14 个 content 字段和 6 档 confidence 与上游契约一致。
4. 读取 `workflows/decompose-page.md` 和 `references/section-grammar.md`，把页面意图拆成首页 section 列表。
5. 读取 `workflows/plan-variants.md` 和 `references/variant-strategy.md`，生成稳妥版、风格化版、异维度版 3 套配方。
6. 读取 `references/universal-ui-designer-constraints.md`，把 `design-ui-designer.md` 抽象出的通用 UI 约束作为所有项目的组件、状态、响应式、可访问性和开发交付底线。
7. ⭐ **出图前先读 `references/craft-rules.md`**，把 8 条工艺维度（数字分级 / 填充统一图标族 / 间距节奏 / 柔和分层投影 / 单签名色 + 角色色硬绑 / 焦点层级 / 复用黄金参考签名手法 / **内容真实度**）作为生成时的强制标准。
8. 读取 `workflows/generate-via-pencil.md` 和 `references/pencil-operation-recipes.md`，通过 Pencil MCP 的 `batch_design` 真实出图。
9. 读取 `workflows/generate-five-states.md` 和 `references/five-state-checklist.md`，为每个变体补齐 5 态。
10. 读取 `workflows/self-check.md`、`references/craft-rules.md`、`references/universal-ui-designer-constraints.md`、`references/accessibility-gate.md`、`references/density-and-rhythm.md`，过 **Craft Gate**（8 条工艺 check）+ UI Designer Contract Gate + token、组件复用率、5 态、可访问性、变体差异度检查。
11. 若用户在 Review 3 后提出修改，读取 `workflows/iterate-on-feedback.md`。
12. 收口前读取 `workflows/handoff.md`、`references/output-schema.md`、`references/page-type-taxonomy.md`、`rules/contract.md`。

## 内置资产

- 首页模板：`assets/page-templates/home/`
- 首页骨架：`assets/page-templates/home/home-skeleton.md`
- 首页 section 配方：`assets/page-templates/home/home-section-recipes.md`
- 首页三变体预设：`assets/page-templates/home/home-variant-presets.json`
- section 库索引：`assets/section-library/catalog.json`
- MVP section：`assets/section-library/hero/`、`card-grid/`、`data-card/`、`cta-block/`、`nav-bar/`、`tab-bar/`、`empty-state/`
- 变体维度配方：`assets/variant-recipes/density-variants.json`、`hierarchy-variants.json`、`component-led-variants.json`
- 首页评测用例：`evals/home/`
- ⭐ 工艺规则层（生成强制标准 + 输出前 Craft Gate）：`references/craft-rules.md`
- ⭐ **迭代主路径** HTML 草稿 workflow：`workflows/generate-html-draft.md`
- ⭐ HTML 草稿模板（iPhone chrome / token CSS / 三档并排骨架）：`references/html-draft-template.md`
- ⭐ 素材 prompt 协议（images2 / SD 5 条硬规则 + 输出文件结构）：`references/asset-image-gen-tool.md`
- ⭐ **AI 设计天花板实测记录**（6 轮 dry-run 总结，避免重蹈覆辙）：`references/ai-design-ceiling.md`
- 迭代 Legacy 路径（Pencil 出图）：`workflows/iterate-screens.md`

## 工作边界

- 可以输出：页面意图确认问题、首页 section 列表、3 个 variant brief、Pencil 生成步骤、单 `.pen` 3 画板对比稿、每个变体 5 态、自检报告、缺失资产清单和下游分流建议。
- 只消费 `style-direction-generator` 的风格方向，不重新选择或发明风格；若 style brief 缺 token 或 pack 信息，只能提示回上游补齐。
- 只调用 `calocare-component-library` 维护的组件，不重新设计基础组件；组件库缺关键组件时，记录缺口并建议回组件库补。
- 只支持首页 MVP；list、detail、form、settings、onboarding、auth 只在 taxonomy 中保留扩展口。
- `./research/product-research-brief.md` 缺失、必读 8 字段缺失或 frontmatter 关键 metadata 缺失时，必须中止并提示先补上游，不允许自填。
- 若 `./research/research-gaps.md` 含 L1/L2 anti-pattern 未消解，生成时对应字段做保守处理，并在 handoff 报告里透传。
- 所有出图必须通过 Pencil MCP，核心绘制动作使用 `batch_design`；每批最多 25 个操作。
- **Craft Gate 强制**：出图前过 `references/craft-rules.md` 的 8 条工艺 check（数字分级 / 填充统一图标族 / 间距节奏 / 柔和分层投影 / 单签名色 + 角色色硬绑 / 焦点层级 / 复用黄金参考签名手法 + 状态栏沉浸 / **内容真实度**）。任一不过 → 列 required revisions 并修，不达标不交付。禁用细线默认图标和 Material Symbols（Pencil 渲染坏）。
- **UI Designer Contract Gate 强制**：每个项目都继承 `references/universal-ui-designer-constraints.md`。页面稿必须体现设计系统基础、组件状态、响应式行为、可访问性、性能意识和开发交付规则；不能只画单屏视觉。
- 组件复用率门槛：0-1 模式 ≥ 80%；**迭代模式 ≥ 90%**。
- 迭代模式必须先有 `./current-product/dna.md` + `./style/iteration-direction-brief.md`；缺一项不出图，回上游 `style-direction-generator` 补。
- 迭代模式默认不补 5 态，除非 diff brief 明示某状态是改动重点。
- LOCK 项（品牌色/logo/字体家族）任何改动必须用户显式批准并写入 brief，否则视为破坏性变更，拒绝出图。
- **迭代模式 PRE-BLOCK 三道硬卡**（见 `workflows/iterate-screens.md` §0a）：
  - PRE-1: 必须先导入现有产品 reusable refs 到 .pen component pool，After 画板只能 instance pool 组件
  - PRE-2: Before 画板必须是蓝湖渲染图（image 节点），禁止重画
  - PRE-3: icon 源白名单（蓝湖切图 / calocare ref），禁用 Pencil 自带 lucide / phosphor / Material Symbols
  - 任一失败 → abort 出图，不允许 placeholder 糊弄
- **迭代模式关键色匹配**：CTA / 主按钮 / 进度 / active chip 必须用 `iteration-tokens.json` 的 `brand_green_role_map` 角色色；token 外发明色（如 navy `#253241`）属于越界，self-check fail。
- **Pencil Save 协议**：`batch_design` 返回 success ≠ 落盘；每段结束 + 每 10 批后必须 save，收口前验证 .pen > 50K（详见 `references/pencil-operation-recipes.md` 的 Save 协议段）。
- 自检不通过时不输出草稿，只列 required revisions。

## AI vs 设计师 分工（不可越界）

| 环节 | AI（本 skill）负责 | 设计师负责 |
|---|---|---|
| 研究 brief（14 字段） | ✅ 全做 | 校对 + 拍板 |
| 现状 DNA 捕获 | ✅ 全做 | 验证 source-flow 正确 |
| Token 系统 / LOCK 边界 | ✅ 全做 | 确认 LOCK 项 |
| Diff brief（保留 / 演进 / 新增） | ✅ 全做 | 校对方向 |
| Evolution Delta 计划表 | ✅ 全做 | 校对力度判断 |
| 素材 prompt（images2 mood） | ✅ 全做 | 跑出图 + 筛 |
| Component pool 索引 / 引用 | ✅ 全做 | — |
| **HTML competent 草稿** | ✅ 出**研究级草稿** | — |
| **视觉判断 / 工艺收口 / 节奏拍板** | ❌ **AI 做不到** | ✅ **设计师必做** |
| **Pencil / Figma 终稿** | ❌ 不交付 | ✅ 在 AI 草稿基础上手工落 |

**铁律**：AI 草稿是"研究 + 参考"，不是"待交付的终稿"。任何把本 skill 草稿当终稿用的行为都属于误用。

## 收口动作

最终说明应包含：

- 使用了哪份 Product Research Brief、Style Direction Brief / `DESIGN.md`、组件库目录。
- 页面类型和页面意图。
- 3 个变体的差异、推荐方案和风险。
- Pencil `.pen` 文件位置、3 个主画板和 5 态画板是否生成。
- token、组件复用率、5 态、可访问性、变体差异度自检结果。
- 缺失资产清单。
- 是否需要继续进入资产生成、动效、组件库补齐或 handoff 标注阶段。
