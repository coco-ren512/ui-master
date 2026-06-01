# Icons

This file is the detailed icon taxonomy for the CaloCare Lanhu project. It is based on the uploaded launch/home icon board, the local Lanhu reference screens, and the component-library files. The main finding is that the icons are not one broad "MBE style"; they are a layered system with cream badge icons, colored action tiles, semantic data glyphs, utility line icons, and larger flat/reward icons.

## Lanhu Icon Observations

Representative screens checked:

- `048_启动性别选择.png`: gender / identity icons use a warm cream circular base. The base is a flat fill; the visual weight comes from black outlines on the inner avatar / flower symbol.
- `046_选择饭数.png` and `047_选择做饭情况.png`: meal and cooking choices reuse the same cream circular base, with food / book / face symbols made from thick black outline + flat warm fills.
- `087_首页.png`: meal section icons use pale circular bases and simpler sun / meal line-fill symbols. Top nav, copy, chevron, tab, and add states use utility line icons.
- `075_搜索页1.png`: quick-entry icons sit on rounded square color tiles. The tile itself is a flat color surface; the icon is black / dark line or filled symbol.
- `088_AI扫描食物详情.png`: macro icons are semantic rounded-square badges with white glyphs; photo overlay uses white/green UI symbols.
- `150_营养素.png`: nutrient rows use small semantic color squares plus white glyphs and matching progress bars.
- `166_月度挑战.png` and `206_Progress页面.png`: reward / streak assets use larger flat filled icons, badges, and medals. They are not cream badge icons and should not be forced into the choice-icon system.

Key conclusion:

- The cream circle is the **base surface**. It may remain borderless in production because that is what the Lanhu screens show.
- The thick black outline belongs mainly to the **inner content shape**: avatar, food, plate, face, package, or body symbol.
- If a future generated asset needs stronger separation, use an optional outer badge outline variant; do not apply it automatically to every existing cream badge.

## 0. Selection Flow

1. Decide screen role:
   - Startup / onboarding / choice pages: use `CaloCare Cream Badge`.
   - Home concept modules and friendly summary cards: use `CaloCare Cream Badge` or `Nutrition Data Glyph`.
   - Navigation, search, scan, add, tab, and row actions: use `Utility Line`.
   - Challenge, streak, reward, and rating moments: use `Reward Badge`.
   - Camera recognition and subscription scan hero: use `Scan Overlay UI`.
2. Pick the subject family below.
3. Pick output type:
   - Simple UI action: SVG.
   - Complex cream badge / food / body / emotion icon: generate concept with `gpt-image-2`, then clean into SVG/PNG.
4. Verify the result at `20px`, `24px`, `40px`, `56px`, and `72px`.

## 0.1 External Icon Reference Sources

These sites are built into the CaloCare icon workflow as **style and operations references**, not as direct asset sources. Do not copy or ship third-party icons unless the final asset license, attribution, and commercial use rights are checked and recorded.

| Source | What to learn | CaloCare mapping | Use boundary |
| --- | --- | --- | --- |
| Hugeicons | Premium UI icon polish, large consistent families, rounded stroke, twotone / duotone / solid variants, dev handoff formats. | Best reference for `Utility Line System`, tab icons, toolbar icons, photo overlay actions, and refined empty-state action icons. | Use for stroke rhythm and state variants. Do not mix sharp and rounded sets in one screen. |
| Flaticon | Very broad visual search, icon packs, stickers, animated icons, editable formats, UI icon style ranges such as thin / regular / bold / solid. | Good for subject discovery: food categories, packaged food, meal objects, reward shapes, illustration direction. | Use only as moodboard and subject taxonomy unless license is cleared. Avoid importing random mixed-author sets directly. |
| Noun Project | Universal semantic symbols, black/monochrome pictograms, accessibility and inclusive concept search. | Useful for simplifying concepts before adapting them into CaloCare cream badge, data glyph, or utility line forms. | Treat as ideation for silhouette clarity. Raw Noun icons are often too plain for CaloCare final UI without restyling. |
| Iconfont | China product-team asset operations: icon project management, SVG symbol / font class workflows, naming, asset grouping. | Reference for internal icon library workflow, naming, export, and engineering handoff. | Do not use as a visual style by itself; use it to organize final CaloCare-owned SVG assets. |

### Reference Selection Rules

- Start with the **CaloCare family** first, then choose a reference source to refine it.
- Use Hugeicons when the problem is UI action quality: back, search, scan, copy, edit, tab, filter, close, calendar.
- Use Flaticon when the problem is subject breadth: food, snack, body, lifestyle, achievement, subscription hero sticker concepts.
- Use Noun Project when the problem is semantic clarity: warning, restriction, accessibility, body state, generic nutrition concept.
- Use Iconfont when the problem is asset governance: naming, symbol export, team library, code handoff.
- Never mix downloaded icons from different sources in one component family. Redraw or regenerate into one CaloCare-owned style.

### CaloCare Adaptation Pipeline

1. Search reference source for subject and silhouette.
2. Pick one CaloCare target family: `Cream Badge`, `Utility Line`, `Nutrition Data Glyph`, `Reward Badge`, `Scan Overlay`.
3. Rewrite the asset into CaloCare rules: palette, radius, stroke, base shape, and detail level.
4. If complex, generate a concept with `gpt-image-2`; if simple, draw SVG directly.
5. Store final source in the CaloCare icon system with a project name, not the reference source name.
6. Check at target sizes and document status in `component-inventory.md` when the icon belongs to a reusable component.

## 1. CaloCare Cream Badge Icon System

This is the primary system shown in the uploaded board. It covers startup icons and the richer home-page concept icons.

## Icon Style Parameter Matrix

| System | Base / container | Base outline | Content outline | Content shape | Fill / flat colors | Corner / radius | Use |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cream badge icon | `40-56px` cream circle `#FFF2D8` | Default none; optional `1-2px #111111` only for large standalone assets | `#111111`, rounded cap/join, about `2.4-3px` at `40-56px` display | Avatar, face, food, body, package, plate, chart | Warm flat fills: yellow, orange, blue, green, coral, white | Circle `50%`; inner shape corners rounded | Startup choices, cooking/meal choices, friendly home highlights |
| Home meal icon | `40-48px` pale circle, often cream / pale green | None | `2.4-3px`, dark or orange/green | Sun, horizon, breakfast/dinner line-fill symbol | Orange / green active meal cues | Circle `50%` | Breakfast / Lunch / Dinner headers |
| Search action tile icon | `82 x 90px` rounded square tile | None | `2.6px`, dark `#202020` | Camera, barcode, mic, quick log | Tile fills: lavender, mint, cream yellow, pale blue | Tile `11px`; icon strokes round | Scan Food, Barcode Scan, Say Food, Quick Log |
| Utility line icon | No fixed base, optional pale circle for add/next | None | Default `2.25px`, rounded cap/join | Back, search, copy, chevron, camera, tab, settings | Dark `#253241`, muted `#C9C9C9`, active green `#05B100`, white on filled controls | SVG line; no inner fill except active state | Navigation, tab bar, row actions, copy, add, close |
| Semantic data glyph | `18-32px` rounded square / pill | None | Usually none; glyph is white fill | Protein, carbs, fat, fiber, water, macro chart | Blue, yellow, red/coral, green + white glyph | Radius `5-10px` depending size | Macro rows, nutrients, AI detail facts |
| Flat hero icon | No cream base; standalone filled silhouette | None or very subtle internal edge | Usually none; optional small highlight shapes | Flame, badge, streak, trophy, medal | Orange/yellow for streak, green/lime for badge, white highlights | Large rounded silhouette | Encouragement, streak, challenge, progress |
| Reward badge | Shield / medal / hex badge | Soft light rim or dark green-gray rim when needed | Optional internal line, not heavy black | Number, laurel, shield, medal layers | Green, lime, yellow, white, gray rim | Custom badge geometry | Monthly challenge, badges earned, premium rewards |
| Scan overlay UI | Transparent over photo | N/A | White / green `2.4-3px` UI stroke | Scan brackets, check, bookmark, delete, recognition labels | White, green, translucent dark/white | Circles / pills / overlay cards | AI scan, food verification, subscription scan hero |

### 1.1 Shared Base

| Property | Rule |
| --- | --- |
| Badge shape | Perfect circle. Do not use squircle for this family. |
| Badge color | Warm cream `#FFF2D8`; acceptable range `#FFF0D2` to `#FFF5E3`. |
| Source size | Generate at `256px` or `512px`; export app assets at `40px`, `56px`, `72px`, `96px`. |
| Inner symbol area | `60-70%` of badge diameter. Keep `14-20%` cream safe area around the symbol. |
| Base outline | Default none in current Lanhu choice icons. Optional outer ring: `#111111`, `1-2px` at `40-56px`, only when the icon is used as a standalone asset and needs stronger separation. |
| Content outline | Black or near-black `#111111`, rounded caps and joins. Around `2.4-3px` at `40-56px`, `6-8px` at `256px`, `12-16px` at `512px`. |
| Fill style | Flat, saturated, clean fills. No realistic texture, no heavy gradient, no glass / metal effect. |
| Shape corners | Inner filled blocks should use rounded corners: small food/package corners `4-8px`, avatar hair/body curves organic, chart segments rounded if simplified. |
| Detail level | 1 dominant silhouette + 1-3 small semantic details. The icon must still read at `40px`. |
| Shadow | Usually none. If needed, use only a very soft object shadow inside the symbol, never a dark badge shadow. |
| Background | Transparent outside the cream circle. No extra scene, no square tile, no text. |

### 1.2 Palette Rhythm

Use these colors as the first palette pass. Do not force every icon to use every color.

| Role | Color | Usage |
| --- | --- | --- |
| Badge base | `#FFF2D8` | Outer circle |
| Outline | `#111111` | Main stroke |
| Product green | `#05B100` | Positive health, vegetables, progress |
| Orange | `#FF7109` | Energy, cooking, warm food |
| Yellow | `#FFBA00` | Face, reward, egg, lightbulb |
| Blue | `#5BB9EC` | Water, scan, milk, cold object |
| Coral | `#FF8E72` | Skin, body, warm accents |
| Danger red | `#FF5B4F` | Warning, blood drop, restriction |
| Off-white | `#FFFFFF` / `#FFF8EC` | Plates, labels, eyes, inner gaps |

## 2. Cream Badge Subject Families

### 2.1 Action / Motivation

Observed in the board: rocket, thumbs-up, trophy, lightbulb, upward chart, heart-hands.

Use for:

- Startup motivation.
- Onboarding completion feedback.
- Home coaching cards.
- Positive goal / streak / achievement moments.

Construction:

- One large object centered in the cream circle.
- Use tiny spark marks only when they clarify action, for example around thumbs-up or lightbulb.
- Avoid complex scenes. A rocket is one rocket, not rocket + planet + trail + stars.

`gpt-image-2` prompt seed:

```text
Create one CaloCare cream badge icon for a mobile nutrition app.
Subject: [rocket / thumbs-up / trophy / lightbulb / upward progress chart / heart hands].
Style: cream circle base without outer border, inner object with thick black rounded outline, flat warm fills, premium MBE-like object icon, friendly and polished, transparent background outside the circle.
Composition: one dominant object, 60-70% of the badge, 1-3 tiny accent marks only, readable at 40px.
Palette: #FFF2D8 badge, #111111 outline, #05B100, #FF7109, #FFBA00, #5BB9EC, #FF8E72.
Avoid: text, emoji, photorealism, 3D rendering, brand logos, thin strokes, busy background.
```

### 2.2 Emotion / Face

Observed in the board: thinking face, happy face, tired face, sleepy face, skeptical / neutral face.

Use for:

- Startup mood choices.
- Feedback states.
- Friendly coaching moments.
- Rating / satisfaction modules.

Construction:

- Face is usually yellow with black outline.
- Expression must be readable from eyes + mouth + brow only.
- Add blush, sweat, sleep moon, or small question mark only when needed.
- Do not make the face look like a raw emoji; keep it as a custom illustrated asset.

`gpt-image-2` prompt seed:

```text
Create one CaloCare cream badge emotion icon for a nutrition coaching app.
Subject: [happy face / thinking face / tired face / sleepy face / unsure face / proud face].
Style: cream circle base without outer border, custom illustrated yellow face with thick black rounded outline, flat vector-like fills, friendly premium MBE style, transparent background outside the badge.
Expression: simple eyes, brows, and mouth; one optional small cue such as blush, sleep moon, sweat, or question mark.
Palette: #FFF2D8, #111111, #FFBA00, #FF8E72, #5BB9EC.
Avoid: default emoji style, text, realistic skin, excessive facial details, gradients, scary expressions.
```

### 2.3 Food Object

Observed in the board: donut, burger, chicken leg, steak, noodle bowl, rice bowl, eggs, cheese, bread, chocolate, fruit, vegetables, wheat.

Use for:

- Food category.
- Meal preference.
- Diet habit choice.
- Friendly no-photo food placeholders.

Construction:

- Show one food or one compact food cluster.
- Ingredient identity must be stronger than decoration.
- For food clusters, limit to 2-3 objects, for example milk + apple, fruit trio, vegetable bundle.
- Food silhouette sits slightly lower than visual center when it needs weight, such as bowl, burger, or plate.

`gpt-image-2` prompt seed:

```text
Create one CaloCare cream badge food icon for a nutrition app.
Subject: [donut / burger / chicken leg / steak / noodle bowl / rice bowl / egg / cheese / bread / chocolate bar / fruit trio / vegetable bundle / wheat].
Style: cream circle base without outer border, inner food object with thick black rounded outline, flat saturated fills, custom MBE-inspired food object, transparent background outside the badge.
Composition: one clear food silhouette or a compact 2-3 item cluster, 60-70% badge coverage, readable at 40px, no brand labels.
Palette: #FFF2D8, #111111, #05B100, #FF7109, #FFBA00, #FF8E72, #FFFFFF.
Avoid: realistic food photo, tiny garnish overload, text labels, brand packaging, 3D clay, messy shadows.
```

### 2.4 Packaged Food / Snack

Observed in the board: soda can, snack bag, fries carton, milk carton, salt shaker, chocolate wrapper, packaged chips.

Use for:

- Processed food category.
- Grocery / barcode / packaged-food choices.
- Nutrition warnings related to packaged items.

Construction:

- Use simplified generic packaging, never a real brand.
- Use blocky label panels, stripes, or abstract waves instead of readable text.
- Add small bubble / sparkle marks sparingly for soda or snack energy.

`gpt-image-2` prompt seed:

```text
Create one CaloCare cream badge packaged food icon for a calorie tracking app.
Subject: [generic soda can / snack bag / fries carton / milk carton / salt shaker / chocolate wrapper / chips bag].
Style: cream circle base without outer border, inner package object with thick black rounded outline, flat bright package colors, no readable brand name, no text, transparent background outside the badge.
Composition: one package object, front-facing or slight 3/4 angle, large simple label blocks, readable at 40px.
Palette: #FFF2D8, #111111, #FF5B4F, #5BB9EC, #FFBA00, #05B100, #FFFFFF.
Avoid: real brands, small nutrition text, barcode detail, photoreal packaging, glossy 3D.
```

### 2.5 Body / Health / Warning

Observed in the board: torso, abdomen, muscle arm, heart, blood drop, scale, warning triangle, no-entry sign.

Use for:

- Body goal / body part selection.
- Health marker.
- Measurement and progress.
- Warning, caution, restriction, or medical-adjacent states.

Construction:

- Keep anatomy abstract and respectful.
- Avoid clinical realism, veins, organs with gore, or overly detailed body rendering.
- Warning and restriction icons can be stronger red/yellow but should still keep rounded friendly geometry.

`gpt-image-2` prompt seed:

```text
Create one CaloCare cream badge health icon for a nutrition and body-goal app.
Subject: [torso / abdomen / muscle arm / heart / blood drop / bathroom scale / warning triangle / no-entry restriction symbol].
Style: cream circle base without outer border, inner health symbol with thick black rounded outline, flat clean fills, friendly health-app illustration, transparent background outside the badge.
Composition: one simplified health symbol, no gore, no clinical realism, readable at 40px.
Palette: #FFF2D8, #111111, #FF8E72, #FF5B4F, #FFBA00, #5BB9EC, #FFFFFF.
Avoid: medical horror, realistic anatomy, tiny labels, text, sharp dangerous style, 3D rendering.
```

### 2.6 Profile / Identity

Observed in the board: male avatar, female avatar, flower-like neutral / friendly identity symbol.

Use for:

- Gender / identity choices.
- Profile setup.
- Persona, coach, or social proof avatar when a photo is not used.

Construction:

- Use bust/avatar silhouette with simple hair shape and one clothing color.
- Facial details stay minimal; no tiny eyes if not needed.
- For neutral identity, use a soft avatar, flower, or abstract friendly marker; do not use text labels inside the icon.

`gpt-image-2` prompt seed:

```text
Create one CaloCare cream badge profile icon for a mobile onboarding flow.
Subject: [male avatar / female avatar / neutral avatar / friendly flower identity symbol].
Style: cream circle base without outer border, inner bust or symbolic profile with thick black rounded outline, flat warm fills, friendly and inclusive, transparent background outside the badge.
Composition: centered portrait or symbol, clean hair/clothing shape, readable at 40px.
Palette: #FFF2D8, #111111, #5BB9EC, #FF8E72, #FFBA00, #05B100.
Avoid: stereotypes, realistic portrait, detailed facial features, text, emoji, brand mascot.
```

### 2.7 Meal / Data / Checklist

Observed in the board: plate with fork, checklist, pie chart, open book, balance scale, meal cycle mark.

Use for:

- Meal plan.
- Diary / logging.
- Nutrition education.
- Macro split and progress summaries.

Construction:

- Use the same cream badge base when the icon is illustrative.
- For dense list rows, switch to `Nutrition Data Glyph` instead of a detailed cream badge.
- Charts should have only 2-4 colored segments; no tiny axis labels.

`gpt-image-2` prompt seed:

```text
Create one CaloCare cream badge meal-data icon for a nutrition app.
Subject: [plate with fork and knife / checklist / pie chart / open nutrition book / balance scale / meal cycle arrows].
Style: cream circle base without outer border, inner data symbol with thick black rounded outline, flat warm fills, simple app-friendly data symbol, transparent background outside the badge.
Composition: one readable symbol, 2-4 color segments maximum for charts, no text or numbers.
Palette: #FFF2D8, #111111, #05B100, #FFBA00, #5BB9EC, #FF7109, #FFFFFF.
Avoid: tiny labels, spreadsheet detail, photoreal objects, complex dashboard charts, 3D.
```

## 3. Utility Line System

This is separate from the cream badge system. Use it for home actions and navigation.

Observed / expected icons:

- Back arrow.
- Search.
- Camera scan.
- Barcode.
- Microphone.
- Plus / add.
- Check / selected.
- Close.
- Copy.
- Bookmark / save.
- Calendar.
- Filter.
- Tab icons for calorie, meal, recipe, progress.

Rules:

- Build as SVG, not bitmap.
- Viewbox usually `24 x 24`; back arrow keeps a `22 x 22` visual box.
- Stroke `2.4-2.8px`, rounded caps and joins.
- Neutral color: `#253241` or `#333333`.
- Inactive tab: `#C9C9C9`.
- Active tab / add / confirm: `#05B100`.
- Do not stretch source assets. Preserve aspect ratio.
- Do not mix sharp Material-style corners with this rounded system.

State mapping:

| State | Container | Icon color |
| --- | --- | --- |
| Back / neutral nav | none | `#777777` or `#253241` |
| Search / scan / copy | none or pale tile | `#253241` |
| Add | pale green circle | `#05B100` |
| Selected | green circle | white glyph |
| Disabled | none or pale tile | `#C9C9C9` |
| Active tab | none | `#05B100` |

## 4. Nutrition Data Glyph

Use this in macro rows, nutrient cards, progress panels, and compact analytics.

Construction:

- Container: rounded square, circle, or tiny pill; `18-28px`.
- Fill: semantic color.
- Glyph: white, simple, high contrast.
- Stroke: usually no black outer stroke in dense data rows.
- Use a food / body glyph only if it clarifies the nutrient.

Semantic mapping:

| Nutrient / data | Color | Glyph idea |
| --- | --- | --- |
| Protein | Blue `#5BB9EC` | dumbbell, fish, egg, simple P |
| Carbs | Yellow `#FFC25A` | grain, bread, lightning |
| Fat | Coral/red `#FF5B4F` | droplet, avocado, oil |
| Fiber / greens | Green `#05B100` | leaf, vegetable |
| Water | Blue `#5BB9EC` | droplet |
| Progress | Green/orange/yellow | ring, bar, check |

## 5. Scan Overlay UI

Use only on camera, AI scan, barcode, or subscription hero screens.

Pieces:

- Scan corners or brackets.
- Focus dot.
- Floating food label.
- Recognition card / macro pill.
- White/green overlay on real food photo.

Rules:

- This is interface chrome, not a decorative icon family.
- Keep overlay functional and readable over food images.
- Do not use cream badge icons inside the active camera frame unless the design explicitly calls for a friendly empty state.

## 6. Reward Badge

Use for challenge, streak, achievement, and rating moments.

Construction:

- Base shape: medal, shield, ribbon, coin, trophy, laurel.
- May use light dimensional polish, but should still sit with the flat CaloCare system.
- Works larger than regular icons: `64-96px`.
- Green/yellow/orange should carry success; red is for caution only.

## 7. Do / Don't

Do:

- Keep the cream badge family consistent across startup and home highlight icons.
- Use the same black outline weight within a generated batch.
- Generate one icon per prompt unless producing a style exploration sheet.
- Keep every complex icon asset readable at `40px`.
- Save prompt, source image, cleaned asset, and export sizes together.

Don't:

- Use raw emoji as final production icons.
- Mix cream badge icons and utility line icons inside the same small control.
- Put text, brand logos, barcode digits, or product names inside generated icons.
- Generate photoreal food for icon slots; use real photos only for food thumbnails.
- Add decorative square tiles behind cream badge icons.

## 8. Asset Naming

Recommended names:

- `icon_badge_action_rocket_v1.png`
- `icon_badge_emotion_happy_v1.png`
- `icon_badge_food_donut_v1.png`
- `icon_badge_packaged_soda_v1.png`
- `icon_badge_health_scale_v1.png`
- `icon_badge_profile_female_v1.png`
- `icon_line_search.svg`
- `icon_glyph_macro_protein.svg`

Keep `_source` files for generated concepts and `_clean` files for production-ready cleaned assets when both exist.
