# Pipeline — UI Master 数据流与契约

## 4 个 skill 的边界

| skill | 输入 | 输出 | 不做 |
|---|---|---|---|
| `prd-product-research` | 自然语言 PRD / 产品想法 | `./research/product-research-brief.md`（14 字段 + frontmatter）| 风格定调 / 竞品研究 / 用户访谈执行 |
| `style-direction-generator` | research brief + 竞品 / 参考图 / 风格图 | `./style/{style-direction-brief.md \| iteration-direction-brief.md}` + `iteration-tokens.json`（迭代）| 终稿页面 / 完整组件库 / 切图 |
| `calocare-component-library` | 蓝湖导出 / 现有组件 | `./component-library/`（DESIGN.md + 组件规范 + 预览）| 实现单页而不沉淀规范 |
| `screen-design-generator` | 上面 3 个产物 | `./screens-html/`（HTML 草稿 + tokens.css + handoff report）| 风格定调 / 组件库维护 / 动效输出 / 设计师终稿 |

## 数据流图

```
 用户                                                       设计师
   │                                                          ▲
   │ PRD                                                      │ HTML 草稿 + handoff 报告
   ▼                                                          │
┌──────┐  research brief  ┌──────┐  style brief  ┌──────┐    │
│ PRD  │ ───────────────▶ │Style │ ────────────▶ │Screen│ ───┘
└──────┘                  └──────┘               └──────┘
                              │                      ▲
                              │ semantic tokens      │
                              ▼                      │
                          (consumed by)              │
                                                     │
   ┌────────────────────────────────────────────────┘
   │ component library inventory
┌──────────────┐
│  Components  │
└──────────────┘
   ▲
   │ 蓝湖导出 / 现有组件
   │
 用户 / 设计师
```

## stage 元数据流

PRD 的 frontmatter 决定整个流水线的 stage：

```yaml
stage: 0-1        # or "iteration"
industry: health-wellness  # 8 个枚举值
evidence-grade: mixed
market-context: overseas-ios-default
```

每个下游 skill 必须按 `stage` 分流：

- **stage=0-1**
  - style-direction-generator → 输出 `./style/style-direction-brief.md`
  - screen-design-generator → 0-1 主流程，Pencil 路径默认（HTML 路径可选）
  - 0-1 HTML 路径要求 style brief 输出完整 semantic token naming（见下）

- **stage=iteration**
  - 上游必须先有 `./current-product/dna.md` + `./current-product/locked-tokens.json`
  - style-direction-generator → 输出 `./style/iteration-direction-brief.md` + `./style/iteration-tokens.json`
  - screen-design-generator → 走 `generate-html-draft.md` 主路径，产出 3 档（微改 / 中改 / 大改）HTML

## Semantic Token Contract（0-1 HTML 路径硬依赖）

`style-direction-generator` 必须在 0-1 模式下输出以下 CSS 变量命名（来自
`style-direction-generator/references/output-schema.md` "Semantic Token Contract → Naming Convention"）：

- **品牌签名**：`--color-primary` / `--color-primary-hover` / `--color-primary-soft`
- **中性面**：`--color-bg` / `--color-surface` / `--color-surface-alt` / `--color-border`
- **文本层级**：`--color-text-primary` / `--color-text-secondary` / `--color-text-tertiary` / `--color-text-on-primary`
- **状态语义**：`--color-success` / `--color-warning` / `--color-danger` / `--color-info`
- **字体 / 间距 / 圆角 / 阴影**：`--font` / `--space-1..9` / `--radius-sm..xl` / `--shadow-card/float`

下游 `screen-design-generator` 的 0-1 HTML 路径 `_tokens.css` 直接消费这套命名。

## Hero Type A/B 分流（screen-design-generator）

`screen-design-generator/references/section-grammar.md` 的 Hero 决策树按 PRD `industry` + style pack：

| PRD industry | 默认 Hero 类型 |
|---|---|
| `fintech-payments` / `ai-productivity` / `efficiency-saas` / `graphics-drawing` | B（data-led，数字焦点） |
| `health-wellness` / `social-community` / `photo-video-tools` | A（image-led，氛围 + overlay） |
| `other` | 由 brief 拍板 |

style pack（如 `trust-fintech-clean` / `airy-liquid-ios`）可 override industry 默认。

## Craft Gate 8 条工艺

screen-design-generator 生成前必过 `craft-rules.md` 的 8 条：

1. 数字 / 数据分级
2. 图标填充统一族（HTML 路径用 Phosphor CDN webfont）
3. 间距节奏（非均匀）
4. 投影统一柔和分层
5. 单签名色 + 0-1 角色色硬绑
6. 焦点层级
7. 复用黄金参考签名手法 + 状态栏沉浸
8. 内容真实度（禁占位 / Lorem Ipsum / "Card 1"，列表 ≥ 6 真实条目）

任一不过 = required revisions，不达标不交付。

## Figma 交付

screen-design-generator 输出 HTML 后，handoff 报告附带：

- html.to.design 插件导入步骤（保留 Auto Layout，token → Local Variables）
- 推荐 Local Variables 命名分组（按 `_tokens.css` 的角色组）

## 设计师语言约束（handoff 强制）

所有 handoff 报告的文字**必须用设计师视角**：
- ❌ "在 `home.html` 第 47 行加了 hero" → ✅ "首页顶部加了一个全屏 hero，文案居中"
- ❌ "引用了 `var(--color-primary)`" → ✅ "CTA 用了 brief 里定的暖橘 #E8825A"
- ❌ "Phosphor CDN 自动注入" → ✅ "icon 在 Figma 用同名插件能 0 下载导入"

例外：handoff-flow 进入标注 / 切图 / 开发对接时，可恢复部分工程语言（读者切换为开发）。
