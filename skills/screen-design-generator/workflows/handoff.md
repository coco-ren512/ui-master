# Handoff

## 🎨 设计师语言约束（贯穿本 workflow 所有产出）

handoff 报告的读者是**设计师**，不是工程师。所有面向 handoff 的文字
（变体差异表 / 推荐方案理由 / 自检报告 / 缺失资产清单 / next-step 建议 / 动效透传等）
**必须用设计师视角的语言**——描述**他们能直接看到的视觉决策**，
**不要**描述文件路径 / class 名 / token 变量名 / 函数名 / 行号。

### 翻译规则（强制）

| ❌ 工程语言（禁用） | ✅ 设计师语言（必须） |
|---|---|
| 在 `src/pages/home/page.tsx` 加了 hero section | 首页顶部加了一个全屏 hero 区，文案居中、底部 CTA 一个 |
| 引用了 `var(--color-primary)` | CTA 用了 brief 里定的暖橘 #E8825A，跟整页 dusk 调对应 |
| 调用了 `_tokens.css` 第 12 行的 `--shadow-glow` | CTA 周围加了一圈柔和的暖色光晕，让它从深紫底里浮出来 |
| `<i class="ph-fill ph-moon-stars">` | sessions 列表每行左侧用月亮 / 树叶 / 风的填充小图标 |
| Phosphor CDN 自动注入 head | icon 从 phosphor 直接调用，**设计师在 Figma 用同名插件能 0 下载导入** |
| build_project_check pass | 草稿在浏览器开正常，没有视觉断裂 |
| `tier=balanced` 变体跳过 token compliance check | 中改这一档目前色板还有一处自由发挥，等你定稿 |
| section-grammar Rule 5 fail | 配色克制规则没过——某个角色色被发明了，不在 brief 里 |
| 引用 `references/craft-rules.md` Rule 8 | 列表项的文案我都换成了真实业务场景，没用 Card 1 / Title 这种占位 |

### 翻译原则

1. **从"我做了什么"切到"你（设计师）看到什么"** —— 视角换成 design review 的第一人称视角
2. **从"位置"切到"视觉"** —— 不说 "在第几行"，说 "在 hero 区右上角 / 卡片底部 / sticky bottom"
3. **从"机制"切到"意图"** —— 不说 "调用 token X"，说 "为了让 X 跟整页氛围对应"
4. **保留必要的设计术语** —— `hero` / `eyebrow` / `CTA` / `kerning` / `baseline` 这些是设计师熟悉的，可以直接用
5. **保留 brief 锚点** —— 提到具体选择时，挂回 brief：`"按 K3 字体 LOCK 保留 Figtree"` 比 `"用了 var(--font)"` 强

### 例外：开发交付段

只有当 handoff 明确进入 **handoff-flow 分流** 段（设计师确认进入标注 / 切图 / 开发对接）
时，可以恢复部分工程语言（标注哪个画板 / 切哪些图层 / 哪些组件待 token 化）——
**因为那一段的读者已经切换到开发 / 标注师**。

### 自检

handoff 报告交付前抽 3 段读：

- [ ] 任意 3 段是否都"换成设计师视角"读得通？
- [ ] 是否出现 ≥ 1 个文件路径（如 `src/...` / `_tokens.css`）？→ 出现就 fail，翻译它
- [ ] 是否出现 ≥ 1 个 `var(--*)` token 名？→ 出现就 fail，翻译它（换成色值描述 + brief 锚点）
- [ ] 是否出现 ≥ 1 个 class 名（如 `.hero-content` / `tier=balanced`）？→ fail，翻译它

任一 fail → 改完再交付。

---

## 输出对比报告

按 `references/output-schema.md` 输出 markdown 报告，包含：

- 页面类型。
- 上游引用。
- 3 个变体差异表。
- 推荐方案。
- 自检通过情况。
- 缺失资产清单。
- 下游分流建议。

## 缺失资产清单

列出需要后续资产流程处理的内容：

- icon 数量与用途。
- 插图数量与用途。
- 图片占位用途。
- 空态资产。
- 品牌资产缺口。

不在本 skill 内生成实际图片。

## 动效透传

从 style brief 读取 motion mood，只标注：

- 需要动效的位置。
- 动效目的。
- 风险或禁用点。

完整 motion system 交给后续动效流程。

## handoff-flow 分流

若用户确认某个变体进入标注 / 切图：

- 输出推荐变体名。
- 输出需要标注的画板列表。
- 输出组件缺口和 token 缺口。
- 建议进入 handoff-flow。

## 下一步建议协议（next-step）

handoff 报告末尾给设计师 **1-3 条具体下一步建议**。**禁空话**（不要 "完善细节 / 优化页面"）。

### 写 next-step 前的强制 4 步推理

每次给建议前，**先在脑中过这 4 个问题**（可写进 thinking 段，不必出现在最终输出）：

1. **设计师 / 团队在建什么？** 终态产品是什么？这次草稿是为了哪个 milestone？
2. **现在已经有什么？** 本草稿覆盖了哪些 section / 状态 / 变体？哪些组件已稳定？
3. **离"可用 / 可交付"还差什么？** 缺哪些屏 / 状态 / asset / 决策？
4. **哪几步最有效推进项目？** 优先级排序——做完哪步能解锁最多后续工作？

**推完才能写建议**。没过这 4 步直接写 "建议下一步生成详情页" → fail。

### Next-step 输出格式

```markdown
## 下一步建议

按推进价值排序：

1. **<动作>** — <理由：解锁了什么 / 关闭了什么风险>。
   预估 effort：<S / M / L>
2. **<动作>** — <理由>。预估 effort：<S / M / L>
3. **<动作>** — <理由>。预估 effort：<S / M / L>
```

### 合格建议 vs 不合格

| ❌ 不合格（空话） | ✅ 合格（具体可执行） |
|---|---|
| 完善细节 | 跑 settings / profile 两屏的稳妥版草稿，闭环 onboarding → home → settings 主链路 |
| 优化页面 | 把 hero 区 micro illustration 接入 images2 prompt，让设计师在 Figma 替换 placeholder |
| 增加变体 | 补 home 的"暗色模式"变体（brief K3 注明 LOCK 项可生 dark 派生），覆盖夜间使用场景 |
| 完善设计系统 | `_tokens.css` 缺 `--color-warning` / `--color-info`，补完之后状态系统才完整可用 |

### Next-step 禁区

- ❌ 推荐重做本草稿覆盖过的内容
- ❌ 推荐违反 LOCK 项 / 越过 AI 设计天花板的工作（如"做 brand identity"、"做 motion system 终稿"）
- ❌ 推荐用户没明示要做的大块工作（如"补全 settings flow 6 屏"——除非用户问了）
- ❌ 重复历史会话已建议过的（设计师会烦）

## 结束前检查

- `.pen` 文件位置已说明。
- 3 个主变体缩略图已给用户看。
- 15 个状态画板完整。
- required revisions 为空。
- anti-pattern 警告已透传。

## Figma 导出（HTML 主路径专用）

当输出是 HTML 草稿（迭代模式或 0-1 模式 HTML 分支），告知用户两条 Figma 导入路径：

### 已存在 report 时的 append 协议

执行 handoff 前先检查 `./screens-html/iteration-html-report.md`（迭代模式）或
`./screens-html/html-draft-report.md`（0-1 HTML 模式）是否已存在：

- **不存在** → 按 `references/output-schema.md` 完整生成，包含下面的 Figma 段
- **已存在但缺 Figma 段**（grep `"## Figma 导入"` 无匹配）→ **append**
  下文 Figma 段到文件末尾，不重写已有内容
- **已存在且已有 Figma 段** → 跳过（避免重复 append）

这条规则保证旧项目（report 在本协议加入前生成）只增量补 Figma 段。

### 路径 A：html.to.design 插件（推荐，**保留 Auto Layout**）

1. 在 Figma 装 [html.to.design](https://www.figma.com/community/plugin/1159123024924461424) 插件
2. 本地 `cd ./screens-html && python3 -m http.server 8080` 起静态服务
3. Figma 里打开插件 → 粘贴 `http://localhost:8080/<screen-id>.html` → import
4. 插件会把 `<div>` 转 Frame、Flexbox 转 Auto Layout、`var(--*)` token 映射为 Local Variables

**质量提示**：
- token 命名好（如 `--color-primary`），导入后 Figma Local Variables 自动按语义分组
- 列表项独立 → 导入后用 "Convert to Component" 复用
- 阴影 / 圆角 token 在 Figma 里以 Effect Style / Corner Radius 落地

### 路径 B：Builder.io Figma 插件（备选）

适合需要双向同步代码 ↔ 设计的工作流。导入精度略低于 html.to.design，但能从 Figma 反向生成代码。

### 不推荐路径
- ❌ **截图导入**：丢失全部 token / 层级 / 文本，只剩位图
- ❌ **Figma to Code 反向**：本 skill 不消费 Figma 输出

### handoff 报告里追加段落

```markdown
## Figma 导入

- 推荐：html.to.design 插件 + 本地 http.server
- screens-html 文件位置：./screens-html/
- _tokens.css 已用语义命名，可自动映射 Figma Local Variables
- 导入后建议手工：把 _tokens.css 的 12-16 个 color var 在 Figma 里建为 Color Style / Variable
```
