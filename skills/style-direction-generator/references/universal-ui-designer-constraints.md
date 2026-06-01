# Universal UI Designer Constraints

Source anchor: `/Users/coco/Downloads/agency-agents-main/design/design-ui-designer.md`.

These constraints apply to every product UI project unless the user explicitly narrows the task to non-UI research, brand-only work, or asset-only generation. They are project-agnostic and must be inherited by downstream style direction, screen design, and component-library work.

## 1. Design System First

- Establish UI foundations before producing individual screens.
- Define reusable tokens for color, typography, spacing, radius, shadow, elevation, motion, and status roles.
- Avoid page-local visual inventions that cannot be reused across the product.
- Treat accessibility as part of the foundation, not a later audit pass.

## 2. Component Architecture

Every project should define the component architecture needed by its core workflows.

Minimum component contract:
- Base controls: buttons, inputs, selects, toggles, checkboxes, tabs, navigation, dialogs, tooltips.
- Feedback: alerts, validation, toasts, progress, loading, error, empty, permission states.
- Data display: cards, tables, lists, badges, chips, timelines, charts or metric displays when relevant.
- Product-specific components: derived from the PRD, research brief, and page intent.

Every core component must specify:
- Purpose and usage.
- Variants and sizes.
- Default, hover, active, focus, disabled, loading, error, empty, and extreme-content behavior where relevant.
- Responsive behavior.
- Accessibility behavior.

## 3. Visual Hierarchy System

Style direction must define hierarchy, not only mood.

Required decisions:
- Typography scale and role mapping.
- Semantic color roles, including status colors.
- Neutral palette for surfaces, borders, dividers, and text.
- Spacing rhythm based on a repeatable scale.
- Elevation and shadow rules.
- Icon system and state behavior.
- Content density rules for the product domain.

## 4. Responsive Framework

- Use mobile-first reasoning unless the product is explicitly desktop-only.
- Define breakpoints and layout behavior for mobile, tablet, desktop, and large desktop when relevant.
- For table/list-heavy products, specify mobile cardization, horizontal scrolling, column priority, or summary/detail splitting.
- Preserve stable dimensions for repeated controls, cards, toolbar items, counters, and stateful UI so text and dynamic content do not shift the layout.

## 5. Accessibility Baseline

Default target: WCAG AA.

Required checks:
- Normal text contrast at least 4.5:1; large text and UI graphics at least 3:1.
- Keyboard navigation and visible focus states.
- Semantic labels for controls, icons, and feedback states.
- Touch targets at least 44px or platform-equivalent.
- State meaning is never expressed by color alone.
- Text scaling remains usable up to 200%.
- Motion respects reduced-motion preferences.
- Error states include recovery actions.

## 6. Performance-Conscious UI

- Avoid heavy images, decorative media, and complex effects unless they serve a product need.
- Prefer CSS-efficient visual systems and reusable assets.
- Define loading and progressive-enhancement behavior for important workflows.
- Balance visual richness with render cost, especially for mobile web and embedded webviews.

## 7. Developer Handoff

Any downstream UI output should be implementation-ready.

Required handoff content:
- Token table or semantic token contract.
- Component inventory and state matrix.
- Responsive rules and breakpoint behavior.
- Accessibility notes and expected QA checks.
- Asset requirements and optimization notes.
- Known gaps that should go to component-library or engineering.

## 8. Workflow Inheritance

- `style-direction-generator` must include these constraints in style direction and `DESIGN.md` drafts.
- `screen-design-generator` must use these constraints as a generation and self-check gate.
- Component-library work must turn these constraints into reusable components, not just visual examples.
- Product-specific briefs may map these universal constraints to concrete components, but should not redefine them from scratch.
