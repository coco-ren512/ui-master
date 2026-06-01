# Asset Style Generator

## Layer

- Type: asset / visual production rule pack
- Role: define reusable style rules for icons, illustrations, stickers, badges, photos, 3D objects, and generated-image prompts.
- Boundary: this pack creates asset direction and prompt guidance; final image generation belongs to image generation or design production workflows.

## Use When

- The style brief needs icon, illustration, sticker, photo, mascot, 3D, or AI image direction.
- The user asks to "补齐 icon 风格", "生成插图风格", "图片风格", "资产风格", "prompt", "喂图提炼资产风格".
- A product has multiple screens and needs consistent assets across onboarding, home, empty states, badges, tabs, and feature cards.
- The visual direction uses references, and assets must be translated without copying third-party work.

## Avoid When

- The user only wants the final `.figma` page and assets are already locked.
- The user asks for actual bitmap generation only; hand off to image generation after this pack defines style.
- The product domain forbids decorative imagery or requires only official/regulated visual assets.

## Required Inputs

- Product stage and target audience.
- Selected base style pack and rule overlays.
- Reference image / competitor evidence.
- Asset types needed: icon, illustration, sticker, badge, photo, 3D, mascot, generated image.
- Brand or safety restrictions.
- Output target: DESIGN.md, component library, Figma, prompt guide, or asset generation handoff.

## Icon Reference Sources

Use these sources for icon style observation, semantic coverage, and category planning. Do not copy source icons by default.

- Iconfont: https://www.iconfont.cn/
  - Useful for Chinese product icon categories, icon font/SVG workflows, industry function coverage.
  - For US/EU-facing products, extract only structure and semantic coverage unless the visual style fits.
- Hugeicons: https://hugeicons.com/icons
  - Useful for modern unified icon families, rounded/standard/sharp variants, stroke/solid/duotone/twotone/bulk styles.
  - Good source for defining consistent grid, stroke, style families, and implementation handoff.
- The Noun Project: https://thenounproject.com/icons/
  - Useful for broad semantic metaphors, inclusive symbols, education/public-interest icons, and hard-to-name concepts.
  - Use as meaning reference; check author/license before any direct use.
- Flaticon: https://www.flaticon.com/
  - Useful for interface icons, stickers, colorful icons, lifestyle categories, and badge/sticker trend observation.
  - If access is limited by login/403/region, use user-provided screenshots or exported references.

For each source, record search terms, style family, author or icon set when visible, source URL, observation date, transferable rules, and license risk.

## Output Structure

Every asset style brief should include:

- Asset role map:
- Icon system:
- Illustration system:
- Sticker / badge system:
- Photo direction:
- 3D / generated object direction:
- Prompt anatomy:
- Negative prompt / avoid list:
- Naming and export rules:
- Accessibility and safety rules:
- Copyright / originality guard:
- Handoff target:

## Asset Role Map

Define which asset types are needed and where they appear:

- Navigation icons: tab bar, top bar, primary actions.
- Functional icons: search, filter, add, save, share, edit, close, info, safety.
- Category icons: product-specific categories and interest tags.
- Status icons: active, locked, safe, warning, empty, success, error.
- Stickers / badges: social proof, achievements, mood, premium, safety, age-aware.
- Illustrations: onboarding, empty states, education, success, error, feature explainers.
- Photos: hero, profile, content card, lifestyle, product context.
- 3D / generated objects: mascot, companion object, product object, abstract support shapes.

## Icon System Rules

- Family: line, filled, duotone, sticker glyph, or mixed.
- Grid: 24 px base grid unless the component library requires otherwise.
- Stroke: 2.25-2.8 px for consumer mobile; 1.75-2.25 px for dense professional tools.
- Cap / join: rounded for young or friendly apps; square/technical only when the product tone requires it.
- Sizes: 24 px tab, 18-20 px chip, 28-32 px card action, 44-56 px empty-state icon tile.
- States: inactive, active, pressed, disabled, selected, unread, locked/safety, warning.
- Pairing: icon-only only for familiar actions; unfamiliar actions need labels.
- Avoid: mixed icon packs, random emoji, copied app icons, thin enterprise icons in playful products.

## Icon Source Evaluation

When checking icon websites, score each candidate style 1-5:

- Semantic fit: does the metaphor match the product action?
- Family consistency: are stroke, fill, corner, and optical sizes coherent?
- Coverage: does the style cover Tab, actions, statuses, categories, and badges?
- Youth / market fit: does it fit US/EU audience expectations and product age tone?
- Accessibility: can it stay readable at 18-24 px?
- License risk: can it be used commercially, or only as reference?

## Illustration System Rules

- Define illustration type: spot illustration, editorial scene, mascot, doodle, sticker, abstract object, 3D object.
- Keep proportions, lighting, line weight, texture, and camera angle consistent.
- Use original subjects and compositions; never recreate exact reference illustrations.
- Match complexity to screen density: onboarding can be richer; utility screens need smaller spot assets.
- Safety or error states should remain clear and respectful, not overly cute.

## Sticker / Badge Rules

- Use for lightweight emotion, status, achievements, age/safety cues, or social proof.
- Keep sticker shapes simple: circle, squircle, pill, stamp, small burst, tape label.
- Use 1-2 accent colors per screen; do not scatter stickers everywhere.
- Safety badges must be readable and literal.

## Photo Direction Rules

- Define subject, demographic fit, setting, lighting, crop, color grade, and UI overlay treatment.
- For US/EU young audiences, prefer natural light, candid composition, inclusive casting, and clean but not stock-like scenes.
- Avoid dark, blurred, overly cropped, generic stock, or brand-inconsistent photos when users need to inspect content.
- If using generated photos, specify realism level and negative constraints.

## 3D / Generated Object Rules

- Use only when the product tone can support it.
- Define material, shape language, lighting, camera, color, and relationship to UI.
- Avoid glossy generic AI objects unless the selected style pack explicitly calls for them.
- Mascots must be original and not derived from existing characters.

## Prompt Anatomy

Use this prompt structure for each generated asset:

- Asset type:
- Subject:
- Product context:
- Audience:
- Composition:
- Shape / material:
- Color palette:
- Lighting:
- Texture:
- Camera / perspective:
- UI integration:
- Brand fit:
- Negative constraints:

## Copyright / Originality Guard

- Do not copy third-party illustrations, mascots, icon sets, screenshots, trademarks, or exact photo compositions.
- Use references only to extract transferable rules.
- Store source links and observations, not protected source images, unless the user owns or explicitly provides rights.
- For generated assets, prefer original subjects, altered compositions, and product-specific details.

## Handoff Rules

- If going to component library: convert icon sizes, asset slots, badge rules, and naming into component tokens.
- If going to screen design: include which assets are required per screen and where placeholders should sit.
- If going to image generation: provide prompts, negative prompts, count, sizes, and export formats.
- If going to Figma: list frames/components/assets to create and naming conventions.
