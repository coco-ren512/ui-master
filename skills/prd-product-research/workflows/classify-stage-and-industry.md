# Classify Stage and Industry

## 阶段判断

读取 `references/stage-classification.md`。

0-1 信号：

- 中文：新产品、从零、探索、创新、暂无 MVP、首版、冷启动
- English: new product, from scratch, MVP, prototype, launch, explore

迭代信号：

- 中文：已有版本、优化、新功能、现有用户、数据反馈、改版、v2
- English: iterate, redesign, existing users, analytics, v2, feature update

## 硬步骤

stage classification 等同硬卡：

- 信号清晰：给出判断，在 Review 1 让用户确认。
- 信号矛盾：必须在 Review 1 问用户，不允许继续。
- 信号缺失：必须在 Review 1 问用户，不允许默认猜测。

## 行业归类

读取 `references/industry-taxonomy.md`，归到：

- 健康/医疗/Wellness
- 金融/支付
- AI 工具/生产力
- 社交/社区
- 效率工具/SaaS
- 摄影摄像工具
- 图形/绘画工具
- 其他

跨行业冲突按 taxonomy 的主任务规则解决。若仍不确定，标 `其他` 并在 Review 1 对齐。

## Review 1 输出

固定格式：

```markdown
我理解你做的是 [0-1/迭代] 阶段的 [行业] 产品，对吗？

判断依据：
- 阶段信号：[引用原文]
- 行业信号：[引用原文]
```
