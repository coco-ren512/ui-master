# Bars And Navigation

## Onboarding Progress Bar

Usage:

- Onboarding and conversion question flows.

Spec:

- Track width: default `132px`.
- Track height: `4px`.
- Track color: `#E6E7EB`.
- Fill color: `#05B100`.
- Radius: `2px`.
- Position: nav/progress row top around `63px`.

Behavior:

- Fill width represents step progress.
- Keep rounded ends.
- Do not use a text percentage.

## Macro Progress Bar

Usage:

- Nutrition detail screens.
- Macro target screens.

Spec:

- Height: `10px`.
- Radius: full pill.
- Track: tinted version of macro color.
- Fill: macro semantic color.

Colors:

- Protein: `#5BB9EC`.
- Carbs: `#FFC25A`.
- Fat: `#FF5B4F` or `#FF8E72`.
- Fiber/green: `#05B100`.

## Challenge Progress Bar

Usage:

- Monthly Challenge, Progress pages.

Spec:

- Height: `12px` or low pill depending card.
- Track: `#F0F0F5`.
- Fill: challenge accent, often orange `#FF7109`.
- Counter sits to the right: `1/10`, `0/5`.

## Search Tab Segment

Usage:

- Food search list categories.

Spec:

- Text-only horizontal tabs.
- Active: dark and bold.
- Inactive: gray.
- Separator: light vertical `|`.

## Bottom Tab Bar

Usage:

- Main app navigation.
- Home, Meal plan, Recipe, and Progress root pages.

Spec:

- Height: about `92px`.
- Background: white.
- Four tabs: Calorie, Meal plan, Recipe, Progress.
- Item layout: icon above label, centered.
- Icon visual box: `24-28px`.
- Label: `12-13px / 16px / 600`.
- Active / clicked: green icon and label `#05B100`, label `700-800`.
- Default: gray icon and label `#C9C9C9`, label `600`.
- Only one tab is active at a time.
- Home indicator remains visible at bottom.

Boundaries:

- This is a global navigation bar, not a content filter.
- Do not use this style for search text tabs or chart range segments.
- Do not add a selected pill, underline, or raised button unless the Lanhu reference screen adds one.

## iOS Home Indicator

Spec:

- Width: `140px`.
- Height: `5px`.
- Radius: full.
- Bottom: `9px`.
- Color: black.
