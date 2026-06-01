#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

test -f "$SKILL_DIR/SKILL.md"
test -f "$SKILL_DIR/assets/app-competitor-library/catalog.json"
test -f "$SKILL_DIR/assets/app-competitor-library/reference-board.html"
test -d "$SKILL_DIR/assets/app-competitor-library/apps"
test -d "$SKILL_DIR/assets/app-competitor-library/style-directions"
test -f "$SKILL_DIR/scripts/ingest_qimai_ranking.py"
test -f "$SKILL_DIR/scripts/ingest_ui_inspiration.py"
test -f "$SKILL_DIR/workflows/ingest-qimai-ranking.md"
test -f "$SKILL_DIR/workflows/ingest-ui-inspiration.md"
test -f "$SKILL_DIR/workflows/web-style-scouting.md"
test -f "$SKILL_DIR/workflows/refresh-trend-library.md"
test -f "$SKILL_DIR/workflows/generate-asset-style.md"
test -f "$SKILL_DIR/assets/templates/qimai-ranking-import.csv"
test -f "$SKILL_DIR/assets/templates/ui-inspiration-import.csv"
test -f "$SKILL_DIR/assets/ui-inspiration-library/catalog.json"
test -f "$SKILL_DIR/assets/ui-inspiration-library/reference-board.html"
test -f "$SKILL_DIR/assets/anti-pattern-library/catalog.json"
test -d "$SKILL_DIR/assets/anti-pattern-library/patterns"
test -f "$SKILL_DIR/assets/style-packs/catalog.json"
test -d "$SKILL_DIR/assets/style-packs/packs"
test -f "$SKILL_DIR/assets/style-packs/packs/tactile-human-warmth.md"
test -f "$SKILL_DIR/assets/style-packs/previews/style-pack-visual-preview.html"
test -f "$SKILL_DIR/assets/rule-packs/catalog.json"
test -f "$SKILL_DIR/assets/rule-packs/platform/material-3-expressive.md"
test -f "$SKILL_DIR/assets/rule-packs/feature/ai-native-ui.md"
test -f "$SKILL_DIR/assets/rule-packs/asset/asset-style-generator.md"
test -f "$SKILL_DIR/assets/templates/style-pack.md"
test -f "$SKILL_DIR/assets/source-packs/default-source-coverage.md"
test -f "$SKILL_DIR/references/global-style-preferences.md"
test -f "$SKILL_DIR/references/universal-ui-designer-constraints.md"
test -f "$SKILL_DIR/references/agency-design-learnings.md"
test -f "$SKILL_DIR/references/style-match-scoring.md"
test -f "$SKILL_DIR/references/style-pack-selection-guide.md"
test -f "$SKILL_DIR/references/paico-style-system-learnings.md"
test -f "$SKILL_DIR/references/trend-refresh.md"
test -f "$SKILL_DIR/references/asset-license-risk.md"
test -f "$SKILL_DIR/references/accessibility-style-gate.md"
test -f "$SKILL_DIR/references/style-output-checklist.md"
test -f "$SKILL_DIR/references/output-schema.md"
test -f "$SKILL_DIR/assets/qimai-ranking-seeds/health-fitness-us-starter.csv"
test -f "$SKILL_DIR/assets/source-packs/cn-optional-apps/README.md"
test -f "$SKILL_DIR/evals/style-choice/catalog.json"

python3 -m json.tool "$SKILL_DIR/assets/app-competitor-library/catalog.json" >/dev/null
python3 -m json.tool "$SKILL_DIR/assets/ui-inspiration-library/catalog.json" >/dev/null
python3 -m json.tool "$SKILL_DIR/assets/anti-pattern-library/catalog.json" >/dev/null
python3 -m json.tool "$SKILL_DIR/assets/style-packs/catalog.json" >/dev/null
python3 -m json.tool "$SKILL_DIR/assets/rule-packs/catalog.json" >/dev/null
python3 -m json.tool "$SKILL_DIR/evals/style-choice/catalog.json" >/dev/null
python3 -m py_compile "$SKILL_DIR/scripts/ingest_qimai_ranking.py"
python3 -m py_compile "$SKILL_DIR/scripts/ingest_ui_inspiration.py"

SKILL_DIR_FOR_PY="$SKILL_DIR" python3 - <<'PY'
import json
import os
import pathlib

skill_dir = pathlib.Path(os.environ["SKILL_DIR_FOR_PY"])
catalog = json.loads((skill_dir / "assets/style-packs/catalog.json").read_text())
rule_catalog = json.loads((skill_dir / "assets/rule-packs/catalog.json").read_text())
required_sections = [
    "## Basic",
    "## Visual DNA",
    "## Color Roles",
    "## Component Grammar",
    "## Asset Rules",
    "## Match Signals",
    "## Product-Fit Adjustments",
    "## Keep / Adapt / Avoid",
    "## Prompt Guide",
]
p0_required_sections = [
    "## Icon Visual Rules",
    "## Component Mini Preview",
    "## Product Adaptation Examples",
]

visual_preview = catalog.get("visual_preview")
if not visual_preview:
    raise SystemExit("style pack catalog missing visual_preview")
if not (skill_dir / "assets/style-packs" / visual_preview).exists():
    raise SystemExit(f"style pack visual preview missing: {visual_preview}")

slugs = set()
for entry in catalog["packs"]:
    for field in ("slug", "title", "version", "source_type", "visual_tags", "best_for", "pack"):
        if field not in entry:
            raise SystemExit(f"style pack catalog entry missing {field}: {entry}")
    slug = entry["slug"]
    if slug in slugs:
        raise SystemExit(f"duplicate style pack slug: {slug}")
    slugs.add(slug)
    if not isinstance(entry["visual_tags"], list) or not entry["visual_tags"]:
        raise SystemExit(f"style pack {slug} needs visual_tags")
    if not isinstance(entry["best_for"], list) or not entry["best_for"]:
        raise SystemExit(f"style pack {slug} needs best_for")
    priority_tags = [tag for tag in entry["visual_tags"] if tag.startswith("priority-")]
    if entry["source_type"] == "curated-style-synthesis" and len(priority_tags) != 1:
        raise SystemExit(f"curated style pack {slug} must have exactly one priority tag")
    pack_path = skill_dir / "assets/style-packs" / entry["pack"]
    if not pack_path.exists():
        raise SystemExit(f"missing style pack file for {slug}: {pack_path}")
    text = pack_path.read_text()
    missing = [section for section in required_sections if section not in text]
    if missing:
        raise SystemExit(f"style pack {slug} missing sections: {', '.join(missing)}")
    if "priority-p0" in entry["visual_tags"]:
        missing_p0 = [section for section in p0_required_sections if section not in text]
        if missing_p0:
            raise SystemExit(f"P0 style pack {slug} missing sections: {', '.join(missing_p0)}")

rule_slugs = {entry["slug"] for entry in rule_catalog["packs"]}
guide_text = (skill_dir / "references/style-pack-selection-guide.md").read_text()
known_backticks = set()
for token in guide_text.split("`")[1::2]:
    if token in slugs or token in rule_slugs:
        known_backticks.add(token)
    elif "-" in token and token.replace("-", "").replace("_", "").isalnum():
        raise SystemExit(f"selection guide references unknown pack-like token: {token}")

eval_catalog = json.loads((skill_dir / "evals/style-choice/catalog.json").read_text())
for case in eval_catalog["cases"]:
    eval_path = skill_dir / "evals/style-choice" / case["file"]
    if not eval_path.exists():
        raise SystemExit(f"eval {case['slug']} missing file: {case['file']}")
    for key in ("expected_primary", "expected_secondary"):
        value = case.get(key)
        if value and value != "none" and value not in slugs:
            raise SystemExit(f"eval {case['slug']} references missing {key}: {value}")
    for overlay in case.get("expected_overlays", []):
        if overlay not in rule_slugs:
            raise SystemExit(f"eval {case['slug']} references missing overlay: {overlay}")
PY

echo "style-direction-generator library looks valid."
