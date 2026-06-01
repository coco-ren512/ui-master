# Web Style Scouting Workflow

当用户要求“你自己去 Pinterest / Behance / Dribbble 搜索 App UI 并提炼审美”时使用。本流程用于拓展风格包库，不用于复制第三方作品。

## Sources

首选来源：

- Pinterest: moodboard / pattern discovery；若页面登录、403 或反爬，改用用户导出的截图或公开搜索摘要。
- Behance: project-level visual systems, branding, app case studies, richer style direction.
- Dribbble: shot-level UI trends, component treatments, navigation, cards, paywalls, dashboards.

## Search Queries

从宽到窄搜索：

- `app ui design mobile`
- `mobile app ui pastel`
- `app ui 3d mascot onboarding`
- `wellness app ui design`
- `dark mobile app ui music`
- `bottom navigation mobile app ui`
- 结合产品领域：`exam prep app ui`, `fitness app ui`, `learning app ui`, `nutrition app ui`

## Sampling Rules

- 每轮取样 12-30 条即可，优先覆盖不同风格。
- 记录来源 URL、搜索词、观察日期、标题或结果摘要。
- 不批量下载图片，不绕过登录/验证码/付费墙，不把第三方原图打进 skill。
- 只提炼视觉规律：palette、surface、shape、layout、component grammar、asset rules、risks。
- 与用户已给参考图对齐时，优先拓展相近风格；明显偏离的样本只作为备选或反向参考。
- 若是周期性趋势刷新，先读取 `references/trend-refresh.md` 或 `workflows/refresh-trend-library.md`。
- 所有第三方素材默认按 `references/asset-license-risk.md` 标记为 reference-only，除非用户证明授权。

## Clustering

按以下维度聚类：

- Light / pastel / soft
- Dark / neon / immersive
- Health / wellness / fitness
- Education / learning / course
- AI / companion / mascot
- Navigation / component pattern
- Premium / subscription / paywall

如果某一聚类已有 style pack：

- 更新或增强已有 pack 的 match signals / best for / risks。

如果出现 3 个以上稳定新信号：

- 新建 style pack，保存到 `assets/style-packs/packs/{slug}.md`。
- 更新 `assets/style-packs/catalog.json`。

## Output

每轮 web scouting 输出：

- Sources checked
- Access limitations
- Trend clusters
- Style packs added or updated
- Which packs are close to user taste
- Copyright / legality notes

## Handoff

后续用于真实产品时，必须再经过：

- PRD fit
- Target user / region fit
- Competitor fit
- Existing component library fit
- Accessibility gate
- Brand and copyright gate
