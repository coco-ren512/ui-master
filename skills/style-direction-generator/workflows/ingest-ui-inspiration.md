# Ingest UI Inspiration Workflow

## 目标

把 Pinterest、Behance、Dribbble、Refero、Mobbin 或其它 UI 灵感站点中看到的风格样本，整理成可检索的 UI 灵感资产库，用于后续生成产品视觉方向。

## 输入方式

优先级从高到低：

1. 用户整理的 CSV / JSON。
2. 用户提供的 Pinterest / Behance / Dribbble 搜索结果链接和挑选后的项目 URL。
3. 用户提供的截图路径或截图文件夹。
4. 用户口述的风格观察。

不要自动抓取登录态页面、绕过反爬、保存第三方原图或批量下载受版权保护图片。

## 推荐 CSV 字段

```csv
title,source,source_url,query,category,visual_tags,image_path,image_url,notes
Soft Health Dashboard,dribbble,https://dribbble.com/search/ui,app UI,Health,soft-gradient;rounded-card;dashboard,,,"Warm cards and soft progress visualization."
```

模板见：

`assets/templates/ui-inspiration-import.csv`

## 入库命令

```bash
python3 scripts/ingest_ui_inspiration.py --input /absolute/path/to/ui-inspiration.csv
```

常用参数：

- `--input`: CSV 或 JSON 文件。
- `--limit`: 限制导入数量。
- `--dry-run`: 只预览，不写文件。
- `--library`: 指定 `assets/ui-inspiration-library` 路径。

## 自动生成内容

- `assets/ui-inspiration-library/items/<slug>.md`
- `assets/ui-inspiration-library/raw/<slug>.json`
- `assets/ui-inspiration-library/catalog.json`
- `assets/ui-inspiration-library/reference-board.html`

## 提炼维度

每条灵感样本至少提炼：

- Visual tone：整体气质
- Color signal：颜色策略
- Layout signal：版式和密度
- Component signal：卡片、列表、tab、按钮、图表等
- Asset signal：icon、插图、照片、3D、动效
- Fit：适合什么产品
- Risk：哪里容易撞风格或不适合当前项目

## 使用方式

在生成产品风格方向时：

- 七麦 / App Store：提供竞品候选和产品真实上下文。
- Pageflows / Mobbin / Refero：提供真实 App 流程和截图结构。
- Behance / Dribbble：提供视觉风格、趋势、插图和组件气质。
- Pinterest：适合补充 moodboard 式审美聚类；若页面受限，优先用用户截图。
- 最终方案必须回到产品目标和用户任务，不因为灵感图好看就直接套用。
