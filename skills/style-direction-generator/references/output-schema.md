# Output Schema

## Competitor Matrix

| App | Category | Useful flows | Visual tone | Asset style | Reuse | Avoid |
| --- | --- | --- | --- | --- | --- | --- |

## Style Direction Brief

```markdown
# Style Direction Brief

## Upstream Research Inheritance

- Source brief:
- Product stage inherited:
- Product positioning inherited:
- Target market inherited:
- Target users inherited:
- Core flows inherited:
- Trust requirements inherited:
- Existing constraints inherited:
- Style must not override:

## Product Reading

- Product stage:
- Product positioning:
- Target users:
- Core tasks:
- Trust requirements:

## Brand Foundation Snapshot

- Purpose:
- Promise:
- Personality:
- Positioning:
- Voice:

## User / Research Evidence

- Target segment:
- Context of use:
- Primary tasks:
- Pain points:
- Evidence confidence:

## Competitor Signals

- Interaction signals:
- Visual signals:
- Asset signals:
- Anti-patterns:

## Reference Evidence Gate

- Sources inspected:
- Built-in style packs considered:
- User image signals:
- Competitor / inspiration signals:
- Evidence confidence:
- Missing evidence:

## Competitor Matrix

| Reference | Use for | Evidence | Confidence | Reuse | Avoid |
| --- | --- | --- | --- | --- | --- |

## UI Inspiration Matrix

| Inspiration | Source | Visual signal | Component signal | Asset signal | Risk |
| --- | --- | --- | --- | --- | --- |

## Reference Image Anchor

- Image role:
- Extracted visual DNA:
- Transferable rules:
- Product-fit adjustments:
- Accessibility / legality risks:
- Keep / Adapt / Avoid:

## Style Pack Match

- Selected pack:
- Fit score / confidence:
- Matched signals:
- Product-fit adjustments:
- Keep / Adapt / Avoid:
- Icon visual rules used:
- Component mini preview:
- Product adaptation examples:
- Downstream use:

## Style Match Score

- Total score:
- Confidence:
- Hard gates passed / failed:
- Product / audience fit:
- Reference evidence fit:
- Interaction / layout fit:
- Asset system fit:
- Trust / accessibility fit:
- Component / implementation fit:
- Trend freshness / differentiation:

## Anti-pattern Gate

- Possible anti-pattern hits:
- Rejected anti-patterns:
- Why rejected:
- How the recommendation avoids them:

## Rule Pack Overlays

- Base visual pack:
- Platform layer:
- Feature layer:
- Texture / warmth layer:
- Asset layer:
- Adopt:
- Block:
- Reason:

## Direction Options

### Direction A

- Mood:
- Colors:
- Typography:
- Layout density:
- iOS 26 spacious layout translation:
- Components:
- Icons:
- Icon visual rules:
- Icon system coverage:
- Component mini preview:
- Product adaptation examples:
- Rule pack overlays:
- Match score:
- Anti-pattern risks:
- Illustrations:
- Photos:
- Motion mood / handoff only:
- Accessibility:
- Inclusion:
- Evidence confidence:
- Risk:

### Direction B

...

## Recommended Direction

- Why:
- What to keep:
- What to avoid:

## iOS 26 Layout Check

- Content-first hierarchy:
- Safe-area and margins:
- Spacing rhythm:
- Floating controls / navigation:
- Touch target comfort:
- Density risks:

## Icon System

- Reference sources:
- Search terms:
- Family:
- Stroke / fill:
- Grid and sizes:
- Tab icons:
- Functional icons:
- Badge / sticker icons:
- States:
- Pairing rules:
- Avoid:

## Asset Style System

- Asset role map:
- Icon asset rules:
- Illustration rules:
- Sticker / badge rules:
- Photo rules:
- 3D / generated object rules:
- Prompt guide:
- Negative constraints:
- Naming / export rules:
- Handoff target:

## Semantic Token Contract

- Core roles:
- Surface roles:
- Muted roles:
- Status roles:
- Structure roles:
- Chart roles:
- Navigation roles:
- Icon roles:
- Shape / effect roles:
- Typography role:

### Naming Convention（必须，下游 HTML 路径硬依赖）

所有 semantic token 必须按 CSS 变量命名约定输出，下游
`screen-design-generator` 的 0-1 HTML 路径（见 `screen-design-generator/references/html-draft-template.md`
"0-1 模式 _tokens.css 语义命名模板"）会直接消费这套命名：

| 角色组 | 必填 var 名 | 用途 |
|---|---|---|
| 品牌签名 | `--color-primary` | CTA / 主按钮 / 焦点 |
|  | `--color-primary-hover` | hover 态（降亮度 8-12%） |
|  | `--color-primary-soft` | pill bg / focus ring（primary 12-16% 透明） |
| 中性面 | `--color-bg` | 页面底色 |
|  | `--color-surface` | 卡片 / 浮层背景 |
|  | `--color-surface-alt` | 次级 surface |
|  | `--color-border` | 分隔线 / card border |
| 文本层级 | `--color-text-primary` | 标题 / 主数字 |
|  | `--color-text-secondary` | 副标 / 标签 |
|  | `--color-text-tertiary` | placeholder / disabled |
|  | `--color-text-on-primary` | primary 背景上的字 |
| 状态语义 | `--color-success` / `--color-warning` / `--color-danger` / `--color-info` | 功能不装饰 |
| 字体 | `--font` | 唯一文本字体 |
|  | `--font-display`（可选） | 大标题用 |
| 间距阶 | `--space-1` ~ `--space-9`（4/8 基数：4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 56） | 通用间距 |
| 圆角阶 | `--radius-sm` / `--radius-md` / `--radius-lg` / `--radius-xl` | 卡 / button / hero |
| 阴影 | `--shadow-card` / `--shadow-float`（可选 `--shadow-glow`） | 统一柔和分层 |

**0-1 模式硬要求**：上述带"必填"标记的 var 名**全部必须输出**，缺一项就 fail。

**迭代模式宽松**：从 `iteration-tokens.json` 转译，已有产品 LOCK 色保留原命名
（如 `--brand-primary` / `--brand-success`）；本约定主要为 0-1 模式服务。

## Preview Context Checks

- Mobile home / discovery:
- Detail or task flow:
- Empty / error / permission state:
- Data or progress module:
- Navigation / tab / floating action layer:

## Generation Planning Mode

- Mode:
- Why this mode:
- Extra questions needed before final page design:

## Accessibility Style Gate

- Contrast risk:
- Touch target risk:
- Text density risk:
- Color-only meaning risk:
- Safety clarity risk:
- Glass / blur / texture risk:
- Required revisions:

## Asset License Risk

- Reference-only sources:
- Approved direct-use assets:
- Unknown / high-risk sources:
- Attribution or license checks needed:
- Replacement plan:

## Style Acceptance

- Reference-first passed:
- Score passed:
- Anti-patterns rejected:
- Accessibility style gate passed:
- Asset license risk handled:
- Product-fit passed:
- Downstream workflow:

## AI Native UI Check

- AI entry point:
- Recommendation / generation explanation:
- User control actions:
- AI output states:
- Safety / uncertainty rules:
- Icon requirements:
- What not to AI-brand:

## Motion Handoff

- Motion mood:
- Should feel:
- Avoid:
- Next workflow:

## DESIGN.md Seed

- Visual Theme & Atmosphere:
- Rule Pack Overlays:
- Color Roles:
- Typography:
- Component Styling:
- Layout & Density:
- Icon System:
- Asset Style System:
- Do / Don't:

## Asset Prompt Direction

- Subject:
- Context:
- Action:
- Lighting:
- Camera / composition:
- Style / color grade:
- Brand fit:
- Negative constraints:

For full asset systems, continue with `workflows/generate-asset-style.md`.

## Handoff Gate

- Accepted direction:
- Files carried forward:
- Assumptions:
- Open questions:
- Acceptance criteria:
- Next workflow:
```
