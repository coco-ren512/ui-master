# Generate HTML Draft（迭代模式主路径 + 0-1 HTML 模式）

迭代项目的视觉草稿生成主 workflow。**主输出 = HTML/CSS 视觉草稿**，供设计师在 Pencil/Figma 里参考落终稿。

⚠️ **本 workflow 取代了 Pencil 出图作为迭代模式默认路径**。Pencil 路径（`iterate-screens.md`）保留为 legacy，仅在用户显式要求时走。

## Stage Dispatch

- **`stage = iteration`**：走本文件主流程（下文第 0 节～第 7 节）。`_tokens.css` 用第 2 节的迭代模式模板（从 `iteration-tokens.json` 转译，含 LOCK 项）。
- **`stage = 0-1` 且用户显式要求 HTML 路径**：
  1. 跳过本文件第 0 节（前置校验里的 dna / iteration-tokens / iteration-brief 全部 N/A）
  2. `_tokens.css` 改用 `references/html-draft-template.md` 的 **"0-1 模式 `_tokens.css` 语义命名模板"** 段（色值从 `style-direction-brief.md` 取，按语义角色命名）
  3. 没有 Evolution Delta 计划（0-1 没有 Before）；用 `variant-strategy.md` 的 3 档配方（稳妥/风格化/异维度）替代
  4. 没有 sibling-flow Before 截图，每屏直接画 3 档 After
  5. 其余流程（icon 白名单、token 纪律、self-check、handoff）通用
- **`stage = 0-1` 默认**：仍走 Pencil 路径（`generate-via-pencil.md`），本文件不适用。

## 为什么走 HTML 而不是 Pencil

LLM 写 HTML/CSS 比写 Pencil batch_design 表达力强一个量级：
- 真字体加载（Google Fonts Figtree）
- 真 box-shadow / gradient / flex / grid
- CSS 变量直接绑 `iteration-tokens.json`
- iOS chrome 模拟（390×844 + 状态栏 + home indicator）
- 浏览器开就能看，不依赖 Pencil app

设计师审完 HTML 草稿 → 手工在 Pencil/Figma 里落终稿。**HTML = 视觉参考、设计沟通介质；终稿仍然是设计师工具里的文件**。

## 0. 前置校验

- ✅ `./current-product/dna.md`
- ✅ `./current-product/locked-tokens.json`
- ✅ `./style/iteration-direction-brief.md`
- ✅ `./style/iteration-tokens.json`（含 brand_green_role_map / radius_normalization_map / spacing_scale / shadow_tokens）
- ✅ `./research/product-research-brief.md` 且 `stage = 迭代`
- ✅ 蓝湖现有同流页 render PNG 可拉（用作 Before / sibling anchor）

任一缺失 → 不进入本流程。

## 1. 圈定影响的屏 + Evolution Delta 计划

读 PRD「要优化的需求」+ diff brief「演进/新增」段，列每个受影响屏 + 每屏 × 每档要演进的维度。

输出 `./screens-html/evolution-delta-plan.md`：

```markdown
# Evolution Delta 计划

## LoseSpeed
| 档位 | 组件 | 承自 | 演进维度 | from | to | 理由 |
|---|---|---|---|---|---|---|
| 微改 | Button | onboarding 现状 CTA | 圆角 / shadow | r16 + y2b4 | r14 + y1b3 | 着陆更克制 |
| 微改 | List item | pace 选项 | spacing 节奏 | 均匀 12px | hero 区 20px / 同类 8px | spacing scale 上身 |
| 中改 | Button | 上同 | 治理 | 实色填充 | inner highlight + soft glow | hierarchy 拉强 |
| ... |
```

这份 plan **就是 HTML 草稿的施工图**，写不出 delta 的档位不允许进入下一步。

## 2. 生成 CSS token 文件

把 `./style/iteration-tokens.json` 转成 `./screens-html/_tokens.css`：

```css
:root {
  /* === Brand (LOCK) === */
  --brand-primary: #05B100;
  --brand-success: #05B100;
  --brand-bg-tint: #E7F8E3;
  
  /* === Text (LOCK semantic) === */
  --text-primary: #202020;
  --text-secondary: #333333;
  --text-tertiary: #777777;
  
  /* === Surfaces === */
  --bg: #FFFFFF;
  --surface: #FAFAFA;
  --surface-2: #F2F2F2;
  
  /* === Spacing (4/8 base) === */
  --space-xs: 4px;
  --space-sm: 8px;
  --space-md: 12px;
  --space-lg: 16px;
  --space-xl: 24px;
  --space-2xl: 32px;
  --space-3xl: 40px;
  --space-4xl: 48px;
  
  /* === Radius === */
  --radius-xs: 2px;
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 16px;
  --radius-xl: 24px;
  --radius-hero: 40px;
  
  /* === Shadow === */
  --shadow-sm: 0 2px 4px rgba(0,0,0,0.09);
  --shadow-md: 0 2px 8px rgba(0,0,0,0.08);
  
  /* === Font === */
  --font: 'Figtree', -apple-system, BlinkMacSystemFont, sans-serif;
}
```

LOCK 项的色值 / 字体必须**逐字**对应 `locked-tokens.json` 的 LOCK 段。

## 3. 生成每屏的 HTML 草稿

按 `references/html-draft-template.md` 的骨架，每屏一个 HTML 文件：`./screens-html/<screen-id>.html`，文件内含 3 档 iPhone shell 并排（微改 / 中改 / 大改）。

每档 iPhone shell 必须：
- 严守 390×844 容器 + 47px 状态栏 + 21px home indicator
- 加载 Figtree（Google Fonts CDN，禁止用本地未确认的字体）
- 引用 `_tokens.css`，**所有色值 / 字号 / 圆角 / 阴影必须经 CSS 变量**，禁止硬编码 hex
- 严守 `evolution-delta-plan.md` 里该档该屏的 delta（每条 delta 在 HTML 里有对应 CSS 体现）
- 末尾 footer 附该档的 Evolution Delta 摘要（可见的小字注释）

### 关于 Before 列

每屏的 HTML 文件**只画 3 档 After**。"Before"另外单独一份 `./screens-html/<screen-id>-before.html`，内含：
- 有对应原画板 → 蓝湖 render PNG 嵌入 `<img>`
- 完全新增页 → 2-3 张 sibling-flow render PNG 缩略并排作为 style anchor

不允许把 Before 重画为 HTML——保留为真截图。

### 关于 icon / illustration

- **icon 源优先级**（按 `references/craft-rules.md` Rule 2）：
  1. 迭代模式有蓝湖切图 → 优先用 `<img src>` 引用 `./assets/icons/`
  2. 0-1 模式或迭代缺图 → 用 **Phosphor CDN webfont**（已在 `references/html-draft-template.md` 的默认 `<head>` 注入）+ `<i class="ph-fill ph-<name>"></i>`
- illustration：优先用蓝湖现有切图；如果是新增页需要新插画，**插入 `<div class="placeholder-illustration">` 占位** + 在 `./assets/illustration-prompts.md` 列出 images2 prompt（5 条规则见 `references/asset-image-gen-tool.md`）
- **禁用**：Material Icons / Material Symbols（Pencil 渲染坏）/ 细线 lucide / emoji 暂代 / inline SVG。**Phosphor CDN 例外允许**（见 craft-rules Rule 2 HTML 路径协议）

### 关于 LOCK 项

- 品牌色 `#05B100` 只能从 `var(--brand-primary)` 来，不允许直接 hex
- 字体只允许 Figtree
- LOCK 项被改动 → 草稿停下，问用户

## 4. 生成 index.html

`./screens-html/index.html`：列出所有屏 + Before + 3 档草稿的链接，附 evolution-delta-plan 链接 + LOCK 边界声明。

## 5. （可选）Mood 参考接 C 路径

若 hero 页（如 LoseSpeed 大改）需要 mood 灵感图：
- 按 `references/asset-image-gen-tool.md` 格式输出 prompt
- prompt 必须包含：现状参考图（蓝湖 render）+ 演进意图描述 + 负面约束 `no text, no UI chrome`
- 用户在 `/Users/coco/Downloads/index.html` 跑出图 → 下载到 `./screens-html/mood/`
- HTML 草稿里把 mood 图嵌入对应档位的 `<aside class="mood-ref">`，不替代主设计

## 6. Self-check

走 `workflows/self-check.md`，迭代模式 6b 段额外触发：
- Token 纪律：所有色值 / 字号 / 圆角 / 阴影必须经 CSS 变量；硬编码 hex / px 数值 → fail
- LOCK 保留：品牌色 / 字体 / logo 未改
- Evolution Delta 表完整：每个 After 档位有 delta + HTML 里能找到对应 CSS 变化
- 三档梯度视觉可区分：在浏览器里截图对比，三档不能像素级相似
- iOS chrome：状态栏 + home indicator 在每个 shell 里存在
- Before 是真截图：每个 `*-before.html` 含 `<img>` 引用蓝湖 render，没有重画
- icon / illustration 源白名单：HTML 中 `<img>` 都引用 `./assets/` 本地资源或蓝湖 render，没有外部 icon font

## 7. 交付

- `./screens-html/index.html` —— 入口页
- `./screens-html/_tokens.css` —— token 文件
- `./screens-html/<screen-id>.html` —— 每屏 3 档草稿
- `./screens-html/<screen-id>-before.html` —— Before 真截图
- `./screens-html/evolution-delta-plan.md` —— Evolution Delta 计划表
- `./screens-html/mood/` —— 可选 mood 参考图
- `./screens-html/iteration-html-report.md` —— 总报告：
  - 每屏 × 每档的 Evolution Delta 实施情况
  - Token 纪律检查结果
  - LOCK 边界检查
  - 已交给设计师手工落 Pencil/Figma 终稿的明确边界
- 浏览器开 `index.html` 即可全面审视

设计师审完 → 手工在 Pencil/Figma 落终稿；本 skill 不负责最终设计文件落地，**只产出可审视的视觉草稿与脚手架**。

## 铁律

- 主路径 = HTML，**不要再回 Pencil 路径**（除非用户显式要求）
- 所有色值 / 字号 / 圆角 / 阴影必须经 CSS 变量
- LOCK 项绝不能在 HTML 里被改
- Before 必须是真截图，不允许重画
- icon / illustration 优先蓝湖切图，没有的列 images2 prompt
- 写不出 Evolution Delta 的档位不允许出 HTML
