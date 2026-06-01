# Iterate Screens

迭代项目的页面生成主 workflow。前置：上游 `style-direction-generator` 已出 diff brief（`./style/iteration-direction-brief.md`），且 `./current-product/dna.md` + `locked-tokens.json` 已就绪。

## 0. 前置校验

- ✅ `./current-product/dna.md`
- ✅ `./current-product/locked-tokens.json`
- ✅ `./style/iteration-direction-brief.md`（含保留/演进/新增）
- ✅ `./research/product-research-brief.md` 且 `stage = 迭代`

任一缺失 → 不进入本流程。

## 0a. PRE-BLOCK 三道硬卡（任一失败 → abort 出图，不允许 placeholder 糊弄）

### PRE-1 [BLOCK]: 导入 reusable refs 到 component pool（按"流类型"限定来源）

- 在 .pen 顶部 `x:-1500` 区域建 component pool 画板
- **⚠️ Pool 源必须按"被迭代的流类型"限定**——禁止跨流混用组件：
  - 迭代 **启动流程 / onboarding** → pool 只能取自现有启动流程页（如 CaloCare 的 启动性别选择 / 年龄选择 / 体型选择 / 选择周期 / 挑战时间，蓝湖 y≈15400-17200 带）
  - 迭代 **主 App 页** → pool 只能取自主 App 页
  - 迭代 **付费/订阅页** → pool 只能取自付费/订阅页
  - 不允许把主 App 的 Button 拿去画 onboarding（按钮造型/CTA 饱和度/字号系统都不同），反之亦然
- 必须从下面任一源导入（按流类型限定）：
  ① lanhu MCP 拉切图（同流的现有组件资产，含命名）
  ② `calocare-component-library` skill 的 ref 文件（注明所属流类型）
- Pool 必须覆盖该流的：**Button / Card / List item / Chip / Input / Progress / Illustration / Icon set**（含该流的 illustration 与 icon 系统，不只是交互组件）
- 后续所有 After 画板**只能 instance 同流 pool 里的组件**，禁止用 Pencil 原语自造，也禁止跨流借用
- 验收：每个 After 画板 ≥1 个 ref 指向 pool；CTA / 主按钮 / chip / 列表项 / illustration / icon 全部是 pool instance
- 失败 → 报告 "找不到对应流的现有组件，请补该流的蓝湖切图"，**abort 出图**

### PRE-2 [BLOCK]: Before 画板必须是现状渲染图（禁止重画 + NEW 页必须有 sibling-flow 锚点）

- 有对应原画板的页（如"当前体型"对应蓝湖"体型选择"）：Before 画板底图必须通过蓝湖 MCP `render_url` 拉**对应原画板的 PNG**，作为 image 节点占满 frame；不允许自绘
- **完全新增页（"NEW"，如 LoseSpeed / Part 1）**：Before 列**不允许**只标"NEW + 空白"——必须放 **sibling-flow style anchor**：
  - 取 **同流相邻 2-3 个现有页**的蓝湖 render PNG，并排放进 Before frame（缩略）
  - 标题改为"Sibling Flow Style Anchor: <列出哪几页>"
  - 这些 sibling 是 After 画板的**视觉语汇锚点**——新页按钮/list/illustration/icon 必须匹配这些 sibling 的风格
- 不允许在 Before 上自绘 fill / text / shape 节点，**只能加红色批注层**
- 验收：
  - 有对应 → Before 根 child = 1 个 image 节点 + annotation
  - NEW 页 → Before 根 child = 2-3 个 image 节点（sibling 缩略）+ 标题 + annotation
- 失败 → 报告 "Before 源缺失"或"sibling-flow 锚点缺失"，**abort 出图**；不允许凭 dna.md / brief 描述脑补重画

### PRE-3 [BLOCK]: icon 源白名单（迭代模式独占）

- 迭代模式 icon 来源严格限定：
  ① 蓝湖现有切图（如 `卡路里-首页`、`meal plan-首页-点击状态`）
  ② `calocare-component-library` 的现有 icon ref
- **禁用** Pencil 自带 icon 字体：`lucide` / `phosphor` / `Material Symbols` / 任何系统默认 icon-font
- 验收：用 `search_all_unique_properties` 扫 .pen 所有 `fontFamily`，不允许出现以上字体名
- 失败 → 报告 "icon 找不到现有资产，请补蓝湖切图"，**abort 出图**

## 1. 圈定影响的屏

读 PRD「要优化的需求」 + diff brief「演进/新增」段，列出受影响的屏：

- 直接改的屏（要重出）
- 间接连带屏（要校验一致性）
- 不动的屏（提示不出图，只在 self-check 里被引用做一致性比对）

落到 `./screens/affected-screens.md`。

## 2. 现状基底捕获

⚠️ **PRE-2 已强制 Before = 蓝湖渲染图**，本段是其实施细节：

- 通过蓝湖 MCP 拉**每个受影响屏对应的 render_url**，下载 PNG
- 在 Pencil .pen 文件 x:0 列建"Before"画板（iOS 标准 390×844 + 状态栏 + home indicator）
- 把蓝湖 PNG 作为 **image 节点**填满整个 frame，**不要重画**
- 可在 PNG 上加红色 annotation 层标改动区域
- 如果某屏蓝湖里没有对应画板（即纯新增页，如 LoseSpeed） → Before 列改写"NEW（无 Before 基线）"标签 + 空白 frame；不要凭空画 Before

## 3. 改动梯度 3 档变体（**演进，不是搬运**）

⚠️ **核心原则**：Pool 是**理解现状 DNA 的参考库**，不是**盖章工具**。每一档 After 都必须是**重新设计**的组件，不能 1:1 复用 pool 原件。每档要显式列出"我在哪些维度做了什么演进"。

每个受影响屏出 3 个 After 变体：

| 档位 | 演进力度 | 必须做什么 |
|---|---|---|
| **微改 (Conservative)** | 现状 DNA + 微调 | 在 pool 组件基础上做**至少 2 处微调**（如 button：圆角 -2px / 阴影更柔 / 内 padding 调整 / hierarchy 优化）。**禁止 1:1 复用 pool 原件**——若 After 上某组件与 pool 完全相同，本档 fail |
| **中改 (Balanced)** | 现状 DNA + 有意识演进 | 至少**重新设计 1-2 个组件维度**（如 button：保留品牌绿 + 重整治理，治理可改为 outlined / soft fill / gradient 等；卡片：选中态从勾勾改为色块渐变 + 描边）。每条演进列 "from / to / why" |
| **大改 (Bold)** | LOCK 守住 + 组件**重新设计** | 守 LOCK（品牌色 / 字体家族 / logo）；其余维度全部**重新设计**——button 可以是新形状（如 soft glow capsule / pill with sparkle / 双层胶囊），card 可以是新治理（如 immersive 全屏 reveal / 渐变 hero），引入黄金参考的 ≥2 个签名手法 |

**所有档位必须**：

- 基于现状 DNA 演进，**不是从零**
- LOCK 项原样保留（品牌色 / 字体 / logo）
- 每个 After 画板末尾 / 报告里必须列 **Evolution Delta**：本档对每个组件做了什么演进，from / to / why

### Reuse 概念校正

之前规则要求"组件复用率 ≥ 90% = After 必须 instance pool"——**这条改写**：

- 复用率 ≥ 90% **指 DNA 血缘清晰**（每个 After 组件能 trace 到 pool 某个 ref + 列出 evolution delta），不指"1:1 exact instance"
- 1:1 exact instance（After 与 pool 像素一致）→ **本档 fail**，理由："这是搬运，不是设计"
- 完全无血缘（After 组件与 pool 任何 ref 都对不上 DNA）→ 也 fail，理由："失锚，不是迭代"
- 验收：每个 After 组件必须能用一句话说清楚"承自 pool 的 \<ref\>，本档演进了 \<dimensions\>"

## 4. Pencil 出图

按 `references/pencil-operation-recipes.md` 在同一 .pen 文件里横向排：

- x:0 = Before（现状复刻）
- x:470 = After-微改
- x:940 = After-中改
- x:1410 = After-大改

每屏一行；多屏垂直堆。

## 5. 5 态可选

迭代项目默认**不强制补 5 态**（5 态是 0-1 节奏）；除非 diff brief 明示某状态是改动重点（如错误态优化），才补对应状态。

## 6. Self-Check

走 `workflows/self-check.md`，迭代模式额外触发 `6b` 段全部检查，特别注意：

- PRE-1/2/3 三道 BLOCK 已实际通过（不是 caveat 糊弄）
- 一致性（未改动区域 vs Before）
- LOCK 边界（对照 `locked-tokens.json`）
- 组件复用率 ≥ 90%（**必须是 pool instance ref 数 / 总交互元素数**，不是语义映射）
- 关键色匹配：CTA / 主按钮 / 进度 / active chip 必须用 `iteration-tokens.json` 的 `brand_green_role_map` 角色色，**禁止发明 token 外的色**（如 `#253241` 这类 navy 是越界）
- 大改档黄金参考引用 ≥ 2 条签名手法（显式列 `<gold-ref-id> 的 <signature-move>`）
- 占位色与 token compliance 隔离（标 `placeholder_pending`，不计入 token 合规分母）

## 7. 交付

- Pencil .pen 文件（Before + 3 档 After）
- `./screens/iteration-report.md`：每屏改了什么 / 哪一档推荐 / 风险
