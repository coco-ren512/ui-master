# Global Style Preferences

These preferences apply before every style decision unless the user explicitly overrides them.

## Reference-First Gate

- Do not choose a visual direction from imagination alone.
- First inspect the user's screenshots, reference images, uploaded style packs, built-in style packs, competitor cards, or public UI inspiration sources.
- If the user gives many images, extract transferable rules: palette behavior, density, component geometry, icon language, illustration/photo treatment, motion cues, and what to avoid.
- If no direct references are available, pick the closest built-in style pack and state the confidence and missing evidence.
- For 0-1 products, aim to compare at least 3 competitor interaction references and at least 3 visual style references when sources are available.
- For iteration products, start from the existing product screens/components first, then adapt the new requirement.

## Youthful Bright Bias

When the user's reference set resembles the uploaded `好的ui.zip` batch or the user asks for a younger, lighter, brighter style:

- Prefer fresh, high-energy palettes: lime, sky blue, soft pink, mint, warm yellow, and clean white/off-white surfaces.
- Use playful but controlled contrast: sticker accents, soft mascot/emoji-like moments, expressive chips, and rounded floating controls.
- Avoid overly corporate, clinical, gray-heavy, dark-slate, or safety-product aesthetics unless the PRD requires them.
- Keep trust and safety visible as product rules, but do not let them dominate the emotional first impression.

## iOS 26 Spacious Layout Preference

Use iOS 26 / Liquid Glass as a layout tendency for mobile screens:

- Content is the main layer; controls and navigation sit above it as a distinct functional layer.
- Give the screen more breathing room than older dense iOS layouts: generous safe-area padding, 16-24 px side margins, 12-20 px vertical rhythm, and clear section breaks.
- Use rounded, floating, touch-friendly controls that feel concentric with modern rounded device corners.
- Keep bottom navigation visually lightweight and content-aware; use translucency or floating surfaces only when legibility remains strong.
- Avoid cramped stacked cards, tiny chips, overfilled hero blocks, and navigation that steals too much vertical space.
- Keep primary actions at least 44 px tall, with enough hit area and no text collision.
- If using glass/translucency, preserve contrast and do not blur important content into illegibility.

Source anchors for the layout tendency:

- Apple Developer: Human Interface Guidelines / Materials — https://developer.apple.com/design/human-interface-guidelines/materials
- Apple Developer: Adopting Liquid Glass — https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass
- Apple Newsroom, 2025-06-09: Apple introduces a delightful and elegant new software design — https://www.apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/

## Icon System Is Required

Every style direction must define an icon system, not just say "rounded icons":

- Icon family: line, filled, duotone, sticker glyph, or mixed system.
- Stroke: weight, cap/join, corner radius, optical size.
- Grid and size: base grid, navigation icon size, in-card icon size, badge icon size.
- State behavior: default, active, pressed, disabled, unread/alert, locked/safety state.
- Required sets: Tab icons, primary actions, feature/category icons, empty-state icons, badge/sticker icons.
- Pairing rules: how icons sit with labels, chips, cards, avatars, illustration, and photos.
- Ban list: styles that conflict with the direction, such as generic outline packs, inconsistent emoji, thin enterprise icons, or copied app-store assets.

## Layered Rule Packs

Use rule packs as overlays, not as replacements for the selected visual direction:

- Base visual style: selected from user references, competitor evidence, or `assets/style-packs/`.
- Platform layer: `material-3-expressive` only when Android, cross-platform, or Material influence is appropriate.
- Feature layer: `ai-native-ui` only when AI, recommendation, generation, matching, or agentic flows are visible to users.
- Asset layer: `asset-style-generator` when icons, illustrations, photos, stickers, badges, 3D objects, or generated-image prompts need style rules.
- Texture layer: `tactile-human-warmth` is a real style pack and can be selected alone or blended with another base pack.
- Motion: only capture motion mood and handoff; do not generate a full motion system in this skill.

## Quality Gates

- Trend freshness is maintained with `references/trend-refresh.md`.
- Third-party asset references are checked with `references/asset-license-risk.md`.
- Visual directions must pass `references/accessibility-style-gate.md`.
- Final style direction output should pass `references/style-output-checklist.md`.
