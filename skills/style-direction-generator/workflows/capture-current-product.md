# Capture Current Product DNA

迭代项目的"现状捕获"步骤。把现有产品的视觉 DNA 提炼出来，落地到项目目录 `./current-product/`，作为后续迭代的**主锚点**。

## 产物

- `./current-product/dna.md` — 现有产品 DNA 卡（模板见底部）
- `./current-product/screens/` — 截图源用到的原始素材
- `./current-product/locked-tokens.json` — LOCK / EVOLVE / FREE 分类

## 输入源（按权威性优先级，可叠加）

### 优先级 1｜已有 DESIGN.md / token 文件

若项目目录已存在 `DESIGN.md` / `design-tokens.{json,css}`，或上游 `calocare-component-library` 输出：

- 直接读取 token（color / font / radius / shadow / spacing）
- **最权威的现状基线**，全部默认标 LOCK，除非用户明示哪些可演进

### 优先级 2｜Figma MCP

若用户给了 Figma 文件链接，调 figma MCP 拉真实 token + 组件清单：

- 提炼主色/辅色精确 hex、字体家族 + 字阶、圆角阶、阴影定义、组件列表
- 写进 dna.md 的「采样 hex / 字阶 / 组件清单」段

### 优先级 3｜蓝湖 MCP

若团队用蓝湖，调 lanhu MCP（Developer 角色）拉设计稿 + 标注：

- 提炼精确色值、字号、间距、组件命名
- 与 Figma 数据冲突时以 Figma 为准并记录差异

### 优先级 4｜截图（fallback）

用户只能给截图时：

- 截图丢 `./current-product/screens/`
- 复用 `assets/gold-reference-library` 的 DNA 提炼管线：
  1. >5 屏先用 Pillow 建 montage contact sheet（spread 采样 + 标 index）扫 signature 屏
  2. 选 3-5 张关键屏（home / 详情 / 列表 / 空态 / 关键 CTA）
  3. 对每张 Pillow `quantize` 取主色（8-10 色）+ `getpixel` 在已知坐标取强调色精确 hex
  4. 肉眼补：字体家族（不能精确测时给候选）、圆角阶、阴影感、间距节律、图标族、签名手法
- 截图精度低于 Figma/蓝湖，在 dna.md 标 `source: screenshots (approximated)`

## LOCK / EVOLVE / FREE 分类（必做）

捕获完每个维度，**与用户确认分类**：

| 类别 | 含义 | 默认归类 |
|---|---|---|
| **LOCK** | 不可动，改要显式批准 | brand color、logo、字体家族（品牌识别） |
| **EVOLVE** | 可演进但要解释为什么 | 圆角阶、阴影、间距密度、组件造型、icon 族 |
| **FREE** | 当前无规则可自由发挥 | 新功能区视觉、空态插画风格、动效气质 |

落到 `./current-product/locked-tokens.json`：

```json
{
  "lock": { "brand_color": "#XXXXXX", "logo": "...", "font_family": "..." },
  "evolve": { "radius": [...], "shadow": [...], "spacing": [...] },
  "free": ["新功能模块视觉", "..."]
}
```

## 与黄金参考库的关系（写在 dna.md 末尾）

> 本现状 DNA 是迭代设计的**主锚点**。黄金库仅在「EVOLVE / FREE」维度作为次级灵感被有限引用，不得替换 LOCK 项。

## dna.md 模板

```markdown
# <产品名> — Current Product DNA

## Meta

- source: design-md | figma | lanhu | screenshots (approximated)
- captured: <date>
- coverage: <几个屏 / 哪些模块>

## Palette (现状精确 hex)

- brand: #XXXXXX  [LOCK]
- ...

## Typography

- family: ...  [LOCK / EVOLVE]
- 字阶: ...

## Shape & Elevation

- radius: ...  [EVOLVE]
- shadow: ...  [EVOLVE]

## 组件清单

- 现有组件名 + 是否在 calocare-component-library

## 签名手法 / 现状特征

- ...

## 现状痛点（承接 PRD「要优化的需求」）

- ...

---

> 本 DNA 是迭代设计的**主锚点**。黄金库仅在 EVOLVE/FREE 维度作为次级灵感被有限引用。
```
