# Generate Style Direction Workflow

## 输入

尽量收集：

- PRD 或需求摘要
- 产品阶段：0-1 / 迭代
- 目标用户
- 行业与信任要求
- 竞品链接或截图
- 参考图 / 风格图 / 已有截图
- 已有组件库 / 蓝湖 / Figma / DESIGN.md
- 需要避开的风格

若用户提供参考图或说“要这种类型的风格”，先读取 `workflows/reference-image-anchor.md`，把图片拆成风格锚点，再继续做竞品和产品约束校准。

若用户提供多张图或指定已内置风格包，读取 `assets/style-packs/catalog.json`，并按 `workflows/build-style-pack-from-images.md` 或 `workflows/match-style-pack.md` 处理。

若用户需要先看风格是否对味，打开 `assets/style-packs/previews/style-pack-visual-preview.html`，用其中的 P0/P1/P2、mobile mini preview、icon 样张、组件语法、资产语言和禁用项辅助选择；该预览只用于审美校准，不替代评分和硬门槛。

每次推荐方向前，读取 `references/style-match-scoring.md` 和 `assets/anti-pattern-library/catalog.json`：

- 先过硬门槛：Reference、Trust、Accessibility、Copyright、Platform。
- 再输出 100 分评分和信心等级。
- 列出最可能误入的 anti-pattern，以及这次如何避开。

同时读取 `references/style-pack-selection-guide.md`：

- 先按产品类型 shortlist 3 个候选包。
- 若没有强用户参考图，优先从 P0 候选开始筛选。
- 选中 P0 包时必须读取该包的 `Icon Visual Rules`、`Component Mini Preview`、`Product Adaptation Examples`，并转译进 Icon System、核心组件和产品适配说明。
- P1 可作为行业/功能强化，P2 只作为特殊场景或备选。
- 输出为什么 rejected，避免只展示最后一个推荐。

同时读取：

- `references/accessibility-style-gate.md`：检查风格级可读性、触控、颜色语义、玻璃/纹理风险。
- `references/asset-license-risk.md`：检查第三方 icon、插图、照片、贴纸、截图的 reference-only / direct-use 风险。
- `references/style-output-checklist.md`：收口前做风格输出验收。
- `references/paico-style-system-learnings.md`：需要把风格转成可复用系统时，补齐 semantic token contract 和多场景预览检查。

若 PRD、平台或风格目标触发叠加规则，读取 `assets/rule-packs/catalog.json`：

- Android / 跨平台 / Google Material 倾向：读取 `assets/rule-packs/platform/material-3-expressive.md`。
- AI / 推荐 / 生成 / 智能匹配 / agentic workflow：读取 `assets/rule-packs/feature/ai-native-ui.md`。
- icon / 插图 / 照片 / 贴纸 / badge / 3D / AI 生成图 / asset prompt：读取 `assets/rule-packs/asset/asset-style-generator.md`，必要时再读取 `workflows/generate-asset-style.md`。
- 需要有人味、触感、贴纸、纸感或避免 AI 模板感：优先从 style pack 选择 `tactile-human-warmth`，而不是把它当功能规则。

开始生成方向前，必须过一遍 `references/global-style-preferences.md`：

- 先确认参考来源：用户图、风格包、竞品、UI 灵感站点或已有产品截图。
- 移动端布局默认按 iOS 26 宽松布局倾向校准，不做过密的信息堆叠。
- 方向输出必须补齐 icon system；如果 icon 证据不足，明确列出需要补采或补生成的 icon 集。
- 只输出 motion mood / handoff，不在本流程生成完整 motion system。

## 输出结构

1. 产品风格判断
2. 品牌基础快照
3. 用户/研究证据快照
4. Reference Evidence Gate
5. Reference Image Anchor（如有）
6. Style Pack Match（如有）
7. Style Match Score
8. Anti-pattern Gate
9. Rule Pack Overlays（如有）
10. 竞品矩阵
11. UI 灵感矩阵
12. 方向方案 A/B/C
13. 推荐方向
14. iOS 26 Layout Check
15. Icon System
16. Asset Style System
17. Semantic Token Contract
18. Preview Context Checks
19. Generation Planning Mode
20. AI Native UI Check（如有）
21. Accessibility Style Gate
22. Asset License Risk
23. Style Acceptance
24. DESIGN.md 草案
25. 资产风格与 prompt 方向
26. 组件库影响
27. Handoff 下一步

## 方向方案模板

每个方向写清楚：

- Direction name
- Suitable for
- Mood keywords
- Interface density
- Color system
- Typography
- Shape and elevation
- iOS 26 spacious layout translation
- Icon style
- Icon visual rules
- Icon system coverage
- Component mini preview
- Product adaptation examples
- Rule pack overlays
- Illustration style
- Photo style
- Motion mood / handoff only
- Accessibility / inclusion risk
- Evidence confidence
- Match score
- Anti-pattern risks
- Core components
- Risks

## 推荐规则

优先选择同时满足这些条件的方向：

- 能支撑核心业务任务
- 符合用户信任预期
- 能吸收参考图的可迁移气质，但不复制具体画面或资产
- 优先满足 reference-first 证据链：能清楚说出来自哪些参考、哪些被保留、哪些被改写
- 移动端布局有 iOS 26 的宽松感：内容优先、控件浮层化、留白足、触控舒服
- icon system 完整，能支撑 Tab、核心功能、状态和徽章/贴纸，而不是只定义一个模糊 icon 风格
- 与现有产品资产不冲突
- 组件库可落地
- 后续页面和动效可扩展
- 叠加规则只增强方向，不替代主风格包或用户参考图

## DESIGN.md 草案

草案不要写成品牌故事。重点写可执行规则：

- Visual Theme & Atmosphere
- Color Roles
- Typography
- Layout & Density
- Components
- Rule Pack Overlays
- Icon System
- Asset Style System
- Semantic Token Contract
- Preview Context Checks
- Motion Handoff
- Do / Don't
- Prompt Guide

## Rule Pack Overlays

按层说明，不要混成主风格：

- Base visual pack:
- Platform layer:
- Feature layer:
- Texture / warmth layer:
- Asset layer:
- Adopt:
- Block:
- Reason:

## Style Match Score

- Total score:
- Confidence:
- Hard gates passed / failed:
- Product / audience fit:
- Reference evidence fit:
- Interaction / layout fit:
- Asset system fit:
- Trust / accessibility fit:
- Component / implementation fit:
- Trend freshness / differentiation:

## Anti-pattern Gate

- Possible anti-pattern hits:
- Rejected anti-patterns:
- Why rejected:
- How the recommendation avoids them:

## Asset Style System

必须定义或说明不适用：

- Asset role map:
- Icon asset rules:
- Illustration rules:
- Sticker / badge rules:
- Photo rules:
- 3D / generated object rules:
- Prompt guide:
- Negative constraints:
- Naming / export rules:
- Handoff target:

## Semantic Token Contract

需要把推荐风格映射成可迁移 token：

- Core roles: primary / primary-foreground / secondary / secondary-foreground / accent / accent-foreground.
- Surface roles: background / foreground / card / card-foreground / popover / popover-foreground.
- Muted roles: muted / muted-foreground.
- Status roles: destructive / destructive-foreground / success / warning.
- Structure roles: border / input / ring.
- Chart roles: chart-1 through chart-5, if data appears.
- Navigation roles: nav / nav-foreground / nav-active / nav-border.
- Icon roles: icon-default / icon-active / icon-muted / icon-danger / icon-disabled.
- Shape / effect roles: radius scale, shadow/elevation, blur/glass if relevant.
- Typography role: font-sans or domain-appropriate type category.

## Preview Context Checks

需要说明该风格至少在这些上下文里是否成立：

- Mobile home / discovery:
- Detail or task flow:
- Empty / error / permission state:
- Data or progress module:
- Navigation / tab / floating action layer:

## Generation Planning Mode

- Mode: quick-match / deep-planning
- Why this mode:
- Extra questions needed before final page design:

## Accessibility Style Gate

- Contrast risk:
- Touch target risk:
- Text density risk:
- Color-only meaning risk:
- Safety clarity risk:
- Glass / blur / texture risk:
- Required revisions:

## Asset License Risk

- Reference-only sources:
- Approved direct-use assets:
- Unknown / high-risk sources:
- Attribution or license checks needed:
- Replacement plan:

## Style Acceptance

- Reference-first passed:
- Score passed:
- Anti-patterns rejected:
- Accessibility style gate passed:
- Asset license risk handled:
- Product-fit passed:
- Downstream workflow:

## AI Native UI Check

仅在 PRD 有 AI / 推荐 / 生成 / 智能匹配时输出：

- AI entry point:
- Recommendation / generation explanation:
- User control actions:
- AI output states:
- Safety / uncertainty rules:
- Icon requirements:
- What not to AI-brand:

## Motion Handoff

本 skill 只输出动效气质，不输出完整 motion system：

- Motion mood:
- Should feel:
- Avoid:
- Next workflow: motion / animation system

## iOS 26 Layout Check

必须检查：

- 主内容是否先被看见，而不是被卡片/浮层/导航压住。
- 安全区、边距、卡片间距、触控尺寸是否足够宽松。
- 底部导航或浮动控件是否轻量、可读、不会抢走内容焦点。
- 是否避免了过多小字、过密 chips、连续嵌套卡片。

## Icon System

必须定义：

- Icon family:
- Stroke / fill:
- Corner / cap / join:
- Grid and sizes:
- Tab icons:
- Functional icons:
- Badge / sticker icons:
- State rules:
- Pairing rules:
- Avoid:

## 资产 Prompt 方向

若需要 icon、插图或照片，给出 prompt anatomy：

- Subject:
- Context:
- Action:
- Lighting:
- Camera / composition:
- Style / color grade:
- Brand fit:
- Negative constraints:

## Handoff Gate

输出末尾必须包含：

- Accepted direction:
- Required source files:
- Assumptions:
- Open questions:
- Acceptance criteria:
- Next workflow: component library / screen design / asset generation / motion

---

## 迭代模式输出格式（stage = 迭代 时本段优先）

迭代模式下**不出 2-3 个新方向**，改出**一份 diff brief**（结构见 `workflows/iterate-existing-product.md` §5）：

- 主锚点必须是 `./current-product/dna.md`
- 保留（Keep）/ 演进（Evolve）/ 新增（Add）三段
- 每条 evolve 必须 before/after
- 必须显式列「黄金库参考：<id>，仅用于 <维度>」
- 必须显式列 LOCK 边界检查通过

可选给 1 个"激进版"备选，**仍然基于现有 DNA**。
