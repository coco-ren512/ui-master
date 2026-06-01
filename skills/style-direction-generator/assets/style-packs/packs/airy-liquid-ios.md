# Airy Liquid iOS

## Basic

- Pack ID: airy-liquid-ios
- Version: 0.1.0
- Priority: P0 candidate from preview; recommended for first official use.
- Name: Airy Liquid iOS
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: consumer lifestyle, light utility, wellness home, learning home
- Avoid for: dense enterprise dashboards, low-contrast glass, safety-critical flows without stronger contrast

## Visual DNA

- Mood: airy, modern, gentle, spacious, iOS-native.
- Palette: #F5F9FF background, #FFFFFF surfaces, #5FA8FF primary, #D8ECFF secondary, #14161A text; keep color roles purposeful rather than decorative.
- Surface: Floating capsule navigation, translucent search or action bars, light grouped cards, and touch targets above 44px.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: Content is the primary layer; controls float as a secondary functional layer with 16-24px margins and roomy section rhythm.
- Components: Floating capsule navigation, translucent search or action bars, light grouped cards, and touch targets above 44px.
- Assets: Soft glows, frosted surfaces, pale blue or white haze, no proprietary OS assets or copied chrome.
- Motion hints: Subtle scale and blur-settle transitions around 150-220ms; preserve legibility over effect.

## Color Roles

- Background: #F5F9FF
- Surface: #FFFFFF
- Primary: #5FA8FF
- Secondary: #D8ECFF
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #14161A
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Floating capsule navigation, translucent search or action bars, light grouped cards, and touch targets above 44px.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.
- Illustrations: Soft glows, frosted surfaces, pale blue or white haze, no proprietary OS assets or copied chrome.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: airy-liquid-ios-tab-icon, airy-liquid-ios-action-icon, airy-liquid-ios-state-badge, airy-liquid-ios-empty-state, airy-liquid-ios-hero-asset.

## Match Signals

- Strong signals: liquid-glass, ios-spacious, floating-controls, consumer-mobile, soft-surface; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Low-contrast glass, excessive blur, controls covering primary content.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: airy, modern, gentle, spacious, iOS-native.
- The icon system: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.
- The component language: Floating capsule navigation, translucent search or action bars, light grouped cards, and touch targets above 44px.
- The asset language: Soft glows, frosted surfaces, pale blue or white haze, no proprietary OS assets or copied chrome.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Low-contrast glass, excessive blur, controls covering primary content.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Icon Visual Rules

- Construction: 24px grid, 1.75-2px rounded stroke, 2px optical padding, soft corners, no sharp technical terminals.
- Visual sample set: home = light outline house; search = rounded magnifier; add = plus inside translucent capsule; saved = soft bookmark; profile = circular person glyph.
- Active state: icon sits in a pale filled capsule or frosted disc; inactive icons stay outline with 55-65% opacity and a text label when recognition is weak.
- Navigation set: Home, Search, Create/Add, Saved, Profile must share the same stroke and corner language; the central action may be a filled glyph but keeps the same optical size.
- State set: success/check, warning, error, locked, offline use literal symbols plus labels; never rely on blur, color, or glow alone.
- Avoid: copied iOS system chrome, ultra-thin SF-symbol-like icons without product ownership, low-contrast glass icons over busy content.

## Component Mini Preview

- Home preview: top greeting, one translucent search/action bar, two roomy grouped cards, one floating capsule nav; keep 16-24px outer margin.
- Card preview: white/frosted surface, 14-18px radius, one clear title, one supporting line, one trailing action icon; no card-in-card nesting.
- Control preview: floating pill with 4-5 icons max, active item gets pale fill and text if needed; center action can rise 4-6px above the pill.
- Empty state preview: small soft glow or abstract object, short title, one action; leave breathing room instead of filling the screen with illustration.

## Product Adaptation Examples

- Wellness home: use airy cards for today's status and a floating add-log action; keep metrics light and avoid clinical density.
- Learning home: use a large next-lesson card, small progress chips, and a gentle reminder module; avoid game-heavy badges.
- Lifestyle utility: use search and saved collections as the primary rhythm; photos can appear but should not overpower the calm iOS surface.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for consumer lifestyle, light utility, wellness home, learning home using airy, modern, gentle, spacious, iOS-native. mood, content is the primary layer; controls float as a secondary functional layer with 16-24px margins and roomy section rhythm., floating capsule navigation, translucent search or action bars, light grouped cards, and touch targets above 44px., and icons defined as: 24px grid, 1.75-2px rounded stroke, consistent tab/action/empty-state family, active state with a soft filled container.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
