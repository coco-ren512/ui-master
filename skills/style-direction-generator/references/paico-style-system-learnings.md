# Paico Style System Learnings

Source inspected: `https://paico.ai/app/` on 2026-05-18.

This note records transferable product and style-system patterns only. Do not copy Paico UI, screenshots, proprietary assets, default design-system previews, or generated examples.

## What Paico Appears To Embed

Paico's visible architecture is not a flat public library of named style packs. It is closer to a generation product with these layers:

- Text-to-design generation with example prompts for UI, app, SaaS, dashboard, food delivery, fitness, learning, project management, and customer management.
- Two generation modes:
  - Chat mode: faster direct generation for clear UI requirements.
  - Agent mode: deeper planning and multi-step generation for complex pages.
- Requirement Planning: AI asks clarifying questions before generating a complete UI / website proposal.
- Design System module:
  - Default design systems.
  - User-created custom design systems.
  - Save / save as / rename / delete design systems.
- Global style customization:
  - Color.
  - Font.
  - Radius.
  - Shadow.
- Preview contexts for design systems:
  - Dashboard.
  - APP.
  - Web.
- Export / edit flow:
  - Generated UI preview.
  - Code view.
  - Copy/export into design tools.
  - Optional component recognition / component-level editing.

## Transferable Style Mechanics

### 1. Style Pack Should Export A Token Contract

Paico's custom design system exposes semantic tokens, not just mood words. The useful token pattern:

- Core roles: `primary`, `primary-foreground`, `secondary`, `secondary-foreground`, `accent`, `accent-foreground`.
- Surface roles: `background`, `foreground`, `card`, `card-foreground`, `popover`, `popover-foreground`.
- Muted roles: `muted`, `muted-foreground`.
- Status roles: `destructive`, `destructive-foreground`.
- Structure roles: `border`, `input`, `ring`.
- Chart roles: `chart-1` through `chart-5`.
- Navigation roles: `sidebar`, `sidebar-foreground`, `sidebar-primary`, `sidebar-primary-foreground`, `sidebar-accent`, `sidebar-accent-foreground`, `sidebar-border`, `sidebar-ring`.
- Shape / effect roles: `radius`, `shadow-x`, `shadow-y`, `shadow-blur`, `shadow-spread`, `shadow-color`.
- Typography role: `font-sans`.

For our skill: every reusable style pack should be able to emit semantic roles in addition to palette descriptions. This helps later page generation stay coherent across cards, inputs, charts, navigation, states, and empty screens.

### 2. Style Must Be Previewed In Multiple Product Contexts

Paico validates a design system against Dashboard / APP / Web preview contexts. The useful pattern is not those exact contexts, but the idea that a style should be tested against different component pressures.

For our mobile-first style skill, use these context checks:

- Mobile app home / discovery.
- Detail or task flow.
- Empty / error / permission state.
- Data or progress module when relevant.
- Navigation / tab / floating action layer.

If a style only looks good on a color card but breaks in one of these contexts, mark it as incomplete.

### 3. Global Style Controls Are Small But High Leverage

Paico exposes color, font, radius, and shadow as the user-editable style dimensions. This is a useful minimum control set for AI-generated UI.

For our style direction output, always state:

- Color roles: semantic tokens, not only swatches.
- Typography: at least font category, weight rhythm, and readability constraints.
- Radius: component-level scale, not one global number only.
- Shadow/elevation: whether the style uses none, soft elevation, glass, tactile shadow, or dark inset.

### 4. Prompt Examples Act As Style Seeds

Paico uses example prompts such as food delivery with white base, orange primary accent, and yellow secondary accent. These work as quick style seeds.

For our skill, example prompts should be stored as prompt guidance inside style packs, but they must include:

- Product category.
- Audience / region.
- Base style pack.
- Semantic color roles.
- Icon direction.
- Asset direction.
- Must avoid.

### 5. Generation Mode Should Influence Style Handoff

Paico separates direct generation from deeper planning. In our skill:

- Quick style match: acceptable when the PRD is clear and references are strong.
- Deep style planning: required when the product is 0-1, has no references, has multiple user groups, or involves trust/safety/medical/finance.

The style output should name which mode was used and why.

## What To Borrow Into Our Style Library

Borrow:

- Semantic token contract per selected style pack.
- Multi-context style preview checklist.
- Explicit color/font/radius/shadow controls.
- Requirement-planning gate before style selection.
- Prompt seed format that includes product + audience + tokens + icon + asset + avoid rules.

Do not borrow:

- Paico's UI layout, screenshots, previews, generated examples, brand assets, icons, or exact default systems.
- The idea that color/font/radius/shadow alone are enough; our skill still requires icon system, asset language, product fit, accessibility, and reference evidence.

## Suggested Additions To Style-Direction-Generator

- Add a `Semantic Token Contract` section to P0 style packs or generated style output.
- Add `Preview Context Checks` to the final style acceptance gate.
- Add `Generation Planning Mode` to style direction output:
  - `quick-match`
  - `deep-planning`
- Require selected P0 packs to define how their tokens map to:
  - mobile background / surface / card / nav / input / status / chart / badge.
  - icon active / inactive / disabled / danger states.

