# Trend Refresh

Use this reference only when updating the internal style, competitor, or inspiration libraries. It keeps the skill current without turning it into page production.

## Cadence

- Light refresh: monthly, 8-15 samples across existing sources.
- Deep refresh: quarterly, 30-60 samples across competitor, inspiration, icon, and asset sources.
- Emergency refresh: when the user says a style feels outdated, too corporate, too generic, or not aligned with their reference images.

## Sources

- Product flows: Pageflows, Mobbin, Refero, App Store screenshots, user-provided screenshots.
- UI inspiration: Behance, Dribbble, Pinterest, curated user image batches.
- Icon / asset direction: Iconfont, Hugeicons, The Noun Project, Flaticon, user-owned asset libraries.
- Platform trends: Apple HIG / Liquid Glass, Google Material, major OS design updates.

## Refresh Steps

1. Pick a product area: social, AI, wellness, learning, creator tools, commerce, health, or platform UI.
2. Sample references and record source URL, search term, date, region, and access limitations.
3. Cluster signals by palette, layout, surface, typography, icon, illustration/photo, density, and interaction cues.
4. Decide whether to update an existing pack, add a new pack, or add an anti-pattern.
5. Apply `references/style-match-scoring.md` and `references/accessibility-style-gate.md`.
6. Record copyright/licensing risk with `references/asset-license-risk.md`.
7. Update catalog JSON files and run `scripts/validate_library.sh`.

## Aging Rules

- Mark a pack as "needs refresh" when its reference signals are older than 6 months and the target domain changes quickly.
- Keep evergreen packs if they are based on stable product needs, such as clinical trust or data-rich progress.
- Retire or demote a pack when it repeatedly scores below 70 for real prompts or triggers anti-patterns.

## Output

```markdown
# Trend Refresh Note

- Refresh date:
- Product area:
- Sources checked:
- Access limitations:
- New signals:
- Packs updated:
- Packs added:
- Anti-patterns added:
- License / copyright risks:
- Accessibility risks:
- Follow-up:
```
