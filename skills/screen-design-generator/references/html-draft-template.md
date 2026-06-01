# HTML Draft Template

迭代模式 HTML 视觉草稿的骨架与规则。所有 `./screens-html/<screen>.html` 文件按这个模板生成。

## 文件结构

每屏 HTML = 一个独立文件，含 3 档 iPhone shell 并排（微改 / 中改 / 大改）。

```
./screens-html/
  index.html                          ← 入口，列所有屏 + Before 链接
  _tokens.css                         ← 从 iteration-tokens.json 生成的 CSS 变量
  _shared.css                         ← 通用 reset + iPhone chrome + tier-row 布局
  <screen-id>.html                    ← 该屏 3 档草稿
  <screen-id>-before.html             ← 该屏 Before 真截图（蓝湖 render PNG）
  assets/
    icons/                            ← 蓝湖切图（icon / illustration）
    sibling-renders/                  ← Before / sibling anchor PNG
    mood/                             ← 可选，images2 出的 mood 图
  evolution-delta-plan.md
  iteration-html-report.md
```

## 单屏 HTML 骨架

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>LoseSpeed · 3 档迭代草稿</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap">
  <link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/fill/style.css">
  <link rel="stylesheet" href="./_tokens.css">
  <link rel="stylesheet" href="./_shared.css">
  <style>
    /* 仅本屏特有的局部样式 */
  </style>
</head>
<body>
  <header class="page-header">
    <h1>LoseSpeed</h1>
    <p class="subtitle">3 档迭代草稿 · CaloCare onboarding</p>
    <p class="meta">
      <span class="tag">NEW page</span>
      <a href="./lose-speed-before.html">查看 sibling-flow anchor →</a>
    </p>
  </header>

  <main class="tier-row">
    <!-- 微改 -->
    <section class="tier" data-tier="conservative">
      <div class="tier-label">微改 / Conservative</div>
      <div class="iphone">
        <div class="status-bar">
          <span class="time">9:41</span>
          <span class="right">
            <span class="signal">●●●●</span>
            <span class="wifi">⌃</span>
            <span class="battery">▮▮▮</span>
          </span>
        </div>
        <div class="screen-content">
          <!-- 这一档的内容 -->
        </div>
        <div class="home-indicator"></div>
      </div>
      <details class="delta-footer">
        <summary>Evolution Delta（微改）</summary>
        <ul>
          <li><b>Button</b>: r16 → r14；shadow y2b4 → y1b3（更克制）</li>
          <li><b>List item</b>: 同类间距 12 → 8，hero 区 20</li>
        </ul>
      </details>
    </section>

    <!-- 中改 -->
    <section class="tier" data-tier="balanced">
      <div class="tier-label">中改 / Balanced</div>
      <div class="iphone">...</div>
      <details class="delta-footer">...</details>
    </section>

    <!-- 大改 -->
    <section class="tier" data-tier="bold">
      <div class="tier-label">大改 / Bold</div>
      <div class="iphone">...</div>
      <details class="delta-footer">
        <summary>Evolution Delta（大改）</summary>
        <ul>
          <li><b>Button</b>: 形态重设 → soft glow capsule（保 #05B100 + Figtree）</li>
          <li><b>引用</b>: gentler-soft-data 径向暖光晕 + 数字大小分级</li>
        </ul>
      </details>
    </section>
  </main>
</body>
</html>
```

## _shared.css 内容（iPhone chrome + 布局）

```css
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body { font-family: var(--font); color: var(--text-primary); }

body {
  background: #1a1a1a;
  padding: 40px;
  min-height: 100vh;
}

.page-header { color: #fff; margin-bottom: 32px; max-width: 1300px; }
.page-header h1 { font-size: 24px; font-weight: 700; }
.page-header .subtitle { font-size: 14px; opacity: 0.7; margin-top: 4px; }
.page-header .meta { margin-top: 12px; font-size: 13px; opacity: 0.8; display: flex; gap: 12px; align-items: center; }
.page-header .tag {
  background: rgba(255,255,255,0.1);
  padding: 2px 8px;
  border-radius: 4px;
  font-weight: 600;
}
.page-header a { color: #6aaaff; text-decoration: none; }

.tier-row {
  display: flex;
  gap: 48px;
  align-items: flex-start;
  flex-wrap: wrap;
}

.tier {
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.tier-label {
  color: #fff;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 14px;
  padding: 4px 12px;
  background: rgba(255,255,255,0.1);
  border-radius: 4px;
}

/* === iPhone shell (390×844) === */
.iphone {
  width: 390px;
  height: 844px;
  background: var(--bg);
  border-radius: 47px;
  overflow: hidden;
  position: relative;
  box-shadow: 0 30px 60px rgba(0,0,0,0.45);
  font-size: 14px;
  color: var(--text-primary);
}

.status-bar {
  height: 47px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 28px 0 32px;
  position: relative;
  z-index: 100;
  font-size: 17px;
  font-weight: 600;
  font-feature-settings: "tnum";
}
.status-bar .right { display: flex; gap: 7px; font-size: 14px; align-items: center; }
.status-bar .battery { display: inline-block; width: 26px; height: 12px; border: 1.5px solid currentColor; border-radius: 3px; position: relative; }
.status-bar .battery::after { content: ""; position: absolute; right: -3px; top: 3px; width: 2px; height: 6px; background: currentColor; }
.status-bar .battery::before { content: ""; position: absolute; left: 1.5px; top: 1.5px; bottom: 1.5px; width: 18px; background: currentColor; border-radius: 1px; }

.screen-content {
  position: absolute;
  top: 47px;
  left: 0;
  right: 0;
  bottom: 21px;
  overflow: hidden;
}

.home-indicator {
  position: absolute;
  bottom: 8px;
  left: 50%;
  transform: translateX(-50%);
  width: 134px;
  height: 5px;
  background: var(--text-primary);
  border-radius: 5px;
  opacity: 0.85;
}

.delta-footer {
  width: 390px;
  margin-top: 16px;
  font-size: 12px;
  color: rgba(255,255,255,0.75);
  background: rgba(255,255,255,0.06);
  border-radius: 8px;
  padding: 12px 16px;
}
.delta-footer summary {
  cursor: pointer;
  font-weight: 600;
  color: #fff;
}
.delta-footer ul {
  margin-top: 8px;
  padding-left: 18px;
  line-height: 1.6;
}
.delta-footer b { color: var(--brand-primary); }
.delta-footer .ref {
  color: #ffc36a;
  font-style: italic;
}

/* === Placeholder for not-yet-generated illustration === */
.placeholder-illustration {
  background: linear-gradient(135deg, var(--brand-bg-tint), var(--surface));
  border: 1px dashed var(--brand-primary);
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--text-tertiary);
  font-size: 11px;
  text-align: center;
  padding: 12px;
  min-height: 80px;
}
```

## Token 纪律（强制）

- 所有 `color / background / border-color / fill` 必须用 `var(--*)`，禁止 hex / rgb literal
- 所有 `font-size / font-family / font-weight` 必须用 token；`font-family` 只能是 `var(--font)`
- 所有 `padding / margin / gap` 优先用 `var(--space-*)` token；px literal 仅允许出现在画布几何（如 `width: 390px`、`height: 47px`、`border-radius: 47px` 等 iOS 规范值）
- `border-radius` 必须用 `var(--radius-*)` token；iPhone 自身 r47 / home-indicator r5 等容器几何例外
- `box-shadow` 必须用 `var(--shadow-*)` token；mood / 大改特殊光晕例外但必须在 delta 里说明

## LOCK 项规则

- `--brand-primary` `#05B100` 不允许在文件里被任何其他值覆盖
- `--font` `Figtree` 是唯一文本字体
- LOCK 被改 → self-check fail，停下问用户

## 0-1 模式 `_tokens.css` 语义命名模板

迭代模式 `_tokens.css` 从 `iteration-tokens.json` 生成，已有产品品牌色直接灌入。
0-1 模式没有现有产品色板，**色值从匹配的黄金参考取**，但**必须**按角色命名（craft-rules Rule 5
的 0-1 角色色硬绑要求）。落地模板：

```css
/* _tokens.css — 0-1 模式 */
:root {
  /* === 颜色（语义角色 → 黄金参考色值）=== */
  /* 角色命名规则：每个 var 名能反推用途；同一色值只能有一个语义名 */

  /* 品牌 / 签名 */
  --color-primary:       #XXXXXX;  /* 黄金参考的签名色，CTA / 主按钮 / 焦点 */
  --color-primary-hover: #XXXXXX;  /* primary 降亮度 8-12% */
  --color-primary-soft:  #XXXXXX;  /* primary 30% 透明 / pill 背景 */

  /* 中性面 */
  --color-bg:            #XXXXXX;  /* 页面底色 */
  --color-surface:       #XXXXXX;  /* 卡片 / 浮层背景 */
  --color-surface-alt:   #XXXXXX;  /* 次级 surface（如 input 内底）*/
  --color-border:        #XXXXXX;  /* 分隔线 / card border */

  /* 文本层级 */
  --color-text-primary:   #XXXXXX;  /* 标题 / 主数字 */
  --color-text-secondary: #XXXXXX;  /* 副标题 / 标签 */
  --color-text-tertiary:  #XXXXXX;  /* placeholder / disabled */
  --color-text-on-primary:#XXXXXX;  /* primary 背景上的字 */

  /* 状态语义（功能不装饰）*/
  --color-success: #XXXXXX;
  --color-warning: #XXXXXX;
  --color-danger:  #XXXXXX;
  --color-info:    #XXXXXX;

  /* === 字体 === */
  --font:        '<Google Font 1>', system-ui, sans-serif;  /* 唯一文本字体 */
  --font-display:'<Google Font 2>', var(--font);            /* 可选，大标题用 */

  /* === 间距阶（基数 4 / 8）=== */
  --space-1: 4px;  --space-2: 8px;  --space-3: 12px;
  --space-4: 16px; --space-5: 20px; --space-6: 24px;
  --space-7: 32px; --space-8: 40px; --space-9: 56px;

  /* === 圆角阶 === */
  --radius-sm: 12px;  /* tag / pill 小 */
  --radius-md: 18px;  /* button / input */
  --radius-lg: 26px;  /* card */
  --radius-xl: 40px;  /* hero card / sheet */

  /* === 阴影（统一柔和分层 + 色调匹配元素）=== */
  /* 阴影色 = primary 或 surface 同色调降透明，禁纯黑通用 */
  --shadow-card:   0 4px 16px 0 rgba(R,G,B,0.08);
  --shadow-float:  0 10px 28px 0 rgba(R,G,B,0.12);
}
```

**审计规则**（craft-rules Rule 5 0-1 硬绑）：
- 任何屏 HTML 里出现 hex literal、`text-[#...]`、`bg-[#...]` 等任意色 → fail
- 任何 var 名不能反推用途（如 `--color-1` / `--c-a`） → fail
- 同一色值出现在 2 个语义名下 → fail（角色冲突，回去合并）
- LOCK 项约束：0-1 模式没有 LOCK，但 brief 一旦定稿，**`--color-primary` 锁住**，后续变体不能换

## index.html 入口骨架

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <title>CaloCare 迭代视觉草稿 · 索引</title>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&display=swap">
  <link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/fill/style.css">
  <link rel="stylesheet" href="./_tokens.css">
  <style>
    body { font-family: var(--font); padding: 40px; background: var(--bg); }
    h1 { font-size: 28px; margin-bottom: 8px; }
    .lock-banner {
      background: var(--brand-bg-tint);
      border-left: 4px solid var(--brand-primary);
      padding: 12px 16px;
      border-radius: var(--radius-md);
      margin: 24px 0;
      font-size: 14px;
    }
    .screen-card {
      display: flex;
      gap: 16px;
      padding: 16px;
      border: 1px solid var(--surface-2);
      border-radius: var(--radius-lg);
      margin-bottom: 12px;
    }
    .screen-card a { color: var(--brand-primary); font-weight: 600; text-decoration: none; }
  </style>
</head>
<body>
  <h1>CaloCare 迭代视觉草稿</h1>
  <p>iteration target: post-1.8.7 · onboarding flow</p>
  
  <div class="lock-banner">
    <b>LOCK</b>: brand #05B100 · Figtree · 现有 logo / 核心 icon 命名体系
  </div>
  
  <h2>受影响屏</h2>
  
  <div class="screen-card">
    <div>
      <h3>LoseSpeed（NEW）</h3>
      <a href="./lose-speed.html">3 档草稿 →</a>　
      <a href="./lose-speed-before.html">Sibling anchor →</a>
    </div>
  </div>
  
  <div class="screen-card">
    <h3>Current Body Type</h3>
    <a href="./current-body-type.html">3 档草稿 →</a>　
    <a href="./current-body-type-before.html">Before 真截图 →</a>
  </div>
  
  <!-- ... -->
  
  <h2>资源</h2>
  <ul>
    <li><a href="./evolution-delta-plan.md">Evolution Delta 计划表</a></li>
    <li><a href="./iteration-html-report.md">本轮 HTML 草稿报告</a></li>
    <li><a href="./assets/illustration-prompts.md">images2 mood prompts</a></li>
  </ul>
</body>
</html>
```

## Before / sibling anchor HTML 骨架

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <title>LoseSpeed · Sibling Flow Anchor</title>
  <link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/fill/style.css">
  <link rel="stylesheet" href="./_tokens.css">
  <link rel="stylesheet" href="./_shared.css">
  <style>
    .sibling-row { display: flex; gap: 24px; flex-wrap: wrap; }
    .sibling { display: flex; flex-direction: column; align-items: center; }
    .sibling-label { color: #fff; font-size: 13px; margin-bottom: 12px; }
    .sibling img {
      width: 280px;
      height: auto;
      border-radius: 24px;
      box-shadow: 0 20px 40px rgba(0,0,0,0.4);
    }
  </style>
</head>
<body>
  <header class="page-header">
    <h1>LoseSpeed · Sibling Flow Style Anchor</h1>
    <p class="subtitle">本页是完全新增页，没有 Before；引用同流相邻 onboarding 页作为视觉语汇锚点</p>
  </header>
  <main class="sibling-row">
    <div class="sibling">
      <div class="sibling-label">选择周期</div>
      <img src="./assets/sibling-renders/选择周期.png" alt="选择周期">
    </div>
    <div class="sibling">
      <div class="sibling-label">挑战时间</div>
      <img src="./assets/sibling-renders/挑战时间.png" alt="挑战时间">
    </div>
  </main>
</body>
</html>
```

## 浏览器测试

跑完 workflow 后：
```bash
cd ./screens-html
open index.html
```

设计师/用户在浏览器里浏览 → 截图给反馈 → workflow 迭代。
