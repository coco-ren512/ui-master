# Asset License Risk

This is not legal advice. It is a style-direction safety check so the skill does not confuse "reference" with "usable asset".

## Default Rule

- Treat third-party icons, illustrations, photos, screenshots, mascots, stickers, and brand assets as reference-only unless the user proves usage rights.
- Store observations, source URLs, search terms, and style rules; do not bundle protected assets into the skill.
- If license terms are unclear, mark risk as `high` and generate original replacements later.

## Risk Levels

| Level | Use | Default action |
| --- | --- | --- |
| Low | User-owned assets, internal component library, approved brand kit, explicitly licensed project assets | Can inform style and may be reused per project rules |
| Medium | Free libraries with conditions, attribution requirements, export restrictions, or unclear commercial scope | Use as reference until license is confirmed |
| High | Third-party app screenshots, Behance/Dribbble/Pinterest images, mascots, brand icons, paid icon sets, unclear source files | Reference only; do not copy or ship |
| Blocked | Trademarked characters, copied UI compositions, brand logos, private paid-wall material, scraped assets | Do not use; only describe as avoid/copyright risk |

## Icon Source Defaults

- Iconfont: reference-only until each icon/project license is checked.
- Hugeicons: reference-only until plan/license permits direct use.
- The Noun Project: reference-only until license, attribution, and author terms are checked.
- Flaticon: reference-only until license, attribution, and subscription terms are checked.

## Required Fields

When an asset source influences style direction, record:

- Source:
- Asset type:
- Search term / set name:
- URL:
- Owner / author if visible:
- Observed style rules:
- Direct-use status: approved / reference-only / blocked / unknown
- Attribution needed:
- Commercial-use risk:
- Replacement plan:

## Replacement Plan

When direct use is not approved:

- Generate an original icon or illustration system based on abstracted rules.
- Change subject, composition, proportions, palette, and implementation details.
- Avoid copying exact silhouettes, mascot identity, icon paths, or screenshot layouts.
