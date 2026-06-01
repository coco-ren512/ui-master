# AI Native UI

## Layer

- Type: feature / interaction structure rule pack
- Role: define visible UI rules for AI, personalization, recommendation, generation, and agentic flows.
- Not a visual theme: layer it on top of the selected style pack.

## Use When

- PRD includes AI assistant, AI generation, smart recommendation, automated analysis, personalized matching, or agent workflow.
- The product needs to show why content was recommended or generated.
- User trust depends on editability, transparency, provenance, or safety controls.

## Avoid When

- AI is not visible to end users.
- The product is a simple static content app with no personalized or generated output.
- Adding AI framing would make a deterministic feature feel vague or less trustworthy.

## Core UI Rules

- Show the AI entry clearly: prompt bar, assistant card, recommendation module, or contextual refine action.
- Make AI output editable: regenerate, refine, undo, save, dismiss, and report should be placed where the user expects control.
- Explain recommendations when they affect choice: include "why this", matching factors, source cues, or confidence where useful.
- Label generated or inferred content when ambiguity could affect trust.
- Show uncertainty and limits in plain language, especially for health, finance, education, minors, safety, and social matching.
- Keep AI affordances subordinate to the task; do not let the AI surface dominate every screen.

## Pattern Set

- Prompt bar: concise input, clear action icon, optional suggestion chips.
- AI card: generated answer, source/context, refine controls, save/share.
- Recommendation card: reason chips, "not for me", tune preferences, safety labels.
- Agent progress: steps, current state, cancel/stop, result review.
- Error / uncertainty: recoverable next action, no false confidence.
- Safety gate: age, content, sensitive domain, or moderation state shown before risky actions.

## Visual Integration

- Match the selected visual style pack for colors, radius, typography, and icon language.
- Use a small AI marker only where it clarifies provenance; avoid generic sparkle overuse.
- Pair AI controls with familiar icons: wand/spark, sliders/tune, refresh, undo, check, shield, info.
- Prefer explanation chips and compact panels over long AI disclaimers on the home screen.

## Product-Fit Adjustments

- Social products: AI recommendation must include user control and safety filters; avoid creepy personalization.
- Teen products: surface age-aware and moderation rules before private contact or sensitive content.
- Health / education: include evidence/source or human review language when needed.
- Productivity: emphasize time saved, traceability, and undo.

## Output Notes

When this pack is used, the style brief must include:

- AI entry point:
- AI output states:
- User control actions:
- Explanation / provenance rules:
- Safety and uncertainty rules:
- Icon requirements:
- What not to AI-brand:
