# Style Output Checklist

Use this checklist before finalizing any style direction. It checks whether the output is really a useful style decision, not just an attractive description.

## Must Pass

- Reference-first: sources, user images, style packs, competitors, or UI inspiration are named.
- Product-fit: target user, region, product stage, and trust requirements are reflected.
- Score: style match score and confidence are included.
- Anti-patterns: likely wrong directions are named and rejected.
- Platform: iOS 26 / Material / cross-platform logic is explicit when relevant.
- Layout: density, spacing, navigation, and content hierarchy are defined.
- UI Designer constraints: design-system-first, component architecture, state coverage, responsive behavior, accessibility baseline, performance awareness, and developer handoff are reflected.
- Icon system: family, stroke/fill, grid, sizes, states, and required icon sets are defined.
- P0 pack detail: when a P0 pack is selected, icon visual rules, component mini preview, and product adaptation examples are reflected in the recommendation.
- Asset style: illustration, photo, sticker/badge, and generated asset rules are defined or marked not applicable.
- Semantic tokens: reusable role tokens are included for core color, surface, status, structure, navigation, icon, radius, shadow, and typography.（when `stage=0-1`：必须按 `output-schema.md` Semantic Token Contract 的 Naming Convention 输出全部必填 var 名；缺一项 fail）
- Preview contexts: the style is checked against mobile home, detail/task, empty/error/permission, data/progress, and navigation/floating controls when relevant.
- Accessibility: style-level accessibility gate is passed or revisions are listed.
- Downstream UI contract: the output names what `screen-design-generator` and component-library must preserve.
- Copyright: reference assets are treated as reference-only unless usage rights are confirmed.
- Next workflow: handoff is named without doing the downstream work.

## Must Not Do

- Do not generate final page specs, Figma/Sketch files, component libraries, production icons, final images, or motion systems.
- Do not copy third-party screenshots, icons, illustrations, photos, mascots, or exact layouts.
- Do not accept a direction because it is trendy if it fails product trust or accessibility.

## Final Acceptance

```markdown
## Style Acceptance

- Reference-first passed:
- Score passed:
- Anti-patterns rejected:
- Accessibility style gate passed:
- UI Designer constraints passed:
- Asset license risk handled:
- Product-fit passed:
- Downstream workflow:
```
