# Eval Case: AI Companion Home

## 输入

Product Research Brief 摘要：

- stage：0-1
- industry：ai-productivity
- evidence-grade：assumption-driven
- market-context：overseas-ios-default
- 产品一句话定位：帮助独立创作者整理今日计划、记录灵感并获得轻量建议。
- 目标用户：独立创作者、内容运营、小团队创始人。
- 关键场景：早晨安排任务、随手记录想法、晚上回顾进展。
- 高频任务：创建任务、记录灵感、查看建议。
- 信任要求：清楚说明数据用途和可撤回。
- 商业模式：订阅。
- 平台策略：iOS。

Style Brief 摘要：

- 主推 pack：warm-productivity-companion。
- 备选 pack：structured-creator-workbench。
- token：温和、清晰、轻陪伴。

页面意图：

- 做一个首页，让用户看到今天计划，并马上新增一个任务或灵感。

## 期望输出

- A：今日计划 + 进度卡 + 新增 CTA。
- B：更强 greeting 和陪伴语气，CTA 贴近 hero。
- C：task-led，把新增任务、记录灵感、查看建议前置。

## 测试通过条件

- 因 `assumption-driven`，文案避免过度承诺。
- 三变体在层级和组件主导上不同。
- 错误态提供重试或本地保存提示。
- motion mood 只在 handoff 透传，不在本 skill 生成动效。
