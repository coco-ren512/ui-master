# Match Style Pack Workflow

当用户后续给新图、PRD 或说“按之前内置的某种风格出设计方向/设计图”时使用。目标是从内置 `style pack` 中匹配、融合并产出可执行的设计方向。

## 输入

- PRD / 页面需求 / 产品阶段。
- 新参考图或指定 style pack 名称。
- 可选：已有组件库、蓝湖/Figma、目标平台、设计输出类型。

## 匹配步骤

1. 读取 `assets/style-packs/catalog.json`。
2. 若需要人工审美预览，打开 `assets/style-packs/previews/style-pack-visual-preview.html` 对照 P0/P1/P2 候选、icon 样张、组件语法、资产语言与禁用项。
3. 读取 `references/style-match-scoring.md` 和 `assets/anti-pattern-library/catalog.json`。
4. 如用户指定 pack，读取对应 `assets/style-packs/packs/*.md`。
5. 如用户只给新图，先按 `workflows/reference-image-anchor.md` 提炼，再与每个 pack 的 match signals 对比：
   - Mood fit
   - Palette fit
   - Surface / shape fit
   - Layout / component fit
   - Asset fit
   - Product / trust fit
   - Accessibility risk
6. 使用 100 分矩阵评分，并检查硬门槛：
   - Reference gate
   - Trust gate
   - Accessibility gate
   - Copyright gate
   - Platform gate
7. 若候选包是 P0，额外检查：
   - `Icon Visual Rules` 是否能覆盖 Tab、核心功能、状态、安全/权限和空状态。
   - `Component Mini Preview` 是否能转译成当前产品的首页/核心流。
   - `Product Adaptation Examples` 是否有接近当前产品的场景，或是否需要写明改写方式。
8. 选择：
   - 单一 pack：匹配度高且适合产品信任要求。
   - 混合 pack：主 pack 70-80%，副 pack 20-30%，只在用户明确要混合或产品确实需要时使用。
   - 不采用：图片漂亮但行业错配、低对比严重、版权相似度风险高。
9. 输出：
   - Selected style pack
   - Fit score / confidence
   - Score breakdown
   - Hard gates passed / failed
   - Anti-pattern hits / avoid plan
   - Keep / Adapt / Avoid
   - Icon visual rules used
   - Component mini preview
   - Product adaptation examples
   - DESIGN.md seed
   - 组件影响
   - 设计验证页或页面生成 prompt

## 设计图生成边界

- 本 skill 负责把风格包转成方向 brief、DESIGN.md seed、组件规则和可视化验证稿。
- 若需要最终页面稿、Figma/Sketch 交付或完整组件库，应把选定 style pack 交给后续页面设计/组件库工作流。
- 生成设计图时不得复刻原参考图；必须根据当前 PRD、页面内容和组件系统重新布局。
