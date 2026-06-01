# Fresh Lime Wellness

## Basic

- Pack ID: fresh-lime-wellness
- Version: 0.1.0
- Name: Fresh Lime Wellness
- Created from: `/Users/coco/Desktop/好的ui.zip`
- Source count: observed across roughly 12 images in the first user UI batch
- Source type: user-provided UI reference batch
- Region fit: US/EU consumer wellness, nutrition, fitness, and habit apps
- Best for: nutrition, fitness, wellness, daily progress, habit coaching, lightweight health dashboards
- Avoid for: clinical diagnosis, government certification, enterprise admin, luxury editorial products

## Visual DNA

- Mood: fresh, energetic, clean, optimistic, daily-coach oriented.
- Palette: off-white and pale gray backgrounds with electric lime, soft green, white cards, black CTA anchors, small warm food accents.
- Surface: clean rounded white cards, lime hero cards, subtle shadows, low-noise dashboard surfaces.
- Shape: 18-28px cards, round icon chips, soft progress rings, pill actions.
- Typography: large black display titles, strong numbers, compact health labels, muted captions.
- Layout: iPhone-first dashboard stacks, hero intro plus daily plan, health metric grid, meal/progress rows.
- Components: progress rings, daily guide cards, calendar strips, meal rows, quick-add buttons, bottom tabbar with center action.
- Assets: real food photography or clean 3D/product objects, simple line icons, occasional leaf/health motifs.
- Motion hints: progress ring fill, daily card reveal, quick-add micro bounce, bottom action pulse.

## Color Roles

- Background: `#F5F6F4` or pale gray.
- Surface: `#FFFFFF` and `#F7FAF3`.
- Primary: electric lime around `#A8E92F` to `#DFFF35`.
- Secondary: soft green and mint.
- Accent: warm food colors used through imagery, not UI chrome.
- Success: lime/green with explicit labels.
- Warning: soft amber for calorie or goal warnings.
- Error: muted red only for health-safe alerts.
- Text: near-black `#171A1D`.
- Border: very light gray with low shadow.

## Component Grammar

- Buttons: pill CTAs, usually black/ink text surface or lime primary, with clear touch targets.
- Cards: large rounded metric cards, one metric per card, generous padding.
- Chips / tags: soft pills for meal type, day, status, or filter.
- Tabs / navigation: bottom tabs with central highlighted add/scan button.
- Progress: rings, bars, and streak modules; always include text labels.
- Lists: meal rows with thumbnail overlaps and plus controls.
- Forms: minimal, focused on quick logging.
- Charts / data: friendly, simple, daily-progress oriented.
- Empty states: fresh food/fitness object plus one action.

## Asset Rules

- Icons: rounded line icons, black or green accents.
- Illustrations: minimal; prefer food/health object or clean 3D object over character-heavy art.
- Photos: bright food closeups, clean produce, human-light context if needed.
- 3D / generated assets: glossy but restrained product objects, avoid toy-like mascots.
- Naming rules: `daily-guide-card`, `meal-row`, `nutrition-progress-ring`, `quick-add-tab`.

## Match Signals

- Strong signals: lime accent, daily wellness dashboard, nutrition/meal cards, progress ring, white rounded cards.
- Medium signals: produce imagery, health metric grid, calendar strip, center add action.
- Weak signals: green alone, any fitness chart alone.
- Do not match when: product must feel clinical, official, very premium, or dark/immersive.

## Product-Fit Adjustments

- Trust: show exact numeric labels and avoid vague wellness promises.
- Density: medium density works well; keep hero screens simpler.
- Accessibility: lime needs dark text or dark companion label; never rely on lime alone.
- Localization / region: direct English copy, no over-cute mascots for US adult users.
- Existing component library: map to cards, metric tiles, progress, meal/list rows, tabbar.

## Keep / Adapt / Avoid

Keep:

- Fresh lime as the energetic identity accent.
- White card hierarchy and daily dashboard structure.
- Progress rings and quick-add actions.
- Bright food or product-context imagery.

Adapt:

- Replace food content with domain-specific daily tasks when not nutrition.
- Use restrained lime for serious products.
- Add text labels beside all status color.

Avoid:

- Low contrast lime text.
- Overcrowded dashboard grids.
- Making every card lime.
- Copying exact app names, layouts, or food imagery.

## Prompt Guide

Use this style when generating product UI:

- Build a clean iPhone wellness dashboard with off-white background, large white cards, electric-lime progress highlights, bold black numeric hierarchy, quick-add pill controls, and bright domain-relevant imagery.

Negative constraints:

- Do not copy source screen layouts, logos, produce compositions, or app names. Avoid low-contrast lime text, fake health claims, and color-only status indicators.
