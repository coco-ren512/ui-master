# Asset Image Generation Tool — images2

本 skill 输出的资产 prompt（插画 / 照片 / mood board / 装饰图）默认在这个工具里跑生成。

## 工具

- 位置：`/Users/coco/Downloads/index.html`
- 名称：images2 · 生图工具
- 用法：浏览器打开 → 填 prompt → 选模型 + 尺寸 → 可选传参考图 → 生成 → 下载

## 模型

| 模型 | 单价 | 备注 |
|---|---|---|
| `gpt-image-2` | $0.04 | **默认推荐**，便宜量大 |
| `gpt-image-2-vip` | $0.13 | 质量提升档 |
| `nano-banana` | $0.14 | 通用 |
| `nano-banana-2` | $0.12 | nano-banana 改进版 |
| `nano-banana-pro` | $0.18 | 最贵，肖像/写实场景适用 |

成本估算：单 asset 1 张 + 1-2 张备选 ≈ $0.08-0.40。批量素材（如 10 张插画）≈ $0.40-1.80。

## 尺寸预设

- 1:1 (1024×1024) — 默认，方形 icon 容器 / 通用插画
- 16:9 (1280×720) — 横版 hero / mood board
- 9:16 (720×1280) — **iOS hero 图、引导页全屏插画首选**
- 4:3 (1280×960) — 卡片插画
- 3:4 (960×1280) — 列表插画
- 自定义：64-4096 任意

## 支持参考图

可上传 1-N 张参考图，**用于风格统一**。用法：
- 把黄金参考库的 ref `screen.png` 当参考图传入 → 输出会贴合该风格
- 把已生成的资产传回去当参考 → 维持系统一致性
- 第三方版权图**不要**传，参考图也算复用

## 适用范围 ✅

只能用在**素材层**，不能用在设计层：

| 适合 | 不适合 |
|---|---|
| 空态插画 | UI 截图 / 组件 |
| 品牌 hero 照片 | 完整页面布局 |
| 情绪 mood board | 含关键文案的卡片（文字会糊） |
| 引导页装饰图 | iOS 规范元素（状态栏 / safe area） |
| 列表占位插画 | 数据可视化 |
| badge / sticker 视觉 | 任何要严格守 LOCK token 的设计 |
| 3D 物体作 hero | 含精确数字 / 字体 family 的展示 |

## 与本 skill 的对接

`generate-asset-style.md` 的 Prompt Guide 段输出的 prompt 直接拿来粘。每条 asset prompt 末尾建议附：

```
推荐模型: gpt-image-2
推荐尺寸: 9:16 (720×1280)
参考图: refs/<gold-ref-id>/screen.png  # 如需风格锚定
负面约束: no text, no UI chrome, no logos
```

## 输出去哪儿

工具生成完用户下载到本地，落到项目目录 `./assets/generated/<asset-type>/<name>.png`。`screen-design-generator` 在出图时通过 Pencil MCP 引用这个路径作为图层贴图。

## 边界

- 工具生成的图是**栅格 PNG**，不可编辑。设计师拿到的是"高级素材"，不是"可编辑设计稿"。
- 文字渲染不可靠 → prompt 里必须加 `no text` 负面约束；UI 文案靠 Pencil/Figma 里另加文本图层。
- 不守 LOCK token → 涉及 LOCK 项（品牌色 / 字体）的素材，prompt 里要显式硬塞色值 + 让人工审。
- 第三方版权风险：参考图必须是 license-clean 或用户自有。

## 相关

- 上游 prompt 来源：`workflows/generate-asset-style.md` 的 Prompt Guide 段
- license 风险：`references/asset-license-risk.md`
- 黄金参考做风格锚：`assets/gold-reference-library/`
