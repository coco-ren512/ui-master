---
name: prd-product-research
description: 当需要把 PRD、自然语言需求、产品想法转成结构化 Product Research Brief（含产品阶段、定位、用户、场景、任务、信任要求、约束、缺口）时使用；适合作为 UI Master 流程的最上游入口；不做风格定调、用户访谈执行、深度市场调研。
---

# PRD Product Research

## 入口判断

- 用于：Markdown PRD、自然语言产品想法、已有产品迭代需求、把模糊需求整理成 `Product Research Brief`、判断 0-1 / 迭代、归类 7 个 MVP 行业、产出研究缺口和访谈问题。
- 不用于：风格定调、竞品视觉分析、页面设计稿、组件库沉淀、用户访谈执行、完整市场调研、图片/PDF/Notion/飞书解析。

## 启动动作

1. 读取 `workflows/main.md`，按主流程执行。
2. 读取 `references/upstream-input-contract.md`，确认输入形态是否属于 MVP 支持范围。
3. 读取 `references/brief-schema.md` 和 `references/output-schema.md`，把输出锁定为固定 schema。
4. 读取 `references/stage-classification.md` 和 `references/industry-taxonomy.md`，完成阶段与行业判断。
5. 读取 `references/gap-severity-rubric.md`，执行硬卡、软门槛和红牌警告规则。
6. Standard 模式读取 `assets/industry-templates/catalog.json` 与对应行业模板；Fast 模式只提取 PRD 明示信息。
7. 读取 `assets/market-context/default-overseas-ios.md` 和 `assets/market-context/trust-baseline-gdpr-ccpa-att.md`，处理默认市场上下文。
8. 读取 `references/trust-requirements-map.md`，叠加 Layer 1 市场基线与 Layer 2 行业信任要求。
9. 读取 `references/prd-anti-patterns.md` 与 `assets/prd-anti-pattern-library/catalog.json`，识别 PRD 反模式并按 L1/L2/L3 处置。
10. 若需要竞品快查，读取 `workflows/competitor-quick-scan.md`，并引用 `~/.codex/skills/style-direction-generator/assets/app-competitor-library/catalog.json`；不要复制该竞品库。
11. 输出前读取 `workflows/assemble-brief.md` 和 `workflows/handoff.md`，写入当前工作目录 `./research/`。

## 内置资产

- 行业模板：`assets/industry-templates/`
- 默认市场上下文：`assets/market-context/`
- 阶段处理清单：`assets/stage-patterns/`
- 输出模板：`assets/brief-templates/`
- PRD 反模式库：`assets/prd-anti-pattern-library/`
- 质量契约：`rules/contract.md`
- 评估用例：`evals/`
- 校验脚本：`scripts/validate_brief.sh`

## 工作边界

- 可以输出：`product-research-brief.md`、`research-gaps.md`、`competitor-quick-scan.md`、硬卡中止说明、PRD 改写建议、访谈问题清单。
- 不做风格判断：颜色、字体、视觉气质、资产风格方向交给 `style-direction-generator`。
- 不执行用户访谈：只列出建议问题，不把问题答案当作事实。
- 不做深度联网搜索：v1.0 只用 PRD 明示信息和内置资产，`workflows/deep-research.md` 仅保留扩展位。
- 不评判产品决策对错：只中立提取、标注缺口和风险。
- 不在硬卡未通过时输出最终 brief：定位、目标用户、关键场景必须解析或按规则推断通过。
- 竞品库与 taxonomy 只引用 `style-direction-generator` 的资源，不复制进本 skill。
- 下游默认从 `./research/product-research-brief.md` 读取；找不到时提示用户先跑本 skill。

## 收口动作

最终说明应包含：

- 本次模式：Fast / Standard。
- 阶段与行业分类，以及 Review 1 是否已确认。
- 输出文件位置：`./research/product-research-brief.md`、`./research/research-gaps.md`、可选 `./research/competitor-quick-scan.md`。
- 哪些字段是 PRD 提取，哪些字段是行业模板或团队上下文推断。
- 所有硬卡、软门槛、红牌警告和对应访谈问题。
- 所有触发的 anti-pattern 与 L1/L2/L3 处置。
- 下游建议：进入 `style-direction-generator`，迭代产品同时建议读取 `calocare-component-library` 现有规范。
