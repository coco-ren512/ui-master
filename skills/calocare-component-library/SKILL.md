---
name: calocare-component-library
description: 当需要基于蓝湖导出搭建、整理、扩展或审计移动端组件库时使用；不用于单纯实现某一个页面而不沉淀规范的场景；产出可复用的 component-library 结构、DESIGN.md 规则、组件参考文档与可视化预览。
---

# CaloCare Component Library

## 入口判断

- 用于：蓝湖项目拆组件、补组件状态、整理 design.md 规范、统一后续页面风格、为团队沉淀共享组件库。
- 不用于：只改某个业务页面且不需要沉淀到组件库；纯代码功能开发；与蓝湖/设计规范无关的任务。

## 启动动作

1. 在当前工作区发现或创建组件库根目录。
2. 读取 `workflows/main.md`。
3. 若任务是共享/迁移/初始化，额外读取 `workflows/bootstrap.md`。
4. 若任务涉及取舍、合并、删重，读取 `rules/contract.md`。

## 按需读取

- 主流程：`workflows/main.md`
- 初始化新库：`workflows/bootstrap.md`
- 质量契约：`rules/contract.md`
- 安装说明：`INSTALL.md`
- 使用说明：`USAGE.md`
- 固定基础组件族：`references/app-fixed-families.md`
- 分类规则：`references/component-taxonomy.md`
- 视觉规则：`references/visual-rules.md`
- 本地完整参考源：`references/library-source/`
- 可复用种子文件：`assets/component-library-seed/`

## 收口动作

1. 同步更新可视化预览与参考文档。
2. 运行视觉检查或截图检查。
3. 若形成了更完整的共享版本，更新或重打 skill 包。

## 失败处置

- 工作区没有现成组件库：按 `workflows/bootstrap.md` 在最相关的蓝湖导出目录创建一份。
- 参考资料缺失：优先使用 skill 内自带的 `library-source` 和 `component-library-seed`。
- 组件重复或边界模糊：回到 `rules/contract.md` 与 `references/component-taxonomy.md` 做合并判断。
