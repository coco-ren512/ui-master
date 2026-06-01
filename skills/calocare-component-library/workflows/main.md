# Main Workflow

## 1. 发现目标目录

在当前工作区按这个顺序查找：

1. 已存在的 `component-library/`
2. 同时包含 `component-library.html`、`DESIGN.md`、`references/` 的目录
3. 最相关的蓝湖导出目录，例如 `data/lanhu_designs/...`

建议搜索：

```bash
rg --files | rg 'component-library/(component-library\.html|DESIGN\.md|references/)'
rg --files | rg 'lanhu|designs|component-library'
```

## 2. 判断任务类型

- 补组件或补状态：先读现有 `component-library.html` 与对应 `references/*.md`
- 整理结构或删重：先读 `references/component-taxonomy.md` 和 `rules/contract.md`
- 风格调整：先读 `DESIGN.md`、`references/visual-rules.md`、`references/library-source/` 中相关文档
- 新项目起库：先读 `references/app-fixed-families.md`，再跳到 `workflows/bootstrap.md`

## 3. 编辑顺序

1. 改可视化预览：`component-library.html`
2. 改全局规则：`DESIGN.md`
3. 改组件规格：`references/components.md`、`references/bars.md`、`references/icons.md` 等
4. 改状态追踪：`references/component-inventory.md`

若当前是从零拆新项目，在进入业务组件前，必须先补齐固定基础组件族：

- Foundation
- Typography
- Spacing
- Radius
- Buttons
- Card Examples
- Navigation / Bars
- Input / Search
- Tabs / Chips
- Lists / Selection
- Progress
- Empty State

并检查 Wise 启发的 5 个成熟度增强项：

- Size Scale
- Padding Scale
- Interaction States
- Feedback Patterns
- List Item Variant Matrix

## 4. 组件归类原则

- 同类组件必须在同一画板或同一组件族中维护
- 状态跟着组件走，不单独散落
- 整页布局属于 pattern 或 screen recipe，不冒充基础组件
- 若顶部概览和详细画板重复，保留详细画板，删掉缩略重复项

## 5. 验证

- 静态 HTML 用 Chrome headless 截图或 Browser 插件查看
- 检查：是否拥挤、是否重复、是否比例失真、是否把页面布局误放进组件板

## 6. 最终输出

最终说明要包含：

- 这次更新了哪一类组件
- 更新了哪些规范文件
- 是否做了截图验证
