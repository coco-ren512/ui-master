# Bootstrap Workflow

## 目标

在新的电脑或新的工作区里，快速落一份可用的组件库基础结构，不依赖原机器上的本地文件。

## 资源来源

- 参考文档源：`references/library-source/`
- 组件库种子：`assets/component-library-seed/`
- 初始化脚本：`scripts/bootstrap_component_library.sh`

## 步骤

1. 找到当前项目最合适的落点目录。
   - 优先：当前蓝湖导出目录
   - 次选：当前工作区根目录下新建 `component-library/`

2. 执行初始化脚本。

```bash
bash scripts/bootstrap_component_library.sh /absolute/path/to/target/component-library
```

3. 初始化后检查是否生成：

- `component-library.html`
- `DESIGN.md`
- `components.css`
- `tokens.css`
- `design-tokens.json`
- `references/`
- `examples/`
- `openui/`

4. 按当前项目再做二次裁剪与替换。
   - 保留结构
   - 替换成当前蓝湖项目的组件与参数
   - 不要把旧项目名字、固定 id、绝对路径遗留进去

## 团队共享建议

- 技能本身放到 `${CODEX_HOME:-$HOME/.codex}/skills/`
- 组件库内容放到各自项目工作区
- 若项目组已有统一蓝湖目录结构，优先落到该结构内部
