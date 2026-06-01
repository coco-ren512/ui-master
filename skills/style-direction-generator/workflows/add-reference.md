# Add Reference Workflow

## 目标

把新的 App、链接、截图或人工观察追加到可复用竞品资产库，不让参考散落在聊天记录里。

## 新增来源类型

- URL：Pageflows、Mobbin、Refero、App Store、官网、文章。
- 榜单：七麦数据榜单导出、App Store 榜单、用户整理的竞品表。
- 截图：用户提供的本地图片或导出的页面图。
- 人工笔记：用户口述、PRD、竞品调研表。
- 设计稿：蓝湖、Figma、Sketch 导出的当前产品页面。

## 文件位置

新增 App 卡片：

`assets/app-competitor-library/apps/<slug>.md`

新增截图或本地资源时，建议项目侧使用：

`style-references/<slug>/`

不要把大型第三方截图直接塞进 skill；skill 里只保留模板、样例和可迁移的分析结构。

## 必填字段

- App name
- Category
- Platform
- Source links
- Core flows
- Visual tone
- Interaction notes
- Asset notes
- Reuse opportunities
- Avoid copying
- Verification date

## 命名规则

- slug 使用小写英文和连字符，例如 `myfitnesspal`、`apple-health`。
- 截图命名：`<app>-<flow>-<screen>-<index>.png`。
- 资产命名：`<app>-<asset-type>-<meaning>.png`。

## 推荐命令

可以用脚本生成空卡片：

```bash
bash scripts/add_app_reference.sh my-app "My App"
```

从七麦榜单批量入库时：

```bash
python3 scripts/ingest_qimai_ranking.py --input /absolute/path/to/qimai-ranking.csv --enrich-itunes --country cn --limit 20
```

然后手动补充内容，并同步更新 `catalog.json` 和 `reference-board.html`。

## 版权边界

- 可以记录来源链接、截图路径、观察笔记和风格结论。
- 不把第三方商业截图当成可复用设计资产。
- 不复制品牌 logo、商标、专有插图、摄影图或完整 UI 组合。
