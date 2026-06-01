# OpenUI Integration

本文把 Thesys OpenUI skill 拆成可落地到 CaloCare 蓝湖组件库的工作流。OpenUI 不是新的视觉风格，而是一层 AI 生成 UI 的结构协议：它把现有设计规范、组件 CSS 和页面 recipe 包装成模型可理解、可约束、可渲染的组件契约。

## 1. OpenUI Skill 核心拆解

OpenUI skill 的关键点：

- `Library`：使用 Zod schema 和 React renderer 定义组件库。它是 App 和 AI 之间的合同，限制模型只能生成被允许的组件和 props。
- `Prompt Generator`：由 `library.prompt()` 自动生成 system prompt，包含语法规则、组件签名和 streaming 指南。
- `Parser`：逐行解析 OpenUI Lang，校验组件 schema，生成类型化元素树。
- `Renderer`：React `<Renderer />` 把解析后的元素树映射到真实组件，并支持边生成边渲染。

OpenUI Lang 规则：

- 第一行必须赋值给 `root`。
- 一行一个语句，格式是 `id = Component(...)`。
- 建议按 Layout -> Components -> Data 的顺序输出。
- props 通过 Zod schema 的 key 顺序做 positional mapping。
- 支持前向引用，先写布局再补组件内容。

## 2. 对 CaloCare 组件库的赋能方式

当前蓝湖组件库已经有三层能力：

- 视觉规范：`DESIGN.md`、`references/*.md`。
- 可执行样式：`tokens.css`、`components.css`、`design-tokens.json`。
- 可视化预览：`styleguide.html`、`component-library.html`、`examples/*.html`。

OpenUI 应作为第四层：

- 组件契约：`openui/calo-openui-library.tsx`。
- 生成规则：`openui/SKILL.md`。
- DSL 示例：`openui/examples/calo-openui-examples.openui`。

这样后续新增页面时，流程从“看设计稿后直接写 HTML”升级为：

```text
蓝湖页面需求
-> DESIGN.md / references 判断风格、删格、圆角、组件归属
-> OpenUI 组件契约约束模型输出
-> OpenUI Lang 草图表达页面结构
-> React Renderer 或静态 HTML 使用 components.css 落地
-> 截图对比蓝湖设计稿
```

## 3. CaloCare OpenUI 组件分层

OpenUI component library 不应把所有 CSS class 暴露给模型，而是暴露稳定的语义组件。

### Foundation

- `CaloScreen`：固定 390 x 844 页面壳，支持 `onboarding` / `app` / `detail`。
- `StatusBar`：iOS 状态栏。
- `AppHeader`：标题、右侧 pill / icon action。
- `BottomTabBar`：Calorie / Meal plan / Recipe / Progress。
- `PrimaryButton`：底部主 CTA、绿色 Log、outline pill。

### Component

- `SearchField`：搜索入口，包含 `default` / `active`。
- `TextSwitchTabs`：搜索列表文字 tab。
- `ChoiceCard`：启动页大选择卡。
- `OptionList` / `OptionRow`：问答选项列表。
- `ProgressIndicator`：step / macro / task / ring / donut。
- `DateTimePicker`：wheel / range / week-strip。
- `EmptyState`：上图下文空状态。

### Composite

- `FoodRow`：左图 + 主标题 + 副标题 + 右侧操作。
- `MealCard`：首页 Food Intake 卡。
- `TimelineMealRow`：Meal plan 餐段行。
- `QuickLogGrid`：搜索页顶部四宫格。
- `AnalyticsChartCard`：Progress 图表卡。
- `PlanCardGroup`：订阅套餐卡。
- `MacroPillGroup`：AI Food Detail 营养 pill。

### Pattern

- `ComparisonMotivationLayout`：对比动机页排版结构。
- `ChallengeTaskPanel`：挑战任务卡片结构。
- `PaywallHeroPattern`：订阅/扫描 hero 结构。

### Screen Recipe

- `OnboardingChoiceScreen`
- `MealPlanScreen`
- `AiFoodDetailScreen`
- `SearchQuickLogScreen`
- `ProgressAnalyticsScreen`

Screen Recipe 只装配组件，不反向定义新组件。

## 4. 生成新页面时的 OpenUI Prompt 规则

每次生成前必须输入：

- 页面类型：onboarding / app / search / scan detail / subscription / widget / progress / rating。
- 蓝湖参考图或需求单链接。
- 选择的 app style direction。
- 选择的 icon style direction。
- 是否有真实切图；没有切图时是否允许 CSS/SVG 自绘或 `gpt-image-2` 生成。

模型输出必须包含：

1. `Component Map`：列出使用哪些 CaloCare 组件。
2. `OpenUI Lang Draft`：用 DSL 表达结构。
3. `Implementation Notes`：需要补哪些 CSS、图片、icon 或变体。
4. `Verification Checklist`：返回按钮、标题折行、bar、删格、圆角、CTA、图形位置、画布高度。

禁止：

- 直接编造未登记组件。
- 把页面 recipe 当成通用组件。
- 新建一套按钮 / 进度条 / tab / card 样式。
- 用 emoji 或粗糙占位图当正式 icon。
- 忽略 `component-inventory.md` 的 Missing / Partial 状态。

## 5. 缺失组件的处理规则

如果需求需要当前没有的组件：

1. 先判断它属于 `Component`、`Composite`、`Pattern` 还是 `Screen Recipe`。
2. 在 `references/component-inventory.md` 新增或更新状态。
3. 在 `references/components.md` 写使用场景、状态矩阵和参数。
4. 在 `components.css` 写最小可复用样式。
5. 在 `component-library.html` 加到同类型画板，不要分散。
6. 在 `openui/calo-openui-library.tsx` 暴露对应语义组件。

## 6. 当前优先接入清单

P0：

- `OnboardingChoiceScreen`
- `OptionList`
- `SearchQuickLogScreen`
- `MealPlanScreen`
- `DateTimePicker`
- `ProgressIndicator`
- `EmptyState`

P1：

- `AiFoodDetailScreen`
- `AnalyticsChartCard`
- `PlanCardGroup`
- `RatingSocialProof`
- `WidgetBottomSheet`

P2：

- `PaywallHeroPattern`
- `NutritionEducationCard`
- `PhotoOverlayActionBar`
- `CarouselDots`
- `AchievementBadge`

## 7. 与现有 HTML 的关系

OpenUI 契约不替代当前静态 HTML。它负责让 AI 生成结构更稳定：

- `component-library.html` 仍是给设计/产品预览的可视化组件库。
- `styleguide.html` 仍是 token、色板、字号、删格、icon 风格预览。
- `openui/*.tsx` 是后续接入生成式 UI 或 AI 页面生成时的组件协议。
- 静态页面实现仍应继续引入 `tokens.css` 和 `components.css`。

