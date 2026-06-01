# Typography

## Font Stack

Primary CSS stack:

```css
Figtree, Poppins, -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", Arial, sans-serif
```

Role split:

- `Figtree` or SF-like stack: screen titles, app rows, body text.
- `Poppins`: CTA labels, bold metrics, compact card labels.
- `Apple Color Emoji`: only for preview or where original design uses emoji-like symbols. Production should use icons/assets.

## Core Type Scale

| Role | Size / Line Height | Weight | Color | Usage |
| --- | --- | --- | --- | --- |
| Onboarding title | `26px / 32px` | `700` | `#333333` | Question pages, comparison title |
| App title | `28px / 34px` | `800` | `#333333` | Today, Balanced, page headings |
| Search/page nav title | `22px / 27px` | `700` | `#202020` | Breakfast search page |
| Section title | `17px / 22px` | `700` | `#333333` | Food Intake, Suggestions |
| Card title | `19px / 24px` | `700` | `#333333` | Breakfast, Lunch, Avocado Breakfast |
| List title | `17px / 22px` | `700` | `#333333` | Food rows |
| Body | `16px / 20px` | `500` | `#333333` | Normal labels |
| Support copy | `17px / 21px` | `500` | `#777777` | Onboarding subtitle |
| Meta | `14px / 18px` | `500` | `#777777` | calories, serving, extra large |
| CTA | `17px / 62px` | `600` | white | Continue, Done, Start Trial |
| Home log button | `17px / 22px` | `700` | white | Breakfast/Lunch/Dinner `+ Log` pill |
| Big metric | `54px / 81px` | `900` | white/dark | `2X`, calorie rings |
| Empty state title | `24-26px / 32px` | `700` | `#333333` | use onboarding title scale |
| Empty state support | `16-17px / 21px` | `500` | `#777777` | explanatory empty copy |

## Scene Type Scale

| Role | Size / Line Height | Weight | Color | Usage |
| --- | --- | --- | --- | --- |
| Tab label | `12px / 16px` | `600` | `#777777 / #05B100` | Bottom tab bar, segmented tabs |
| Chip label | `12px / 16px` | `600` | `#526159` | Filter chips, status pills, tags |
| Button label | `17px / 62px` | `600` | white | Primary CTA, major action buttons |
| Data value | `20-22px / 24-28px` | `800` | `#333333` | Calories, summary counts, stat cards |
| Subscription price | `20-22px / 28px` | `800` | `#333333` | price card, paywall headline value |
| Search placeholder | `16px / 20px` | `500` | `#9A9A9A` | Search field placeholder |
| Search text tab | `15px / 20px` | active `800`, inactive `600` | active `#333333`, inactive `#9A9A9A` | Recent / My Meal / My Food / Favorites |
| Search row title | `17px / 22px` | `700` | `#333333` | search result food name |
| Search row meta | `14px / 18px` | `500` | `#777777` | search result calories / serving |
| Disclaimer | `12px / 16px` | `400-500` | `#9A9A9A` | legal copy, footnotes, policy text |
| Price strike / old price | `14px / 18px` | `500` | `#9A9A9A` | strikethrough price, compare price |
| Empty support | `16-17px / 21px` | `500` | `#777777` | Empty state explanatory copy |
| Section eyebrow | `12px / 16px` | `700` | `#777777` | Uppercase-ish tiny labels, section hints |
| Metric label | `13px / 16px` | `600` | `#526159` | card stat label, small dashboard labels |
| Progress value | `14px / 18px` | `700` | `#253241` | progress percent, goal/actual pairs |

## Line Breaking

For designed titles, use manual line spans. Do not rely on browser wrapping.

Correct:

```html
<h1 class="cc-onboarding-title">
  <span>Lose <em>twice</em> as much</span>
  <span>weight with Calocare vs.</span>
  <span>trying on your own</span>
</h1>
```

Incorrect:

```html
<h1>Lose twice as much weight with Calocare vs. trying on your own</h1>
```

Recommended by scene:

- Onboarding / hero titles: manual line spans.
- App page titles: one or two lines, never let a long title smash into the bar.
- Price / KPI values: keep numeric groups together, only break at unit or label.
- Empty states: title and support can each wrap once, but avoid stacked paragraphs that feel dense.
- Tab labels and chips: keep them short; if the copy is long, shorten the label instead of wrapping.

## Highlight Text

Use semantic color inside headings sparingly:

- Orange highlight: comparison and motivational emphasis.
- Green highlight: brand name or success/positive statement.

Do not highlight entire long paragraphs.
