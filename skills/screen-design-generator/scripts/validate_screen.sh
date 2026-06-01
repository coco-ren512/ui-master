#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
failures=()

fail() {
  failures+=("$1")
}

require_file() {
  local path="$1"
  [[ -f "$ROOT/$path" ]] || fail "missing file: $path"
}

require_dir() {
  local path="$1"
  [[ -d "$ROOT/$path" ]] || fail "missing dir: $path"
}

require_grep() {
  local pattern="$1"
  local file="$2"
  if [[ -f "$ROOT/$file" ]]; then
    grep -qE -- "$pattern" "$ROOT/$file" || fail "pattern not found in $file: $pattern"
  fi
}

required_files=(
  "SKILL.md"
  "INSTALL.md"
  "USAGE.md"
  "BUILD-NOTES.md"
  "workflows/main.md"
  "workflows/intake-and-validate.md"
  "workflows/decompose-page.md"
  "workflows/plan-variants.md"
  "workflows/generate-via-pencil.md"
  "workflows/generate-five-states.md"
  "workflows/self-check.md"
  "workflows/iterate-on-feedback.md"
  "workflows/handoff.md"
  "references/page-type-taxonomy.md"
  "references/variant-strategy.md"
  "references/section-grammar.md"
  "references/pencil-operation-recipes.md"
  "references/five-state-checklist.md"
  "references/density-and-rhythm.md"
  "references/output-schema.md"
  "references/accessibility-gate.md"
  "references/universal-ui-designer-constraints.md"
  "references/upstream-brief-contract.md"
  "assets/page-templates/home/home-skeleton.md"
  "assets/page-templates/home/home-section-recipes.md"
  "assets/page-templates/home/home-variant-presets.json"
  "assets/section-library/catalog.json"
  "assets/variant-recipes/density-variants.json"
  "assets/variant-recipes/hierarchy-variants.json"
  "assets/variant-recipes/component-led-variants.json"
  "rules/contract.md"
  "evals/home/catalog.json"
  "evals/home/case-fintech-wallet-home.md"
  "evals/home/case-wellness-tracker-home.md"
  "evals/home/case-ai-companion-home.md"
  "agents/openai.yaml"
  "scripts/validate_screen.sh"
)

for file in "${required_files[@]}"; do
  require_file "$file"
done

required_dirs=(
  "workflows"
  "references"
  "assets/page-templates/home"
  "assets/section-library"
  "assets/variant-recipes"
  "rules"
  "evals/home"
  "agents"
  "scripts"
)

for dir in "${required_dirs[@]}"; do
  require_dir "$dir"
done

require_grep '^---$' "SKILL.md"
require_grep '^name: screen-design-generator$' "SKILL.md"
require_grep '^description: 当需要把 PRD/研究 brief' "SKILL.md"

workflow_files=(
  "main.md"
  "intake-and-validate.md"
  "decompose-page.md"
  "plan-variants.md"
  "generate-via-pencil.md"
  "generate-five-states.md"
  "self-check.md"
  "iterate-on-feedback.md"
  "handoff.md"
)

for wf in "${workflow_files[@]}"; do
  grep -q "workflows/$wf" "$ROOT/SKILL.md" || fail "SKILL.md does not reference workflows/$wf"
done

combined_workflows="$(mktemp)"
cat "$ROOT"/workflows/*.md > "$combined_workflows"
reference_files=(
  "page-type-taxonomy.md"
  "variant-strategy.md"
  "section-grammar.md"
  "pencil-operation-recipes.md"
  "five-state-checklist.md"
  "density-and-rhythm.md"
  "output-schema.md"
  "accessibility-gate.md"
  "upstream-brief-contract.md"
)

for ref in "${reference_files[@]}"; do
  grep -q "references/$ref" "$combined_workflows" || fail "workflow files do not reference references/$ref"
done
rm -f "$combined_workflows"

sections=(hero card-grid data-card cta-block nav-bar tab-bar empty-state)
for section in "${sections[@]}"; do
  require_file "assets/section-library/$section/recipe.md"
  require_file "assets/section-library/$section/batch-operations.json"
  require_file "assets/section-library/$section/variants.md"
done

json_files=(
  "assets/page-templates/home/home-variant-presets.json"
  "assets/section-library/catalog.json"
  "assets/variant-recipes/density-variants.json"
  "assets/variant-recipes/hierarchy-variants.json"
  "assets/variant-recipes/component-led-variants.json"
  "evals/home/catalog.json"
)

for section in "${sections[@]}"; do
  json_files+=("assets/section-library/$section/batch-operations.json")
done

for json_file in "${json_files[@]}"; do
  if [[ -f "$ROOT/$json_file" ]]; then
    python3 -m json.tool "$ROOT/$json_file" >/dev/null || fail "invalid json: $json_file"
  fi
done

for term in "产品阶段" "产品一句话定位" "目标市场" "目标用户" "关键场景" "高频任务" "核心流程" "信任要求" "既有约束" "商业模式" "关键 KPI / 北极星指标" "品牌资产现状" "平台策略" "研究缺口"; do
  grep -q "$term" "$ROOT/references/upstream-brief-contract.md" || fail "upstream contract missing field: $term"
done

for confidence in high medium low inferred-from-industry-template inferred-from-team-context inferred-from-stage-pattern; do
  grep -q "$confidence" "$ROOT/references/upstream-brief-contract.md" || fail "upstream contract missing confidence: $confidence"
done

if (( ${#failures[@]} > 0 )); then
  printf 'validate_screen: failed\n' >&2
  for item in "${failures[@]}"; do
    printf -- '- %s\n' "$item" >&2
  done
  exit 1
fi

printf 'validate_screen: ok\n'
