# Style Pack Selection Guide

Use this guide after reading `assets/style-packs/catalog.json` and before recommending a base visual pack. It keeps the expanded 36-pack library usable instead of turning it into a large flat list.

## Priority Tiers

P0 packs are default first-pass candidates for US/EU consumer mobile products:

- `airy-liquid-ios`: broad consumer apps needing modern iOS spaciousness and light floating controls.
- `bright-colorblock-creator`: creator tools, AI generation, templates, playful professional workflows.
- `photo-led-lifestyle`: lifestyle, discovery, marketplace, local/travel products with strong imagery.
- `social-spark-genz`: young social, interest pods, friend updates, reaction-heavy community.
- `friendly-learning-streak`: learning, exam prep, practice loops, habit streaks.
- `soft-ai-companion`: warm AI assistant, recommendation coach, learning/wellness companion.
- `glass-agent-command`: agentic workflows, command search, task orchestration.
- `bento-productivity`: workspace, personal productivity, team dashboard, modular home.
- `sunny-metrics-wellness`: wellness, nutrition, movement, daily metrics.
- `capsule-camera-social`: camera-first UGC, photo diary, capture/check-in.

P1 packs are strong secondary or domain-specific candidates:

- `developer-dark-precision`: devtools, AI coding, technical dashboards.
- `dark-cinematic-creator`: video, music, media creator tools.
- `trust-fintech-clean`: payment, wallet, subscription, insurance.
- `calm-paper-workspace`: notes, reading, calendar, personal organization.
- `expressive-shape-system`: cross-platform or Material-influenced consumer utilities.
- `editorial-discovery-mobile`: content, knowledge, topic discovery.
- `premium-monochrome-lifestyle`: premium retail, sports, hardware, memberships.
- `warm-commerce-cafe`: local commerce, retail rewards, food/drink membership.
- `data-rich-progress`: progress reports, health/learning analytics, operational metrics.
- `handmade-collage-social`: UGC, interest communities, collage/social mood.

P2 packs are specialized backups:

- `neo-brutalist-youth`: campaign, event, music drop, high-energy short flows.
- `retro-pixel-play`: gamified tasks, collectibles, reward loops.
- `cosmic-ai-futurist`: AI lab, science, exploration, experimental creation.
- `calm-clinical-human`: medical, certification, health safety, records.
- `bright-safety-utility`: account safety, verification, permissions, community safety.
- `festival-gradient-energy`: launch, limited-time campaign, membership growth.

## Reference Anchor Packs

The original user-provided and web-scouted packs are not P0/P1/P2 defaults. Treat them as evidence anchors when the user's reference images or PRD strongly match them:

- `pastel-ai-learning`, `fresh-lime-wellness`, `soft-mascot-coach`, `neo-pop-utility`, `dark-neon-entertainment`, `floating-capsule-navigation`
- `calm-pastel-selfcare`, `structured-edtech-mobile`, `dark-performance-training`
- `tactile-human-warmth` is both an anchor and an optional base style when warmth/tactility is the main product feel.

Use anchor packs to sharpen details, icon language, asset mood, and palette intensity. Do not let an anchor override product fit, trust, accessibility, or the P0/P1 shortlist without explaining why.

## Product-to-Pack Shortlist

For each project, shortlist 3 packs before scoring:

- Young social / interest pods: `social-spark-genz`, `handmade-collage-social`, `tactile-human-warmth`.
- AI companion / coach: `soft-ai-companion`, `pastel-ai-learning`, `tactile-human-warmth`.
- AI agent / workflow: `glass-agent-command`, `developer-dark-precision`, `bento-productivity`.
- Wellness / nutrition: `sunny-metrics-wellness`, `fresh-lime-wellness`, `calm-pastel-selfcare`.
- Learning / exam prep: `friendly-learning-streak`, `structured-edtech-mobile`, `pastel-ai-learning`.
- Photo / discovery / lifestyle: `photo-led-lifestyle`, `airy-liquid-ios`, `editorial-discovery-mobile`.
- Camera / UGC capture: `capsule-camera-social`, `social-spark-genz`, `photo-led-lifestyle`.
- Productivity / workspace: `bento-productivity`, `calm-paper-workspace`, `airy-liquid-ios`.
- Fintech / subscription / payment: `trust-fintech-clean`, `airy-liquid-ios`, `bright-safety-utility`.
- Clinical / certification / safety: `calm-clinical-human`, `bright-safety-utility`, `trust-fintech-clean`.
- Premium retail / hardware / sport: `premium-monochrome-lifestyle`, `photo-led-lifestyle`, `dark-performance-training`.
- Creator media: `dark-cinematic-creator`, `bright-colorblock-creator`, `festival-gradient-energy`.

## Blend Patterns

- Young + safe: `social-spark-genz` 70% + `bright-safety-utility` 30%.
- Young + tactile: `social-spark-genz` 70% + `tactile-human-warmth` 30%.
- AI + warm: `soft-ai-companion` 75% + `tactile-human-warmth` 25%.
- AI + command: `glass-agent-command` 75% + `developer-dark-precision` 25%.
- Lifestyle + editorial: `photo-led-lifestyle` 75% + `editorial-discovery-mobile` 25%.
- Wellness + data: `sunny-metrics-wellness` 70% + `data-rich-progress` 30%.
- Clinical + human warmth: `calm-clinical-human` 80% + `tactile-human-warmth` 20%, only if trust stays clear.

Never blend more than two base packs for production direction. Rule packs do not count as base packs.

## Hard Rejections

- Do not use `neo-brutalist-youth`, `retro-pixel-play`, or `festival-gradient-energy` as a whole-app style unless the product is campaign-like or intentionally playful.
- Do not use dark packs for medical, finance, safety, or broad consumer onboarding unless there is strong reference evidence and contrast passes.
- Do not pick a pack from palette alone. Use mood, layout, component grammar, asset language, product trust, and accessibility.
- If the pack's icon system cannot cover Tab, actions, categories, states, badge/sticker, and empty states, mark it as needing asset work before page design.

## Output Requirement

When recommending a pack, include:

- Shortlisted packs:
- Why rejected:
- Selected primary pack:
- Optional secondary pack:
- Priority tier:
- Score:
- Icon system fit:
- Icon visual rules used:
- Component mini preview:
- Product adaptation examples:
- Asset system fit:
- Trust/accessibility fit:
- Next workflow:
