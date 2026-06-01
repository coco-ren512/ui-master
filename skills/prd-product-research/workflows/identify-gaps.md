# Identify Gaps

读取：

- `references/gap-severity-rubric.md`
- `references/interview-question-bank.md`
- `references/prd-anti-patterns.md`
- `assets/prd-anti-pattern-library/catalog.json`

## 硬卡

缺以下字段时不能输出最终 brief：

1. 产品一句话定位
2. 目标用户
3. 关键场景

处理：

- 定位 / 目标用户缺失：直接中止，输出 PM 待补问题。
- 关键场景缺失：尝试智能 fallback。
- 若行业模板 + 用户画像可高置信推断场景：继续，标 `confidence: inferred-from-industry-template`。
- 若 PRD 抽象或用户画像过宽：中止，要求 PM 补。

## 软门槛

其他字段缺失不阻塞下游，写入 `research-gaps.md`：

- 缺失字段
- 影响范围
- 建议补充方式
- 对应访谈问题

## 红牌警告

健康 / 金融 / AI 工具行业信任要求缺失，或社交未成年/匿名 UGC 缺保护机制时：

- 不直接中止。
- `research-gaps.md` 标红。
- Review 2 必须用户明确说“我知道有风险，按基线跑”才能继续。

## Anti-pattern

按 `references/prd-anti-patterns.md` 判断：

- L1：写 warning，继续。
- L2：Review 2 卡放行。
- L3：中止并输出 PRD 改写建议。

每个 anti-pattern 必须列出 reframe 问题。
