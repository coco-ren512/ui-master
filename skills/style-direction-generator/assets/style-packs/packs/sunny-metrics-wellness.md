# Sunny Metrics Wellness

## Basic

- Pack ID: sunny-metrics-wellness
- Version: 0.1.0
- Priority: P0 candidate from preview; recommended for first official use.
- Name: Sunny Metrics Wellness
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: wellness, nutrition, daily fitness, habit metrics
- Avoid for: clinical diagnosis, dense sports analytics, dark premium training

## Visual DNA

- Mood: bright, optimistic, everyday, measurable, supportive.
- Palette: #FFFDF6 background, #FFFFFF surfaces, #B7ED44 primary, #7BDFF2 secondary, #233023 text; keep color roles purposeful rather than decorative.
- Surface: Progress rings, today action cards, trend mini charts, food or movement status cards.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: Show today result plus the next action; numbers should not turn into an admin dashboard.
- Components: Progress rings, today action cards, trend mini charts, food or movement status cards.
- Assets: Food, movement, and metric glyphs with warm charts and a small sunny color layer.
- Motion hints: Ring fill, metric update, completion feedback.

## Color Roles

- Background: #FFFDF6
- Surface: #FFFFFF
- Primary: #B7ED44
- Secondary: #7BDFF2
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #233023
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Progress rings, today action cards, trend mini charts, food or movement status cards.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: Duotone health glyphs with consistent optical size for food, movement, metrics, risk, and plan states.
- Illustrations: Food, movement, and metric glyphs with warm charts and a small sunny color layer.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: sunny-metrics-wellness-tab-icon, sunny-metrics-wellness-action-icon, sunny-metrics-wellness-state-badge, sunny-metrics-wellness-empty-state, sunny-metrics-wellness-hero-asset.

## Match Signals

- Strong signals: wellness, health-metrics, sunny-ui, progress-cards, daily-plan; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Single green palette, clinical severity, intimidating metric walls.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: bright, optimistic, everyday, measurable, supportive.
- The icon system: Duotone health glyphs with consistent optical size for food, movement, metrics, risk, and plan states.
- The component language: Progress rings, today action cards, trend mini charts, food or movement status cards.
- The asset language: Food, movement, and metric glyphs with warm charts and a small sunny color layer.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Single green palette, clinical severity, intimidating metric walls.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Icon Visual Rules

- Construction: duotone health glyphs, 24px grid, rounded forms, consistent optical size across food, movement, water, sleep, plan, and risk icons.
- Visual sample set: meal = bowl/apple; movement = shoe/bolt; metric = ring/chart; plan = checklist; water = droplet; risk = alert circle.
- Active state: current metric uses bright filled blob and strong foreground; inactive metrics use lighter duotone; risk states use warning/error colors plus text.
- Navigation set: Today, Log, Plan, Trends, Profile; each icon should support daily repetition without feeling medical.
- State set: on-track, over, under, missed, risk, adjusted, synced; all need labels or clear numeric context.
- Avoid: clinical symbols unless diagnosis is involved, low-contrast lime text, fitness-bro dark performance aesthetics.

## Component Mini Preview

- Home preview: today result, next action card, progress ring or bar, food/movement status cards, small trend strip.
- Log preview: quick-add chips, icon categories, recent entries, and one visible correction/edit action.
- Trend preview: friendly mini chart with plain-language label; avoid dense analytics unless user asked for detail.
- Empty state preview: small meal/movement glyph, one practical next step, no guilt-heavy messaging.

## Product Adaptation Examples

- Nutrition tracker: make food category icons clear and pair numbers with plain-language guidance.
- Habit wellness app: use bright progress cards and gentle reminders; keep badges lighter than the next action.
- Fitness-lite app: use movement icons and trend chips; avoid dark athletic intensity unless training is the core product.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for wellness, nutrition, daily fitness, habit metrics using bright, optimistic, everyday, measurable, supportive. mood, show today result plus the next action; numbers should not turn into an admin dashboard., progress rings, today action cards, trend mini charts, food or movement status cards., and icons defined as: Duotone health glyphs with consistent optical size for food, movement, metrics, risk, and plan states.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
