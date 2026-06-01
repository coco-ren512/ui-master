# Bento Productivity

## Basic

- Pack ID: bento-productivity
- Version: 0.1.0
- Priority: P0 candidate from preview; recommended for first official use.
- Name: Bento Productivity
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: workspace, project collaboration, personal management, team dashboards
- Avoid for: single-purpose camera flows, immersive media, children-first learning

## Visual DNA

- Mood: organized, calm, modular, efficient, modern.
- Palette: #F6F7FB background, #FFFFFF surfaces, #7C8CFF primary, #00B894 secondary, #1F2937 text; keep color roles purposeful rather than decorative.
- Surface: Bento cards, KPI tiles, task lists, mini charts, quick actions, and calm status badges.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: Modular but not equal-weight; use 12-16px gaps and avoid card-in-card nesting.
- Components: Bento cards, KPI tiles, task lists, mini charts, quick actions, and calm status badges.
- Assets: Small icons, mini charts, product screenshot thumbnails, not marketing illustrations.
- Motion hints: Card press states, data refresh, subtle module reordering.

## Color Roles

- Background: #F6F7FB
- Surface: #FFFFFF
- Primary: #7C8CFF
- Secondary: #00B894
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #1F2937
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Bento cards, KPI tiles, task lists, mini charts, quick actions, and calm status badges.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: 20/24px solid-interface or rounded-line icons; separate informational glyphs from actionable controls.
- Illustrations: Small icons, mini charts, product screenshot thumbnails, not marketing illustrations.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: bento-productivity-tab-icon, bento-productivity-action-icon, bento-productivity-state-badge, bento-productivity-empty-state, bento-productivity-hero-asset.

## Match Signals

- Strong signals: bento, productivity, workspace, modular-cards, task-dashboard; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Dashboard home that looks like a landing page, all modules competing equally.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: organized, calm, modular, efficient, modern.
- The icon system: 20/24px solid-interface or rounded-line icons; separate informational glyphs from actionable controls.
- The component language: Bento cards, KPI tiles, task lists, mini charts, quick actions, and calm status badges.
- The asset language: Small icons, mini charts, product screenshot thumbnails, not marketing illustrations.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Dashboard home that looks like a landing page, all modules competing equally.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Icon Visual Rules

- Construction: 20/24px interface icons, either solid-interface or 1.8-2px rounded line; information icons and action icons stay visually separate.
- Visual sample set: task = check circle; calendar = calendar grid; project = stacked panels; chart = bars/line; quick action = lightning; comment = bubble.
- Active state: selected module uses contained icon and label; quick actions use a stronger filled icon to separate them from passive labels.
- Navigation set: Home, Tasks, Calendar, Reports, Settings/Profile; icons must align to grid because bento layouts expose small inconsistencies.
- State set: due, overdue, blocked, done, assigned, comment, alert; use icon + text or badge, not only colored dots.
- Avoid: marketing illustrations inside productivity surfaces, equal-weight icon tiles everywhere, decorative card nesting.

## Component Mini Preview

- Home preview: 2-4 bento modules with clear hierarchy, one large priority card, two small status cards, quick action rail.
- Task card preview: checkbox/status icon, title, owner/date row, one trailing action; no extra decorative badges.
- Metric preview: compact number, trend icon, label, and optional mini chart with accessible contrast.
- Empty state preview: small interface glyph, one sentence, one action to create/import/connect.

## Product Adaptation Examples

- Personal planner: use a large today module and smaller calendar/task chips; keep setup friendly.
- Team project app: add owner avatars, status icons, and comments while preserving hierarchy.
- AI productivity hub: combine with `ai-native-ui` only around suggestions and automation states, not every card.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for workspace, project collaboration, personal management, team dashboards using organized, calm, modular, efficient, modern. mood, modular but not equal-weight; use 12-16px gaps and avoid card-in-card nesting., bento cards, kpi tiles, task lists, mini charts, quick actions, and calm status badges., and icons defined as: 20/24px solid-interface or rounded-line icons; separate informational glyphs from actionable controls.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
