# Screen Design Generator Skill 安装说明

## 适用场景

用于把 `screen-design-generator` skill 安装到 Codex 或 Claude Code 环境中，供 UI Master 页面生成阶段使用。

## 安装位置

Codex：

`${CODEX_HOME:-$HOME/.codex}/skills/screen-design-generator`

Claude Code：

`~/.claude/skills/screen-design-generator`

## 安装方式

### 方式一：从 zip 安装

1. 获取 `screen-design-generator-skill.zip`。
2. 解压后得到目录：

`screen-design-generator/`

3. 将该目录放到：

`~/.codex/skills/`

如需给 Claude Code 使用，同时复制到：

`~/.claude/skills/`

## 安装后检查

确认以下文件存在：

- `SKILL.md`
- `workflows/main.md`
- `references/upstream-brief-contract.md`
- `assets/page-templates/home/home-skeleton.md`
- `assets/section-library/catalog.json`
- `rules/contract.md`
- `evals/home/catalog.json`
- `agents/openai.yaml`
- `scripts/validate_screen.sh`

## 生效方式

1. 关闭并重新打开 Codex。
2. 或刷新技能列表。

如果技能未出现，检查：

- 目录名是否为 `screen-design-generator`。
- `SKILL.md` 是否在 skill 根目录。
- frontmatter 是否包含 `name` 和 `description`。

## 依赖说明

运行时依赖：

- Pencil MCP。
- 上游 `prd-product-research`。
- 上游 `style-direction-generator`。
- 上游 `calocare-component-library`。

静态校验可执行：

```bash
bash scripts/validate_screen.sh
```
