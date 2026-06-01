# Generate Via Pencil

## 原则

- 所有出图都通过 Pencil MCP。
- 核心绘制动作使用 `batch_design`。
- 每次 `batch_design` 最多 25 个操作，长 section 分批。
- 3 个主变体放在同一个 `.pen` 文件中，横向并排。
- 生成前读取 `references/pencil-operation-recipes.md`。

## 调用顺序

对每个变体 V in `[A, B, C]`：

1. 首次调用 `open_document("new")`，后续在同文件追加画板。
2. 调 `get_editor_state(include_schema: true)`，确认当前画布和 schema。
3. 调 `find_empty_space_on_canvas`，确定画板横向位置。
4. 用 `batch_design` 创建画板容器，命名为 `Home - Variant A/B/C - Default`。
5. 按 section 顺序循环：
   - 从 `assets/section-library/<section>/recipe.md` 读取使用说明。
   - 从 `batch-operations.json` 读取标准操作序列。
   - 从 `variants.md` 读取当前变体可用替换。
   - 用 `batch_design` 执行 insert / copy / replace / update。
   - 将颜色、字号、间距、圆角、阴影映射到 `DESIGN.md` token。
6. 调 `snapshot_layout` 检查布局问题。
7. 调 `get_screenshot` 留存缩略图。

## token 映射

- 优先使用 Pencil 变量：`get_variables` / `set_variables`。
- 若变量缺失，使用 `replace_all_matching_properties` 做一次性替换。
- 不把 style brief 里不存在的 token 写进画板。

## section 写入规则

- section 之间只通过父画板的纵向布局和 gap 串联。
- 卡片、按钮、tab、empty-state 优先 copy 或 ref 组件库节点。
- 不能因为某个 section 缺组件就临时设计一套基础控件。
- 图片位只放占位框和资产需求说明，实际图片生成交给资产流程。

## 生成失败处置

- 单批 `batch_design` 失败：拆小批次，保留已成功画板。
- 布局重叠：用 `snapshot_layout` 定位，再用 `U()` 调整 gap / padding / height。
- token 不存在：停下并提示回 style brief 或 `DESIGN.md` 补 token。
