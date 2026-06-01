# Accessibility Style Gate

This is a style-level gate. It does not replace full product accessibility testing, but it prevents a visual direction from being accepted when the style itself is likely to fail.

## Hard Reject

Reject or revise the direction when:

- Important text relies on pale color over pastel, gradient, glass, image, or texture.
- Active, disabled, warning, success, locked, or safety states differ only by color.
- Primary touch targets are visually designed below 44 px height or width.
- Mobile layout relies on tiny chips, dense stacked cards, or nested cards for primary tasks.
- Bottom navigation or floating controls cover important content.
- Safety, age, health, financial, or error information is made decorative or ambiguous.
- Texture, blur, glass, glow, or photo overlays reduce text or icon legibility.

## Style Checks

- Contrast: use ink/dark text on bright or pastel fills; avoid white text on pale colors.
- Text: headings can be expressive, but body and labels must stay readable.
- Touch: primary actions, tabs, and controls need comfortable mobile hit areas.
- Icon clarity: unfamiliar icons need labels; safety icons must be literal.
- Motion handoff: if motion is mentioned, include reduce-motion caution.
- Teen / youth products: playful style cannot hide reporting, blocking, age, or privacy states.

## Output

```markdown
## Accessibility Style Gate

- Contrast risk:
- Touch target risk:
- Text density risk:
- Color-only meaning risk:
- Safety clarity risk:
- Glass / blur / texture risk:
- Required revisions:
```
