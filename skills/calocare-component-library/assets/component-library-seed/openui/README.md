# CaloCare OpenUI Adapter

这个目录把 OpenUI 的 generative UI 工作流接到当前蓝湖组件库。

文件：

- `SKILL.md`：面向 AI/开发者的项目级 OpenUI 使用规则。
- `calo-openui-library.tsx`：CaloCare 语义组件契约草案，后续可放入真实 OpenUI React 项目。
- `examples/calo-openui-examples.openui`：几个典型页面的 OpenUI Lang 草图。

使用方式：

1. 先读取 `../DESIGN.md`。
2. 按 `../references/openui-integration.md` 判断组件分层。
3. 用 `calo-openui-library.tsx` 中暴露的语义组件生成 OpenUI Lang。
4. 静态 HTML 或 React 渲染时继续使用 `../tokens.css` 和 `../components.css`。
5. 如果新页面需要未登记组件，先更新 `../references/component-inventory.md`，再补组件预览。

当前文件是适配层草案，目的是先把蓝湖组件库变成可被 OpenUI/LLM 稳定调用的组件合同。

