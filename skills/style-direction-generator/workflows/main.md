# Main Workflow

## 1. 明确产品类型

> **Dispatch**：若 `Product Research Brief.stage = 迭代` → 立刻跳出本流程，进入 `workflows/capture-current-product.md` → `workflows/iterate-existing-product.md`。下面的 §1-§5 是 0-1 流程。

先把输入分成两类：

- 0-1 产品：需要理解产品背景、目标用户、核心任务、商业目标、情绪调性。
- 迭代产品：需要看原产品交互、已有品牌/组件、即将优化的需求、历史视觉约束。

若已有来自 `prd-product-research` 的 `Product Research Brief`，先读取并继承其中：

- 产品阶段
- 产品一句话定位
- 目标市场
- 目标用户
- 关键场景
- 高频任务
- 核心流程
- 信任要求
- 既有约束
- 研究缺口

这些字段在本 skill 里默认视为上游事实，不重新凭空改写。

若用户只给了 PRD，先提取：

- 产品一句话定位
- 目标用户
- 高频任务
- 关键页面/流程
- 业务风险与信任要求
- 需要避开的风格

若用户给了参考图、截图或风格图，先按 `workflows/reference-image-anchor.md` 提炼风格锚点，再继续进入竞品选择。参考图不能替代产品、人群、竞品和组件约束。

## 2. 选择竞品和参考

至少建立两组参考：

- 交互竞品：看核心流程怎么组织。
- 视觉竞品：看风格、密度、色彩、组件气质。

默认数量：

- 直接竞品：3 个
- 间接参考：2 个
- 反向参考：1 个，用来明确不要走的方向

优先读取内置资产：

- `assets/app-competitor-library/catalog.json`
- `assets/app-competitor-library/apps/*.md`
- `assets/app-competitor-library/style-directions/*.md`
- `assets/style-packs/catalog.json`
- `assets/rule-packs/catalog.json`
- `assets/anti-pattern-library/catalog.json`

风格选择必须使用 `references/style-match-scoring.md` 的硬门槛和 100 分矩阵；推荐方向低于 70 分时只能作为备选或需要明确说明风险。

若参考图来自 Behance / Dribbble / Mobbin / Pageflows 等来源，记录来源和观察结论；不要复制原图素材。

## 3. 分析维度

每个竞品记录：

- 产品定位：它解决什么问题
- 关键流程：首页、搜索、记录、详情、进度、订阅、空状态
- 信息密度：低、中、高
- 视觉语气：医疗可信、生活化教练、数据表现、轻量陪伴、专业运动等
- 组件特征：卡片、列表、tab、chips、图表、输入、CTA
- 资产特征：icon、插图、照片、空状态图、徽章
- 若有参考图：记录哪些特征可迁移、哪些要按产品信任要求修正、哪些因版权/行业错配禁止使用
- 可借鉴点：最多 3 条
- 不应复制点：最多 3 条

## 4. 形成方向

输出 2-3 个风格方向，每个方向包含：

- 名称
- 适合的产品阶段
- 情绪关键词
- 色彩策略
- 字体策略
- 圆角/阴影/空间策略
- icon/插图/照片策略
- 对组件库的影响
- 可叠加规则包：平台层、功能层、触感层
- motion mood / handoff（只定动效气质，不生成完整动效系统）
- 风险
- 反向风格命中和规避方式

最后给一个推荐方向，并说明原因。

## 5. 后续分流

- 要沉淀组件库：交给 `calocare-component-library`。
- 要做页面设计：交给 `screen-design-generator`，并传递研究 brief、`DESIGN.md` 草案、风格方向、组件库和缺失证据。
- 要做 icon/插图/照片/贴纸/3D/AI 生成图：先进入 `workflows/generate-asset-style.md` 定义资产风格，再进入资产生成。
- 要做动画：等静态页面稿完成后再做 motion spec。
