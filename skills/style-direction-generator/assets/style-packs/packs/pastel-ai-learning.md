# Pastel AI Learning

## Basic

- Pack ID: pastel-ai-learning
- Version: 0.1.0
- Name: Pastel AI Learning
- Created from: user-provided mobile UI reference image
- Source count: 1 seed image; expand with additional images before treating as a mature pack
- Source type: user-provided reference image
- Region fit: US/EU consumer mobile if contrast and age tone are adjusted
- Best for: consumer learning, onboarding, AI tutor, course progress, habit-like study plans
- Avoid for: official/government products, high-stakes clinical flows, enterprise admin, serious certification products unless tightened

## Visual DNA

- Mood: friendly, light-tech, optimistic, guided, playful but not chaotic.
- Palette: cool pale background, pastel blue/yellow/pink cards, mint progress accents, black/ink CTA contrast.
- Surface: large rounded cards, soft shadows, subtle frosted or milky panels.
- Shape: heavy rounded phone corners, pill buttons, circular icon buttons, rounded progress modules.
- Typography: bold compact titles, medium-weight labels, small muted captions, strong numeric progress.
- Layout: iPhone-first stacked cards, onboarding hero, course dashboard, learning timeline.
- Components: hero asset, progress callouts, course cards, chips, timeline cards, date selector, pill CTAs.
- Assets: soft 3D robot/AI companion, small rounded line icons, abstract rounded block patterns.
- Motion hints: gentle card slide, soft asset float, progress bar fill, date/timeline snap.

## Color Roles

- Background: cold off-white / pale blue-gray.
- Surface: very light blue, cream yellow, soft pink.
- Primary: near-black CTA or deep ink for decisive action.
- Secondary: mint or pastel green for progress.
- Accent: lavender, sky blue, warm yellow.
- Success: soft green with text label.
- Warning: warm yellow only with clear labels.
- Error: muted red; avoid bright alarm unless necessary.
- Text: deep charcoal for headings, blue-gray for supporting text.
- Border: translucent pale gray or low-saturation blue.

## Component Grammar

- Buttons: pill-shaped, black/ink primary, soft outlined secondary.
- Cards: large 20-28px radius, pastel fills, roomy padding, one primary idea per card.
- Chips / tags: rounded pills with light fill and thin border.
- Tabs / navigation: minimal, icon-led, large tap zones.
- Progress: horizontal bars and percentage modules, paired with plain text.
- Lists: timeline-style cards or stacked course cards.
- Forms: light fields, rounded containers, avoid dense forms.
- Charts / data: simple progress, avoid heavy analytics.
- Empty states: 3D/soft illustration plus one short action.

## Asset Rules

- Icons: rounded line or filled-soft utility icons.
- Illustrations: soft 3D learning companion or object; keep consistent lighting and material.
- Photos: not primary; if used, keep bright, clean, youth-learning context.
- 3D / generated assets: original companion/object only; do not replicate source robot design.
- Naming rules: name generated assets by role, e.g. `ai-tutor-hero`, `course-progress-object`, `timeline-empty-state`.

## Match Signals

- Strong signals: pastel mobile screens, learning/course metaphors, AI assistant, rounded course cards, progress timeline.
- Medium signals: soft 3D object, friendly onboarding, pill CTA, pale blue background.
- Weak signals: any pastel color alone, any robot alone.
- Do not match when: product needs regulatory seriousness, dense expert workflow, official endorsement, or strong accessibility contrast without visual adaptation.

## Product-Fit Adjustments

- Trust: remove childish cues for exams, healthcare, finance, or trade certification; use clearer labels and restrained assets.
- Density: keep medium-low density for onboarding; increase density carefully for dashboards.
- Accessibility: raise contrast on pastel cards; never put critical state only in color.
- Localization / region: works for US/EU consumer learning when copy is direct and non-childish.
- Existing component library: translate into tokens and reusable card/chip/progress components before page generation.

## Keep / Adapt / Avoid

Keep:

- Pastel card system.
- Large rounded components.
- Guided learning progress.
- Friendly AI or companion energy.

Adapt:

- Replace robot with an original asset aligned to the product domain.
- Increase contrast for body copy and controls.
- Replace course labels with product-specific modules, scores, or tasks.
- Tighten spacing for serious or paid products.

Avoid:

- Copying the robot, exact three-screen composition, decorative grid blocks, or UI layout.
- Making high-stakes products feel childish.
- Low-contrast gray text on pastel surfaces.
- Treating the image as a full app template.

## Prompt Guide

Use this style when generating product UI:

- Create an iPhone-first mobile interface with pale cool background, pastel rounded cards, strong black primary CTA, friendly learning progress modules, pill chips, and an original soft 3D companion/object only when it supports the product.

Negative constraints:

- Do not copy the provided robot, screen arrangement, icons, or decorative block pattern.
- Avoid childish gamification, weak text contrast, fake logos, and unreadable decorative UI text.
