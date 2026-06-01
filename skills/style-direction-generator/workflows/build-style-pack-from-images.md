# Build Style Pack From Images

当用户一次性提供很多参考图，或要求“你自己提炼、内置、以后还能复用”时使用。目标是把多张图归纳为一个或多个可复用 `style pack`，供后续 PRD、截图或页面设计方向匹配。

## 输入

- 多张参考图、截图、设计图、Moodboard 或图片目录。
- 可选：产品类型、目标地区、目标用户、想保留/避开的风格、使用强度。
- 可选：来源链接、版权归属、是否允许复制本地图片进项目。

## 归纳流程

1. 逐图提炼视觉 DNA：
   - Mood / Palette / Surface / Shape / Typography / Layout / Components / Assets / Motion hints / Risks。
2. 聚类：
   - 如果图片风格明显不同，拆成多个 pack。
   - 如果 3 张以上图片共享同一视觉语言，可以沉淀为一个 pack。
3. 归纳共性：
   - 只保留多图反复出现的风格规律。
   - 单张图的特殊构图、角色、图案、专有 icon 只作为 `avoid copying`。
4. 产品校准：
   - 与 PRD、目标用户、地区、竞品、品牌、组件库、可访问性要求对齐。
5. 生成风格包：
   - 使用 `assets/templates/style-pack.md`。
   - 保存到 `assets/style-packs/packs/{slug}.md`。
   - 更新 `assets/style-packs/catalog.json`。

## Style Pack 内容

每个 pack 必须包含：

- Pack ID / Version / Source set
- Best for / Avoid for
- Visual DNA
- Color roles
- Typography rules
- Surface and shape rules
- Component grammar
- Icon / illustration / photo rules
- Motion hints
- Product-fit adjustments
- Accessibility and legality gate
- Prompt guide
- Match signals
- Keep / Adapt / Avoid

## 存图规则

- 默认不把第三方原图复制进 skill，只记录来源、文件路径、观察结论。
- 用户拥有版权或明确要求复制本地素材时，才可以把图片放在项目输出目录；skill 内仍优先保存文本风格规则。
- 不把 copyrighted UI 截图当作可复刻模板；只做风格提炼。

## 输出给用户

- 生成了几个 style pack。
- 每个 pack 适合什么产品/页面。
- 后续喂图时如何匹配和融合。
- 哪些视觉特征会保留，哪些会按产品或版权约束修正。
