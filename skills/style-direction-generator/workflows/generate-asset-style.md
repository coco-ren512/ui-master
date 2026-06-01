# Generate Asset Style Workflow

Use this workflow when the user asks for asset style, icon style, illustration style, photo style, sticker/badge style, generated image prompts, or when a style direction needs assets before page production.

## Inputs

- PRD or product summary.
- Selected visual direction / style pack.
- Rule overlays, if any.
- Reference images, screenshots, competitor links, or style packs.
- Asset types needed: icons, illustrations, stickers, badges, photos, 3D, generated images.
- Existing component library / Figma / Lanhu constraints.
- Brand, safety, copyright, and audience constraints.

## Steps

1. Read `assets/rule-packs/asset/asset-style-generator.md`.
2. Read `references/asset-license-risk.md`.
3. **Read `references/asset-image-gen-tool.md`**（生成插画 / 照片 / mood board / 装饰图时用的官方工具 images2 在 `/Users/coco/Downloads/index.html`；含模型选择、成本、尺寸、参考图、边界）。
4. Confirm the base visual style and reference evidence.
5. If icon style is needed, read the Icon Reference Sites section in `references/source-sites.md`.
6. Build an asset role map by screen and use case.
7. Define separate systems for icon, illustration, sticker/badge, photo, and generated/3D assets.
8. Create prompt anatomy and negative constraints for generated assets.
9. Define naming, export, and handoff rules.
10. 若用户需要真实生成图片：每条 prompt 末尾按 `asset-image-gen-tool.md` 的格式附「推荐模型 / 尺寸 / 参考图 / 负面约束」，用户在 `/Users/coco/Downloads/index.html` 跑出图，结果落到项目 `./assets/generated/<asset-type>/<name>.png`。**禁止把该工具用于 UI 设计层**（仅素材层）。

## Output

```markdown
# Asset Style Brief

## Reference Evidence

- Sources inspected:
- Transferable asset signals:
- Avoid copying:

## Asset License Risk

- Reference-only sources:
- Approved direct-use assets:
- Unknown / high-risk sources:
- Attribution or license checks needed:
- Replacement plan:

## Asset Role Map

| Asset type | Where used | Purpose | Priority | Notes |
| --- | --- | --- | --- | --- |

## Icon System

- Reference sources:
- Search terms:
- Family:
- Grid:
- Stroke / fill:
- Radius / cap / join:
- Sizes:
- States:
- Required icons:
- Pairing rules:
- Avoid:

## Illustration System

- Style:
- Subjects:
- Composition:
- Line / shape:
- Texture:
- Color:
- Usage:
- Avoid:

## Sticker / Badge System

- Style:
- Shapes:
- Colors:
- Required badges:
- Safety / age badges:
- Avoid:

## Photo Direction

- Subject:
- Casting / inclusivity:
- Setting:
- Lighting:
- Crop:
- Color grade:
- UI overlay treatment:
- Avoid:

## 3D / Generated Object Direction

- Applies:
- Material:
- Shape:
- Lighting:
- Camera:
- UI integration:
- Avoid:

## Prompt Guide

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

## Naming / Export Rules

- Naming:
- Sizes:
- Formats:
- Figma / component slots:

## Image Generation Runner（images2 工具对接）

每条 generated asset prompt 末尾按下列格式附：

```
推荐模型: gpt-image-2  # 或 nano-banana-pro 等，按 asset-image-gen-tool.md 选
推荐尺寸: 9:16 (720×1280)  # iOS hero 默认；列表插画/卡片按需选
参考图: <gold-ref-id 路径 / 或 None>
负面约束: no text, no UI chrome, no logos, no watermark
```

工具入口：`/Users/coco/Downloads/index.html`（详见 `references/asset-image-gen-tool.md`）。
工具仅用于素材层（插画/照片/mood/装饰图），**不用于 UI 设计层**。

## Handoff

- Required assets:
- Open questions:
- Next workflow:
```
