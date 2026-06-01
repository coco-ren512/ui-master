# Components

This file describes reusable components and when to use them. CSS implementations live in `../components.css`.

## System Layers

Use the library in five layers:

- `Foundation`: tokens, radius, spacing, typography, buttons, and icon drawing rules.
- `Component`: a single-purpose control or display unit such as a search field, tab switch, choice card, empty state, or calendar strip.
- `Composite`: a reusable grouping of rows, cards, or control clusters such as list families, meal cards, date/time pickers, and analytics charts.
- `Pattern`: a recurring layout relationship that combines multiple components but is still smaller than a full page.
- `Screen Recipe`: a page-level assembly reference. Recipes should compose existing components instead of inventing new generic component names.

## Fixed Families Baseline

Before extracting any new business screen, the library must keep these fixed app-side families available as a reusable baseline:

1. `Color Palette`
2. `Typography Scale`
3. `Spacing Scale`
4. `Border Radius Scale`
5. `Button Variants`
6. `Navigation / Bars`
7. `Input / Search`
8. `Tabs / Chips / Pills`
9. `List / Selection`
10. `Card Examples`
11. `Progress Indicators`
12. `Empty State`

Rules:

- Treat these as the minimum reusable skeleton for any new app project, not as optional polish.
- Build the baseline before moving deeper into screen recipes or isolated page screenshots.
- Keep same-type components together on the same board or family section.
- Do not let a page recipe replace a missing base family.

Wise-inspired maturity checks:

- `Size Scale`: define fixed sizes for icons, thumbnails, buttons, list rows, sheets, and progress controls.
- `Padding Scale`: separate internal component padding from external spacing.
- `Interaction States`: document default, pressed, selected, disabled, loading, and H5 focus states with the component.
- `Feedback Patterns`: keep empty, loading, validation, error, success, and completion states as reusable patterns.
- `List Item Variant Matrix`: list rows must be specified by left visual, text structure, right action, state, density, and use case.

## OpenUI Adapter

OpenUI is used as a generative UI contract layer for this component system. It should not introduce a new visual style. It exposes stable semantic components from the five-layer system so AI output can be constrained before rendering.

Adapter files:

- `../references/openui-integration.md`: breakdown of the OpenUI workflow and CaloCare mapping.
- `../openui/SKILL.md`: project-specific generation rules.
- `../openui/calo-openui-library.tsx`: semantic component contract draft.
- `../openui/examples/calo-openui-examples.openui`: OpenUI Lang sketches.

Rules:

- Generate a Component Map before writing OpenUI Lang.
- First OpenUI Lang statement must be `root = ...`.
- Use only exposed semantic components such as `CaloScreen`, `SearchField`, `OptionList`, `FoodRow`, `MealCard`, `ProgressIndicator`, `DateTimePicker`, `EmptyState`, and `AnalyticsChartCard`.
- If a needed component is missing, update `component-inventory.md` first instead of inventing an ad-hoc component.
- Screen recipes compose components and should not define new visual rules.

## Selection Guide

When adding something new, choose in this order:

1. If you are only defining colors, font sizes, corner radii, button shape, or icon style, keep it in `Foundation`.
2. If the user directly interacts with one control or reads one bounded unit, make it a `Component`.
3. If it is a stable row/card/grouping that appears across multiple screens, make it a `Composite`.
4. If it depends on a fixed page composition of multiple components, make it a `Pattern`.
5. If the reference is a whole screen, keep it as a `Screen Recipe` and do not back-form a new generic component unless it repeats elsewhere.

## Screen Shell

Class: `.cc-screen`

Use for every fixed mobile screen.

Rules:

- Use `390 x 844` unless the specific Lanhu screen is a different target size.
- Set `overflow: hidden` for fixed screens.
- Use `.cc-screen--app` for pale green logged-in app surfaces.

## Status Bar

Classes:

- `.cc-status-bar`
- `.cc-status-time`
- `.cc-status-icons`
- `.cc-signal`
- `.cc-wifi`
- `.cc-battery`

Use on app and onboarding screens unless the Lanhu export provides a status bar asset.

## Nav Progress

Classes:

- `.cc-nav-progress`
- `.cc-back`
- `.cc-progress`

Use in onboarding/question flow pages. Back icon should use original Lanhu 22x22 asset or exact-matching line icon.

## Progress Indicators

Grouped classes:

- `.cc-progress`
- `.cc-progress-line`
- `.cc-progress-line--onboarding`
- `.cc-macro-row`
- `.cc-macro`
- `.cc-macro-track`
- `.cc-macro-fill`
- `.cc-progress-ring`
- `.cc-calorie-donut`
- `.cc-challenge-meter`

Use one grouped board for all progress indicators. Keep use cases or layout pairings as short notes beside the preview, not as full page mocks.

Rules:

- Onboarding step bar: `132 x 4px`, green fill, pale gray track.
- Macro bar: `10px` high, semantic macro colors for protein / carbs / fat / fiber.
- Task progress line: pill bar plus right-side count, green by default and orange for featured challenge.
- Circular progress: use `.cc-progress-ring` for single-value completion and `.cc-calorie-donut` for multi-color calorie / macro composition.
- Do not mix progress indicators with surrounding page shells such as title, CTA, tab bar, or full screen layout in the component board.

State matrix:

- Default: neutral track plus semantic fill.
- Active: current progress state shown in green or semantic macro color.
- Featured: orange-accent task progress for highlighted challenge rows.
- Complete: full fill or high-value ring with strong contrast text.
- Overflow: when actual exceeds goal, preserve the same container and cap visual overflow inside the track.

## Onboarding Title

Class: `.cc-onboarding-title`

Rules:

- Use manual `<span>` per line.
- Use `<em>` for orange highlight word.
- Center align.
- Do not let browser wrap it differently.

## Onboarding Subtitle

Class: `.cc-onboarding-subtitle`

Use for secondary explanation under a question title.

## Choice Card

Classes:

- `.cc-choice-stack`
- `.cc-choice-card`
- `.cc-choice-card.is-selected`
- `.cc-choice-avatar`
- `.cc-check`

Used for gender, habits, meal count, cooking status, time commitment, health status.

States:

- Default strong choice: `#FAFAFA` card fill, thin gray border, `18px` radius. This is measured from `048_启动性别选择.png`; do not use `30px` for the gender / identity choice cards.
- Option-list unselected: `#FAFAFA` fill, `#ECECEC` border, `18px` radius. Use this for the newer startup iteration screens where the option looks like a quiet list row rather than a large choice pill.
- Selected: pale green background, thick green border, green circular check.

State matrix:

- Default: white/soft surface with light border.
- Selected: pale green fill, thick green border, check visible.
- Disabled: keep shape and spacing, mute text/icon, remove strong green contrast.
- Long label: allow two lines but preserve the same left visual and right check alignment.

## List Components / Rows + Cards

All list-related primitives should be maintained on the same component board in `component-library.html`, with the primitive on the left and a real use case attached on the right.

Included list primitives:

- Option list row: onboarding questions and health goal choices.
- Food list row: search results, recent logs, favorites, and saved foods.
- Timeline meal row: meal-plan meal sections and grouped diary rows with timeline, section title, calorie summary, and add action.
- Rating / social proof card: rating screens, subscription trust blocks, and review summaries.

Do not split rating cards into the empty-state board or search-only boards; they share list-card structure, spacing, and body text rhythm with the other row/card lists.

Variant matrix:

- Left visual: none, icon circle, MBE avatar, food photo, timeline node, social avatar.
- Text structure: single label, title + meta, title + calorie, section title + card, quote/testimonial.
- Right action: none, check, plus, chevron, icon button, switch/radio in future projects.
- State: default, pressed, selected, checked, disabled, loading.
- Density: compact 56px, standard 72px, rich 88px+, media card.

Family state matrix:

- Selection state: default, selected, checked, or no-action.
- Content density: single-line title, title + meta, or title + timeline header + card.
- Right action: chevron, add, check, or hidden.
- Grouping context: plain list, grouped timeline list, trust/social list.

## Option List Card

Classes:

- `.cc-option-list-stack`
- `.cc-option-list-card`
- `.cc-option-list-card.is-selected`
- `.cc-option-list-icon`

Used for newer onboarding question screens with compact row-like choices, such as time willingness, cooking skill, meal count, habits, health concerns, and challenge duration.

Group this with list-row components in previews because it shares the same list structure: left visual, primary label, optional secondary/status copy, and right-side state/action.

Rules:

- Unselected state must use a subtle bottom color: `--cc-option-list-bg` / `#FAFAFA`.
- Keep the border light: `--cc-border-option-list` / `#ECECEC`.
- Use `18px` radius, not `30px`; this is visually closer to a list row.
- Keep the icon placeholder or generated icon in a `50px` circle.

## Primary CTA

Class: `.cc-primary-button`

Used for:

- Continue
- Done
- Commit to My Goal
- Start My 3-Day Free Trial
- Add to Home Screen

Do not create alternate dark CTA dimensions. Use the same pill style unless a Lanhu screen says otherwise.

## App Card

Class: `.cc-card`

Used for:

- Home meal blocks.
- Meal plan items.
- Nutrition summary.
- Progress/challenge groups.

Use white surface, rounded corners, soft shadow/border.

## Meal Card

Classes:

- `.cc-meal-card`
- `.cc-meal-card--home`
- `.cc-meal-head`
- `.cc-meal-title`
- `.cc-log-button`

Use only for home food intake cards such as Breakfast, Lunch, Dinner in `087_首页.png`.

Measured rules:

- Container width: `342px`.
- Container radius: `18px`.
- Padding: around `20px`, with food rows divided by a very light `1px` line.
- Meal icon: `44px` circle with semantic pale background.
- Meal title: `19px / 24px / 700`.
- Log button: `86 x 42px`, green, `22px` radius, text `17px / 700`.

Do not use this component for the Meal plan timeline cards. Use `.cc-meal-plan-card` for that flow.

## Food Row

Classes:

- `.cc-food-row`
- `.cc-food-thumb`
- `.cc-food-title`
- `.cc-food-meta`
- `.cc-circle-action`

Use for generic food rows. For the search page, wrap rows in `.cc-search-list` to get the Lanhu search proportions. This belongs with Option List Card as a list-row pattern, not with the Search Field component.

Search-page row rules from `075_搜索页1.png`:

- Row height: about `76px`.
- Thumbnail: `48 x 48px`, `9px` radius.
- Title: `17px / 22px / 700`.
- Meta: `14px / 18px / 500`.
- Right-side functional button: `36 x 36px` circular add/check state. Treat it as part of the row composition, not a standalone add-state component.

State matrix:

- Default row: plus action visible.
- Added row: check action visible.
- Multi-line meta: allow two-line support copy without shifting action alignment.
- Read-only row: keep chevron or no action, but preserve list spacing.

## Timeline Meal Row

Classes:

- `.cc-meal-timeline`
- `.cc-meal-section`
- `.cc-meal-node`
- `.cc-meal-section-head`
- `.cc-meal-plan-card`

Use for grouped list scenarios where the row has a section title before the card, especially Meal plan and time-grouped diary/log flows.

Rules:

- This is still a list component, not a separate page-only object.
- Left side keeps a thin dashed timeline and hollow circular node.
- Section head combines title, calorie summary, and right-side `Add` action.
- The card below uses white surface, large image thumbnail, title, meta row, and trailing chevron.
- In previews, keep this component grouped with other list rows/cards. The full Meal plan page should only demonstrate layout composition around it.

State matrix:

- Default: section title plus add action and one white card.
- Multi-section: repeated nodes with shared left timeline.
- Empty section: title can remain while card area is omitted or replaced by add-first CTA.
- Read-only: hide add action, preserve section head and card rhythm.

## Rating / Social Proof Card

Classes:

- `.cc-rating-card`
- `.cc-stars`
- `.cc-avatar-stack`
- `.cc-avatar-dot`

Use as a list-card primitive on rating/review screens and lightweight trust blocks.

Rules:

- Card: white surface, `18px` radius, compact internal padding.
- Stars: yellow, `18px` icons, tight `4px` gap.
- Avatar stack: overlapping `30px` circles with `2px` white stroke.
- Copy: use the same body/list scale as other list cards so it reads as part of the global list system.

## Quick Log Action Grid Layout

Layout classes:

- `.cc-action-tile-row`
- `.cc-action-tile`
- `.cc-action-tile--scan`
- `.cc-action-tile--barcode`
- `.cc-action-tile--say`
- `.cc-action-tile--quick`
- `.cc-ai-badge`

Use only as the top function-entry layout on food search/logging pages. This is a layout pattern, not the Search Field component and not the text-list tab component.

Rules from `075_搜索页1.png`:

- Tile: `82 x 90px`, `11px` radius.
- Row: four columns, `9px` gap, screen left/right inset `18px`.
- Icon inside tile: about `30px`, heavier stroke than normal utility icons.
- Label: `15px / 18px / 700`, two lines when needed.
- Scan Food uses an `AI` corner badge.

## Search Field

Class: `.cc-search-field`

Use on food search pages. Keep this component isolated from quick action tiles, tabs, and result rows.

States:

- Default / unselected: `352 x 50px`, strong dark `2px` outline, `25px` radius, muted placeholder text and search icon.
- Active / selected / focused: green outline, pale green background, primary text, green search icon.

State matrix:

- Empty: placeholder visible.
- Focused: green border and active icon.
- Filled: query text visible with active styling.
- Disabled: muted border and text, no bright green emphasis.

## Date & Time Pickers

Grouped classes:

- `.cc-wheel-picker`
- `.cc-wheel-picker--single`
- `.cc-wheel-picker--time`
- `.cc-wheel-picker--compact`
- `.cc-wheel-column`
- `.cc-wheel-item`
- `.cc-wheel-selection`
- `.cc-date-range-card`
- `.cc-date-range-row`
- `.cc-date-chip`
- `.cc-calendar-strip`
- `.cc-calendar-day`
- `.cc-date-nav`

Use one grouped board for all date and time selection components. Keep page shells such as onboarding title, bottom CTA, meal timeline, and tab bar outside this component board.

Included patterns:

- Birth date wheel: month / day / year three-column wheel for birthday, start date, and target date.
- Single date wheel: one-column wheel for Copy meal, quick log date, and simple day switching.
- Time wheel: hour / minute / AM-PM for reminders and meal-time settings.
- Copy / To range fields: two stacked fields with active row state, followed by wheel or quick date chips.
- Week calendar strip: seven equal columns, selected date in a green circle, today marker dot, optional disabled future day.

Measured rules:

- Wheel selection band: `34px` high, pale green `#D5F7D1`, `10px` radius.
- Wheel selected item: black, `22-24px`, regular weight, centered in the green band.
- Wheel near items: gray, lower opacity; top and bottom fade out with white gradient masks.
- Calendar selected day: `34-38px` green circle, white date text; label turns green and `800`.
- Copy / To active row: pale green background and green border; inactive row uses `#FAFAFA` with light border.

State matrix:

- Wheel: selected, near, far/faded.
- Range fields: inactive row, active row, quick chip selected, quick chip default.
- Calendar: default day, today marker, selected day, disabled future day.
- Date nav: current date label with previous/next controls, same spacing on both sides.

## Bottom Tab Bar

Classes:

- `.cc-tab-bar`
- `.cc-tab`
- `.cc-tab.is-active`
- `.cc-tab-icon`

Use only on logged-in main app surfaces.

Representative screens:

- `087_首页.png`
- Meal plan / Progress main app pages that share the same 4-tab shell.

Structure:

- Four equal columns: Calorie, Meal plan, Recipe, Progress.
- Keep the tab bar docked to the bottom app shell at about `92px` high.
- Each item is icon above label, centered on the same vertical axis.
- Icon visual box: `24-28px`; label: `12-13px / 16px`.

States:

- Default: icon and label use neutral gray `#C9C9C9`, label weight `600`.
- Clicked / current page: icon and label use primary green `#05B100`, label weight `700-800`.
- Only one tab can be active at a time.
- Do not add a filled pill, underline, or badge unless a Lanhu screen explicitly shows it.

Usage boundary:

- Use `Bottom Tab Bar` only for the app's global page navigation.
- Use `Text List Switch Tabs` for search result category switching.
- Use chart range segments for analytics time ranges.

## Bottom Sheet

Classes:

- `.cc-bottom-sheet`
- `.cc-sheet-close`

Use for modal flows such as date picker, copy picker, widget onboarding, and plan actions. The date/time controls inside the sheet should come from `Date & Time Pickers`.

## Plan Card

Classes:

- `.cc-plan-row`
- `.cc-plan-card`
- `.cc-plan-card.is-selected`
- `.cc-plan-price`
- `.cc-badge`

Use for subscription carousel pages.

## Macro Row

Classes:

- `.cc-macro-row`
- `.cc-macro`
- `.cc-macro-icon`
- `.cc-macro-track`
- `.cc-macro-fill`

Use for nutrition and food detail macro summaries. In component previews, group this with other progress indicators.

## Button System

Classes:

- `.cc-button`
- `.cc-button--primary`
- `.cc-button--green`
- `.cc-button--danger`
- `.cc-button--outline`
- `.cc-button--ghost`
- `.cc-icon-button`

Use `.cc-primary-button` for fixed bottom CTA inside a 390x844 screen. Use `.cc-button` variants for inline controls in component cards, lists, sheets, and panels.

圆角分层和具体使用场景见 `radius.md`，按钮、卡片、缩略图和 sheet 都要按场景取值，不要凭感觉随手改半径。

Rules:

- Primary commitment actions stay dark navy.
- Primary bottom CTA text is `17px / 600`, matching the exported comparison page.
- Logging/add actions stay green.
- Home Log pill is `86 x 42px`, `17px / 700`.
- Compact add controls can use `.cc-button--compact` at `36px` height and `15px / 700`.
- Inline outline buttons use dark navy border.
- Do not create a new pill radius; use full pill.

## Icon Primitive

Classes:

- `.cc-icon`
- `.cc-icon--sm`
- `.cc-icon--lg`
- `.cc-icon--solid`
- `.cc-mbe-avatar`

Use inline SVG or exported SVG assets. The preview file contains reusable symbols for back, next, check, plus, search, camera, barcode, mic, quick log, tab, star, and the CaloCare cream badge onboarding / home icon families.

Rules:

- Normal utility icons use `2.25px` rounded strokes.
- Search action tile icons use `2.6px` rounded strokes because the Lanhu search entry icons are visually heavier.
- Add/check row actions use `23-25px` icon boxes inside a `36px` circle.
- Back icon uses a `22px` box and must not be stretched.
- Cream badge icons sit inside a `40px` cream circle.
- Avoid emoji in implementation files.

## Text List Switch Tabs

Classes:

- `.cc-segment`
- `.cc-segment-item`
- `.cc-segment-item.is-active`

Use for food search list categories such as Recent, My Meal, My Food, Favorites. This is a text list switch tab; keep it with tab components, separate from search input and result rows.

Rules from `075_搜索页1.png`:

- Use `15px / 20px`.
- Active tab is dark and `800`; inactive tabs are muted gray and `600`.
- Keep separators light gray and visually narrow. Do not make this a pill segmented control.

## Progress Line

Classes:

- `.cc-progress-line`
- `.cc-progress-line--onboarding`

Use when a reusable low pill progress bar is needed outside `.cc-progress` or `.cc-macro-track`. In component previews, group this with other progress indicators.

Custom properties:

- `--cc-progress-line-h`
- `--cc-progress-line-track`
- `--cc-progress-line-fill`
- `--cc-progress-line-value`

## Comparison Motivation Layout

Layout classes:

- `.cc-compare-card`
- `.cc-compare-bars`
- `.cc-compare-bar`
- `.cc-compare-bar--without`
- `.cc-compare-bar--with`
- `.cc-smile-badge`
- `.cc-compare-caption`

Use as an onboarding motivation page layout pattern, not as a reusable atomic component. Preserve the page structure: top navigation/progress, fixed three-line title with the highlighted orange word, centered gray comparison area, low gray "Without CaloCare" block, tall green "With CaloCare" block, smile badge position, caption, and bottom CTA.

## Photo Primitives

Classes:

- `.cc-photo-thumb`
- `.cc-photo-thumb--lg`
- `.cc-photo-hero`
- `.cc-scan-corner`

Use photo thumbnails for food rows and larger meal plan imagery. Use photo hero only for scan/subscription/detail screens where the design uses a food hero.

## Challenge Card

Classes:

- `.cc-challenge-card`
- `.cc-challenge-item`
- `.cc-challenge-item.is-featured`
- `.cc-challenge-title`
- `.cc-challenge-meter`

Use on monthly challenge and progress task screens. Featured challenge uses orange border and orange progress count. Treat the progress line as an instance of the Progress Indicators board; this section only defines the challenge task layout.

## Empty State

Classes:

- `.cc-empty-state`
- `.cc-empty-illustration`
- `.cc-empty-title`
- `.cc-empty-copy`

Use for no search results, no meal logs, no progress, and planning/loading states.

Structure:

- Always use an image-over-copy layout: illustration first, then title, then explanatory copy.
- Keep content centered as one vertical stack; do not mix empty state with rating cards, image crops, tabs, or list rows in the same component board.
- Optional CTA can appear below the copy, but it is a button instance, not part of the empty-state primitive.

Measured rules:

- Illustration: `150 x 150px`, circular pale green base, simple dark rounded line work, yellow/orange/green accent dots.
- Title: `26px / 32px / 700`, primary text color, short direct wording.
- Copy: `16px / 21px / 500`, secondary text color, max width around `280-294px`, preferably no more than two lines.
- Spacing: illustration to title `18-28px`; title to copy `12-18px`; keep at least `32px` of whitespace from surrounding page content.

Use cases:

- No results: search and filter empty states.
- No logs: meal log and activity log empty states.
- Planning empty: meal plan, grocery, or generated plan placeholders.

## Components Still Needed

These are the next reusable components required by the Lanhu project. The P0 items now have CSS + preview scaffolds in `../components.css` and `../component-library.html`; they still need final page-level QA against the Lanhu screenshots before being marked stable.

### Meal Plan Timeline

Proposed classes:

- `.cc-meal-timeline`
- `.cc-meal-node`
- `.cc-plan-food-card`

Use on meal-plan screens as a layout wrapper. The week strip comes from `Date & Time Pickers`, while the meal section header and meal food card themselves belong to `Timeline Meal Row` inside `List Components`.

Reference screen: `085_Meal_plan0.png`.

### Home Intake Suggested Meals

Proposed classes:

- `.cc-date-nav`
- `.cc-streak-mini`
- `.cc-copy-action`
- `.cc-meal-section-icon`
- `.cc-suggested-meals`
- `.cc-suggested-row`

Use on the calorie/home intake surface. Suggested meals need a pale green container with green dashed border, row-level add/check actions, and the same food thumbnail scale as the main meal card.

Reference screen: `087_首页.png`.

### AI Food Detail

Proposed classes:

- `.cc-photo-action`
- `.cc-verified-banner`
- `.cc-serving-edit`
- `.cc-calorie-donut`
- `.cc-macro-pill`
- `.cc-nutrition-tag`
- `.cc-facts-toggle`
- `.cc-ingredient-scale`

Use on scan detail pages. This is not just a macro row: it needs a photo hero with floating actions, translucent verified banner, donut calorie chart, colored macro pills, nutrition tags, accordion header, and gradient nutrient scale.

Reference screen: `088_AI扫描食物详情.png`.

### Progress Analytics

Proposed classes:

- `.cc-range-segment`
- `.cc-weight-kpi-row`
- `.cc-line-chart`
- `.cc-chart-tooltip`
- `.cc-goal-line`

Use on progress dashboards for Weight, body fat, body measurements, and nutrition trend charts. The chart system only covers the range segment, KPI row, green series with circular points, green tooltip bubble, orange goal label/line, and horizontal grid. Profile header, streak summary, bottom tab bar, and log CTA are page-shell or action components, not chart primitives.

Reference screen: `206_Progress页面.png`.

### Subscription Paywall

Proposed classes:

- `.cc-paywall-hero`
- `.cc-recognition-pin`
- `.cc-carousel-dots`
- `.cc-plan-card--subscription`
- `.cc-trial-ribbon`
- `.cc-plan-check`
- `.cc-legal-links`
- `.cc-commitment-row`

Use on subscription carousel pages. The hero needs scan brackets and food recognition pins over a real food photo. Plan cards need monthly/yearly sizing, red selected border, free-trial ribbon, circle check, commitment row, and legal link row.

Reference screen: `099_轮播订阅页面-1.png`.

### Widget Onboarding Modal

Proposed classes:

- `.cc-home-backdrop`
- `.cc-widget-sheet`
- `.cc-widget-phone`
- `.cc-widget-preview`
- `.cc-sheet-dots`

Use for add-widget onboarding. It combines an iOS home-screen backdrop, tall rounded bottom sheet, large close button, phone mockup/widget preview, carousel dots, and bottom CTA.

Reference screen: `107_Widget弹窗food.png`.

### Rating Testimonial Page

Proposed classes:

- `.cc-rating-hero`
- `.cc-star-selector`
- `.cc-social-avatar-cluster`
- `.cc-testimonial-card`
- `.cc-reviewer-row`

Use on rating/review screens. The current `cc-rating-card` is only the small card primitive; the page also needs the large 5-star selector, centered trust copy, overlapping photo avatar cluster, and testimonial card with avatar/name/flag.

Reference screen: `231_评论1.png`.

### Education / Motivation Interstitial

Proposed classes:

- `.cc-interstitial`
- `.cc-hero-illustration`
- `.cc-interstitial-title`
- `.cc-interstitial-copy`
- `.cc-nutrient-education-card`
- `.cc-warning-panel`

Use on encouragement and nutrients education pages. Large standalone illustrations must use the icon/illustration rules, not emoji placeholders. Nutrient education needs the gray backdrop, white macro card, and expanded warning panel.

Reference screens: `031_鼓励.png`, `150_营养素.png`.
