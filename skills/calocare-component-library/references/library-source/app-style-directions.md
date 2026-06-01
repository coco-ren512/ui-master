# App Style Directions

This file is the CaloCare app-style direction picker. It follows the open-design idea of selecting a visual direction before generating or implementing screens.

Reference sources checked on `2026-05-12`:

- Apple China Health & Fitness free chart: Huawei Health, Mi Fitness, Keep, Boohee, StressWatch, OKOK, etc.
- Apple US Health & Fitness free chart: Cal AI, MyFitnessPal, Cronometer, AI Calorie Tracker, Fig, MenuFit, etc.
- Qimai app pages for related calorie/nutrition apps such as Eato, MyFitnessPal, and Calo.

These references are used as category signals only. Do not copy any competitor's exact layouts, colors, icons, screenshots, or brand elements.

## Selection Workflow

1. Identify the new page type and country/market target.
2. Pick one primary direction below.
3. Optionally pick one secondary accent direction.
4. Pick a matching icon direction from `icon-style-directions.md`.
5. Keep CaloCare core tokens: green `#05B100`, dark CTA `#253241`, app background `#F2FBF5`.
6. Do not mix more than two app directions in one screen.

## Direction A: China Head Health Cards

Inspired by:

- Keep-style fitness coaching.
- Boohee-style diet/weight management.
- OKOK-style body data management.

Best for:

- China-market onboarding.
- Weight management entry.
- Home summary modules.
- Body data and plan summaries.

Visual traits:

- Fresh white + pale green foundation.
- Friendly large cards.
- Progress rings, streak cards, health-score panels.
- Light coaching copy, not clinical copy.
- Rounded line icons mixed with small illustrated health badges.

Component choices:

- `cc-screen--app`
- `cc-card`
- `cc-macro`
- `cc-challenge-card`
- `cc-button--green`
- `Nutrition Data Glyph` or `Soft 3D Food Badge` icons.

Rules:

- Use green as trust/action color.
- Keep content card-based and scannable.
- Avoid overly dense macro tables on first-view home screens.
- Use real food thumbnails only when the content is meal-specific.

## Direction B: AI Scan Photo First

Inspired by:

- Cal AI / Calo / AI calorie scanner category.
- Eato-style AI image recognition and meal logging.

Best for:

- AI food scan.
- Barcode / camera flow.
- Food recognition result.
- Subscription hero that explains scan value.

Visual traits:

- Food photo is the first visual signal.
- Scan brackets, focus dots, food labels, result pills.
- Strong white cards over or below image.
- High-contrast CTA.
- Minimal decoration outside the recognition UI.

Component choices:

- `cc-photo-hero`
- `cc-scan-corner`
- `cc-food-row`
- `cc-macro`
- `cc-primary-button`
- `Scan Overlay UI` icons.

Rules:

- Use real-looking food imagery.
- Keep overlay UI precise and functional.
- Do not use cute cream badge avatars in scan result pages.
- Use nutrition colors for macro outputs.

## Direction C: Data-Dense Macro Tracker

Inspired by:

- MyFitnessPal-style daily diary and macro tracking.
- Cronometer-style nutrient precision.

Best for:

- Nutrition detail pages.
- Daily summary dashboards.
- Macro and micronutrient tracking.
- Advanced users who need comparison and targets.

Visual traits:

- Compact list density.
- More numbers visible per screen.
- Progress bars and charts.
- Blue/green semantic data accents.
- Less illustration, more hierarchy.

Component choices:

- `cc-card`
- `cc-macro`
- `cc-progress-line`
- `cc-food-row`
- `Utility Line System` icons.

Rules:

- Increase information density without reducing tap targets.
- Use calm data colors: blue, green, yellow, coral.
- Avoid decorative hero images.
- Use typography hierarchy to make dense data readable.

## Direction D: Lifestyle Coach Soft Premium

Inspired by:

- High-retention habit and wellness apps.
- Coach-led diet and health apps.

Best for:

- Motivation pages.
- Plan explanation.
- Empty states.
- Gentle upsell lead-ins.

Visual traits:

- Softer spacing.
- Warm cream / pale green support surfaces.
- Gentle food or habit illustration.
- Conversational copy.
- Subtle shadows and generous breathing room.

Component choices:

- `cc-empty-state`
- `cc-card`
- `cc-choice-card`
- `cc-primary-button`
- `Soft 3D Food Badge` or `CaloCare Cream Badge System` icons.

Rules:

- Use this when the page needs trust or reassurance.
- Avoid heavy gamification.
- Avoid dense tables.
- Illustrations should feel polished, not childlike.

## Direction E: Gamified Challenge Bright

Inspired by:

- Streak, challenge, badge, and self-improvement apps.
- Current CaloCare monthly challenge screens.

Best for:

- Challenges.
- Streaks.
- Goal commitment.
- Completion / celebration.
- Review prompts.

Visual traits:

- Green + orange + yellow accents.
- Badges, medals, trophies, rings.
- Progress bars and counters.
- Clear reward state.
- Dark navy CTA remains the anchor.

Component choices:

- `cc-challenge-card`
- `cc-progress-line`
- `cc-rating-card`
- `cc-primary-button`
- `Gamified Badge` icons.

Rules:

- Orange is an accent, not the global brand color.
- Use one hero badge/medal, not many competing decorations.
- Keep reward visuals refined and app-like.

## Direction F: Compact Conversion Fit

Inspired by:

- 375 x 667 small-screen variants.
- Subscription/onboarding flows that must fit more content.

Best for:

- Small-screen adaptation.
- Short onboarding.
- Paywall lead-in.
- Dense modal/picker pages.

Visual traits:

- Same brand tokens.
- Reduced vertical rhythm.
- Fewer decorative assets.
- CTA still large and reachable.
- More careful line breaks.

Component choices:

- `cc-screen` with legacy canvas.
- `cc-choice-card`
- `cc-progress`
- `cc-primary-button`
- `Utility Line System` icons.

Rules:

- Use only when target size requires it.
- Preserve the top progress/back row.
- Avoid tall illustrations.

## Direction Matrix

| Page Type | Preferred Direction | Backup Direction | Icon Direction |
| --- | --- | --- | --- |
| Startup question | China Head Health Cards | Lifestyle Coach Soft Premium | CaloCare Cream Badge System |
| Goal / body / habit choice | China Head Health Cards | Compact Conversion Fit | CaloCare Cream Badge System |
| Home summary | China Head Health Cards | Data-Dense Macro Tracker | Utility Line System |
| Meal plan | China Head Health Cards | Lifestyle Coach Soft Premium | Soft 3D Food Badge |
| Food search / quick log | Data-Dense Macro Tracker | AI Scan Photo First | Utility Line System |
| AI scan result | AI Scan Photo First | Data-Dense Macro Tracker | Scan Overlay UI |
| Nutrition detail | Data-Dense Macro Tracker | China Head Health Cards | Nutrition Data Glyph |
| Subscription hero | AI Scan Photo First | Lifestyle Coach Soft Premium | Scan Overlay UI |
| Empty state | Lifestyle Coach Soft Premium | China Head Health Cards | Soft 3D Food Badge |
| Challenge / streak | Gamified Challenge Bright | China Head Health Cards | Gamified Badge |
| Rating / review | Gamified Challenge Bright | Lifestyle Coach Soft Premium | CaloCare Cream Badge System |
| 375 x 667 adaptation | Compact Conversion Fit | China Head Health Cards | Utility Line System |
