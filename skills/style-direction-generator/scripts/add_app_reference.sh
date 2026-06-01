#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: bash scripts/add_app_reference.sh <slug> \"App Name\"" >&2
  exit 1
fi

SLUG="$1"
APP_NAME="$2"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
TARGET="$SKILL_DIR/assets/app-competitor-library/apps/$SLUG.md"

if [[ -e "$TARGET" ]]; then
  echo "Refusing to overwrite existing card: $TARGET" >&2
  exit 1
fi

cat > "$TARGET" <<EOF
# $APP_NAME

## Basic

- Slug: $SLUG
- Category:
- Platform: iOS
- Verification date:
- Source links:

## Product Reading

- Positioning:
- Target user:
- Core job:
- Monetization / conversion moment:

## Useful Flows

- Onboarding:
- Home / Today:
- Search / Discover:
- Log / Track:
- Detail / Result:
- Progress / Analytics:
- Subscription / Paywall:

## Visual Notes

- Tone:
- Color:
- Typography:
- Density:
- Shape:
- Navigation:
- Components:

## Asset Notes

- Icon:
- Illustration:
- Photo:
- Empty state:
- Badge / achievement:

## Reuse Opportunities

1.
2.
3.

## Avoid Copying

1.
2.
3.
EOF

echo "Created app reference card: $TARGET"
echo "Next: update assets/app-competitor-library/catalog.json and reference-board.html if this should be built in."
