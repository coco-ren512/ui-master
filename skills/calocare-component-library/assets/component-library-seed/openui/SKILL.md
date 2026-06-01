---
name: calocare-openui
description: "Use OpenUI-style generative UI rules to build or extend CaloCare screens from the Lanhu component library. Use when generating new CaloCare app pages, converting design notes into components, creating OpenUI Lang drafts, or deciding whether a UI belongs in Foundation, Component, Composite, Pattern, or Screen Recipe."
---

# CaloCare OpenUI Skill

This skill adapts OpenUI to the local CaloCare Lanhu component library.

## Read First

Always read these files before generating or changing a screen:

1. `../DESIGN.md`
2. `../references/openui-integration.md`
3. `../references/components.md`
4. `../references/component-inventory.md`
5. `../tokens.css`
6. `../components.css`

For visual direction also read:

- `../references/app-style-directions.md`
- `../references/icon-style-directions.md`
- `../references/grid.md`
- `../references/radius.md`

## OpenUI Generation Contract

Generate UI in this order:

1. Component Map
2. OpenUI Lang Draft
3. Implementation Notes
4. Verification Checklist

OpenUI Lang rules:

- First statement must be `root = ...`.
- One statement per line.
- Prefer top-down structure: screen -> regions -> components -> data.
- Use only components exposed by `calo-openui-library.tsx`.
- Forward references are allowed.
- Do not invent component names. If missing, mark it as `Missing` in `component-inventory.md`.

## Component Layering

Use the five-layer system:

- `Foundation`: colors, typography, spacing, radius, icon primitive, status/nav bars, base buttons.
- `Component`: single-purpose controls such as search field, text tabs, choice cards, progress indicators, date pickers, empty state.
- `Composite`: reusable groups such as list rows, meal cards, quick log grid, analytics chart, macro pills.
- `Pattern`: recurring layout relationships such as comparison motivation, challenge task panel, paywall hero.
- `Screen Recipe`: full-page assemblies such as onboarding choice, meal plan, AI food detail, progress analytics.

Screen recipes compose existing components. They must not define new generic component rules unless the same structure repeats across screens.

## CaloCare Hard Rules

- Keep mobile canvas at `390 x 844` unless the Lanhu screen uses another size.
- Onboarding title line breaks must be manual.
- Back buttons must preserve the 22x22 visual box and not deform.
- Search field, text tabs, option lists, food rows, progress bars, date pickers, and bottom tabs must reuse existing classes.
- Same type of component must be documented in the same board inside `component-library.html`.
- If Lanhu has no cut image, draw with CSS/SVG using current icon rules, or generate high-quality bitmap references with `gpt-image-2` before final cleanup.
- Do not use emoji or rough placeholder icons as final assets.

## Verification Checklist

Before final delivery:

- Component belongs to the correct layer.
- Existing token/class is reused where possible.
- New variants are added to `references/components.md`.
- Missing/partial coverage is updated in `references/component-inventory.md`.
- Visual preview exists in `component-library.html` or a relevant `examples/*.html`.
- Screenshot check covers canvas height, title wrapping, navigation bar, progress/bar state, icon fidelity, radius, grid alignment, and CTA placement.

