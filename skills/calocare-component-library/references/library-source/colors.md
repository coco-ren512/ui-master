# Colors

The palette is organized by usage, not only by hue. Prefer semantic tokens in code.

## Primary Colors

| Token | Value | Usage |
| --- | --- | --- |
| `--cc-green` | `#05B100` | Primary brand action, selected state, active tab, progress fill |
| `--cc-green-bright` | `#0BDF05` | Gradient highlight for large green comparison cards |
| `--cc-dark` | `#253241` | Primary CTA, dark outline, important nav/action text |
| `--cc-text-primary` | `#333333` | Main text, headings, list titles |

## Secondary Colors

| Token | Value | Usage |
| --- | --- | --- |
| `--cc-orange` | `#FF7109` | Emphasis word, food energy accent, challenge highlight |
| `--cc-yellow` | `#FFBA00` | Sparkles, stars, positive decorative highlight |
| `--cc-blue` | `#5BB9EC` | Protein/info macro |
| `--cc-coral` | `#FF8E72` | Fat macro, warm chart segment |
| `--cc-red` | `#FF5B4F` | Subscription selected border, warning/danger accent |

## Background And Surface

| Token | Value | Usage |
| --- | --- | --- |
| `--cc-bg` | `#FFFFFF` | Onboarding/conversion screen background |
| `--cc-bg-app` | `#F2FBF5` | Logged-in app screen background |
| `--cc-surface` | `#FFFFFF` | Cards, bottom sheets |
| `--cc-surface-soft` | `#FAFAFA` | Light comparison container |
| `--cc-green-soft` | `#E7F8E3` | Selected choice background, plus button background |
| `--cc-option-list-bg` | `#FAFAFA` | Unselected onboarding option-list row on white background |
| `--cc-orange-soft` | `#FFF0DE` | Orange nutrition/status chip background |
| `--cc-blue-soft` | `#E2F3FC` | Protein chip/background |
| `--cc-yellow-soft` | `#FFF4DD` | Carbs chip/background |

## Text Colors

| Token | Value | Usage |
| --- | --- | --- |
| `--cc-text-primary` | `#333333` | Headlines, primary rows |
| `--cc-text-secondary` | `#777777` | Subtitles, meta text |
| `--cc-text-muted` | `#9A9A9A` | Tertiary labels, inactive values |
| `--cc-text-disabled` | `#C9C9C9` | Inactive tab labels and icons |
| `--cc-text-link` | `#8F8F8F` | Legal links on subscription pages |

## Status Colors

| Semantic | Value | Usage |
| --- | --- | --- |
| Success | `#05B100` | Completed, selected, verified, active |
| Success soft | `#E7F8E3` | Selected card background |
| Warning | `#FFBA00` | Stars, attention without error |
| Danger | `#FF5B4F` | High cholesterol/fat warning, selected subscription border |
| Info | `#5BB9EC` | Protein/info nutrition category |
| Disabled | `#C9C9C9` | Disabled nav/tab/icon |

## Icon Colors

| Token | Value | Usage |
| --- | --- | --- |
| `--cc-icon-active` | `#05B100` | Active tab, active plus/check |
| `--cc-icon-muted` | `#C9C9C9` | Inactive tab |
| `--cc-icon-dark` | `#253241` or `#333333` | Nav arrows, search icons, functional icons |
| `--cc-icon-white` | `#FFFFFF` | Icon on green/dark/red filled control |

## Button Colors

| Button | Background | Text | Border |
| --- | --- | --- | --- |
| Primary CTA | `#253241` | `#FFFFFF` | none |
| Log action | `#05B100` | `#FFFFFF` | none |
| Circle add | `#E7F8E3` | `#05B100` | none |
| Circle selected | `#05B100` | `#FFFFFF` | none |
| Outline pill | transparent | `#253241` | `#253241` |
| Subscription selected | `#FFFFFF` | `#333333` | `#FF5B4F` |

## Color Do/Don't

Do:

- Use green for progress and selected state.
- Use dark navy for primary commitment actions.
- Use pale green app background for product screens.
- Keep card surfaces white.

Don't:

- Introduce purple/blue gradients for primary surfaces.
- Use red for normal negative states unless the Lanhu screen uses subscription or nutrition warnings.
- Replace white onboarding backgrounds with app pale green.
