# Output Schema

本 skill 固定输出 3 份 Markdown 文件到当前工作目录 `./research/`。

## product-research-brief.md

用途：给 `style-direction-generator`、`screen-design-generator` 和后续组件库流程读取。

结构：

1. YAML frontmatter：`project-id`、`stage`、`industry`、`evidence-grade`、`mode`、`created-at`、`market-context`。
2. 14 个 content 字段：按 `references/brief-schema.md` 顺序渲染。
3. 每个字段必须含 `value`、`evidence`、`confidence`。

## research-gaps.md

用途：给 PM 和下游说明哪些事实缺失、哪些推断需要确认。

结构：

1. Summary：模式、阶段、行业、是否可进入下游。
2. Hard Gates：定位、目标用户、关键场景。
3. Red Cards：健康 / 金融 / AI 工具行业信任要求警告。
4. Soft Gaps：其他字段缺口和影响。
5. Anti-patterns：触发的 PRD 反模式、等级、处置动作。
6. Interview Questions：按字段列出 3-5 个问题。
7. Review 2 Decision：补充 / 按假设跑 / 跳过 / 中止。

## competitor-quick-scan.md

用途：给 `style-direction-generator` 复用的产品层竞品快查。

结构：

1. Scope：行业、市场、竞品来源路径。
2. Competitors：3-5 个竞品。
3. 每个竞品记录：定位、目标用户、核心流程、信任做法、可借鉴点、不应复制点。
4. 不记录颜色、字体、视觉风格，不复制第三方截图或商标。

## 文件冲突规则

若目标文件已存在，必须询问用户：

- 覆盖
- 写到 `product-research-brief-v2.md` / 对应 v2 文件
- 中止

不允许静默覆盖。
