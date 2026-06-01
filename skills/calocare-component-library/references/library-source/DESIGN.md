# CaloCare Design System

来源项目：`CaloCare（26_1月后需求）`

蓝湖 project id：`41232a41-3c37-4918-a7bf-63a433a65b47`

用途：这是后续实现、修复、迭代 CaloCare 页面时使用的项目级设计合同。组织方式参考 open-design：顶层 `DESIGN.md` 保持清晰，详细规范拆到 `references/`，可执行 token 放在 `tokens.css` 与 `design-tokens.json`，组件样式放在 `components.css`。icon 规范按“底座 + 子族 + 生产方式”拆分，方便后续直接喂给 `gpt-image-2` 生成同风格资产。

## 1. 产品气质

CaloCare 是轻量、友好、偏行动效率的营养和热量管理 App。界面应保持干净、直接、乐观、健康感，而不是厚重或装饰优先。

新增页面先选择风格方向，再进入具体组件实现。可选方向见 [app-style-directions.md](./references/app-style-directions.md)。这些方向参考同品类头部健康、热量、饮食记录 App 的抽象视觉语系，不复制任何竞品的具体 UI、品牌色、截图或 icon：

- China Head Health Cards：中国区健康/饮食管理头部 App 语系，适合首页、目标、计划摘要和体重管理。
- AI Scan Photo First：AI 热量扫描类语系，适合拍照识别、条码、订阅 hero 和识别结果。
- Data-Dense Macro Tracker：营养数据追踪语系，适合宏量/微量营养详情、日记和高级数据页。
- Lifestyle Coach Soft Premium：柔和健康教练语系，适合空状态、计划解释、轻转化和信任建立。
- Gamified Challenge Bright：挑战/打卡/成就语系，适合连续记录、挑战、评分和完成反馈。
- Compact Conversion Fit：375x667 小屏与短转化页适配，适合小屏 onboarding、paywall lead-in 和密集弹层。

核心视觉原则：

- Onboarding / 转化页：白底、居中大问题、顶部返回与进度条、深 navy 主 CTA、清晰选择卡。
- 登录后产品页：浅绿色 App 背景、白色圆角卡片、真实菜品照片、绿色记录按钮、底部 tab bar。
- 订阅 / 扫描 / Widget：优先使用真实食物 hero、扫描叠层或设备 mockup，但仍保持清爽和产品感。
- 数据页：可以提高信息密度，但必须靠字号、数字权重、语义色和进度条保持可扫读。
- 风格延展：复杂 icon、徽章和插画必须先选 icon 细分族群，不再用粗糙 emoji、临时面性图标或单一线框占位。
- 不引入新的大面积渐变、紫色系、深色 dashboard 面板或不属于蓝湖项目的色彩体系。

## 2. 颜色系统

完整色板见 [colors.md](./references/colors.md)，代码使用 `tokens.css`。

颜色分组：

- 主色：`#05B100` 绿色、`#253241` 深 navy。
- 辅助色：橙 `#FF7109`、黄 `#FFBA00`、蓝 `#5BB9EC`、珊瑚 `#FF8E72`、红 `#FF5B4F`。
- 状态色：success、warning、danger、info、disabled。
- icon 色：active 绿、inactive 灰、dark outline、white-on-color。
- 按钮色：深 navy 主 CTA、绿色 log/action、浅绿圆形 add、红色订阅选中态。

规则：

- 绿色只承担品牌、选中、进度、active、成功。
- 深 navy 只承担关键提交动作和强描边。
- 红色不要泛用为错误，当前项目里主要用于订阅选中和少量营养警示。
- App 主背景用 `#F2FBF5`，Onboarding 不改成浅绿底。

## 3. 字体与文字层级

完整文字规范见 [typography.md](./references/typography.md)。

默认字体栈：

```css
Figtree, Poppins, -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", Arial, sans-serif
```

常用层级：

- 大标题 / Onboarding：`26px / 32px / 700`。
- App 标题：`28px / 34px / 800`。
- 页面导航标题：`22px / 27px / 700`。
- 副标题 / 辅助文案：`17px / 21px / 500`。
- 列表标题：`17px / 22px / 700`。
- 列表辅助：`14px / 18px / 500`。
- 空状态标题：`24-26px / 32px / 700`。
- CTA：`17px / 62px / 600`。

场景层级：

- Tab label：`12px / 16px / 600`，用于底部 tab、segment 和过滤胶囊。
- Chip label：`12px / 16px / 600`，用于 status chip、筛选标签、短提示。
- 数据值：`20-22px / 24-28px / 800`，用于 calorie、count、KPI、价格。
- 搜索占位：`16px / 20px / 500`，用于搜索框 placeholder，不要过重。
- 免责声明：`12px / 16px / 400-500`，用于法律、脚注、订阅说明。
- 进度值 / 小指标：`13-14px / 16-18px / 600-700`，用于百分比、goal/actual、卡片副标值。
- 价格 / 订阅 headline：`20-22px / 28px / 800`，用于 price card、paywall 价格位。

设计稿里需要固定折行的标题必须手动分行：

```html
<h1 class="cc-onboarding-title">
  <span>Lose <em>twice</em> as much</span>
  <span>weight with Calocare vs.</span>
  <span>trying on your own</span>
</h1>
```

不要依赖浏览器自动换行，也不要使用负 letter-spacing。

## 4. 间距与画布

完整间距规范见 [spacing.md](./references/spacing.md)。

基础画布：

- 主画布：`390 x 844`。
- 旧稿：`375 x 667`。
- 长内容：按蓝湖具体页面扩展，但普通静态页不得无意高于设计稿。

关键间距：

- 屏幕左右边距：`24px`。
- CTA 左右边距：`25px`。
- 标题到副标题：`18px`。
- 选择卡间距：`16px`。
- App 卡片间距：`14-16px`。
- 图片到文字：`12px`。
- 底部 CTA 到安全区：CTA bottom `60px`，home indicator bottom `9px`。
- 顶部返回 / 进度条行：top 约 `63px`，高 `22px`。

## 5. 删格系统

完整删格规范见 [grid.md](./references/grid.md)。

基础删格：

- 主画布：`390 x 844`，`4` 列，左右边距 `24px`，列间距 `14px`，列宽 `75px`。
- 旧稿：`375 x 667`，`4` 列，左右边距 `20px`，列间距 `12px`，列宽约 `75px`。
- 基线节奏：`8px`。

使用规则：

- 主内容优先贴列边界，不要随意漂在中间。
- 卡片、按钮、图片、数据块都应从网格中切出来。
- 外层布局保持 4 列母网格，内层可以再分 2 列或 1 列。
- 图片和图形优先用网格控制位置，再考虑视觉中心。
- 复杂页面先做列对齐，再做装饰细节。

场景建议：

- Onboarding / 转化页：大标题和选择卡都按 4 列母网格组织。
- 首页 / 日记页：常用 `2 列 + 2 列` 或 `4 列` 卡片排布。
- 搜索 / 记录：结果列表、action tiles、筛选 chip 都应按列收齐。
- 扫描 / 订阅：hero、结果 sheet、图形容器通常占满 4 列。
- 数据页：图表和 KPI 卡片使用 1/2/4 列组合，但基线保持一致。

## 6. 圆角与形态

完整圆角规范见 [radius.md](./references/radius.md)，代码使用 `tokens.css` 中的 radius token。

圆角分层：

- `2px`：细进度条、极低 bar。
- `8-10px`：食物缩略图、小图表块、紧凑数据 chip。
- `11px`：搜索/记录功能入口、方形工具按钮。
- `18px`：标准白卡、meal card、rating card、challenge card。
- `22px`：bottom sheet 上圆角、log pill、较高胶囊按钮。
- `24-28px`：首屏大卡、scan hero、订阅/对比图形容器。
- `18px`：onboarding choice card、标准白卡、meal card、rating card、challenge card。
- `30px`：仅用于特殊大胶囊选择项，当前性别选择页不用。
- `31px`：`340 x 62` 底部主 CTA。
- `999px` / `50%`：标签、segment、progress、圆形头像与 action icon。

使用规则：

- 圆角表达层级：图片小圆角，卡片中圆角，选择项和 CTA 大圆角。
- 同一组件组保持同一圆角，不要一组选择卡混用 `18px`、`22px`、`30px`。
- 食物缩略图保持 `9-10px` 方形裁切，不做圆形，除非它是头像/品牌标记。
- Bottom sheet 只圆上两个角，贴底边不圆。

## 7. 组件体系

完整组件说明见 [components.md](./references/components.md)，预览见 `component-library.html`。

### 团队固定骨架 / Fixed Families

无论后续拆哪个 App 项目，只要目标是“团队可复用组件库”，起库时必须先固定以下 12 类基础组件族，再进入业务页面拆解：

1. Color Palette
2. Typography Scale
3. Spacing Scale
4. Border Radius Scale
5. Button Variants
6. Navigation / Bars
7. Input / Search
8. Tabs / Chips / Pills
9. List / Selection
10. Card Examples
11. Progress Indicators
12. Empty State

当前项目里的画板映射：

- `Color Palette` -> `颜色色板`
- `Typography Scale` -> `文字层级`
- `Spacing Scale` -> `间距`
- `Border Radius Scale` -> `圆角与使用场景`
- `Button Variants` / `Navigation / Bars` -> `Bar 类型`、`导航 / Shell 组件`
- `Input / Search` / `Tabs / Chips / Pills` -> `输入 / Tab / 日期组件`、`首页 Tab 状态`
- `List / Selection` / `Card Examples` -> `选择 / 列表组件`、`卡片 / 功能入口 / 数据组件`
- `Progress Indicators` / `Empty State` -> `Bar 类型`、`卡片 / 功能入口 / 数据组件`

固定骨架规则：

- 先补固定基础组件族，再拆具体页面。
- 同类组件必须收在同一个组件族或同一块画板里维护。
- `Screen Recipe` 只说明页面如何装配，不反向定义新的基础组件。
- 缺少以上任一类时，当前产物只能算页面摘录，不算团队可复用组件库。

Wise 基础层增强：

- `Size Scale`：固定 icon、缩略图、按钮高度、列表行高、sheet 高度等尺寸 token，避免靠视觉估算。
- `Padding Scale`：单独管理组件内部留白，不和外部 `Spacing Scale` 混用。
- `Interaction States`：所有可交互组件至少标记 default、pressed、selected、disabled、loading；H5/键盘场景补 focus ring。
- `Feedback Patterns`：空状态、错误、成功、验证、加载、进度完成页作为 pattern 管理，不散落到 screen recipe。
- `List Item Variant Matrix`：列表统一按左侧视觉、主副文案、右侧操作、状态和使用场景建矩阵。

系统分层：

- `Foundation`：token、字号、间距、圆角、按钮、基础 icon，负责视觉底层契约。
- `Component`：单一职责、可直接被调用的输入或显示控件，例如 `cc-search-field`、`cc-segment`、`cc-choice-card`、`cc-empty-state`。
- `Composite`：由多个基础组件拼成、但仍可跨页面复用的组合组件，例如 `List Rows + Cards`、`Meal Card`、`Progress Analytics Chart`、`Date & Time Pickers`。
- `Pattern`：具有明显页面结构关系、但不是单一组件的布局模式，例如 `Comparison Motivation`、`Quick Log Action Grid`、`Challenge Task Card`。
- `Screen Recipe`：面向具体页面的装配参考，只说明这些组件如何组合，不反向定义新组件，例如 `Meal Plan`、`AI Food Detail`。

组件地图：

- `Foundation`：`cc-screen`、`cc-status-bar`、`cc-back`、`cc-primary-button` / `cc-button`、基础 icon、颜色 / 间距 / 圆角 token。
- `Component`：`cc-progress` / `cc-progress-line`、`cc-onboarding-title` / `cc-onboarding-subtitle`、`cc-choice-card`、`cc-search-field`、`cc-segment`、`cc-calendar-strip`、`cc-empty-state`、`cc-tab-bar`、`cc-bottom-sheet`。
- `Composite`：`List Components / Rows + Cards`、`cc-card` / `cc-meal-card`、`cc-food-row` / `cc-food-thumb`、`cc-meal-section` / `cc-meal-plan-card`、`Date & Time Pickers`、`Progress Indicators`、`Progress Analytics Chart`、`cc-plan-card`。
- `Pattern`：`Comparison Motivation`、`Quick Log Action Grid`、`Challenge Task Card`。
- `Screen Recipe`：`Meal Plan`、`AI Food Detail`，以及后续需要按蓝湖页面持续补充的完整页面 recipe。

组件选型决策：

1. 先判断是不是视觉底层规则。
   如果只是在定义颜色、字号、圆角、按钮、icon 粗细，用 `Foundation`，不要建新组件。
2. 再判断是不是单一操作控件。
   例如搜索输入、文字 tab、选择卡、空状态、周历日期条，用 `Component`。
3. 如果它是“一个列表项 / 一张卡 / 一组控件”的稳定组合，用 `Composite`。
   例如 `Food row`、`Timeline meal row`、`Meal card`、`Date & Time Pickers`。
4. 如果它必须依赖多个组件的固定排版关系，才进入 `Pattern`。
   例如对比动机页、搜索顶部四宫格、挑战任务卡。
5. 如果讨论的是整页结构，就只写成 `Screen Recipe`。
   这类 recipe 不能反过来生成新的通用组件名。

高优先级复用提醒：

- `List Components / Rows + Cards`：所有列表类组件统一维护在同一画板，包含 `cc-option-list-card`、`cc-food-row`、`cc-meal-section` / `cc-meal-plan-card`、`cc-rating-card`；左侧展示组件样式，右侧附启动页、搜索页、Meal plan、评分页等实际案例。
- `Date & Time Pickers`：已归到单一组件画板；生日三列、单列日期、时间滚轮、Copy/To 范围、周历日期条都从这里复用。
- `cc-meal-timeline`：用于 Meal plan 左侧虚线时间轴和 meal 节点；其中餐段标题 + 大图卡片归入 `List Components`，顶部周历复用 `Date & Time Pickers`。
- `cc-suggested-meals`：用于首页 Suggested Meals 绿色虚线区、食物行、加号/选中 check 状态；后续应补到组合组件层，不单独作为页面截图保留。
- `cc-calorie-donut` / `cc-ingredient-scale` / `cc-verified-banner`：属于 `AI Food Detail` screen recipe 内的高频复用组合，后续适合拆成更明确的 composite 小组。
- `cc-range-segment` / `cc-weight-kpi-row` / `cc-line-chart` / `cc-chart-tooltip` / `cc-goal-line`：属于 `Progress Analytics Chart` 组件家族，不包含 profile header、streak summary、底部 tab 和页面级 CTA。
- `cc-paywall-hero` / `cc-plan-card--subscription` / `cc-trial-ribbon`：属于订阅页 recipe 内的复用组合，后续应从“整页预览”抽离成单独的 composite 组。
- `cc-widget-sheet`：属于 Widget 引导弹层 recipe，后续同样应从页面层拆回组合组件层。
- `cc-star-selector` / `cc-testimonial-card`：属于评分页 recipe 的高频复用组合，不和 `cc-rating-card` 混用命名。
- `cc-interstitial` / `cc-nutrient-education-card`：属于教育页 / 鼓励页 recipe 的组合组件，不直接作为基础组件使用。

实现规则：

- 先判断层级，再决定新增内容该放在 `Foundation / Component / Composite / Pattern / Screen Recipe` 的哪一层。
- 先使用 token 和组件 class，再按具体蓝湖页面补坐标。
- 不要为了一个页面复制一套新按钮、进度条或 tab。
- 页面级特殊图形可画，但必须沿用本文件里的颜色、圆角、字体、间距。

## 8. Icon 规范

完整 icon 规范见 [icons.md](./references/icons.md)。

新增或重画图标前，必须先选择 icon 风格方向，见 [icon-style-directions.md](./references/icon-style-directions.md)。不要再用粗糙 emoji 或临时占位图替代正式图标。

外部参考源已内置到 [icons.md](./references/icons.md) 和组件预览页：Hugeicons 用于高级 UI 线性 / duotone 参考，Flaticon 用于食物与贴纸题材广度参考，Noun Project 用于语义符号和轮廓清晰度参考，Iconfont 用于 SVG symbol / font class / 团队资产管理参考。它们只作为风格和流程参考，正式资产必须重绘、生成或清理成 CaloCare 自有风格，并确认授权。

Icon 分组：

- CaloCare Cream Badge System：启动页和首页内的概念 icon 主体系，进一步拆成 action / motivation、emotion / face、food object、packaged food、body / health、profile / identity、meal / data 子族，统一浅米圆底、内容厚黑描边、扁平暖色填充。
- Utility Line System：首页功能、返回、搜索、扫描、复制、tab 使用，2.4-2.8px 圆角线，支持 active 双音。
- Soft 3D Food Badge：Meal plan、食物类目和无照片状态使用，软 3D/clay 质感，统一光源和视角。
- Nutrition Data Glyph：营养素、宏量/微量数据和分析行使用，语义色 badge + 白色 glyph。
- Gamified Badge：挑战、连续打卡、奖励和评分使用，盾牌/奖章/丝带底座，轻立体高完成度。
- Scan Overlay UI：扫描和订阅 hero 使用，真实食物画面上叠扫描角、识别点和结果标签。
- Editorial Spot Illustration：空状态、计划解释、教育卡片使用，120-220px 精致插画。

规则：

- 正式实现不要用 emoji 代替产品 icon。
- 若蓝湖没有切图，可以用 SVG/CSS 自己画，但必须匹配上述形态。
- 复杂 cream badge、食物 badge、徽章、插画可以用 `gpt-image-2` 先生成高质量概念，再清理成 SVG/PNG 正式资产。
- 先在 `references/icons.md` 里选具体子族，再在 `references/icon-style-directions.md` 里套用 prompt 模板。
- 返回按钮不能变形，保持 22x22 视觉盒和灰色线性箭头。

## 9. 插画与图片

完整插画规范见 [illustrations.md](./references/illustrations.md)，图片规范见 [imagery.md](./references/imagery.md)。

插画：

- 缺省插画：浅绿 / 米色底、圆润对象、简洁线条、健康 / 食物 / 计划主题。
- 活动插画：徽章、挑战、里程碑，使用绿、黄、橙，保持明快但不复杂。
- 订阅 / 扫描：优先真实食物 hero，不用抽象占位。
- Widget：真实设备 mockup + 产品内 widget UI。

图片：

- 菜品照片必须真实、明亮、可识别。
- 缩略图常用 `44-48px`，Meal plan 可到 `72px`。
- 圆角 `8-12px`，保持方形裁切。
- 不使用黑暗餐厅照、模糊大背景或不可识别食物图。

## 10. Bar 与导航

完整 bar 规范见 [bars.md](./references/bars.md)。

Bar 类型：

- Progress indicators：同一含义的进度表达放在同一画板；包含 onboarding step bar、macro progress、challenge/task progress、圆环 / donut progress。具体页面布局只附使用场景示例，不做整页 mock。
- Onboarding progress：`132 x 4`，track `#E6E7EB`，fill `#05B100`。
- Macro progress：`10px` 高，使用蛋白质/碳水/脂肪/纤维语义色。
- Challenge progress：低圆角条 + 右侧计数，橙色高亮当前任务。
- Circular progress：单值达成率用 `cc-progress-ring`；热量 / macro 构成用 `cc-calorie-donut`。
- Search field：未选中为深色描边 + 灰色占位；选中/聚焦为绿色描边 + 浅绿底 + 绿色搜索 icon。
- Search text segment：文字列表切换 tab，active 深色 `15px / 20px / 800`，inactive 灰色 `15px / 20px / 600`，不是 pill segment。
- Bottom tab bar：高约 `92px`，4 个 tab；默认态图标/文字 `#C9C9C9`，点击态/当前页图标和文字 `#05B100`，仅一个 tab 激活。
- Home indicator：`140 x 5`，bottom `9px`。

## 11. 后续页面实现流程

实现新蓝湖页面时按这个顺序：

1. 判断页面类型：onboarding、app home、search/log、scan detail、subscription、widget、challenge/progress、rating。
2. 选择 App 风格方向：读取 `app-style-directions.md`。
3. 选择 Icon 风格方向：读取 `icon-style-directions.md`。
4. 检查删格场景：读取 `grid.md`，确认列数、边距和跨度。
5. 检查圆角场景：读取 `radius.md`，确认卡片、图片、sheet、CTA 的圆角层级。
6. 引入 `tokens.css` 和 `components.css`。
7. 复用已有组件，必要时创建页面级 class。
8. 蓝湖有切图时优先使用原始 asset；没有切图时按 icon / illustration / imagery 规则自绘。
9. 锁定画布尺寸，避免页面高于设计稿。
10. 截图对比蓝湖参考图，重点检查返回按钮、标题折行、图形位置、bar、高度、删格、圆角和 CTA。

参考文件：

- [colors.md](./references/colors.md)
- [app-style-directions.md](./references/app-style-directions.md)
- [icon-style-directions.md](./references/icon-style-directions.md)
- [typography.md](./references/typography.md)
- [spacing.md](./references/spacing.md)
- [grid.md](./references/grid.md)
- [radius.md](./references/radius.md)
- [icons.md](./references/icons.md)
- [illustrations.md](./references/illustrations.md)
- [imagery.md](./references/imagery.md)
- [bars.md](./references/bars.md)
- [components.md](./references/components.md)
- [component-inventory.md](./references/component-inventory.md)

## 12. OpenUI 生成式组件协议

如果后续要用 AI 直接从需求单或蓝湖页面生成新页面，优先走 OpenUI 适配层，而不是让模型自由拼 HTML。

OpenUI 相关文件：

- [openui-integration.md](./references/openui-integration.md)：OpenUI skill 拆解、CaloCare 映射、组件分层和接入流程。
- [openui/SKILL.md](./openui/SKILL.md)：项目级 AI 生成规则。
- [openui/calo-openui-library.tsx](./openui/calo-openui-library.tsx)：CaloCare 语义组件契约草案。
- [openui/examples/calo-openui-examples.openui](./openui/examples/calo-openui-examples.openui)：典型页面的 OpenUI Lang 草图。

OpenUI 使用原则：

1. 先读 `DESIGN.md` 和 `references/`，再生成 OpenUI Lang。
2. 先输出 Component Map，再输出 `root = ...` 开始的 OpenUI Lang 草图。
3. 模型只能使用 `calo-openui-library.tsx` 暴露的语义组件。
4. 如果需要新组件，先更新 `component-inventory.md`，再补 `components.md`、`components.css` 和 `component-library.html`。
5. Screen Recipe 只做页面装配，不能反向变成新的通用组件。
