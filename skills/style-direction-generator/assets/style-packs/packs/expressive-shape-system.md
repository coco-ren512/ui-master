# Expressive Shape System

## Basic

- Pack ID: expressive-shape-system
- Version: 0.1.0
- Priority: P1 candidate from preview; strong secondary pack.
- Name: Expressive Shape System
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: multi-feature apps, cross-platform utilities, light entertainment, lifestyle tools
- Avoid for: iOS-native purist flows, clinical trust, dense enterprise dashboards

## Visual DNA

- Mood: expressive, flexible, rounded, friendly, modern.
- Palette: #FFFBFF background, #FFFFFF surfaces, #6750A4 primary, #FFB3D9 secondary, #1D1B20 text; keep color roles purposeful rather than decorative.
- Surface: Variable-radius cards, shape-container tabs, expressive CTAs, segmented controls, and rounded sheets.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: Shapes express state and hierarchy; do not mutate every element at once.
- Components: Variable-radius cards, shape-container tabs, expressive CTAs, segmented controls, and rounded sheets.
- Assets: Soft geometry and Material-like shapes; do not force Android grammar into iOS-native work.
- Motion hints: Container morph, active shape shift, light spring easing.

## Color Roles

- Background: #FFFBFF
- Surface: #FFFFFF
- Primary: #6750A4
- Secondary: #FFB3D9
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #1D1B20
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Variable-radius cards, shape-container tabs, expressive CTAs, segmented controls, and rounded sheets.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: Rounded symbols inside shape containers; active state is shown with the container shape, not only color.
- Illustrations: Soft geometry and Material-like shapes; do not force Android grammar into iOS-native work.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: expressive-shape-system-tab-icon, expressive-shape-system-action-icon, expressive-shape-system-state-badge, expressive-shape-system-empty-state, expressive-shape-system-hero-asset.

## Match Signals

- Strong signals: expressive-shapes, material-inspired, cross-platform, soft-geometry, consumer-utility; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Too many shapes, mixed platform logic, accessibility loss.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: expressive, flexible, rounded, friendly, modern.
- The icon system: Rounded symbols inside shape containers; active state is shown with the container shape, not only color.
- The component language: Variable-radius cards, shape-container tabs, expressive CTAs, segmented controls, and rounded sheets.
- The asset language: Soft geometry and Material-like shapes; do not force Android grammar into iOS-native work.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Too many shapes, mixed platform logic, accessibility loss.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for multi-feature apps, cross-platform utilities, light entertainment, lifestyle tools using expressive, flexible, rounded, friendly, modern. mood, shapes express state and hierarchy; do not mutate every element at once., variable-radius cards, shape-container tabs, expressive ctas, segmented controls, and rounded sheets., and icons defined as: Rounded symbols inside shape containers; active state is shown with the container shape, not only color.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
