#!/usr/bin/env bash
# UI Master — install / symlink 4 skills into Codex + Claude Code
#
# 用法：
#   git clone <repo> ~/ui-master   # 或任意路径
#   cd ~/ui-master && ./INSTALL.sh
#
# 跑完后 Codex 和 Claude Code 会通过 symlink 看到本仓库里的 4 个 skill。
# 改本仓库 skills/ 下的文件 = 立即对两个 CLI 生效，无需重装。

set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="$REPO_DIR/skills"

CODEX_DIR="$HOME/.codex/skills"
CLAUDE_DIR="$HOME/.claude/skills"

SKILLS=(prd-product-research style-direction-generator calocare-component-library screen-design-generator)

echo "📦 UI Master — installing 4 skills"
echo "Source: $SKILLS_DIR"
echo ""

mkdir -p "$CODEX_DIR" "$CLAUDE_DIR"

for skill in "${SKILLS[@]}"; do
  src="$SKILLS_DIR/$skill"
  codex_link="$CODEX_DIR/$skill"
  claude_link="$CLAUDE_DIR/$skill"

  if [ ! -d "$src" ]; then
    echo "  ⚠️  跳过 $skill：源目录不存在"
    continue
  fi

  for target in "$codex_link" "$claude_link"; do
    if [ -L "$target" ]; then
      # 已是 symlink，更新指向
      rm "$target"
      ln -s "$src" "$target"
      echo "  ✅ $skill → $target（更新 symlink）"
    elif [ -d "$target" ]; then
      # 已有真实目录，警告
      echo "  ⚠️  $target 已存在为目录（非 symlink），跳过避免覆盖。"
      echo "      如需替换：mv \"$target\" \"${target}.bak\"，重跑此脚本。"
    else
      ln -s "$src" "$target"
      echo "  ✅ $skill → $target"
    fi
  done
done

echo ""
echo "🎉 安装完成。"
echo ""
echo "验证："
echo "  ls -la ~/.codex/skills/ | grep ui-master"
echo "  ls -la ~/.claude/skills/ | grep ui-master"
echo ""
echo "使用：在 Codex / Claude Code 里直接调 /<skill-name>，例如："
echo "  /screen-design-generator"
echo "  /style-direction-generator"
echo "  /prd-product-research"
echo "  /calocare-component-library"
