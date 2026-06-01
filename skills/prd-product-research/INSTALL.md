# PRD Product Research Skill 安装说明

## 适用场景

用于把 `prd-product-research` skill 安装到 Codex 环境里，作为 UI Master 流程的最上游入口。

## 安装位置

把整个 skill 目录放到：

`${CODEX_HOME:-$HOME/.codex}/skills/`

常见默认路径：

`~/.codex/skills/prd-product-research`

团队若同时使用 Claude，可同步放到：

`~/.claude/skills/prd-product-research`

## 安装方式

### 方式一：从 zip 安装

1. 获取 `prd-product-research-skill.zip`
2. 解压后得到目录：

`prd-product-research/`

3. 将该目录放到：

`~/.codex/skills/`

最终结构应为：

```text
~/.codex/skills/
└── prd-product-research/
    ├── SKILL.md
    ├── workflows/
    ├── references/
    ├── assets/
    ├── rules/
    ├── evals/
    ├── scripts/
    └── agents/
```

### 方式二：直接复制目录

如果团队内通过共享盘、Git 仓库、AirDrop 或 IM 传输目录，直接把整个 `prd-product-research` 文件夹放到 `~/.codex/skills/` 即可。

## 安装后检查

执行：

```bash
bash ~/.codex/skills/prd-product-research/scripts/validate_brief.sh
```

应看到所有检查通过。

## 生效方式

1. 关闭并重新打开 Codex
2. 或刷新技能列表

如果技能列表未更新，确认：

- skill 目录层级是否正确
- 目录名是否为 `prd-product-research`
- `SKILL.md` 是否位于 skill 根目录

## 依赖说明

本 skill 本身不依赖固定用户名或项目目录。

可选外部引用：

- `~/.codex/skills/style-direction-generator/assets/app-competitor-library/catalog.json`
- `~/.codex/skills/style-direction-generator/references/taxonomy.md`

如果这些路径不存在，竞品快查可以跳过，brief 主流程仍可执行。
