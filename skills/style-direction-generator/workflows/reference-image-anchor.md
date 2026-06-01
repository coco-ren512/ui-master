# Reference Image Anchor Workflow

当用户提前提供截图、参考图、风格图，或说“要这种类型的风格”时使用。本流程把图片作为风格锚点，但最终方向仍必须经过 PRD、目标用户、竞品、品牌、组件、可访问性和版权边界过滤。

若用户提供很多图并要求“提炼、内置、以后复用”，转入 `workflows/build-style-pack-from-images.md`，把单图锚点升级为可复用 `style pack`。

## 核心原则

- 参考图是 style anchor，不是可复制模板。
- 只提炼可迁移规则：色彩角色、空间密度、组件形态、资产语气、交互暗示。
- 不复制具体角色、画面构图、商标、专有插图、专有图标、独特装饰图案。
- 如果参考图与产品信任要求冲突，以产品目标和目标用户优先。
- 若用户没有说明强度，默认把参考图作为 60% 风格锚点，40% 由产品/竞品/可用性约束修正。

## 图片风格拆解

对每张图提炼：

- Mood: 情绪气质，例如轻科技、可信、活泼、专业、premium、calm。
- Palette: 背景色、主色、辅助色、状态色、对比度风险。
- Surface: 卡片背景、透明度、描边、阴影、层级深度。
- Shape: 圆角、胶囊、圆形按钮、异形装饰、手机容器比例。
- Typography: 字重、标题比例、数字层级、正文密度。
- Layout: 屏幕密度、分组方式、瀑布/卡片/列表/仪表盘/时间线。
- Components: CTA、chips、进度条、课程卡、tab、状态块、图表、问题卡。
- Assets: icon、插图、3D、照片、纹理、装饰图案。
- Motion hints: 可推测的动效方向，例如轻弹性、卡片滑入、进度增长、微交互。
- Risks: 可访问性、过度童趣、过度 AI 感、低对比、版权相似度、行业错配。

## 与 Skill 其他约束联动

图片拆解后必须继续调用这些约束：

1. Product fit: 回到 PRD，确认核心任务、信任要求、商业模式、目标用户。
2. Competitor fit: 至少用 3 个交互/视觉竞品校准，避免只跟着参考图跑。
3. Region fit: 若目标是美区/欧美用户，默认使用 US/EU 资产库和 App Store 语境。
4. Existing system fit: 迭代产品要对齐已有组件、蓝湖/Figma、品牌资产；缺组件时先沉淀组件库。
5. Accessibility gate: 文本对比、触控尺寸、色彩语义、低对比 pastel 风险必须标注。
6. Component feasibility: 把图中风格转译为按钮、卡片、chips、进度、列表、空状态等可复用组件。
7. Asset legality: 只生成新资产 prompt；不得要求复刻原图角色、3D 模型、插画或商标。
8. Handoff gate: 输出哪些图像特征被保留、哪些被产品约束修正、哪些被禁止使用。

## 示例锚点：Pastel AI Learning App

适用于用户提供“浅色、柔和 3D、学习/AI、卡片式进度”的移动端参考图时：

- Keep: 冷浅背景、pastel 卡片、胶囊按钮、学习进度条、时间线、轻量 3D/AI 资产、强标题弱正文、友好科技感。
- Adapt: 根据行业替换课程/机器人语义，例如考试备考可改成 readiness、mock score、review queue。
- Tighten: 提高正文和控件对比度，避免浅蓝/浅黄背景上的灰字过淡。
- Avoid: 复刻机器人形象、复制三屏布局、照搬几何装饰块、把严肃证书类产品做得过幼龄。

## 输出要求

在 style direction brief 中增加 `Reference Image Anchor`：

- Image role:
- Extracted visual DNA:
- Transferable rules:
- Product-fit adjustments:
- Accessibility / legality risks:
- Keep / Adapt / Avoid:
