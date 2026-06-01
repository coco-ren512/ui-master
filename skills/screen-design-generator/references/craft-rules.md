# Craft Rules — 工艺规则层

区分"设计师级"和"功能稿"的是**工艺细节**，不是布局。这些规则在生成时强制应用，输出前过 **Craft Gate**。配合黄金参考库使用：色值/签名手法从匹配的黄金参考取，工艺规则保证执行到位。

---

## 7 条工艺维度

### 1. 数字 / 数据处理
- **规则**：关键数字/金额必须**大小分级**，不能一个字号。
- **Spec**：整数最大（48-64px）；货币符 `$`、单位、小数为整数的 ~0.55x；小数部分再降**透明度到 ~80%**；字重 800；数字用 tabular 对齐感。
- 业余：`+$248.50` 一个字号 ｜ 专业：`+$`(30) `248`(58) `.50`(30, 80%透明)
- ✅ Check：主数字是否分级处理？

### 2. 图标系统
- **规则**：**填充统一族**，禁细线。
- **Spec**：用 `phosphor` weight 600-700；**同屏所有图标同族同字重**；主图标禁用细线默认 lucide（线框感）；**禁用 Material Symbols（Pencil 渲染成星芒，坏）**。
- **HTML 路径 icon 来源**（0-1 + 迭代通用）：`index.html` 头部加
  `<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@latest/src/fill/style.css">`；
  组件里直接 `<i class="ph-fill ph-<name>"></i>`。**禁 emoji 暂代**（headless / Figma 渲染破坏）；
  **禁 inline SVG**（违反 skill 全局 no-SVG 规则）。设计师在 Figma 用 Phosphor 官方插件按同名导入，0 下载。
- **Pencil 路径 icon 来源**（legacy）：优先用蓝湖切图引用 `./assets/icons/`；
  缺图时**禁 emoji**，列入 `./assets/icon-prompts.md` 待设计师补。
- ✅ Check：图标是否填充、同族、同字重？HTML 路径是否走 CDN 而非 emoji / inline SVG？

### 3. 间距 / 节奏
- **规则**：**非均匀**，有呼吸有重点。
- **Spec**：外边距 18-24px；基数 4/8；hero 区留白更大；同类元素紧凑、跨类区块间距更大；不要全篇等距。
- ✅ Check：间距是否有节奏（非均匀堆叠）？

### 4. 投影层级
- **规则**：**统一柔和分层**，色调匹配。
- **Spec**：卡片 offset y4-6 / blur 14-18；浮层(tab/sheet) y8-12 / blur 24-30；**阴影色用元素同色调降透明**（如紫卡用 `#9B82F740`），不要满屏纯黑通用阴影。
- ✅ Check：投影是否统一柔和、色调匹配元素？

### 5. 配色克制
- **规则**：**一个签名色 + 克制**，色值来自黄金参考。
- **Spec**：色板从**匹配的黄金参考**取（不自创、不拍脑袋）；1 个签名强调色贯穿（如 lime）；其余颜色服务功能不装饰；禁渐变堆色 / 彩虹 / 浑浊中间调；状态不靠纯色（配图标+文字）。
- ✅ Check：是否单签名色？色值是否来自黄金参考？
- ⭐ **0-1 模式角色色硬绑**：从黄金参考取的每个色**必须**在 `_tokens.css` 里有**语义名**（`--color-primary`/`--color-accent`/`--color-danger`/`--color-bg`/`--color-surface`/`--color-text-*` 等），且每个语义对应**唯一一个**色值；**HTML 里禁止直接写 hex**（含 `style="color:#..."` 和 inline tailwind 任意色 `text-[#...]`），只能引用语义 var。审计时随机抽 3 处颜色，必须能从 var 名反推角色用途。
- ⚠️ **迭代模式 override**：本规则在 0-1 模式适用；**迭代模式**下签名色 = 现有产品品牌色（LOCK 项，如 CaloCare 的 `#05B100`），**绝不能用黄金参考的色替换 LOCK 品牌色**。黄金参考在迭代模式下只能提供 **hierarchy / motion / 节奏 / 签名手法** 灵感，不提供颜色。CTA / 主按钮 / 进度 / active chip 必须用 `iteration-tokens.json` 的 `brand_green_role_map` 角色色；token 外发明色（如 navy `#253241`）属于越界。

### 6. 焦点层级
- **规则**：每屏**一个明确视觉主角**。
- **Spec**：一个 hero（最大/最重/最饱和，如余额卡或大数字）；其余元素降权；避免所有卡片同等大小同等用力。
- ✅ Check：是否有唯一视觉主角，而非平均用力？

### 7. 细节工艺
- **规则**：复用黄金参考的**签名手法**。
- **Spec**：圆角统一阶（sm 12 / md 18 / lg 26）；光学对齐；特征元素（大胆箭头 / 头像亮色环 / 胶囊 pill / 3D 物体 / 展开式 tab）至少复用黄金参考的 2 个；**状态栏沉浸**（同屏底色，不留突兀色条）。
- ✅ Check：是否复用了黄金参考 ≥2 个签名手法 + 状态栏沉浸？

### 8. 内容真实度（content realism）
- **规则**：所有可见文案 / 数据 / 标签必须**贴产品域**，禁占位、禁通用词、禁 Lorem Ipsum。**空架子稿是 AI UI 最大破绽**——业余稿和设计师稿的视觉差 30% 来自文案密度。
- **Spec**：
  - 文案锚定 `product-research-brief.md` 的"用户场景 / 任务 / 信任要求"段，**取真实表达，不发明**
  - 每个列表 / 卡片网格 / tab 标签至少 **6 项真实条目**；凑不出 6 项 → 改 section grammar 不要列表，**禁止 placeholder 填行**
  - 数字 / 时间 / 价格 / 评分用**可信范围且多样化**：禁 `123` / `$99` / `★★★★★ 5.0` / 全部 4.8 分；价格分布、评分小数位、时间戳要散
  - 头像 / 用户名 / 评论**必须多样化**：禁全 `User 1 / User 2`、禁全英文名、禁全 male、禁全 default avatar
  - 图片 `alt` + 文件名都用素材 prompt 里的描述（即 `hero-warm-morning-coffee.jpg`），禁 `image.jpg` / `photo-1.png`
  - 空状态文案也要贴域（如 calorie tracker 空态 = "今天还没记录任何餐"，不是 "No items"）
- ❌ 反例：`<h1>Hero Title</h1>` / `<p>Subtitle goes here</p>` / `<div>Card 1 / Card 2 / Card 3</div>` / 6 张卡评分全 5.0
- ✅ Check：随机抽 3 条文案，能否仅凭文案还原所属产品？不行 → fail，回去补真实文案。

---

## 输出前 Craft Gate

生成完、交付前，逐条过上面 8 个 Check：

- **全过** → 可输出。
- **任一不过** → 列出 required revisions（指明哪条、怎么改），修完再过 gate，**不达标不交付**。

额外硬门槛（沿用）：
- iOS chrome：390×844 + 状态栏 + home indicator（见 home-skeleton）。
- 5 态完整、token 合规、可访问性、变体差异（含 tab 差异）。
- **HTML 输出**：所有 hex 必须包在 `_tokens.css` 的语义 var 里（见 Rule 5 的 0-1 模式角色色硬绑）。
- **内容真实度**：每屏抽样 3 条文案，必须能反推产品域（见 Rule 8）。

---

## 与黄金参考库的分工

- **黄金参考库**（style-direction-generator）决定"长什么样"：色值、签名手法、调性。
- **craft-rules**（本文件）决定"做到多精"：执行工艺标准。
- 两者缺一不可：有好参考但工艺糙 = 还是业余；工艺好但没好参考 = 平庸但工整。
