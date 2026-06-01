# App Fixed Families

## 目标

无论拆哪个 App 项目，只要目标是生成“团队可复用组件库”，就必须优先保留一批固定基础组件族。它们是 App 端对应 Web DESIGN.md 常见基础区块的等价结构。

## 必须固定保留的组件族

### 1. Foundation / Design Tokens

至少包含：

- Color Palette
- Typography Scale
- Spacing Scale
- Border Radius Scale
- Elevation / Surface / Shadow
- 状态色与语义色
- Text / Icon / Surface color

### 2. App Shell / Navigation

至少包含：

- Status Bar
- Top App Bar / Header
- Back / Close / Overflow actions
- Bottom Tab Bar
- Text Tabs / Segmented Tabs
- Search Bar
- Nav Progress / Progress Bars

### 3. Button Variants

至少包含：

- Primary
- Secondary
- Outline
- Text Button
- Icon Button
- Disabled
- Pressed / Active

### 4. Input / Form Family

至少包含：

- Text Input
- Search Input
- Field with label
- Default / Focused / Disabled
- Modal / Bottom Sheet 中的输入场景

### 5. Card Examples / Surface Examples

至少包含：

- Standard Card
- Media Card
- Stat / Metric Card
- Action Card
- Modal / Sheet surface example

### 6. List / Selection Family

至少包含：

- Option row
- Select row
- Content / food row
- Timeline row
- Rating / social proof row
- Checked / unchecked / selected / disabled states

### 7. Tabs / Chips / Pills

至少包含：

- Bottom tab
- Text switch tab
- Range segment
- Filter chip
- State pill / badge

### 8. Progress & Data Feedback

至少包含：

- Step progress
- Linear progress
- Task progress with count
- Circular / donut progress
- KPI / metric display

### 9. Empty / Placeholder / Loading

至少包含：

- Empty State
- No results
- No data
- Optional loading skeleton / placeholder surface

### 10. Icons / Imagery / Illustration

至少包含：

- Icon primitive family
- Filled vs line icons
- Selected / add / close / back icons
- Illustration direction
- Image cropping / thumbnail rules

## Web 到 App 的等价映射

Web 端常见固定区块：

- Color Palette
- Typography Scale
- Button Variants
- Cards & Containers
- Forms
- Spacing Scale
- Border Radius Scale
- Elevation
- Responsive Behavior

App 端等价要求：

- Color Palette -> 颜色色板 + 语义色 + surface tokens
- Typography Scale -> 标题/正文/辅助/标签/按钮字号体系
- Button Variants -> App 按钮家族
- Cards & Containers -> Card Examples + surface examples
- Forms -> Input / Search / Picker / Sheet form family
- Spacing Scale -> 间距系统
- Border Radius Scale -> 圆角系统
- Elevation -> 卡片层级 / sheet 层级 / 选中 ring
- Responsive Behavior -> 多机型适配 / safe area / touch target / bottom sheet / tab bar 适配

## 新项目最低交付清单

开始拆一个新 App 项目时，组件库最低必须先有：

1. Color Palette
2. Typography Scale
3. Spacing Scale
4. Border Radius Scale
5. Button Variants
6. Card Examples
7. Navigation / Bars
8. Input / Search
9. Tabs / Chips / Pills
10. List / Selection
11. Progress Indicators
12. Empty State

如果这些没先建立，就不能算“可复用组件库”，只能算页面摘录。

## Wise 启发的成熟度增强项

在 12 类最低清单之外，每个新 App 项目还要检查 5 个基础层增强项：

1. Size Scale：icon、缩略图、按钮高度、列表行高、sheet 高度、进度条尺寸。
2. Padding Scale：组件内部留白独立成表，不和外部 spacing 混用。
3. Interaction States：default、pressed、selected、disabled、loading；H5/键盘场景补 focus ring。
4. Feedback Patterns：empty、loading、validation、error、success、completion 单独成 pattern。
5. List Item Variant Matrix：列表按左侧视觉、文案结构、右侧操作、状态、密度、场景建矩阵。

这些增强项不替代 12 类最低清单，而是判断组件库是否足够团队复用的成熟度标准。

## 何时判定遗漏

出现以下情况，视为缺失：

- 有业务页面截图，但没有 color / typography / spacing / radius 基础板
- 有 CTA，但没有按钮家族
- 有列表页面，但没有列表 / 选择组件族
- 有底部导航页面，但没有 tab bar 规范
- 有卡片 UI，但没有 card examples 或 surface examples
- 有多个进度表达，但没有统一 progress family
