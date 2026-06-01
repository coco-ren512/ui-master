# Floating Capsule Navigation

## Basic

- Pack ID: floating-capsule-navigation
- Version: 0.1.0
- Name: Floating Capsule Navigation
- Created from: `/Users/coco/Desktop/好的ui.zip`
- Source count: observed across roughly 7 navigation/reference images plus repeated nav motifs
- Source type: user-provided UI reference batch
- Region fit: broad US/EU mobile apps; strongest for consumer tools
- Best for: mobile navigation, creation flows, commerce, social, habit apps, utility dashboards
- Avoid for: dense enterprise apps, strict platform-native apps, flows needing maximum vertical content

## Visual DNA

- Mood: modern, tactile, app-like, efficient, polished.
- Palette: neutral white/black base with one strong accent, often lime, blue, or pink.
- Surface: floating rounded pill, glass/frosted background, subtle shadow, detached from screen edge.
- Shape: pill container, circular center action, icon-led tabs, active capsule state.
- Typography: tiny labels or icon-only; active item may include text.
- Layout: bottom safe-area nav, center plus/action, optional search field inside expanded nav.
- Components: bottom tabbar, center action, icon tabs, active pill, glass search-nav combo.
- Assets: simple line/fill icons, no decorative illustrations.
- Motion hints: active pill slide, center action scale, nav blur on scroll, icon morph.

## Color Roles

- Background: depends on app theme.
- Surface: white, translucent white, dark glass, or frosted black.
- Primary: selected tab or center action accent.
- Secondary: inactive gray icons.
- Accent: one high-energy center action color.
- Success: not navigation-specific.
- Warning: not navigation-specific.
- Error: avoid in nav except badges.
- Text: black/white depending surface.
- Border: translucent or none with soft shadow.

## Component Grammar

- Buttons: circular or pill icon buttons; center action is largest.
- Cards: not applicable, but nav should visually float above cards.
- Chips / tags: active nav can become a chip with icon + label.
- Tabs / navigation: 4-5 primary destinations max; one special action max.
- Progress: avoid in nav except subtle badges.
- Lists: nav overlays list content without blocking key action.
- Forms: optional search field embedded only in search-heavy apps.
- Charts / data: not relevant.
- Empty states: nav remains stable.

## Asset Rules

- Icons: lucide-like rounded line or filled soft icons; consistent stroke width.
- Illustrations: none.
- Photos: none.
- 3D / generated assets: none.
- Naming rules: `floating-tabbar`, `center-action`, `active-nav-pill`, `glass-search-nav`.

## Icon System Specs

- Family: rounded line icons by default; active destination may switch to filled soft glyph if the product style allows it.
- Stroke / fill: 2.25-2.6 px rounded stroke on 24 px grid; active fill must preserve silhouette clarity.
- Sizes: 24 px for standard tabs, 28 px for center action, 14-16 px for notification badges.
- Tab icons: 4 destinations plus one center action max; keep labels for young/general audiences unless the icon is globally obvious.
- Functional icons: home, discover/pods, create/plus, chat, profile, search, filter, shield/safety.
- Badge / sticker icons: only for notification, safety lock, or creation prompt; do not crowd the nav.
- States: inactive medium gray, active ink on accent capsule, center action as highest contrast, disabled at 35-45% opacity.
- Pairing: icon and label stack vertically inside 44-60 px hit targets; active state can become a capsule with light glass/white surface.
- Avoid: more than 5 tabs, multiple accent colors in nav, icon-only critical destinations, tiny labels, nav covering primary content.

## Match Signals

- Strong signals: floating bottom pill, center plus/action, active capsule, glass nav.
- Medium signals: icon-only tabs, rounded search-nav hybrid, detached tabbar shadow.
- Weak signals: any bottom nav alone.
- Do not match when: platform-native strictness, accessibility text size, or content density makes floating nav harmful.

## Product-Fit Adjustments

- Trust: keep labels on critical destinations; avoid icon-only ambiguity for serious products.
- Density: reserve bottom vertical space and test small screens.
- Layout: treat navigation as the iOS 26-style functional layer above content; keep the content layer readable underneath.
- Accessibility: tap targets at least 44px; labels or tooltips where icons are ambiguous.
- Localization / region: works broadly; avoid hiding text in utility-heavy apps.
- Existing component library: create as a reusable navigation pattern, not a full visual theme.

## Keep / Adapt / Avoid

Keep:

- Floating pill container.
- Clear active state.
- One center action max.
- Consistent rounded icons.

Adapt:

- Switch between light glass and dark glass per product theme.
- Include labels for professional or older-user products.
- Use accent only for active or primary action.

Avoid:

- Too many tabs.
- Multiple competing center actions.
- Icon ambiguity.
- Covering primary page content or controls.

## Prompt Guide

Use this style when generating product UI:

- Use a floating capsule bottom navigation with 4-5 icons, a clear active pill, one prominent center action when needed, soft glass/white surface, and generous tap targets.

Negative constraints:

- Do not copy exact icon sets or tab arrangements. Avoid tiny touch targets, hidden labels for critical actions, and nav bars that cover content.
