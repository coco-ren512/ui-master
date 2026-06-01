# Component Inventory

This inventory maps reusable components to the local Lanhu reference screens and records the current component-library coverage.

Status legend:

- `Stable`: implemented as reusable CSS/HTML guidance and safe to use directly.
- `Partial`: base style exists, but the Lanhu-specific combination or important state is missing.
- `Missing`: not yet represented as a reusable component; page builds will need custom work until added.

## Fixed Family Baseline

These are the non-negotiable app-side families that should exist before treating the library as team-reusable.

| Fixed family | Current mapped board | Status | Notes |
| --- | --- | --- | --- |
| Color Palette | `颜色色板` | Stable | Primary, semantic, selected, and surface colors are documented. |
| Typography Scale | `文字层级` | Stable | Onboarding, app title, list, chip, KPI, and empty-state levels are present. |
| Spacing Scale | `间距` | Stable | Core screen padding and component rhythm are documented. |
| Border Radius Scale | `圆角与使用场景` | Stable | Radius hierarchy exists for thumb, card, pill, CTA, and sheet usage. |
| Button Variants | `导航 / Shell 组件`, `卡片 / 功能入口 / 数据组件` | Partial | Primary CTA and green action button are stable; full disabled/pressed/icon-button family still needs tighter coverage. |
| Navigation / Bars | `Bar 类型`, `导航 / Shell 组件`, `首页 Tab 状态` | Partial | Bottom tab, onboarding progress, and shell examples exist; app-header variants and overlay actions are still incomplete. |
| Input / Search | `输入 / Tab / 日期组件` | Stable | Search field and core input direction are documented. |
| Tabs / Chips / Pills | `首页 Tab 状态`, `输入 / Tab / 日期组件`, `卡片 / 功能入口 / 数据组件` | Partial | Bottom tab and text tab exist; filter chip, compact range segment, and more state pills still need consolidation. |
| List / Selection | `选择 / 列表组件` | Partial | Choice card and option list are stable; food row, timeline row, and rating list variants are still incomplete. |
| Card Examples | `卡片 / 功能入口 / 数据组件` | Partial | Meal card and plan card examples exist; surface examples and a fuller card matrix are still needed. |
| Progress Indicators | `Bar 类型`, `卡片 / 功能入口 / 数据组件` | Partial | Linear and KPI-linked progress exist; circular/donut/task progress family still needs a more complete shared board. |
| Empty State | `卡片 / 功能入口 / 数据组件` | Stable | Base empty-state structure is documented as a reusable component. |

## Foundation Maturity Add-ons

These additions are inspired by Wise's foundation structure and should be checked whenever this skill is used for a new app project.

| Add-on | Current mapped board | Status | Notes |
| --- | --- | --- | --- |
| Size Scale | `尺寸与内边距 / Size + Padding` | Stable | Icon, thumbnail, button, and list-row sizes are now documented. |
| Padding Scale | `尺寸与内边距 / Size + Padding` | Stable | Internal component padding is separated from external spacing. |
| Interaction States | `交互状态 / Interaction States` | Stable | Default, pressed, selected, disabled, loading, and H5 focus states are documented. |
| Feedback Patterns | `反馈模式 / Feedback Patterns` | Stable | Empty, validation, error, success, and loading patterns are grouped. |
| List Item Variant Matrix | `选择 / 列表组件` | Stable | Lists are mapped by left visual, text structure, right action, state, density, and use case. |

## Current Coverage

| Component | Representative screens | Status | Notes |
| --- | --- | --- | --- |
| Screen shell | All 390x844 screens | Stable | Fixed mobile canvas exists. |
| Status bar | Onboarding, app, search | Stable | Base iOS-style bar exists. |
| Back button | Onboarding, search, detail | Partial | 22x22 rule exists, but needs exact variants for light gray onboarding back, dark app back, and photo-overlay white circular back. |
| Progress bar | Gender, birthday, nutrients, rating | Stable | Onboarding line and generic progress line exist. |
| Onboarding title/subtitle | Gender, birthday, comparison, nutrients | Stable | Manual line control documented. |
| Choice card | Gender, meal count, cooking, habits, health | Stable | Large selected/unselected card exists. |
| Option-list card | Time willingness and newer onboarding iterations | Partial | Unselected and selected visual tokens exist; still needs a full documented example with right check placement and icon sizing from `024_选择投入时间.png`. |
| Primary CTA | Continue, Done, Commit, Start Trial | Stable | Bottom fixed CTA exists. |
| Comparison card | Comparison page | Stable | Gray block, bar comparison, smile badge pattern exists. |
| App header | Today, Balanced | Partial | Base title/pill exists; date navigation, streak mini indicator, copy action, and detail overlay actions are still missing. |
| App card | Home, Meal plan, Progress | Stable | Generic white card exists. |
| Meal card | Home, Meal plan | Partial | Base card exists; meal-section header icons, suggested meals panel, and timeline placement are missing. |
| Food row | Home, Search, Meal plan | Partial | Base row exists; selected/add circle variants, AI placeholder row, and meal-plan large media row need variants. |
| Search action tile | Search page | Partial | Tile colors exist; AI corner badge and exact tile icon family need componentized variants. |
| Search field | Search page | Stable | Dark outline search input exists. |
| Segment tabs | Search page, progress range | Partial | Search segment exists; progress range segmented control needs its own compact card variant. |
| Bottom tab bar | Home, Meal plan, Recipe, Progress | Stable | Main tab shell exists; default and clicked/current states are documented on the top component board. |
| Bottom sheet | Widget modal, copy picker | Partial | Sheet shell exists; copy picker, widget onboarding modal, close button scale, carousel dots, and backdrop states are missing. |
| Plan card | Subscription carousel | Partial | Basic plan card exists; trial ribbon, selected circle check, yearly/monthly sizing, legal links, and commitment row need variants. |
| Macro row | AI detail, nutrients | Partial | Macro row exists; donut chart, nutrient tags, facts accordion, ingredient scale, and warning card are missing. |
| Challenge card | Monthly Challenge | Stable | Challenge list/card base exists. |
| Empty state | Search, meal logs, progress | Stable | Empty state base exists. |
| Rating/social proof card | Rating page | Partial | Card base exists; large star selector, avatar photo cluster, testimonial card, and stats headline need variants. |

## Missing / Partial Components To Add

| Priority | Component to add | Reference screens | Status | Required pieces |
| --- | --- | --- | --- | --- |
| P0 | Date & time pickers | `036_年龄选择页.png`, `223_添加控件.png`, `085_Meal_plan0.png` | Added | Single grouped board now covers birthday wheel, single date wheel, time wheel, Copy/To fields, quick chips, week strip, and date nav. |
| P0 | Onboarding selected option-list example | `024_选择投入时间.png` | Partial | CSS + preview scaffold added. Still needs exact icon artwork and row height checks against each onboarding iteration. |
| P0 | Meal plan timeline | `085_Meal_plan0.png` | Partial | Week strip now belongs to Date & Time Pickers, and meal section row/card belongs to List Components; this item still needs full page scroll behavior and all meal sections. |
| P0 | AI food detail / nutrition facts | `088_AI扫描食物详情.png` | Partial | CSS + preview scaffold added. Still needs real food image asset, exact overlay icons, expanded nutrition facts state. |
| P0 | Progress analytics chart | `206_Progress页面.png` | Partial | CSS + preview scaffold added. Still needs responsive SVG chart data binding and exact login/header icons. |
| P1 | Home intake suggested meals block | `087_首页.png` | Missing | Streak count, copy action, meal header icon, suggested meals green dashed panel, selected/check state. Date nav should reuse Date & Time Pickers. |
| P1 | Search page refinements | `075_搜索页1.png` | Partial | AI badge on scan tile, exact action tile icon set, Suggestions heading, selected check and add circle variants. |
| P1 | Subscription/paywall carousel | `099_轮播订阅页面-1.png` | Missing | Food scan hero, scan brackets, recognition label pins, carousel dots, plan card variants, trial ribbon, legal link row. |
| P1 | Widget onboarding modal | `107_Widget弹窗food.png` | Missing | Home-screen blurred/dimmed backdrop, tall bottom modal, phone mockup image well, carousel dots, large close icon. |
| P1 | Rating / testimonial page | `231_评论1.png` | Partial | Large stars row, social avatar cluster, testimonial card with avatar/name/flag, centered trust headline. |
| P1 | Nutrition education card | `150_营养素.png` | Missing | Floating macro card on gray backdrop, expanded warning row, alert icon row, large nutrient progress rows. |
| P1 | Motivation interstitial | `031_鼓励.png` | Missing | Large flat flame/reward illustration slot, centered education title, long body copy, CTA layout. |
| P2 | Photo overlay action bar | `088_AI扫描食物详情.png`, `099_轮播订阅页面-1.png` | Missing | Floating round icon buttons, white/blur overlays, bookmark/delete/more/back variants. |
| P2 | Carousel dots | `099_轮播订阅页面-1.png`, `107_Widget弹窗food.png` | Missing | Small dot row, active/inactive contrast, placement rules for hero and sheet flows. |
| P2 | Data badges and achievement badges | `206_Progress页面.png`, `166_月度挑战.png` | Partial | Badge earned card, streak flame, achievement shield, count + label row. |

## Representative Screens Used

- `048_启动性别选择.png`
- `036_年龄选择页.png`
- `024_选择投入时间.png`
- `046_选择饭数.png`
- `047_选择做饭情况.png`
- `050_对比页.png`
- `031_鼓励.png`
- `087_首页.png`
- `075_搜索页1.png`
- `088_AI扫描食物详情.png`
- `085_Meal_plan0.png`
- `099_轮播订阅页面-1.png`
- `107_Widget弹窗food.png`
- `150_营养素.png`
- `166_月度挑战.png`
- `206_Progress页面.png`
- `223_添加控件.png`
- `231_评论1.png`
