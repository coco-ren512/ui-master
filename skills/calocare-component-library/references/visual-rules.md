# CaloCare Visual Rules

## Density

- Use vertical stacking for mobile-width component boards.
- Avoid left-preview/right-copy layouts when the card is around 390px wide.
- Keep cards readable: `16-22px` inner padding, `14-20px` vertical gaps for dense boards.
- Do not nest cards inside cards unless the inner element is the component being demonstrated.
- If a user says "拥挤", first increase layout breathing room, then adjust component dimensions if needed.

## Typography

- Onboarding title: large centered title, manual line breaks when needed.
- App title: strong compact heading.
- Card/list title: do not use hero-scale text.
- Tab labels: short labels, no wrapping.
- Specs in component docs should be readable; prefer one-label-per-row when the board is narrow.

## Radius

- `2px`: fine progress bars.
- `9px`: food thumbnails.
- `11px`: search / quick-log tile.
- `18px`: standard white cards, meal cards, option rows, rating cards.
- `24px`: hero/media containers and large visual wells.
- `30px`: only large choice pills when Lanhu requires it.
- `999px`: pills, tags, progress tracks, buttons.
- `50%`: avatars, circular actions, MBE bases.

## State Handling

- Show default and active/selected/clicked states together.
- Do not create isolated state cards in unrelated sections.
- Unselected option rows need background `#FAFAFA`, border `#ECECEC`, and `18px` radius.
- Selected option rows use pale green fill plus green border/check.
- Bottom tab default uses gray icon/text `#C9C9C9`; clicked/current uses green `#05B100`.

## Icon Guidance

- Inspect Lanhu icons before inventing new ones.
- MBE startup style: cream circular base, thick black rounded stroke, warm flat fills.
- Utility line style: rounded caps/joins, about `2.4-2.8px`, dark/gray/green depending state.
- Filled/data glyphs: simple semantic shapes on soft color bases.
- Complex generated icons should be specified for `gpt-image-2` with base shape, stroke color/thickness, fill palette, inner motif, and usage scenario.

## Image Guidance

- Food images should be real-looking, bright, inspectable, and cropped with small radius.
- Empty illustrations use soft green/cream bases, rounded forms, and light detail.
- Activity/badge imagery can use green/yellow/orange celebration colors.

## Duplicate Cleanup

When a component appears both in a top overview and a detailed family board:

- Keep the detailed family board if it contains states, specs, and usage.
- Remove the smaller top card if it adds no new rule.
- Preserve references in docs so future generation still knows the component exists.
