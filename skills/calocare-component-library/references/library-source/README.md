# CaloCare Component Library

这是蓝湖项目 `CaloCare（26_1月后需求）` 的本地组件库和设计系统文件，用于后续接入 `DESIGN.md`、生成页面、修复蓝湖导出页面时保持一致风格。

组织方式参考 open-design：顶层 `DESIGN.md` 只保留关键规则和引用，详细规范拆进 `references/`，可执行的颜色/字号/间距/组件落在 `tokens.css`、`design-tokens.json` 和 `components.css`。

## 结构

```text
component-library/
  DESIGN.md                 # 总设计规范，按 open-design 思路组织
  design-tokens.json         # 机器可读设计 token
  tokens.css                 # CSS 变量 token
  components.css             # 组件 CSS，含按钮、bar、卡片、icon primitive 等
  component-library.html     # 可复用组件预览
  styleguide.html            # 色板/字号/间距/icon/bar 规范预览
  examples/
    new-page-style-options.html # 新页面 3 版样式演示
    style-direction-picker.html # App 风格 + Icon 风格选择器
    onboarding-iteration-preview.html # 启动页 6 屏迭代预览
  openui/
    SKILL.md                  # 面向 AI 的项目级 OpenUI 生成规则
    calo-openui-library.tsx   # CaloCare 语义组件契约草案
    examples/                 # OpenUI Lang 页面草图
  references/
    app-style-directions.md  # App 风格方向选择
    icon-style-directions.md # Icon 风格方向选择与 gpt-image-2 prompt 模板
    colors.md                # 主色、辅助色、状态色、icon色、按钮色
    typography.md            # 字号、字重、行高、文本角色
    spacing.md               # 模块、文字、标题、按钮、图片间距
    grid.md                  # 删格系统、列数、边距、跨度、场景
    radius.md                # 圆角 token、组件场景、使用禁忌
    icons.md                 # 启动页/首页 icon 细分族群、功能线性 icon、生成规则
    illustrations.md         # 缺省插画、活动插画、订阅/Widget 插画
    imagery.md               # 菜品照片、hero 图、mockup 图
    bars.md                  # 进度条、macro bar、challenge bar、tab bar
    components.md            # 组件说明
    component-inventory.md   # 组件与蓝湖参考图映射
```

## 使用方式

静态 HTML:

```html
<link rel="stylesheet" href="./component-library/tokens.css">
<link rel="stylesheet" href="./component-library/components.css">
```

AI/开发迭代:

1. 先读 `DESIGN.md`。
2. 先选 App 风格：`references/app-style-directions.md`。
3. 再选 Icon 风格：`references/icon-style-directions.md`。
4. 补页面结构前先查删格：`references/grid.md`。
5. 再查圆角：`references/radius.md`。
6. 再按需求读取 `references/` 下对应文件。
7. 使用 `tokens.css` / `design-tokens.json` 保证颜色、字号、间距、删格、圆角一致。
8. 使用 `components.css` 复用基础组件。
9. 最后按具体蓝湖页面补页面级坐标、文案、图片和特殊样式。
10. 如果要让 AI 直接生成页面，先读 `openui/README.md` 和 `references/openui-integration.md`，再用 `openui/calo-openui-library.tsx` 约束组件输出。

## 参考图来源

代表页已下载到：

`../../../design_system_refs/41232a41-3c37-4918-a7bf-63a433a65b47/`

覆盖模块：

- 启动/onboarding 选择流
- 对比页、鼓励页、评分页
- 首页、搜索页、Meal plan
- AI 扫描食物详情
- 订阅轮播页
- Widget 弹窗
- 营养素、月度挑战、Progress
- 添加控件、评论页

## 当前状态

版本：`v0.8`

这版已从“单页 CSS 组件”升级为项目级设计系统文件，并补齐了：

- 颜色：主色、辅助色、状态色、icon 色、按钮色。
- 文字：onboarding 标题、app 标题、nav 标题、列表、辅助文案、空状态、metric，并补齐 tab、chip、数据值、价格、免责声明、搜索占位等场景层级。
- 间距：画布、模块、标题/副标题、选择卡、按钮、图片、底部安全区。
- 删格：补齐 390 / 375 的 4 列 grid system、列宽、边距、跨度和场景。
- 圆角：补齐 radius token、组件使用场景和 Do / Don't。
- App 风格：按同品类头部健康、热量、饮食记录 App 的抽象语系，新增 6 个可选方向。
- Icon：从单一线性/面性图标扩展为 7 个方向，并把启动页 / 首页内的 cream badge icon 拆成 action、emotion、food object、packaged food、body/health、profile、meal/data 子族，明确底座、内容描边、线性图标和扁平图标的规则，方便后续用 `gpt-image-2` 批量生成。
- 插画/图片：缺省插画、活动/挑战、订阅 hero、菜品照片裁切。
- Bar：onboarding progress、macro bar、challenge bar、tab bar、home indicator。
- 组件：选择卡、CTA、meal card、food row、search action、bottom sheet、plan card、comparison、challenge、rating、empty state。

复杂 icon 制作建议：

- 简单功能 icon：使用 SVG symbol，统一描边、圆角和视口。
- 复杂 cream badge / 食物 badge / 成就徽章 / 插画：先在 `references/icons.md` 选择具体子族，再用 `references/icon-style-directions.md` 中的 `gpt-image-2` 模板生成概念图，最后清理成正式 SVG/PNG 资产。
- 不使用 emoji、粗糙临时图或单一面性图标替代正式资产。

后续建议继续做两件事：

1. 从蓝湖批量抽取更多页面的真实 CSS 参数，补充组件变体。
2. 基于 `references/icons.md` 与 `references/icon-style-directions.md` 批量生成首套正式 icon asset。
