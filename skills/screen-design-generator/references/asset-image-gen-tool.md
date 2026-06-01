# Asset Image Generation Tool — Prompt 协议

## 这个文件管什么

本 skill 在草稿里需要的**素材层图片**（hero 背景、illustration、mood reference）走外部
AI 出图工具（`images2` / SD / nano-banana 系列）。本文件规定：

- prompt 怎么写（5 条硬规则）
- 输出文件结构（`./assets/illustration-prompts.md` / `./assets/icon-prompts.md`）
- 与 skill workflow 的衔接点

⚠️ **本文件只管素材层（背景图 / 插画 / mood ref）**。UI 内的图标已由 `craft-rules.md` Rule 2 走
Phosphor CDN webfont 解决，不在本文件管辖。

⚠️ **images2 出图**用于设计师参考 / 灵感落地，**不是直接交付 asset**。设计师在 Figma 里
可能用、可能不用，由判断决定。

## 工具

- 本地 images2：`~/Downloads/index.html`（gpt-image-2 / nano-banana 系列）
- 用法：人手在浏览器打开 → 粘 prompt → 出图 → 下载到 `./screens-html/mood/`
- 本 skill **不直接调** images2，**只写 prompt 文件 + 让用户跑**

## 5 条 prompt 硬规则（抄自 readdy 实测）

这 5 条直接对应 LLM 写素材 prompt 时**最常见的破绽**：

### 1. prompt **必须 ≥ 150 字符**

短 prompt → 模型自由发挥 → 不可控。**强制详细描述**主体 + 环境 + 光照 + 风格 + 色调 + 构图。

- ❌ `"warm cozy room with plants"`（37 字符）
- ✅ `"A softly lit Scandinavian living room in the morning, large window with diffused sunlight falling across a low wooden coffee table and a pale linen sofa. Three potted monstera and snake plants sit on the windowsill. Color palette: warm cream, dusty sage, soft terracotta. Painterly illustration style, gentle gradients, no harsh outlines, minimal detail. Composition centered with negative space at the top."`（420 字符）

### 2. prompt **必须显式包含背景描述**

不写背景 → 模型生成杂乱物体 / 写实摄影场景 → 抠图困难、和 UI 不协调。

- 强制段落："Background: <颜色/材质/留白方式>。Foreground subject sits on simple <bg>, no other objects."
- 产品照尤其重要：`"product on clean off-white seamless background, soft overhead lighting, no shadows on background"`

### 3. prompt **禁止模板变量 / 字符串拼接**

URL 和 prompt 必须 hardcoded 全字符串，**禁止** `${variant}`、`{{color}}`、`<style>` 等占位。
LLM 写 prompt 时容易留模板变量，最终输出 URL 带 `{}` 直接拉不出图。

- ❌ `https://images2.local/gen?q={prompt}&w=${width}`
- ✅ `https://images2.local/gen?q=A%20soft%20cream%20background...&w=1600`

### 4. 默认尺寸 **长边 1400-1800px**

- hero / banner / 大背景：长边 1600-1800px、横向
- 卡片内插画 / spot illustration：长边 1400px、正方形或竖向
- mood reference：长边 1400px、任意比例
- 用户明确要超清（4K 海报 / 印刷）才超过 1800px

**理由**：再大也提升不了草稿可读性，反而增加生成时间和文件体积。

### 5. **重生成必须显著改 prompt**

images2 / SD 系列都有**语义缓存**——prompt 仅微调（换几个词、改语序）会命中缓存返回**相似旧图**，
用户感觉"AI 没听我话"。

- ❌ 改图：把 `"warm sunny"` 改成 `"sunny warm"` —— 缓存命中，返回旧图
- ✅ 改图：把整段重写 + 显式加 `"different composition, lower angle, ..."` —— 强制走新生成
- ✅ **改局部** vs **整张重生成**：如果只想改局部（如换光、换色），**用 inpaint / edit_image_ai 工具**
  从已有 URL 走，不要走重生成路径

## 输出文件结构

skill 在每屏生成时同时写：

### `./assets/illustration-prompts.md`

```markdown
# Illustration prompts

| 用途 | 在哪屏哪 section | prompt（≥150 字符）| 尺寸（长边） | orientation |
|---|---|---|---|---|
| Hero 背景 | home / hero | A softly lit Scandinavian living room in the morning... | 1800 | landscape |
| Empty state 插画 | home / bills 空态 | A minimal vector illustration of a clean coffee table with an empty notebook... | 1400 | squarish |
| ... |
```

### `./assets/icon-prompts.md`（仅 Pencil legacy 路径用）

HTML 路径 icon 走 Phosphor CDN（见 craft-rules Rule 2），不走本文件。
Pencil 路径需要切图时：

```markdown
# Icon prompts (Pencil path only)

| 用途 | phosphor 名（设计师按这个找）| weight | 在哪屏 |
|---|---|---|---|
| rent / housing | house-fill | 600 | home, bills |
| utility electricity | lightning-fill | 600 | home, bills |
```

## 与 skill workflow 的衔接

- **`workflows/generate-html-draft.md` § 5（mood 参考接 C 路径）**：触发本文件协议
- **`workflows/handoff.md` 缺失资产清单**：每条 prompt 自动列入"待生成 asset"段
- **`craft-rules.md` Rule 5 配色克制**：illustration 调色板必须从 brief 的角色色 token 取，
  不在 prompt 里发明新色相
- **`craft-rules.md` Rule 8 内容真实度**：illustration 主体（人物 / 场景）必须贴产品域
  （healthcare 不要画 fintech 场景），LLM 写 prompt 时要从 brief 抓主体特征

## Self-check 清单

skill 输出前**抽查 `illustration-prompts.md`** 3 条：

- [ ] 每条 prompt ≥ 150 字符
- [ ] 每条都有显式 background 段
- [ ] URL 无 `${...}` / `{{...}}` 模板残留
- [ ] 长边在 1400-1800 范围
- [ ] 主体描述能反推产品域（GLP-1 减重 app 的 illustration 不应该出现写代码场景）

任一不过 → required revision，回 prompt 段重写。
