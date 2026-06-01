#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: bash bootstrap_component_library.sh /absolute/path/to/component-library" >&2
  exit 1
fi

TARGET="$1"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
SEED_DIR="$SKILL_DIR/assets/component-library-seed"
REF_DIR="$SKILL_DIR/references/library-source"

mkdir -p "$TARGET"
mkdir -p "$TARGET/references"

cp "$SEED_DIR/component-library.html" "$TARGET/"
cp "$SEED_DIR/components.css" "$TARGET/"
cp "$SEED_DIR/tokens.css" "$TARGET/"
cp "$SEED_DIR/design-tokens.json" "$TARGET/"
cp "$REF_DIR/DESIGN.md" "$TARGET/"
cp "$REF_DIR/README.md" "$TARGET/"
cp -R "$SEED_DIR/examples" "$TARGET/"
cp -R "$SEED_DIR/openui" "$TARGET/"
cp "$REF_DIR"/*.md "$TARGET/references/"

echo "Bootstrapped component library at: $TARGET"
