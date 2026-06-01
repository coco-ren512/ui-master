# BUILD NOTES

## 取舍

- MVP 严格只实现首页，保留 list / detail / form / settings / onboarding / auth 的 taxonomy 扩展口。
- 变体策略固定为稳妥版、风格化版、异维度版，避免出现只改颜色的假对比。
- 上游 brief 缺失或关键字段缺失时硬中止，优先保护 UI Master 的链路可信度。
- section-library 采用可读 JSON 操作模板，真实生成时由 agent 按当前 Pencil schema 和组件库节点 id 替换占位。

## 扩展位

- 新页面类型可在 `references/page-type-taxonomy.md` 和 `assets/page-templates/` 下追加。
- 新 section 可在 `assets/section-library/` 下按三件套扩展。
- 更细的行业策略可接入 `prd-product-research` 的 `industry` 和 `research-gaps.md`。
- 更完整的 Pencil 组件复用可在后续绑定具体 component-library 节点 id。

## 已知留白

- 本版本不内置真实图片或图标素材。
- `batch-operations.json` 是标准操作模板，不绑定某个项目的固定组件 id。
- 自检脚本做静态结构校验；真实可访问性和布局仍需在 Pencil 生成后通过 MCP 工具检查。
