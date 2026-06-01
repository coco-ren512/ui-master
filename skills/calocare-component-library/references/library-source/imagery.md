# Imagery

## Food Photos

Food imagery is an important part of CaloCare. Use real, bright, appetizing photos. Avoid vague stock atmosphere.

## Photo Types

### Food Thumbnail

- Size: `44-48px` in search/home rows.
- Larger meal plan thumbnails: about `72px`.
- Radius: `8-12px`.
- Crop: square, food centered, visible texture.
- Background: clean plate/table, high contrast.

### Full-Bleed Hero

Used by:

- AI scan detail.
- Subscription carousel.
- Food recognition result.

Rules:

- Image should reveal the actual food.
- Avoid dark blur overlays unless text readability requires it.
- Crop should support overlay labels/detection markers.
- UI overlays should sit above image with clear contrast.

### Product Mockup Image

Used by Widget onboarding.

Rules:

- Device image should be crisp.
- Screen content inside device should match current product UI.
- Do not substitute generic phone screenshots.

## Photo Color Direction

Preferred:

- Fresh greens.
- Warm breakfast foods.
- White plates.
- Natural daylight.
- Moderate saturation.

Avoid:

- Dark restaurant photos.
- Heavy filters.
- Purely decorative food backgrounds.
- Crops where food is unrecognizable.

## Image Asset Handling

When implementing a Lanhu screen:

1. Download original Lanhu image/slice if present.
2. Store in project asset directory.
3. Use local paths, not Lanhu CDN URLs.
4. Preserve aspect ratio.
5. If no cut image exists, use a real food photo with matching crop, not an abstract placeholder.

