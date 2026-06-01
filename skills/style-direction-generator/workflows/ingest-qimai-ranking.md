# Ingest Qimai Ranking Workflow

## 目标

把七麦数据榜单里的 App 批量转成竞品资产卡片，进入 `assets/app-competitor-library/`，后续可以继续做风格方向、参考图分析和 `DESIGN.md` 草案。

## 输入方式

优先级从高到低：

1. 用户从七麦复制/导出的 CSV 或 JSON 榜单。
2. 用户提供的七麦榜单 URL + 手动复制的榜单文本。
3. 用户提供的 App Store ID / App Store URL 列表。
4. 用户提供的榜单截图，由 Codex 先读图整理成 CSV，再入库。

不要写绕过七麦登录、验证码、反爬或付费墙的抓取逻辑。

## 推荐 CSV 字段

脚本支持中英文字段别名，推荐使用：

```csv
rank,app_name,category,app_store_id,app_store_url,qimai_url,notes
1,Example App,Health & Fitness,123456789,https://apps.apple.com/app/id123456789,https://www.qimai.cn/app/baseinfo/appid/123456789/country/cn,
```

模板见：

`assets/templates/qimai-ranking-import.csv`

## 入库命令

在 skill 根目录执行：

```bash
python3 scripts/ingest_qimai_ranking.py --input /absolute/path/to/qimai-ranking.csv --enrich-itunes --country us --limit 20
```

常用参数：

- `--input`: CSV 或 JSON 文件。
- `--limit`: 限制本次导入数量。
- `--enrich-itunes`: 用 Apple 公开 iTunes Search / Lookup API 补充元数据、图标和截图 URL。
- `--country`: iTunes 国家/地区代码。默认建议 `us`，因为当前主目标用户是欧美用户。
- `--dry-run`: 只预览将入库的 App，不写文件。

## 自动生成内容

每个 App 会生成：

- `apps/<slug>.md`: 竞品资产卡片。
- `raw/<slug>.json`: 原始导入数据和公开元数据。
- `catalog.json`: 追加索引项。
- `reference-board.html`: 追加可视化卡片。

## 风格提炼规则

脚本会做低风险初筛：

- 根据类目、名称、描述、备注推断 tone tags。
- 根据 App Store 截图 URL 记录参考图来源。
- 根据榜单类目推断可能要看的核心流程。

最终风格判断仍需二次确认：

- 打开截图或用户提供的参考图。
- 提炼颜色、字体气质、卡片/列表密度、icon/插图/照片风格。
- 把确认后的结论写回 App 卡片的 `Manual Review Notes`。

## 版权与来源边界

- 可以记录七麦链接、App Store 链接、公开截图 URL、观察笔记。
- 不把第三方截图当成可复用资产售卖或打包。
- 如果需要长期保存参考图，放在项目工作区 `style-references/<slug>/`，并保留来源说明。
