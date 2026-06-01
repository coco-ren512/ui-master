# Calm Paper Workspace

## Basic

- Pack ID: calm-paper-workspace
- Version: 0.1.0
- Priority: P1 candidate from preview; strong secondary pack.
- Name: Calm Paper Workspace
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: notes, reading, calendar, personal management
- Avoid for: high-energy social, media creation, youth campaign pages

## Visual DNA

- Mood: quiet, warm, focused, readable, personal.
- Palette: #FBFAF7 background, #FFFFFF surfaces, #8A7B68 primary, #D9CDBF secondary, #2C2A27 text; keep color roles purposeful rather than decorative.
- Surface: Lists, note cards, schedule rows, reading cards, and soft dividers.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: Text is primary; warm paper surfaces and stable list rhythm lead the experience.
- Components: Lists, note cards, schedule rows, reading cards, and soft dividers.
- Assets: Minimal spot illustrations, almost no texture, occasional paper-grain cues.
- Motion hints: Accordion expand, list reorder, light focus transitions.

## Color Roles

- Background: #FBFAF7
- Surface: #FFFFFF
- Primary: #8A7B68
- Secondary: #D9CDBF
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #2C2A27
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Lists, note cards, schedule rows, reading cards, and soft dividers.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.
- Illustrations: Minimal spot illustrations, almost no texture, occasional paper-grain cues.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: calm-paper-workspace-tab-icon, calm-paper-workspace-action-icon, calm-paper-workspace-state-badge, calm-paper-workspace-empty-state, calm-paper-workspace-hero-asset.

## Match Signals

- Strong signals: paper-ui, workspace, notes, reading, calm-productivity; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Beige monotony, low contrast, static document feeling.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: quiet, warm, focused, readable, personal.
- The icon system: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.
- The component language: Lists, note cards, schedule rows, reading cards, and soft dividers.
- The asset language: Minimal spot illustrations, almost no texture, occasional paper-grain cues.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Beige monotony, low contrast, static document feeling.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for notes, reading, calendar, personal management using quiet, warm, focused, readable, personal. mood, text is primary; warm paper surfaces and stable list rhythm lead the experience., lists, note cards, schedule rows, reading cards, and soft dividers., and icons defined as: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
