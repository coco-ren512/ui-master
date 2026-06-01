# BUILD NOTES

## 版本

- skill: `prd-product-research`
- version: v1.0 complete rebuild
- build date: 2026-05-21

## 已落地决策

- 输入形态：Markdown PRD 文本、自然语言需求、迭代需求描述。
- 模式：Fast + Standard，默认 Standard。
- 硬卡：产品一句话定位、目标用户、关键场景。
- Review 节点：Review 1 分类确认，Review 2 缺口处理。
- 行业模板：7 个 MVP 行业，摄影摄像与图形/绘画拆分。
- 输出文件：`product-research-brief.md`、`research-gaps.md`、可选 `competitor-quick-scan.md`。
- 资源共享：竞品库和 taxonomy 引用 `style-direction-generator`，不复制。
- 默认市场上下文：欧美海外 iOS。
- brief 字段：14 个 content 字段 + frontmatter metadata。
- anti-pattern：L1/L2/L3 三档响应，5 个 MVP pattern。
- 输出位置：当前工作目录 `./research/`，文件冲突必须询问。

## 扩展位

- `workflows/deep-research.md`：保留深度联网搜索扩展位，v1.0 不实现。
- `case-real-prd-PLACEHOLDER.md`：真实 PRD eval 占位，建议团队每周新增真实脱敏 case。
- `competitor-quick-scan.md`：当前只做产品层快查，未来可接更完整竞品采样。

## 取舍说明

- 没有复制 `style-direction-generator` 竞品库，所有模板里未收录竞品均标“待补入库”。
- 没有加入图片、PDF、Notion、飞书解析，以保持 MVP 输入边界清晰。
- 没有加入自动联网搜索，避免 v1.0 研究结果不可复现。
- 社交社区在未成年人/匿名 UGC 场景下增加红牌警告，用于覆盖 eval 中的未成年保护风险。

## 校验

构建后运行：

```bash
bash scripts/validate_brief.sh
```

校验项包括目录完整性、JSON 合法性、7 个行业模板三列表、5 个 anti-pattern、8 个合成 eval + 1 个真实占位、输出模板和关键 workflow。
