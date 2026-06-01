# Agency Design Learnings

Source reviewed: `/Users/coco/Downloads/agency-agents-main.zip`, especially the `design/` and `strategy/coordination/` files.

This file captures reusable methods for `style-direction-generator`. Do not copy the agent personalities; use the following as practical workflow improvements.

## What Is Useful

### 1. Brand Before Style

Before selecting visual references, define:

- Brand purpose: why the product exists beyond features.
- Brand promise: what users can always expect.
- Brand personality: 3-5 traits, each with UI implications.
- Positioning: who it is for, who it is not for, and how it differs.
- Voice: how UI copy should feel in onboarding, errors, empty states, and sensitive moments.

Impact on this skill:

- Style direction should not be only "looks like X".
- Each direction needs a brand rationale and a "what this would make users feel" statement.

### 2. Research Evidence Before Preference

Before recommending a style, document:

- Target user segment.
- Context of use.
- Primary tasks.
- Pain points.
- Trust or safety requirements.
- Competitor signals.
- Evidence confidence: observed, inferred, or assumption.

Impact on this skill:

- Add an evidence column to competitor matrices.
- Separate verified observations from auto-inferred style tags.

### 3. Design System First

UI direction should produce a foundation, not just sample screens:

- Color roles and accessibility pairs.
- Typography hierarchy.
- Spacing and radius logic.
- Component tone: buttons, inputs, cards, tabs, lists, charts.
- Light/dark or system theme decision where relevant.
- States: default, hover/tap, selected, disabled, loading, empty, error.

Impact on this skill:

- `DESIGN.md` seed must include token-level guidance.
- The next handoff to `calocare-component-library` should include component implications.

### 4. Accessibility and Inclusion Are Default Gates

Every direction should pass baseline checks:

- WCAG AA contrast target for core text and controls.
- Touch target and readable type minimums.
- Avoid color-only meaning.
- Inclusive imagery rules for age, body type, skin tone, disability, and cultural context.
- Avoid stereotypical AI imagery and "stock-photo diversity".
- Avoid AI-generated gibberish text, logos, medical claims, or fake credentials.

Impact on this skill:

- Add an accessibility/inclusion risk field to each style direction.
- Add negative constraints for generated imagery.

### 5. Image Prompt Structure

For generated photo or illustration assets, prompts should be structured:

- Subject
- Context / environment
- Action
- Lighting
- Camera / composition
- Style / color grade
- Brand fit
- Negative constraints

Impact on this skill:

- Asset style recommendations should include prompt anatomy, not only mood words.

### 6. Handoff Quality Gate

Before moving to screen design or component library, carry forward:

- Decision summary.
- Files and references used.
- Acceptance criteria.
- Risks and assumptions.
- Evidence needed for final validation.
- Next owner / next workflow.

Impact on this skill:

- Add a phase-gate style section to outputs.
- Make "recommended direction" measurable enough to hand off.

## Recommended Output Additions

When producing a style direction brief, include:

1. Brand foundation snapshot.
2. User/research evidence snapshot.
3. Competitor matrix with evidence confidence.
4. UI inspiration matrix.
5. 2-3 style directions.
6. Accessibility and inclusion gate.
7. Asset prompt direction.
8. DESIGN.md seed.
9. Handoff to component library / screen design.
