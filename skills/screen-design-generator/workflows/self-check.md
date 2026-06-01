# Self-Check

## 硬门槛

生成后必须完成 8 项检查（**Craft Gate 优先**，UI Designer Contract Gate 紧随其后）。不通过时列 required revisions，并停止输出终稿。

## 0. Craft Gate（工艺门槛 —— 最重要）

按 `references/craft-rules.md` 逐条过 8 条工艺 check：

- [ ] 主数字/数据**大小分级**（整数大、符号/小数缩小+半透明）
- [ ] 图标**填充统一族**（phosphor 600-700）；无细线默认图标、无 Material Symbols
- [ ] 间距**有节奏**（非均匀，hero 留白更大）
- [ ] 投影**统一柔和分层**，色调匹配元素
- [ ] **单签名色**，色值取自匹配的黄金参考；无渐变堆色/彩虹/浑浊中间调
- [ ] 有**唯一视觉主角**（非平均用力）
- [ ] 复用黄金参考 **≥2 个签名手法** + 状态栏沉浸
- [ ] **内容真实度**：每屏抽 3 条文案能反推产品域；列表 ≥ 6 项；数字 / 时间 / 用户名多样化；无 `<h1>Title</h1>` / `Card 1` / `User 1` 占位

任一不过 → required revisions 指明哪条、怎么改，修完重过，**不达标不交付**。

## 0a. Hero 类型自查（按 references/section-grammar.md "Hero 视觉规则"）

- [ ] 已按 brief 的 product domain 选定 Type A（image-led）或 Type B（data-led）
- [ ] Type A：背景图是否风格化非写实？暗色 overlay 是否存在？状态栏沉浸？文字居中？
- [ ] Type B：主数字是否分级处理（Rule 1）？背景是否纯色不抢戏？micro illustration ≤ 25% hero 高度？

## 0b. Image prompt 协议自查（按 references/asset-image-gen-tool.md 5 条规则）

仅在生成了 `./assets/illustration-prompts.md` 时触发：

- [ ] 每条 prompt ≥ 150 字符
- [ ] 每条都有显式 background 段
- [ ] URL 无 `${...}` / `{{...}}` 模板残留
- [ ] 长边在 1400-1800 范围
- [ ] 主体描述能反推产品域

## 0c. Icon 来源自查（按 craft-rules.md Rule 2）

- [ ] HTML 路径：`index.html` 含 Phosphor CDN `<link>`；组件用 `<i class="ph-fill ph-*">`；无 emoji 暂代、无 inline SVG
- [ ] Pencil 路径（legacy）：icon 引用 `./assets/icons/` 蓝湖切图或 `./assets/icon-prompts.md` 占位

## 0d. Next-step 协议自查（按 workflows/handoff.md "下一步建议协议"）

仅在 handoff 阶段触发：

- [ ] handoff 报告里 next-step 段含 4 步推理痕迹
- [ ] 1-3 条建议，每条带"解锁了什么 / 关闭了什么风险" + effort（S/M/L）
- [ ] 通过 4 条禁区自检（无重做 / 无越天花板 / 无超大块 / 无重复历史会话）

## 1. UI Designer Contract Gate

按 `references/universal-ui-designer-constraints.md` 检查：

- [ ] 设计系统优先：页面使用可复用 token 和组件规则，不是一次性视觉拼贴。
- [ ] 组件架构：核心组件有用途、变体、尺寸和状态覆盖。
- [ ] 状态矩阵：默认、hover、active、focus、disabled、loading、error、empty、extreme-content 中与页面相关的状态已体现或进入缺口。
- [ ] 响应式：移动、桌面或目标平台适配规则明确，列表/表格类内容有移动端处理策略。
- [ ] 可访问性：WCAG AA、焦点、触控目标、语义、非纯色状态表达、reduced motion 已考虑。
- [ ] 性能意识：没有无必要重图、复杂装饰或影响渲染效率的效果。
- [ ] 开发交付：token、组件 inventory、状态、响应式、QA 和缺口能交给下游实现。

任一不过 → required revisions 指明需要回 `style-direction-generator`、组件库，还是当前页面稿修正。

## 2. Token 合规

调用 `search_all_unique_properties` 检查：

- fillColor
- textColor
- strokeColor
- fontSize
- fontFamily
- fontWeight
- cornerRadius
- padding
- gap

所有颜色、字号、间距、圆角、阴影必须能回到 `DESIGN.md` token 或 style brief token。临时值必须解释来源并列为待规范化项。

## 3. 组件复用率

统计每个 section 的依赖组件：

- 合格线：≥ 80% section 引用 component-library 现有组件。
- 容器、布局 frame、文本节点不计入新组件。
- 不足 80% 时，required revisions 指向 `calocare-component-library`。

## 4. 5 态完整

每个变体必须有 5 个画板：

- Default
- Empty
- Loading
- Error
- Extreme

3 个变体合计 15 个状态画板。缺任何一个都不通过。

## 5. 可访问性

按 `references/accessibility-gate.md` 检查：

- 文本对比度 ≥ AA。
- 点击区 ≥ 44pt。
- 最小字号 ≥ 12。
- 状态不只靠颜色表达。
- 错误态有可恢复操作。

## 6. 变体差异度

3 个变体必须在至少 2 个维度上不同：

- 密度。
- 层级。
- 组件主导。
- CTA 强度。
- style pack。
- section 顺序。
- **tab bar 形态**（3 套不能共用同一 tab —— active 表达 / 中央 FAB / 明暗 / 全标签可变；但图标族、签名色保持一致）。

只改颜色、圆角、阴影或文案，不算有效差异。

- 迭代模式：本段（6）跳过，走 6b。

## 6b. 迭代模式额外检查（stage = 迭代 时必做）

### 路径分流
- **主路径（HTML 草稿）**：走"HTML 草稿"段
- **Legacy 路径（Pencil 出图）**：走"Pencil 前置 BLOCK"段（仅用户显式要求时）

### HTML 草稿（主路径）
- [ ] **Token 纪律**：grep 整个 `./screens-html/` 目录所有 `.html` / `.css`，所有 color/background/border-color/font-family/font-size/box-shadow/border-radius **必须经 CSS 变量**（`var(--*)`）；硬编码 hex / px 容器几何例外（仅 390/47/21/134/5 等 iOS 规范值）。任何硬编码品牌色或字体名 → fail
- [ ] **LOCK 保留**：`_tokens.css` 里 `--brand-primary: #05B100` / `--font: Figtree` 未被改；HTML 文件中 `--brand-primary` 未被局部覆盖
- [ ] **Evolution Delta 表完整**：`evolution-delta-plan.md` 含每屏 × 每档的 delta；每个 HTML 文件的 `<details class="delta-footer">` 内容与 plan 对应；缺失 → fail
- [ ] **三档梯度视觉可区分**：在浏览器里把同屏 3 档截图横向并排，三档不能像素级相似；写在报告里"三档差异点"段
- [ ] **iOS chrome**：每个 `.iphone` shell 都有 `.status-bar` + `.home-indicator`，无遗漏
- [ ] **Before 真截图**：每个 `*-before.html` 含 `<img>` 引用 `./assets/sibling-renders/` 蓝湖 render；不允许 HTML 重画现状
- [ ] **icon / illustration 源白名单**：`<img>` 都引用 `./assets/icons/` 或 `./assets/sibling-renders/` 本地资源；HTML/CSS 里无外部 icon font（Material Icons / Phosphor web font 等）
- [ ] **mood 参考（可选）**：若 hero 大改用了 mood 图，必须放在 `./screens-html/mood/` 并在 `<aside class="mood-ref">` 嵌入，对应 prompt 在 `illustration-prompts.md`

### Pencil 前置 BLOCK（legacy 路径，对应 iterate-screens.md §0a）
- [ ] **PRE-1 流类型 scope**: pool 源必须全部来自被迭代的同一条流（onboarding ↔ onboarding；不允许从主 App / 付费页混入）。报告里每个 ref 必须标 `source-flow: <flow-type>`。混流 → fail
- [ ] **PRE-1 组件覆盖**: .pen 顶部 x:-1500 区域有 component pool，含至少 Button / Card / List item / Chip / Progress / **Illustration / Icon set** 7 类；每个 After 画板 ≥ 1 个 ref 指向 pool
- [ ] **PRE-2 有对应**: Before 画板根 child = 1 个 image 节点（蓝湖渲染图）+ 0-N 个红色 annotation；没有原生 text/rectangle/icon 节点
- [ ] **PRE-2 NEW 页**: 完全新增页（NEW）的 Before 不允许空白；必须含 2-3 张 sibling-flow 现有页 render PNG + 标题"Sibling Flow Style Anchor"
- [ ] **PRE-3**: `search_all_unique_properties` 扫所有 `fontFamily`，**0 个** lucide / phosphor / Material Symbols

### 迭代质量门
- [ ] **关键色匹配**：CTA / 主按钮 / 进度 / active chip 用色必须 ∈ `iteration-tokens.json` 的 `brand_green_role_map` 角色色；token 外的临时色（如 `#253241` 这类发明 navy）→ fail
- [ ] 一致性：未改动区域与 Before 100% 一致（截屏 diff 对照）
- [ ] LOCK 边界：对照 `./current-product/locked-tokens.json`，brand color / logo / font family 未动
- [ ] **DNA 血缘 ≥ 90%（不是 instance 复用率）**：每个 After 组件能 trace 到 pool 某个 ref + 列出 evolution delta（from / to / why）；1:1 exact instance（与 pool 像素一致）→ fail，原因"搬运不是设计"；完全无血缘 → fail，原因"失锚"
- [ ] **Evolution Delta 表完整**：每个 After 画板末尾必须有 Evolution Delta 列表，每个组件一行；缺失或空 → fail
- [ ] 改动 trace：每个改动能 trace 回 `./style/iteration-direction-brief.md` 的某条「演进」或「新增」
- [ ] 3 档改动梯度成立：微/中/大三档改动幅度可区分，不是同一改动的颜色变种
- [ ] **大改档黄金参考引用 ≥ 2**：必须显式列 `引用了 <gold-ref-id> 的 <signature-move>` 至少 2 条（如 `gentler-soft-data 的径向光晕` + `数字大小分级`）；grep 不到 → 大改档 fail，重画
- [ ] **占位色隔离**：临时占位色（如 `#3C3C3C`）必须标记 `placeholder_pending`，独立于 token compliance 统计；不允许混入正式 unique fills 列表

## 输出格式

```markdown
## Self-Check

- Craft Gate（8 条工艺）：pass / fail，未过项：...
- UI Designer Contract Gate：pass / fail，未过项：...
- Token 合规：pass / fail
- 组件复用率：pass / fail，复用率 x%
- 5 态完整：pass / fail
- 可访问性：pass / fail
- 变体差异度（含 tab 差异）：pass / fail

### Required Revisions

- ...
```
