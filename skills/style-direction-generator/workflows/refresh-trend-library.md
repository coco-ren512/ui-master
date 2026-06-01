# Refresh Trend Library Workflow

Use this workflow only when the user asks to update, refresh, expand, or audit the style/reference library. It updates style knowledge, not final designs.

## Inputs

- Product area or audience to refresh.
- Optional sources, search terms, screenshots, or exported reference images.
- Existing style packs, rule packs, competitor assets, and anti-patterns.

## Steps

1. Read `references/trend-refresh.md`.
2. Read `references/source-sites.md`.
3. Sample sources without bypassing login, CAPTCHA, paywalls, or anti-scraping controls.
4. Cluster visual signals and compare with existing style packs.
5. Update existing packs, add a new pack, or add an anti-pattern only when the signal is stable.
6. Run `references/style-match-scoring.md`, `references/accessibility-style-gate.md`, and `references/asset-license-risk.md`.
7. Update catalog JSON files.
8. Run `scripts/validate_library.sh`.

## Output

- Sources checked:
- Access limitations:
- Trends retained:
- Trends rejected:
- Packs updated / added:
- Anti-patterns updated / added:
- License risks:
- Accessibility risks:
- Next refresh:
