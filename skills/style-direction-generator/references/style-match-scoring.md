# Style Match Scoring

Use this scoring matrix whenever choosing or comparing style packs. Scores make the choice explainable and prevent attractive references from overriding product fit.

## Hard Gates

If any hard gate fails, the style cannot be the recommended direction without explicit user override:

- Reference gate: no user reference, competitor reference, style pack, or inspiration evidence.
- Trust gate: style hides safety, compliance, age, medical, financial, or sensitive-domain clarity.
- Accessibility gate: fails `references/accessibility-style-gate.md`.
- Copyright gate: fails `references/asset-license-risk.md` or relies on copying a third-party screenshot, mascot, icon, illustration, brand asset, or exact composition.
- Platform gate: applies Android/Material rules to iOS-only work, or iOS-only visual rules to Android-native work, without reason.

## 100-Point Score

| Dimension | Weight | Score 1 | Score 3 | Score 5 |
| --- | ---: | --- | --- | --- |
| Product / audience fit | 20 | Wrong market, age, or use context | Acceptable but generic | Clearly fits target users and product job |
| Reference evidence fit | 20 | Weak or imagined match | Some matching signals | Strong match to user images, competitors, or style packs |
| Interaction / layout fit | 15 | Layout fights the core workflow | Usable with adaptation | Supports task flow and platform layout well |
| Asset system fit | 15 | Icons/illustrations/photos conflict or are missing | Partial asset fit | Assets can scale across tabs, cards, states, empty screens |
| Trust / accessibility fit | 15 | Risky, low-contrast, unclear, or unsafe | Manageable with changes | Trustworthy, legible, and inclusive by default |
| Component / implementation fit | 10 | Requires new system or heavy custom work | Some new variants | Maps cleanly to existing or planned components |
| Trend freshness / differentiation | 5 | Dated, generic, or overused | Current but common | Current and distinctive without novelty overload |

Total = sum(score / 5 * weight).

## Confidence Levels

- 85-100: strong recommendation.
- 70-84: recommend with adaptations.
- 55-69: viable backup only.
- Below 55: use as negative or partial reference.

## Blend Rules

- Primary pack should carry 70-80% of the visual grammar.
- Secondary pack should carry 20-30% and must solve a specific gap, such as warmth, navigation, assets, or AI UI.
- Never blend more than 2 base style packs unless the output is explicitly a moodboard, not a production direction.
- Rule packs are overlays and do not count as base style packs.

## Required Output

When recommending a direction, include:

- Score:
- Confidence:
- Hard gates passed / failed:
- Primary pack:
- Secondary pack:
- Rule overlays:
- Keep:
- Adapt:
- Avoid:
