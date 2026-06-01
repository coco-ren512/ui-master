# Section Grammar

## 首页合法组合

```text
home =
  [status-bar]
  + [nav-bar]
  + ([hero] | [greeting])
  + ([data-card] | [primary-data-card])
  + ([card-grid] | [quick-action-grid])?
  + ([cta-block] | [activity-feed] | [tip-card])
  + [empty-state]?
  + [tab-bar]
```

MVP section 映射：

- `[nav-bar]` → `assets/section-library/nav-bar/`
- `[hero]` / `[greeting]` → `assets/section-library/hero/`
- `[data-card]` / `[primary-data-card]` → `assets/section-library/data-card/`
- `[card-grid]` / `[quick-action-grid]` → `assets/section-library/card-grid/`
- `[cta-block]` → `assets/section-library/cta-block/`
- `[empty-state]` → `assets/section-library/empty-state/`
- `[tab-bar]` → `assets/section-library/tab-bar/`

## 顺序规则

- `nav-bar` 必须在 hero 前。
- `tab-bar` 必须在底部。
- `empty-state` 不能和完整数据区同时占主位；只能替换数据区或作为局部状态。
- `cta-block` 至少出现一次。
- 连续 3 个同类卡片区块不合法，需插入 CTA、提示或列表节奏。

## 变体允许调整

- A：`nav-bar + hero + data-card + card-grid + cta-block + tab-bar`
- B：`nav-bar + hero(large) + cta-block + data-card + card-grid + tab-bar`
- C：`nav-bar + card-grid + data-card + cta-block + hero(compact) + tab-bar`

## 状态语法

```text
state =
  default
  | empty(data-card -> empty-state)
  | loading(data-card -> skeleton, card-grid -> skeleton-grid)
  | error(data-card -> error-card + retry)
  | extreme(long-text + max-values + max-cards)
```

## Hero 视觉规则（首屏区反平庸）

iOS 首页 hero 区按"信息密度"分两类，规则不同：

### 类型 A：image-led hero（品牌 / onboarding / lifestyle / 健康 / 美食）

适用：style brief 强调情感氛围、视觉表达；产品 hero 不是纯数据展示。

- **状态栏沉浸**：底色匹配 hero 不留突兀色条（与 craft-rules Rule 7 状态栏沉浸一致）
- **整体背景图 + 居中文字 + 暗色 overlay**：hero 占满 390px 宽，背景图 cover 填满
- **暗色 overlay 标准**：
  ```css
  background: linear-gradient(to bottom,
    rgba(0,0,0,0.30) 0%,
    rgba(0,0,0,0.20) 50%,
    rgba(0,0,0,0.30) 100%);
  ```
  保证文字 / CTA 在任意背景图上都有足够对比度。**禁止省略 overlay**。
- **背景图风格**：禁写实摄影场景（生硬），优先**风格化插画 / 艺术摄影 / 抽象**。
  写实摄影会让 UI 文字看起来像贴上去的，破坏氛围。
- **Hero 文案居中**：title / subtitle / 主 CTA 都垂直水平居中，不左对齐贴边
- **CTA 不每个 section 都加图背景**：hero 加，下面 cta-block 不加，避免图片堆叠浑浊

### 类型 B：data-led hero（fintech / 工具 / 仪表盘 / 进度类）

适用：style brief 强调数字层级、信任、效率；用户来到首页第一眼看数据不看图。

- **不走背景图路径**：纯色或微妙渐变底，让数据主体说话
- **焦点 = 主数字**（按 craft-rules Rule 1 数字分级处理）
- **背景色用 token `--color-bg`**，不在 hero 区独立换色
- **可选 micro illustration**：右上角小插图 / 角标，**不超过 hero 高度 25%**
- 不需要 overlay（因为没大图）

### 类型选择决策树

**1. 按 PRD `industry` 字段（frontmatter，必填）**：

| industry | 默认类型 | 理由 |
|---|---|---|
| `fintech-payments` | B（data-led） | 金额 / 余额 / 进度数字优先 |
| `ai-productivity` | B | 任务 / 文件 / 列表为主 |
| `efficiency-saas` | B | 仪表盘 / 数据展示 |
| `graphics-drawing` | B | 工具栏 + 画布 |
| `health-wellness` | A（image-led） | 情感氛围 / 教练叙事 |
| `social-community` | A | mood / 内容流 / 视觉密度 |
| `photo-video-tools` | A | 媒体本身是 hero |
| `other` | 由 brief 拍板 | 无默认 |

**2. style pack 强制 override**（优先级高于 industry 默认）：

| style pack | 强制类型 | 理由 |
|---|---|---|
| `trust-fintech-clean` / `bento-productivity` / `data-rich-progress` / `developer-dark-precision` | B | pack 本身就是 data-led |
| `airy-liquid-ios` / `warm-commerce-cafe` / `photo-led-lifestyle` / `editorial-discovery-mobile` / `tactile-human-warmth` / `headspace-warm-blob` / `premium-monochrome-lifestyle` | A | pack 本身就是 image-led |

**3. 冲突时**：style pack > industry 默认。仍冲突 → 让 brief 显式拍板，本 skill 不擅自选；用 `ask_user` 工具问。

**4. 缺 industry / 缺 style pack**：自检 fail，回 `prd-product-research` / `style-direction-generator` 补，**不允许猜**。

### 反平庸自检

- ✅ 类型 A：背景图是否风格化（非写实）？overlay 是否存在？状态栏是否沉浸？
- ✅ 类型 B：主数字是否分级？背景是否纯色不抢戏？
- ❌ A/B 混用：hero 既要大背景图又要复杂数据卡 → 选 B，把图缩成 micro illustration
- ❌ 全屏写实摄影 + 文字直接叠上无 overlay → 类型 A 不达标
