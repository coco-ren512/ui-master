# Readdy Patterns — 从 readdy.ai 借鉴的 7 个 prompt 工程模式

> 2026-05 期间观察 readdy.ai 这类 agentic UI generator 后总结的 7 个**通用**模式，
> 已落到 UI Master 的相应 skill 里。本文档**只总结模式**，不放原文 prompt。

## 1. 角色色硬绑（color token role binding）

**问题**：LLM 生成页面时容易在 HTML 里直接写 hex literal，导致颜色用法散乱、token 系统形同虚设。

**模式**：上游 style skill 强制输出**角色化**的 CSS 变量命名（`--color-primary` /
`--color-text-secondary` / `--color-success` 等），下游页面生成 skill 在 HTML 里
**只能引用 var**，**禁止直接写 hex**。审计时随机抽 3 个颜色用法，必须从 var 名能反推角色。

**落到**：
- `style-direction-generator/references/output-schema.md` Semantic Token Contract → Naming Convention 段
- `screen-design-generator/references/craft-rules.md` Rule 5

## 2. 内容真实度（content realism）

**问题**：LLM 生成页面时填占位文字（`<h1>Title</h1>` / `Card 1` / `User 1`），稿子看起来像空架子，没设计感。

**模式**：硬性要求每个列表 / 卡片网格至少 N 项真实条目（如 ≥6），文案锚定 brief 的产品域，
数字 / 时间 / 用户名 / 评分多样化，禁止占位。**自检**：随机抽 3 条文案，必须能反推产品域。

**落到**：
- `screen-design-generator/references/craft-rules.md` Rule 8

## 3. Icon 来源协议（icon source whitelist）

**问题**：LLM 在 HTML 里随手用 emoji 或 inline SVG，在 headless / Figma 渲染时会破。

**模式**：HTML 路径强制 **Phosphor CDN webfont**（`<i class="ph-fill ph-house">`），
设计师在 Figma 用同名插件能 0 下载导入。**禁** emoji 暂代 / inline SVG / Material Symbols。
Pencil 路径用蓝湖切图 / 占位 + icon-prompts 清单。

**落到**：
- `screen-design-generator/references/craft-rules.md` Rule 2
- `screen-design-generator/references/html-draft-template.md`（默认 head 注入 Phosphor CDN）

## 4. Stage Dispatch（mode-aware workflow）

**问题**：0-1 模式 vs iteration 模式的输入 / 流程 / 文件命名差异大，单一 workflow 容易写穿。

**模式**：在 workflow 顶部加 dispatch 段，按 PRD 的 `stage` 字段分流：
- `stage=0-1` → 走 0-1 主流程，读 `style-direction-brief.md`
- `stage=iteration` → 走迭代主流程，读 `iteration-direction-brief.md` + `iteration-tokens.json`

**落到**：
- `screen-design-generator/workflows/generate-html-draft.md` 顶部 Stage Dispatch 段
- `screen-design-generator/workflows/intake-and-validate.md` stage-aware 校验

## 5. 图片 prompt 5 条硬规则（image prompt hygiene）

**问题**：LLM 写素材 prompt 时偷懒（短 prompt / 没 background / 留模板变量 / 默认超大尺寸 /
微调命中缓存返回旧图）。

**模式**：5 条硬规则：
1. prompt **≥ 150 字符**
2. **必须**显式 background 段
3. URL **禁** 模板变量 `${...}`
4. 长边 **1400-1800px** 默认
5. **重生成必须显著改 prompt**（避免命中语义缓存）

**落到**：
- `screen-design-generator/references/asset-image-gen-tool.md`

## 6. Hero Type A/B 决策（design-led vs data-led）

**问题**：首页 hero 区按 product domain 应该走完全不同的视觉策略，但 LLM 默认产出"通用 hero"。

**模式**：按 PRD `industry` 字段（8 枚举值）+ style pack override 决策：
- **Type A image-led**（wellness / social / photo-video）：整背景图 + 暗色 overlay + 居中文字
- **Type B data-led**（fintech / productivity / saas / graphics）：纯色底 + 主数字焦点

**落到**：
- `screen-design-generator/references/section-grammar.md` Hero 视觉规则段 + 决策树

## 7. Next-step 4 步推理（actionable suggestions）

**问题**：handoff 报告末尾常给空话（"完善细节 / 优化页面"），设计师拿到没意义。

**模式**：写 next-step 前**强制**model 内推 4 步：
1. 设计师 / 团队在建什么？
2. 现在已经有什么？
3. 离可用 / 可交付还差什么？
4. 哪几步最有效推进项目？

推完才能写 1-3 条具体建议，每条带"解锁了什么 / 关闭了什么风险" + effort 估计（S/M/L）。

**落到**：
- `screen-design-generator/workflows/handoff.md` "下一步建议协议" 段

## 没抄的（明确剔除）

| 模式 | 为什么不抄 |
|---|---|
| 反 jailbreak 协议 | 内部使用，无需 |
| React/SEO/Stripe/Supabase 规则 | UI Master 输出设计文件不是 web app |
| "casual friend" 人设 + slang | 设计协作需要更专业 |
| 6 屏官网最低门槛 | iOS 单页应用不适用 |
| 浏览器 storage / 表单 / 数据库 schema 规则 | 全部 N/A |

## 设计师语言约束（bonus）

虽然这条不算"模式"，但来自同一思路：handoff 报告的读者是设计师，所有文字必须用
设计师视角的语言（描述视觉决策，不是文件路径 / class 名）。已落到
`screen-design-generator/workflows/handoff.md` 顶部。
