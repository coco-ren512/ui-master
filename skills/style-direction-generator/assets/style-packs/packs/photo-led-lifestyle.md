# Photo-Led Lifestyle

## Basic

- Pack ID: photo-led-lifestyle
- Version: 0.1.0
- Priority: P0 candidate from preview; recommended for first official use.
- Name: Photo-Led Lifestyle
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: travel, local discovery, community collections, marketplace browsing
- Avoid for: data dashboards, text-only utilities, photo-light products

## Visual DNA

- Mood: warm, image-led, human, generous, discoverable.
- Palette: #FFFDF9 background, #FFFFFF surfaces, #FF385C primary, #F4C3A4 secondary, #222222 text; keep color roles purposeful rather than decorative.
- Surface: Image cards, save/share buttons, location and rating rows, filter chips, and lightweight detail sheets.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: Photography is the load-bearing visual element; text is secondary and cards use 8-12px gutters with 16px image radii.
- Components: Image cards, save/share buttons, location and rating rows, filter chips, and lightweight detail sheets.
- Assets: Real lifestyle photography with natural light and low filter intensity; third-party images remain reference-only.
- Motion hints: Image scale on press, sheet slide-up, fast save feedback.

## Color Roles

- Background: #FFFDF9
- Surface: #FFFFFF
- Primary: #FF385C
- Secondary: #F4C3A4
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #222222
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Image cards, save/share buttons, location and rating rows, filter chips, and lightweight detail sheets.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.
- Illustrations: Real lifestyle photography with natural light and low filter intensity; third-party images remain reference-only.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: photo-led-lifestyle-tab-icon, photo-led-lifestyle-action-icon, photo-led-lifestyle-state-badge, photo-led-lifestyle-empty-state, photo-led-lifestyle-hero-asset.

## Match Signals

- Strong signals: photo-first, lifestyle, marketplace, discovery, warm-consumer; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Heavy black overlays, stock-photo mood, labels covering the subject.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: warm, image-led, human, generous, discoverable.
- The icon system: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.
- The component language: Image cards, save/share buttons, location and rating rows, filter chips, and lightweight detail sheets.
- The asset language: Real lifestyle photography with natural light and low filter intensity; third-party images remain reference-only.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Heavy black overlays, stock-photo mood, labels covering the subject.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Icon Visual Rules

- Construction: 24px grid, 1.75-2px rounded stroke, strong silhouette recognition, avoid fragile line details over photos.
- Visual sample set: save = bookmark or heart; share = upward arrow; map = folded map pin; rating = star; filter = sliders; invite = person plus.
- Active state: save/like/favorite can fill with the primary accent; all photo-overlaid icons need a solid or blurred circular backing.
- Navigation set: Discover, Map, Saved, Trips/Lists, Profile must work on light surfaces and photo backgrounds.
- State set: open/closed, available/full, verified, sponsored, unavailable use icon plus text; do not communicate availability with color alone.
- Avoid: dark gradient overlays covering subjects, tiny white icons on bright photos, stock-photo-style decorative icons.

## Component Mini Preview

- Home preview: large photo card or staggered grid, location/rating row, save/share buttons, filter chips above content.
- Detail preview: photo first, compact facts row, sticky reservation/save action, bottom sheet for expanded details.
- Card preview: 16px image radius, 8-12px gutter, text below image unless contrast is guaranteed; keep subject faces and key objects unobstructed.
- Empty state preview: simple map/list icon and one CTA; do not fake lifestyle photos when user content is missing.

## Product Adaptation Examples

- Local discovery: emphasize photo crop rules, distance/rating chips, saved-list actions, and friend invite state.
- Travel planning: make itinerary cards and availability sheets more structured while keeping photo warmth.
- Marketplace browsing: add price, seller trust, and delivery states; reduce decorative imagery when transaction risk rises.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for travel, local discovery, community collections, marketplace browsing using warm, image-led, human, generous, discoverable. mood, photography is the load-bearing visual element; text is secondary and cards use 8-12px gutters with 16px image radii., image cards, save/share buttons, location and rating rows, filter chips, and lightweight detail sheets., and icons defined as: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
