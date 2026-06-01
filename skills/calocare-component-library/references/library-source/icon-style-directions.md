# Icon Style Directions

This file makes icon style selection explicit. The previous rough line / filled examples were not enough for future CaloCare pages. New icons should be treated as product assets, not placeholders, and the launch/home board from Lanhu should be read as a family system rather than a single cute icon style.

## Icon Production Workflow

1. Choose one icon family from this file.
2. Decide output type:
   - Simple utility icon: inline SVG.
   - App tab / action icon: SVG symbol or asset SVG.
   - Complex cream badge / food / body / emotion icon: use `gpt-image-2` concept generation, then clean up into SVG/PNG asset.
3. Keep one icon family per component group.
4. Export source and final assets separately.
5. Verify at `20px`, `24px`, `40px`, and `72px` where relevant.

## External Reference Sources

Use these as built-in reference directions before creating or refining icon assets:

- **Hugeicons reference**: use for premium rounded UI icons, consistent stroke weight, active/inactive tab states, toolbar actions, and duotone/solid state variants. CaloCare adaptation should keep rounded caps/joins, 24px viewbox discipline, and optical consistency.
- **Flaticon reference**: use for broad subject exploration across food, packaged goods, rewards, stickers, and animated/illustration-like directions. CaloCare adaptation must normalize mixed source styles into the cream badge, reward, or soft food systems.
- **Noun Project reference**: use for semantic clarity and universally readable silhouette exploration. CaloCare adaptation should add product warmth, color, and stroke refinement, because raw monochrome pictograms can feel too generic.
- **Iconfont reference**: use for Chinese product-team asset workflow, SVG symbol management, naming, grouping, and engineering handoff. It is an asset operations reference more than a visual style reference.

License rule:

- External sites are reference sources. Do not ship icons from these libraries unless licensing, attribution, and commercial permissions are explicitly handled.
- Prefer final CaloCare-owned SVG/PNG assets redrawn, generated, or cleaned into the project style.

Prompt preface for any gpt-image-2 icon generated from references:

```text
Use the provided reference source only for broad style cues and subject clarity.
Do not copy any third-party icon. Create a new CaloCare-owned icon that follows the CaloCare design system: rounded friendly geometry, clear mobile readability, CaloCare palette, and the selected icon family rules.
```

## Style 1: CaloCare Cream Badge System

This is the main style used by the uploaded launch sheet and the homepage concept icon sheet.

### Shared base rules

- Badge: perfect circle, warm cream `#FFF2D8`; no outer border by default in the current Lanhu screens.
- Content outline: thick black or near-black rounded stroke on the inner symbol, not on the base by default.
- Fill: flat, saturated, polished, not raw emoji.
- Background: transparent outside the circle.
- Detail count: one dominant symbol, plus only a few tiny accents.
- Readability target: must still be clear at `40px`.

### 1.1 Action / Motivation subfamily

Use for:

- Rocket.
- Thumbs-up.
- Trophy.
- Lightbulb.
- Upward chart.
- Heart hands / reward.

Prompt template:

```text
Create one CaloCare cream badge icon for a mobile nutrition app.
Subject: [rocket / thumbs-up / trophy / lightbulb / upward progress chart / heart hands].
Style: cream circle base without outer border, inner object with thick black rounded outline, flat warm fills, premium MBE-like object icon, friendly and polished, transparent background outside the circle.
Composition: one dominant object, 60-70% of the badge, 1-3 tiny accent marks only, readable at 40px.
Palette: #FFF2D8 badge, #111111 outline, #05B100, #FF7109, #FFBA00, #5BB9EC, #FF8E72.
Avoid: text, emoji, photorealism, 3D rendering, brand logos, thin strokes, busy background.
```

### 1.2 Emotion / Face subfamily

Use for:

- Happy.
- Thinking.
- Tired.
- Sleepy.
- Neutral / unsure.
- Proud.

Prompt template:

```text
Create one CaloCare cream badge emotion icon for a nutrition coaching app.
Subject: [happy face / thinking face / tired face / sleepy face / unsure face / proud face].
Style: cream circle base without outer border, custom illustrated yellow face with thick black rounded outline, flat vector-like fills, friendly premium MBE style, transparent background outside the badge.
Expression: simple eyes, brows, and mouth; one optional small cue such as blush, sleep moon, sweat, or question mark.
Palette: #FFF2D8, #111111, #FFBA00, #FF8E72, #5BB9EC.
Avoid: default emoji style, text, realistic skin, excessive facial details, gradients, scary expressions.
```

### 1.3 Food Object subfamily

Use for:

- Donut.
- Burger.
- Chicken leg.
- Steak.
- Noodle bowl.
- Rice bowl.
- Egg.
- Cheese.
- Bread.
- Chocolate.
- Fruit.
- Vegetable.
- Wheat.

Prompt template:

```text
Create one CaloCare cream badge food icon for a nutrition app.
Subject: [donut / burger / chicken leg / steak / noodle bowl / rice bowl / egg / cheese / bread / chocolate bar / fruit trio / vegetable bundle / wheat].
Style: cream circle base without outer border, inner food object with thick black rounded outline, flat saturated fills, custom MBE-inspired food object, transparent background outside the badge.
Composition: one clear food silhouette or a compact 2-3 item cluster, 60-70% badge coverage, readable at 40px, no brand labels.
Palette: #FFF2D8, #111111, #05B100, #FF7109, #FFBA00, #FF8E72, #FFFFFF.
Avoid: realistic food photo, tiny garnish overload, text labels, brand packaging, 3D clay, messy shadows.
```

### 1.4 Packaged Food / Snack subfamily

Use for:

- Soda can.
- Snack bag.
- Fries carton.
- Milk carton.
- Salt shaker.
- Chocolate wrapper.
- Chips bag.

Prompt template:

```text
Create one CaloCare cream badge packaged food icon for a calorie tracking app.
Subject: [generic soda can / snack bag / fries carton / milk carton / salt shaker / chocolate wrapper / chips bag].
Style: cream circle base without outer border, inner package object with thick black rounded outline, flat bright package colors, no readable brand name, no text, transparent background outside the badge.
Composition: one package object, front-facing or slight 3/4 angle, large simple label blocks, readable at 40px.
Palette: #FFF2D8, #111111, #FF5B4F, #5BB9EC, #FFBA00, #05B100, #FFFFFF.
Avoid: real brands, small nutrition text, barcode detail, photoreal packaging, glossy 3D.
```

### 1.5 Body / Health / Warning subfamily

Use for:

- Torso / abdomen.
- Muscle arm.
- Heart.
- Blood drop.
- Bathroom scale.
- Warning triangle.
- No-entry / restriction symbol.

Prompt template:

```text
Create one CaloCare cream badge health icon for a nutrition and body-goal app.
Subject: [torso / abdomen / muscle arm / heart / blood drop / bathroom scale / warning triangle / no-entry restriction symbol].
Style: cream circle base without outer border, inner health symbol with thick black rounded outline, flat clean fills, friendly health-app illustration, transparent background outside the badge.
Composition: one simplified health symbol, no gore, no clinical realism, readable at 40px.
Palette: #FFF2D8, #111111, #FF8E72, #FF5B4F, #FFBA00, #5BB9EC, #FFFFFF.
Avoid: medical horror, realistic anatomy, tiny labels, text, sharp dangerous style, 3D rendering.
```

### 1.6 Profile / Identity subfamily

Use for:

- Male avatar.
- Female avatar.
- Neutral avatar.
- Friendly flower identity symbol.

Prompt template:

```text
Create one CaloCare cream badge profile icon for a mobile onboarding flow.
Subject: [male avatar / female avatar / neutral avatar / friendly flower identity symbol].
Style: cream circle base without outer border, inner bust or symbolic profile with thick black rounded outline, flat warm fills, friendly and inclusive, transparent background outside the badge.
Composition: centered portrait or symbol, clean hair / clothing shape, readable at 40px.
Palette: #FFF2D8, #111111, #5BB9EC, #FF8E72, #FFBA00, #05B100.
Avoid: stereotypes, realistic portrait, detailed facial features, text, emoji, brand mascot.
```

### 1.7 Meal / Data / Checklist subfamily

Use for:

- Plate with fork and knife.
- Checklist.
- Pie chart.
- Open nutrition book.
- Balance scale.
- Meal cycle arrows.

Prompt template:

```text
Create one CaloCare cream badge meal-data icon for a nutrition app.
Subject: [plate with fork and knife / checklist / pie chart / open nutrition book / balance scale / meal cycle arrows].
Style: cream circle base without outer border, inner data symbol with thick black rounded outline, flat warm fills, simple app-friendly data symbol, transparent background outside the badge.
Composition: one readable symbol, 2-4 color segments maximum for charts, no text or numbers.
Palette: #FFF2D8, #111111, #05B100, #FFBA00, #5BB9EC, #FF7109, #FFFFFF.
Avoid: tiny labels, spreadsheet detail, photoreal objects, complex dashboard charts, 3D.
```

## Style 2: Utility Line System

Use for:

- Search.
- Camera.
- Barcode.
- Microphone.
- Copy.
- Back / next.
- Tab inactive / active icons.
- Quick log, close, filter, bookmark, calendar, plus, check.

Visual traits:

- Rounded `2.4-2.8px` stroke.
- Simple interior fill accent for active state.
- Two-tone option: dark stroke + pale green fill, or gray stroke + no fill.
- More refined than plain outline, but still app-functional.

Rules:

- Back arrow remains `22 x 22`.
- Tab icons share baseline and optical weight.
- Active icon may use green fill plus dark / green stroke.
- Avoid mixing sharp Material icons with rounded badge icons in the same component.

## Style 3: Soft 3D Food Badge

Use for:

- Food category icons.
- Meal plan modules.
- Empty states.
- Friendly food thumbnails when no photo is available.

Visual traits:

- Soft rounded 3D / clay object.
- Simple food object: egg, avocado, salad bowl, chicken, rice, water.
- Subtle shadow and highlight.
- Placed on a pale green or cream circular / squircle base.
- Not photorealistic, not childish.

gpt-image-2 prompt template:

```text
Create a refined soft 3D food badge icon for a premium calorie tracking app.
Subject: [egg breakfast / salad bowl / avocado toast / protein bowl].
Style: soft clay 3D, rounded forms, subtle studio lighting, clean pale green circular base, no text, no emoji, transparent background, consistent isometric front angle.
Palette: CaloCare green #05B100, cream #FFF2D8, warm yellow #FFBA00, orange #FF7109, white ceramic.
Output: single centered app icon asset, readable at 44px and 72px.
```

## Style 4: Nutrition Data Glyph

Use for:

- Macro rows.
- Nutrient charts.
- Detail analytics.
- Scientific / advanced tracker pages.

Visual traits:

- Rounded square or circle badge.
- Semantic color fill.
- White inner glyph.
- Optional tiny chart mark or molecule / leaf / bolt / fork detail.

Semantic mapping:

- Protein: blue `#5BB9EC`
- Carbs: yellow `#FFC25A`
- Fat: coral / red `#FF5B4F`
- Fiber / greens: green `#05B100`
- Water: blue soft

Rules:

- Keep glyphs simple and legible at `18px`.
- Do not use random food emoji.
- Avoid overly decorative 3D in dense data rows.

## Style 5: Gamified Badge

Use for:

- Monthly challenge.
- Streaks.
- Rewards.
- Achievement cards.
- Review / motivation moments.

Visual traits:

- Shield, medal, laurel, ribbon, or coin base.
- Slight dimensionality.
- Green / yellow / orange positive palette.
- Single large number or symbol can be part of the badge.
- Works at `64-96px`.

gpt-image-2 prompt template:

```text
Create a polished mobile app achievement badge for a nutrition challenge.
Subject: [10-day protein goal / 7-day logging streak / January challenge].
Style: premium gamified badge, soft dimensional vector-like rendering, green shield base, yellow-orange highlights, subtle bevel, no background, no brand text, clean readable center symbol.
Palette: #05B100, #B8F66A, #FFBA00, #FF7109, #FFFFFF, #253241.
Output: single centered badge icon, transparent background, app-store quality.
```

## Style 6: Scan Overlay UI

Use for:

- AI scan hero.
- Camera recognition.
- Subscription scan value proposition.

Visual traits:

- White / green scan brackets.
- Floating food labels.
- Small detection dots.
- Translucent cards.
- Works over real food photography.

Rules:

- This is not a decorative icon family; it is functional UI.
- Overlay must remain readable on photo.
- Use only with image-first screens.

## Style 7: Editorial Spot Illustration

Use for:

- Empty states.
- Plan explanation.
- Education cards.
- Lifestyle coaching moments.

Visual traits:

- Larger than icons: `120-220px`.
- Flat + subtle depth.
- Minimal scene: plate, calendar, fork, leaf, progress, coach.
- Uses CaloCare green, cream, yellow, orange.
- More refined than cream badge choice icons.

gpt-image-2 prompt template:

```text
Create a premium editorial spot illustration for a mobile nutrition app.
Scene: [empty meal log / weekly plan / healthy habit / food search no result].
Style: clean vector-like illustration with subtle depth, rounded friendly shapes, no text, no emoji, transparent background, generous whitespace, health-focused and polished.
Palette: #05B100, #F2FBF5, #FFF2D8, #FFBA00, #FF7109, #253241.
Output: centered illustration, suitable for 160px mobile empty state.
```

## Recommended Pairings

| App Direction | Icon Direction |
| --- | --- |
| China Head Health Cards | CaloCare Cream Badge System + Utility Line System |
| AI Scan Photo First | Scan Overlay UI + Soft 3D Food Badge |
| Data-Dense Macro Tracker | Utility Line System + Nutrition Data Glyph |
| Lifestyle Coach Soft Premium | Editorial Spot Illustration + Soft 3D Food Badge |
| Gamified Challenge Bright | Gamified Badge + filled success glyphs |
| Compact Conversion Fit | Utility Line System + CaloCare Cream Badge System |
