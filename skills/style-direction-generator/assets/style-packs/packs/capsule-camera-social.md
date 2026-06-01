# Capsule Camera Social

## Basic

- Pack ID: capsule-camera-social
- Version: 0.1.0
- Priority: P0 candidate from preview; recommended for first official use.
- Name: Capsule Camera Social
- Created from: candidate style pack preview, awesome-design-md, open-design design systems, ppt-master templates, and public mobile UI inspiration sources.
- Source count: synthesized from 3 design repositories plus the existing mobile reference source map; no third-party image assets are copied.
- Source type: curated-style-synthesis
- Region fit: US/EU consumer mobile apps, with iOS roomy layout as the default adaptation.
- Best for: camera apps, photo diary, check-in, UGC capture
- Avoid for: text-heavy productivity, compliance onboarding, financial products

## Visual DNA

- Mood: instant, tactile, immersive, social, playful.
- Palette: #0B0B0C background, rgba(255,255,255,.14) surfaces, #FFCF4A primary, #62D2FF secondary, #FFFFFF text; keep color roles purposeful rather than decorative.
- Surface: Full-screen preview, capture button, filter capsules, privacy badge, and replay tray.
- Shape: Rounded mobile surfaces tuned to the pack personality; keep touch targets at least 44px and avoid cramped stacked cards.
- Typography: modern mobile sans, strong hierarchy, no viewport-scaled type, no negative letter spacing in app UI.
- Layout: The captured image or video is the main layer; controls float without covering the subject.
- Components: Full-screen preview, capture button, filter capsules, privacy badge, and replay tray.
- Assets: Preview thumbnails, real-time state stickers, capture feedback elements.
- Motion hints: Capture flash, replay tray slide-in, privacy state switch.

## Color Roles

- Background: #0B0B0C
- Surface: rgba(255,255,255,.14)
- Primary: #FFCF4A
- Secondary: #62D2FF
- Accent: use sparingly for state, badge, or visual rhythm; do not let accent color carry meaning alone.
- Success: green or positive state adapted from the palette with explicit text labels.
- Warning: amber or warm accent with an icon and text label.
- Error: accessible red with text, never color-only.
- Text: #FFFFFF
- Border: low-contrast neutral border derived from text at 8-14% opacity.

## Component Grammar

- Buttons: use clear primary/secondary states, 44px+ height, pack-specific radius, and no text overflow.
- Cards: Full-screen preview, capture button, filter capsules, privacy badge, and replay tray.
- Chips / tags: rounded chips for filters, status, reactions, or metadata; active state must be visible beyond color alone.
- Tabs / navigation: iOS roomy bottom navigation or floating controls when mobile; tab icons must be in the same icon family.
- Progress: use progress only when the product has a real next step or goal; pair visuals with labels.
- Lists: keep rows scannable, with one primary action per row and consistent icon slots.
- Forms: reduce density, label fields clearly, and avoid decorative effects inside input text areas.
- Charts / data: simplify to mobile-readable summaries before detailed charts.
- Empty states: use a small asset, clear reason, and one action; do not create mascot-heavy screens unless the product calls for it.

## Asset Rules

- Icons: Capture, flash, privacy, replay, filter, and gallery icons form a separate high-recognition set.
- Illustrations: Preview thumbnails, real-time state stickers, capture feedback elements.
- Photos: use only licensed or user-provided imagery; extract crop, light, and subject rules from references instead of copying images.
- 3D / generated assets: use only when the pack benefits from object-like warmth or campaign energy; keep assets aligned to the pack palette and surface rules.
- Naming rules: capsule-camera-social-tab-icon, capsule-camera-social-action-icon, capsule-camera-social-state-badge, capsule-camera-social-empty-state, capsule-camera-social-hero-asset.

## Match Signals

- Strong signals: camera-first, capture, capsule-controls, ugc, social-photo; product needs this pack's mood, component grammar, and asset language.
- Medium signals: the product has matching layout or icon needs but may need a secondary pack for trust, warmth, or density.
- Weak signals: only the palette matches; do not select the pack from color alone.
- Do not match when: Small capture controls, crowded overlays, copying a specific camera app.

## Product-Fit Adjustments

- Trust: preserve safety, pricing, permissions, medical, financial, or compliance clarity even when the style is playful.
- Density: default to iOS 26 roomy spacing for mobile; increase density only for repeat-use professional screens.
- Accessibility: verify text/background contrast, touch target size, icon labels, focus states, and non-color status cues.
- Localization / region: tune copy and imagery for US/EU expectations; avoid region-specific visual tropes unless the product requires them.
- Existing component library: map the pack to existing buttons, cards, chips, navigation, forms, and data components before adding new variants.

## Keep / Adapt / Avoid

Keep:

- The mood: instant, tactile, immersive, social, playful.
- The icon system: Capture, flash, privacy, replay, filter, and gallery icons form a separate high-recognition set.
- The component language: Full-screen preview, capture button, filter capsules, privacy badge, and replay tray.
- The asset language: Preview thumbnails, real-time state stickers, capture feedback elements.

Adapt:

- Palette intensity to product trust and age range.
- Layout density to the workflow: discovery can breathe more; repeated operations can be tighter.
- Asset amount to the product category; use fewer decorative assets in trust-heavy products.

Avoid:

- Small capture controls, crowded overlays, copying a specific camera app.
- Copying third-party screenshots, icons, logos, mascots, illustrations, photos, or exact compositions.
- Choosing this pack because of palette alone without product, audience, and accessibility fit.

## Icon Visual Rules

- Construction: high-recognition camera controls, 24px grid, 2-2.4px rounded stroke or filled controls, strong contrast over image/video.
- Visual sample set: capture = ring/button; switch camera = rotating arrows; flash = bolt; privacy = eye/lock; gallery = stacked photo; reaction = sticker face; report = flag.
- Active state: capture button is its own visual system; privacy/visibility states need label or badge, not only icon color.
- Navigation set: Capture, Friends, Diary, Inbox, Profile; capture remains primary but does not obscure report, privacy, or close controls.
- State set: recording, uploading, failed, private, friends-only, public, reported, saved; status badges must be legible on bright and dark media.
- Avoid: controls covering faces/key subjects, hidden privacy settings, overusing playful stickers for safety or report actions.

## Component Mini Preview

- Capture preview: full-screen media layer, bottom capture ring, filter capsules, top privacy/flash controls, safe-area-aware spacing.
- Diary preview: photo thumbnails, mood/place chips, friend reactions, saved/private states.
- Reaction preview: sticker-like reactions with count and selected state; keep them away from important photo subjects.
- Empty state preview: camera prompt and small gallery placeholder; do not use fake user photos unless explicitly provided or licensed.

## Product Adaptation Examples

- Photo diary: reduce real-time social pressure, emphasize memory organization and private states.
- Friend check-in app: keep capture flow fast while making visibility and report controls obvious.
- UGC challenge app: add campaign badges and progress, but keep the core camera controls stable.

## Prompt Guide

Use this style when generating product UI:

- Create a mobile app direction for camera apps, photo diary, check-in, UGC capture using instant, tactile, immersive, social, playful. mood, the captured image or video is the main layer; controls float without covering the subject., full-screen preview, capture button, filter capsules, privacy badge, and replay tray., and icons defined as: Capture, flash, privacy, replay, filter, and gallery icons form a separate high-recognition set.

Negative constraints:

- Do not copy source brands or protected assets. Do not use color-only status. Do not ignore iOS roomy layout, accessibility contrast, or the required icon system.
