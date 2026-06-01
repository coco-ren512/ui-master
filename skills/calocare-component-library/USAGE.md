# CaloCare Component Library Skill 使用说明

## 这个 skill 解决什么问题

用于把蓝湖导出的页面沉淀成一套团队共享的组件库，并持续维护：

- `component-library.html` 组件预览
- `DESIGN.md` 全局规范
- `references/*.md` 组件文档
- 组件 seed、examples、openui 资产

## 适合触发它的请求

常见说法：

- “整理这个蓝湖项目的组件库”
- “补一下这个组件的默认态和选中态”
- “把这些页面拆成可复用组件”
- “根据当前规范继续扩展新页面”
- “为这个蓝湖项目生成 DESIGN.md / design.md”
- “把本地组件库做成团队共享版”

不适合：

- 只实现单个业务页面，但不需要沉淀组件规范
- 单纯功能开发
- 与设计系统无关的代码任务

## 日常工作流

1. 先发现当前工作区是否已有组件库
2. 若已有：
   - 更新 `component-library.html`
   - 同步更新 `DESIGN.md`
   - 同步更新 `references/*.md`
3. 若没有：
   - 用 bootstrap 流程先落一份种子组件库
4. 若用户反馈“拥挤”“重复”“不统一”：
   - 先做结构整理
   - 再修组件规格

## 新项目必须先出的固定组件

无论是什么 App 项目，先补这 12 类，再进入业务拆解：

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

详细规则看：

- `references/app-fixed-families.md`

同时检查 5 个基础层增强项：

- Size Scale
- Padding Scale
- Interaction States
- Feedback Patterns
- List Item Variant Matrix

## 如何在新项目里起一份组件库

执行：

```bash
bash scripts/bootstrap_component_library.sh /absolute/path/to/target/component-library
```

执行后会生成：

- `component-library.html`
- `DESIGN.md`
- `README.md`
- `components.css`
- `tokens.css`
- `design-tokens.json`
- `references/`
- `examples/`
- `openui/`

然后再把 seed 内容替换成当前蓝湖项目实际需要的组件与参数。

## 使用时的核心原则

- 同类组件放在一起
- 组件状态跟随组件，不散落
- 页面 recipe 不伪装成基础组件
- 重复组件保留更完整的那一份
- 当前工作区缺参考资料时，优先使用 skill 自带的 `references/library-source/`

## skill 自带的关键内容

### 文档参考

- `references/library-source/`
  - 当前沉淀下来的组件库全套参考文档

### 可复用种子

- `assets/component-library-seed/`
  - 现成的 `component-library.html`
  - 样式文件
  - examples
  - openui 目录

### 流程说明

- `workflows/main.md`
- `workflows/bootstrap.md`
- `rules/contract.md`

## 维护建议

每次完成组件库更新后，建议同步做三件事：

1. 预览 HTML 是否可读
2. 规范文档是否同步
3. skill 包是否需要更新给团队

## 团队协作建议

- 共享的是 skill，本地项目里维护的是组件库实例
- skill 负责提供方法、参考、seed
- 项目目录负责承载具体蓝湖项目的组件实现
