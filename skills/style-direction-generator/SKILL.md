---
name: style-direction-generator
description: 当需要从 PRD、产品背景、竞品链接、截图、参考图、风格图、多图风格包、Pinterest/Behance/Dribbble 等 UI 灵感搜索或蓝湖资料中分析 App 竞品风格、沉淀可追加竞品/风格资产库、生成产品视觉方向、资产风格方向与 DESIGN.md 风格草案时使用；适合 0-1 和迭代产品定调，不负责直接产出最终页面稿或完整组件库。
---

# Style Direction Generator

## 入口判断

- 用于：PRD 到视觉方向、App 竞品风格分析、参考图/截图风格提炼、联网搜索 UI 灵感、多图风格包沉淀、3 个以上竞品参考整理、0-1 产品定调、迭代产品风格延展、icon/插图/照片/贴纸/3D/AI 生成图资产风格定义、生成 `DESIGN.md` 风格草案。
- 不用于：只搭一个具体页面、不需要竞品分析的组件库维护、纯前端功能开发、最终 `.figma` 交付。

## 启动动作

1. 若已有 `Product Research Brief`，先读取它，并把其中的产品阶段、目标用户、关键场景、核心任务、信任要求和既有约束作为事实基础。
2. 若用户只给了 PRD 且产品理解仍不充分，先使用 `prd-product-research` 补齐研究 brief，再进入本 skill。
3. 判断任务是 0-1 产品还是迭代产品（看 Product Research Brief 的 stage 字段，没有就先问用户）：
   - **0-1** → 继续走下面的 4-24 步常规流程
   - **迭代** → 跳到 `workflows/capture-current-product.md` 完成现状 DNA 捕获，再走 `workflows/iterate-existing-product.md`；常规流程的"风格定调/选包/竞品"步骤跳过，因为主锚点已是现有 DNA
4. 读取 `workflows/main.md`。
5. 读取 `references/global-style-preferences.md`，并把其中的 reference-first、iOS 26 宽松布局、icon system 必填规则作为默认门槛。
6. 读取 `references/universal-ui-designer-constraints.md`，把 `design-ui-designer.md` 抽象出的通用 UI 约束作为所有项目的设计系统、组件状态、响应式、可访问性和开发交付底线。
7. 读取 `references/style-match-scoring.md`，用硬门槛和 100 分矩阵解释风格选择。
8. 读取 `references/accessibility-style-gate.md` 和 `references/style-output-checklist.md`，作为风格输出验收门槛。
9. 读取 `references/style-pack-selection-guide.md`，用 P0/P1/P2 和产品场景 shortlist 选择内置风格包。
10. 读取 `references/taxonomy.md` 和 `references/source-sites.md`。
11. 若需要避免常见审美跑偏，读取 `assets/anti-pattern-library/catalog.json`。
12. 若任务需要更完整的品牌/研究/交付方法，读取 `references/agency-design-learnings.md`。
13. 若分析 AI UI 生成工具或设计系统内置方式，读取 `references/paico-style-system-learnings.md`。
14. 若要新增竞品资产，读取 `workflows/add-reference.md`。
15. 若要从榜单批量入库，读取 `workflows/ingest-qimai-ranking.md`。
16. 若要从 Behance / Dribbble 等 UI 灵感站点入库，读取 `workflows/ingest-ui-inspiration.md`。
17. 若用户要求“你自己去 Pinterest / Behance / Dribbble 搜索并提炼”，读取 `workflows/web-style-scouting.md`。
18. 若用户要求更新/扩展/刷新趋势库或参考库，读取 `workflows/refresh-trend-library.md`。
19. 若用户提供参考图、截图、风格图或说“要这种类型的风格”，读取 `workflows/reference-image-anchor.md`。
20. 若用户提供多张图并要求“提炼、内置、以后复用、风格包”，读取 `workflows/build-style-pack-from-images.md`。
21. 若用户后续给图并要求按已有风格生成方向，读取 `workflows/match-style-pack.md`。
22. 若 PRD 或平台需要 Android / Material / AI / 推荐 / 生成 / 智能匹配 / 触感温度 / icon / 插图 / 照片 / 贴纸 / 3D / AI 生成图，读取 `assets/rule-packs/catalog.json` 并按需读取对应规则包。
23. 若涉及第三方 icon / 插图 / 照片 / 贴纸 / 3D / AI 参考资产，读取 `references/asset-license-risk.md`。
24. 若要输出资产风格方向或资产 prompt，读取 `workflows/generate-asset-style.md`。生成插画/照片/mood board/装饰图的 prompt 末尾必须按 `references/asset-image-gen-tool.md` 的格式附「推荐模型/尺寸/参考图/负面约束」，对接 `/Users/coco/Downloads/index.html` (images2 工具) 出图；该工具**仅用于素材层，不用于 UI 设计层**。
25. 若要输出视觉方向，读取 `workflows/generate-style-direction.md`。

## 内置资产

- ⭐ 黄金参考库（审美天花板，**生成前必先匹配并贴着复刻**）：`assets/gold-reference-library/`
- 黄金参考索引（含 taste_profile）：`assets/gold-reference-library/catalog.json`
- 竞品资产库：`assets/app-competitor-library/`
- 竞品索引：`assets/app-competitor-library/catalog.json`
- 竞品卡片：`assets/app-competitor-library/apps/`
- 方向预设：`assets/app-competitor-library/style-directions/`
- 可视化参考板：`assets/app-competitor-library/reference-board.html`
- UI 灵感库：`assets/ui-inspiration-library/`
- 反向风格库：`assets/anti-pattern-library/`
- 多图风格包库：`assets/style-packs/`
- 风格包索引：`assets/style-packs/catalog.json`
- 风格包卡片：`assets/style-packs/packs/`
- 风格包可视化预览：`assets/style-packs/previews/style-pack-visual-preview.html`
- 叠加规则包库：`assets/rule-packs/`
- 叠加规则包索引：`assets/rule-packs/catalog.json`
- 平台规则包：`assets/rule-packs/platform/`
- 功能规则包：`assets/rule-packs/feature/`
- 资产规则包：`assets/rule-packs/asset/`
- 默认来源覆盖说明：`assets/source-packs/default-source-coverage.md`
- 七麦种子榜单：`assets/qimai-ranking-seeds/`
- 追加模板：`assets/templates/`
- 风格包模板：`assets/templates/style-pack.md`
- 七麦榜单导入脚本：`scripts/ingest_qimai_ranking.py`
- UI 灵感导入脚本：`scripts/ingest_ui_inspiration.py`
- AI UI 生成器风格系统学习：`references/paico-style-system-learnings.md`
- ⭐ 迭代主 workflow：`workflows/iterate-existing-product.md`
- ⭐ 现状 DNA 捕获 workflow（支持 DESIGN.md / Figma MCP / 蓝湖 MCP / 截图四源）：`workflows/capture-current-product.md`
- ⭐ 资产生成工具对接（images2，仅素材层）：`references/asset-image-gen-tool.md` → `/Users/coco/Downloads/index.html`

## 工作边界

- 可以输出：竞品矩阵、风格方向、视觉关键词、色彩/字体/圆角/密度建议、icon/插图/照片/贴纸/3D/AI 生成图资产方向、资产 prompt、`DESIGN.md` 草案。
- 若已有 `Product Research Brief`，不得重复改写其中的产品事实；只有在发现证据缺口时，才补充研究问题。
- **铁律（mode-aware）**：
  - **0-1 模式**：风格不能凭空定调，更不能按行业类别"猜"。生成前必须先在 `assets/gold-reference-library/catalog.json` 匹配 1-2 个黄金参考，读其 `dna.md`，贴着精确 DNA（色值/字阶/间距/图标族/签名手法）复刻。没有锚点 → 不出方向；库里没匹配项 → 先请用户提供"审美天花板"截图入库再生成。
  - **迭代模式**：主锚点是 `./current-product/dna.md`（现有产品自己的 DNA），不是黄金库。黄金库**仅在 EVOLVE/FREE 维度**作为次级灵感被有限引用，**绝不替换 LOCK 项**（品牌色/logo/字体家族默认 LOCK）。没有 current-product DNA → 不出方向，先跑 `workflows/capture-current-product.md`。改动 LOCK 项必须用户显式批准并写入 brief。
- 次级来源（黄金库不足时补充）：用户参考图、已内置风格包、竞品资产或公开 UI 灵感来源，并说明转译依据。
- 推荐方向必须有评分和反向风格校验：使用 `references/style-match-scoring.md`，并列出命中的 anti-pattern 与规避方式。
- 移动端默认偏向 iOS 26 的宽松布局感：内容优先、控件成独立功能层、留白更足、导航/浮层不挤压主内容。
- icon 不是附属项：视觉方向必须补齐 icon system，包括风格、线宽、尺寸、状态、Tab icon、功能 icon、徽章/贴纸 icon 和禁用规则。
- 叠加规则不能覆盖主风格：`material-3-expressive` 是平台/趋势层，`ai-native-ui` 是功能结构层，`asset-style-generator` 是资产风格层，`tactile-human-warmth` 是可选视觉风格包。
- 资产风格属于定调阶段：可以定义 icon、插图、照片、贴纸、badge、3D、AI 生成图的风格系统和 prompt；真正生成图片或导出素材要交给后续资产生成流程。
- 动效只输出 motion mood / handoff，不在本 skill 里生成完整 motion system；完整动画规范应交给后续动效流程。
- 不直接复制第三方 App 截图、商标、专有插图或受版权保护图片。
- 从 Pageflows、Mobbin、Refero、七麦数据、Behance、Dribbble 等站点取样时，只记录来源链接、截图路径、人工观察和风格结论。
- 用户喂图时，只提炼可迁移的视觉规则和组件语气；不得照抄具体画面、角色、商标、插画或受保护素材。
- 第三方资产默认 reference-only，除非用户能证明授权；用 `references/asset-license-risk.md` 标记风险。
- 风格输出必须通过 `references/accessibility-style-gate.md` 和 `references/style-output-checklist.md`，否则列出 required revisions。
- 风格输出必须继承 `references/universal-ui-designer-constraints.md`：不只给视觉情绪，还要给设计系统基础、组件状态、响应式、可访问性和开发交付约束。
- 可复用风格输出应尽量提供 semantic token contract：颜色、字体、圆角、阴影、导航、状态、图表和 icon 状态都要有可迁移的角色定义。
- 多图喂入时，优先沉淀成 `style pack`：保存风格 DNA、使用/禁用规则、来源路径或链接；不默认复制第三方原图进 skill。
- 后续按风格包生成设计方向时，必须先匹配 PRD、人群、地区、竞品、已有组件和可访问性；风格包不能覆盖产品信任要求。
- 不绕过登录、验证码、反爬、付费墙或站点访问限制；优先使用用户导出的榜单、用户提供的截图、公开 App Store 元数据。
- 若后续进入组件库沉淀，交给 `calocare-component-library`。
- 若后续进入具体页面设计稿，交给 `screen-design-generator`，并传递 `Product Research Brief`、`Style Direction Brief` / `DESIGN.md`、组件库资料和缺失证据。

## 收口动作

最终说明应包含：

- 使用了哪些竞品或参考来源。
- 推荐了哪一条主视觉方向，备选方向是什么。
- 是否新增了竞品资产卡片。
- 是否需要继续进入组件库、`screen-design-generator` 页面稿、资产生成或动效阶段。

## 输出文件命名约定

- `stage=0-1` 模式：输出到 `./style/style-direction-brief.md`
- `stage=iteration` 模式：输出到 `./style/iteration-direction-brief.md`
- 配套：`iteration-tokens.json` 仅 iteration 模式生成

下游 `screen-design-generator` 按 stage 读对应文件。
