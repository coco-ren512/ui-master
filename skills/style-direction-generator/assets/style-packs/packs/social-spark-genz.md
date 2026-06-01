# Social Spark Gen Z

## Basic

- Pack ID: social-spark-genz
- Version: 0.1.0
- Priority: P0 candidate from preview; recommended for first official use.
- Name: Social Spark Gen Z
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: interest pods, friend updates, casual community, real-time reactions
- Avoid for: clinical trust products, B2B admin, finance, serious education

## Visual DNA

- Mood: young, bright, social, expressive, fast.
- Palette: #FFFFFF background, #F7F5FF surfaces, #7C5CFF primary, #FF6BCB secondary, #202124 text; keep color roles purposeful rather than decorative.
- Surface: Avatar stacks, status dots, reaction chips, lightweight feed cards, and a floating create entry.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: People and status are prioritized above dense feed mechanics; spacing stays more open than traditional social feeds.
- Components: Avatar stacks, status dots, reaction chips, lightweight feed cards, and a floating create entry.
- Assets: Sticker badges, reaction shapes, status marks, and controlled expressive accents.
- Motion hints: Reaction pop, breathing status dots, card enter transitions.

## Color Roles

- Background: #FFFFFF
- Surface: #F7F5FF
- Primary: #7C5CFF
- Secondary: #FF6BCB
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #202124
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Avatar stacks, status dots, reaction chips, lightweight feed cards, and a floating create entry.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: Filled-soft tab icons plus sticker action glyphs; active states use a color container and solid icon, not color alone.
- Illustrations: Sticker badges, reaction shapes, status marks, and controlled expressive accents.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: social-spark-genz-tab-icon, social-spark-genz-action-icon, social-spark-genz-state-badge, social-spark-genz-empty-state, social-spark-genz-hero-asset.

## Match Signals

- Strong signals: gen-z-social, status-first, reaction-chips, bright-social, community; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Enterprise-gray social UI, crowded feeds, over-dark Discord-like treatment.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: young, bright, social, expressive, fast.
- The icon system: Filled-soft tab icons plus sticker action glyphs; active states use a color container and solid icon, not color alone.
- The component language: Avatar stacks, status dots, reaction chips, lightweight feed cards, and a floating create entry.
- The asset language: Sticker badges, reaction shapes, status marks, and controlled expressive accents.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Enterprise-gray social UI, crowded feeds, over-dark Discord-like treatment.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Icon Visual Rules

- Construction: filled-soft tab icons plus rounded sticker action glyphs, 24px grid, simple shapes that remain recognizable at 20px.
- Visual sample set: pods = overlapping circles; chat = rounded bubble; spark/reaction = small burst; safety = shield; create = plus in blob; report = flag.
- Active state: active tab uses a colored container, filled icon, and optional label; inactive icons stay neutral and never compete with avatars.
- Navigation set: Home/Pods, Discover, Create, Messages, Profile; Create can be a floating sticker button but must not hide safety or reporting actions.
- State set: online, new, matched, muted, reported, private use separate marks; status dots need labels or accessible text in final UI.
- Avoid: dating-app hearts as primary metaphor, neon Discord-like dark UI, sticker overload that makes safety actions feel unserious.

## Component Mini Preview

- Home preview: avatar/status row, interest pod cards, reaction chips, bright but sparse badges, floating create entry.
- Pod card preview: title, member avatars, topic chips, recent activity, safety/report affordance in a predictable corner.
- Reaction preview: 4-6 reactions max, sticker-like but readable; selected state gets container + icon + count.
- Onboarding preview: interest chips and friend-safety framing; do not open with a marketing hero.

## Product Adaptation Examples

- Interest pod matching: make topic chips and safety controls first-class; use stickers for energy, not core comprehension.
- Campus/community social: increase trust cues, report/mute visibility, and age-appropriate copy; keep color light and quick.
- Friend update feed: prioritize people, status, and response actions over dense infinite feed mechanics.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for interest pods, friend updates, casual community, real-time reactions using young, bright, social, expressive, fast. mood, people and status are prioritized above dense feed mechanics; spacing stays more open than traditional social feeds., avatar stacks, status dots, reaction chips, lightweight feed cards, and a floating create entry., and icons defined as: Filled-soft tab icons plus sticker action glyphs; active states use a color container and solid icon, not color alone.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
