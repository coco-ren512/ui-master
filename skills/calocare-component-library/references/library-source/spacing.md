# Spacing

Grid system is documented separately in [grid.md](./grid.md). Use spacing for distance between elements; use grid to decide column structure and content alignment.

## Canvas

| Canvas | Size | Usage |
| --- | --- | --- |
| Primary mobile | `390 x 844` | Current main app and onboarding screens |
| Legacy mobile | `375 x 667` | Older 375 screens in Lanhu |
| Extended scroll | `390 x 956+` | Long scan/food detail pages |

Static HTML must lock root height:

```css
html,
body,
.cc-screen {
  width: 390px;
  height: 844px;
  overflow: hidden;
}
```

## Global Insets

| Token | Value | Usage |
| --- | --- | --- |
| Screen inset | `24px` | Main content, cards |
| CTA inset | `25px` | Primary button left/right |
| Search inset | `18-20px` | Search page action row and list |
| Inner card padding | `20px` | App cards |
| Bottom safe area | `9px` | Home indicator bottom |

## Onboarding Vertical Rhythm

| Element | Position / Spacing |
| --- | --- |
| Status bar | top `0`, height `47px` |
| Back/progress row | top `63px`, height `22px` |
| Onboarding title | top around `116-120px` |
| Subtitle | title bottom + `18px` |
| Main content | usually starts `276px+` for visual cards or `354px+` for option stack |
| CTA | bottom `60px`, height `62px` |
| Home indicator | bottom `9px`, height `5px` |

## Module Spacing

| Relationship | Spacing |
| --- | --- |
| Title to subtitle | `18px` |
| Subtitle to option/content block | large flexible gap, usually `120-220px` depending page |
| Choice card stack gap | `16px` |
| App section title to card | `14px` |
| App card to next card | `14-16px` |
| Food row gap | `12px` horizontal |
| Food row separator inset | align with text/thumb content |
| Search action tiles gap | `9px` |
| Search field to tabs | `24px` |
| Bottom sheet title to body | `28-36px` |
| Subscription plan cards gap | `12px` |
| CTA to legal copy | `18-22px` |

## Image Spacing

| Image Type | Size / Spacing |
| --- | --- |
| Food thumbnail | `44-48px`, radius `8-10px`, row gap `12px` |
| Meal plan thumbnail | `72px`, radius `10-12px` |
| Full-bleed food hero | top of detail/subscription, crop from actual food |
| Cream badge choice icon | `40px`, margin-right `23px` |
| Badge/medal illustration | right aligned in cards, about `64-72px` |

## Button Spacing

| Button | Size / Position |
| --- | --- |
| Primary CTA | `340 x 62`, left `25px`, bottom `60px` |
| Log pill | about `86 x 42`, radius `22px` |
| Circle add/check | `36 x 36` |
| Outline grocery pill | about `86 x 44`, radius `22px` |
| Bottom sheet CTA | same as primary CTA, bottom `36-60px` depending sheet |
