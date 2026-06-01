#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

fail() {
  echo "FAIL: $1" >&2
  exit 1
}

ok() {
  echo "OK: $1"
}

required_files=(
  "SKILL.md"
  "INSTALL.md"
  "USAGE.md"
  "BUILD-NOTES.md"
  "workflows/main.md"
  "workflows/intake.md"
  "workflows/classify-stage-and-industry.md"
  "workflows/extract-fields.md"
  "workflows/augment-with-templates.md"
  "workflows/map-trust-requirements.md"
  "workflows/identify-gaps.md"
  "workflows/competitor-quick-scan.md"
  "workflows/assemble-brief.md"
  "workflows/deep-research.md"
  "workflows/handoff.md"
  "references/brief-schema.md"
  "references/industry-taxonomy.md"
  "references/stage-classification.md"
  "references/trust-requirements-map.md"
  "references/gap-severity-rubric.md"
  "references/interview-question-bank.md"
  "references/prd-anti-patterns.md"
  "references/output-schema.md"
  "references/upstream-input-contract.md"
  "assets/industry-templates/catalog.json"
  "assets/market-context/default-overseas-ios.md"
  "assets/market-context/trust-baseline-gdpr-ccpa-att.md"
  "assets/stage-patterns/zero-to-one-checklist.md"
  "assets/stage-patterns/iteration-checklist.md"
  "assets/brief-templates/product-research-brief.template.md"
  "assets/brief-templates/research-gaps.template.md"
  "assets/brief-templates/competitor-quick-scan.template.md"
  "assets/prd-anti-pattern-library/catalog.json"
  "rules/contract.md"
  "evals/catalog.json"
  "evals/case-template.md"
  "evals/case-real-prd-PLACEHOLDER.md"
  "agents/openai.yaml"
  "scripts/validate_brief.sh"
)

for file in "${required_files[@]}"; do
  [[ -f "$file" ]] || fail "missing $file"
done
ok "required files exist"

grep -q "name: prd-product-research" SKILL.md || fail "SKILL.md frontmatter missing name"
grep -q "Product Research Brief" SKILL.md || fail "SKILL.md missing brief wording"
ok "SKILL.md metadata looks valid"

python3 -m json.tool assets/industry-templates/catalog.json >/dev/null || fail "industry catalog JSON invalid"
python3 -m json.tool assets/prd-anti-pattern-library/catalog.json >/dev/null || fail "anti-pattern catalog JSON invalid"
python3 -m json.tool evals/catalog.json >/dev/null || fail "eval catalog JSON invalid"
ok "JSON files parse"

industry_templates=(
  "health-wellness"
  "fintech-payments"
  "ai-productivity"
  "social-community"
  "efficiency-saas"
  "photo-video-tools"
  "graphics-drawing"
)

for id in "${industry_templates[@]}"; do
  file="assets/industry-templates/${id}.md"
  [[ -f "$file" ]] || fail "missing industry template $file"
  grep -q "## 竞品 / 商业模式 / 北极星指标" "$file" || fail "$file missing competitor/business/north-star table"
  grep -q "## 典型商业模式" "$file" || fail "$file missing business model section"
  grep -q "## 典型 KPI / 北极星指标" "$file" || fail "$file missing north-star section"
done
ok "7 industry templates include required business/KPI/competitor sections"

pattern_count="$(find assets/prd-anti-pattern-library/patterns -name '*.md' | wc -l | tr -d ' ')"
[[ "$pattern_count" == "5" ]] || fail "expected 5 anti-pattern files, got $pattern_count"
for file in assets/prd-anti-pattern-library/patterns/*.md; do
  grep -q "level: L" "$file" || fail "$file missing level"
  grep -q "## Reframe 问题" "$file" || fail "$file missing reframe questions"
  grep -q "## Reframe 话术模板" "$file" || fail "$file missing talk template"
done
ok "anti-pattern library complete"

synthetic_count="$(find evals -name 'case-*.md' ! -name 'case-template.md' ! -name 'case-real-prd-PLACEHOLDER.md' | wc -l | tr -d ' ')"
[[ "$synthetic_count" == "8" ]] || fail "expected 8 synthetic eval cases, got $synthetic_count"
grep -q "TODO: 用户填真实 PRD" evals/case-real-prd-PLACEHOLDER.md || fail "real placeholder missing TODO"
ok "eval cases complete"

for idx in "1. 产品阶段" "2. 产品一句话定位" "14. 研究缺口"; do
  grep -q "$idx" references/brief-schema.md || fail "brief schema missing $idx"
  grep -q "$idx" assets/brief-templates/product-research-brief.template.md || fail "brief template missing $idx"
done
ok "brief schema and template include ordered fields"

grep -q "./research/product-research-brief.md" workflows/handoff.md || fail "handoff missing research output path"
grep -q "覆盖" workflows/assemble-brief.md || fail "assemble workflow missing overwrite handling"
grep -q "写到" workflows/assemble-brief.md || fail "assemble workflow missing v2 handling"
grep -q "中止" workflows/assemble-brief.md || fail "assemble workflow missing abort handling"
grep -q "Layer 1" references/trust-requirements-map.md || fail "trust map missing Layer 1"
grep -q "Layer 2" references/trust-requirements-map.md || fail "trust map missing Layer 2"
ok "handoff, conflict, trust requirements checks pass"

echo "All checks passed for $ROOT"
