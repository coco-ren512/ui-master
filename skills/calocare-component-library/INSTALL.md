# CaloCare Component Library Skill 安装说明

## 适用场景

用于把 `calocare-component-library` skill 安装到另一台电脑上的 Codex 环境里，供团队共享使用。

## 安装位置

把整个 skill 目录放到：

`${CODEX_HOME:-$HOME/.codex}/skills/`

常见默认路径：

`~/.codex/skills/calocare-component-library`

## 安装方式

### 方式一：从 zip 安装

1. 获取 `calocare-component-library-skill.zip`
2. 解压后得到目录：

`calocare-component-library/`

3. 将该目录放到：

`~/.codex/skills/`

最终结构应为：

```text
~/.codex/skills/
└── calocare-component-library/
    ├── SKILL.md
    ├── workflows/
    ├── rules/
    ├── references/
    ├── assets/
    ├── scripts/
    └── agents/
```

### 方式二：直接复制目录

如果团队内通过共享盘、Git 仓库、AirDrop 或 IM 传输目录，直接把整个 `calocare-component-library` 文件夹放到 `~/.codex/skills/` 即可。

## 安装后检查

检查以下文件是否存在：

- `SKILL.md`
- `agents/openai.yaml`
- `workflows/main.md`
- `workflows/bootstrap.md`
- `rules/contract.md`
- `references/library-source/`
- `assets/component-library-seed/`
- `scripts/bootstrap_component_library.sh`

## 生效方式

1. 关闭并重新打开 Codex
2. 或刷新技能列表

如果技能列表未更新，确认：

- skill 目录层级是否正确
- 目录名是否为 `calocare-component-library`
- `SKILL.md` 是否位于 skill 根目录

## 依赖说明

这个 skill 本身不依赖当前这台电脑的用户名、绝对路径或固定蓝湖项目 id。

可选本地能力：

- Chrome headless：用于静态 HTML 截图检查
- Codex Browser 插件：用于直接在应用内检查组件库页面

## 推荐团队分发方式

1. 维护一个稳定 zip 版本
2. 同时保留一个目录版，方便团队内部继续迭代
3. 当 skill 更新后，重新打包并替换旧版本
