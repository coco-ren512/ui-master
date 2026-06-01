# CaloCare Component Taxonomy

## Layers

- Foundation: color, typography, spacing, radius, grid, icon primitives, image rules.
- Component: single reusable control or display unit.
- Composite: stable row/card/group made of components.
- Pattern: recurring layout relationship, not a full page.
- Screen Recipe: complete page assembly reference.

## Grouping Rules

- Same component type lives on one board.
- States live with their base component.
- Usage examples sit beside the component; do not create separate scattered boards.
- Full page screenshots are screen recipes unless their internal unit repeats elsewhere.
- If two boards express the same component family, keep the richer one and delete the smaller duplicate.

## Current Grouping Decisions

Progress:

- Keep onboarding progress, macro bars, task count bars, circular progress, and donut progress on `Component Family / Progress Indicators`.
- Treat `Challenge Task Card` as a pattern using progress indicators.
- Remove smaller `Progress Indicators` cards from top overview sections when duplicated.

Navigation:

- `Bottom Tab Bar`: global app navigation with default and clicked/current state.
- `Text List Switch Tabs`: search result or list category text tabs.
- Chart range segment: analytics time range selector.
- Do not mix these three.

Search:

- Search field states: input/search component.
- Quick Log Grid: layout pattern for four search/action entry tiles.
- Search result tabs: text list switch tabs.
- Food rows: list component family.

Lists:

- Option list row.
- Food list row.
- Timeline meal row.
- Rating/social proof card.
- Star selector when it behaves as a rating input.

Date/Time:

- Wheel picker.
- Date range rows.
- Quick date chips.
- Week calendar strip.
- Date navigation.

Empty State:

- One detailed top-image/bottom-text component board.
- Usage scenes: no meals, no logs, no search results, planning empty.
- Do not use empty-state board to host page layouts.

Cards/Data:

- Meal Card: only home Food Intake card parameters and usage.
- Suggested Meals: home suggested meal block.
- Plan Cards: subscription plan choices.
- Macro Pills: nutritional data chips.
- Analytics Chart: chart style and usage, not full progress page.

Icons:

- MBE startup icons.
- Utility line icons.
- Selected/check/add icons.
- Nutrition/data glyphs.
- Activity/badge icons.
- External reference sources are inspiration only, not direct asset imports.
