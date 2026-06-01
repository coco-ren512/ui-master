# PRD Product Research Skill 使用说明

## 这个 skill 解决什么问题

用于把 PRD、自然语言需求或产品想法整理成结构化 `Product Research Brief`，让下游 `style-direction-generator`、组件库和页面设计流程能从同一份事实基础开始。

## 适合触发它的请求

常见说法：

- “把这份 PRD 整理成 Product Research Brief”
- “先做产品研究 brief”
- “我有一个产品想法，帮我结构化”
- “把这个迭代需求交给下游风格定调前先分析”

不适合：

- 只做视觉风格方向
- 直接画页面或写前端
- 从 PDF、图片、Notion、飞书里解析内容
- 做完整市场调研或联网竞品分析

## 日常工作流

1. 接收 PRD 或自然语言需求。
2. 判断 0-1 / 迭代和行业。
3. Review 1：确认阶段和行业。
4. 提取 14 个字段。
5. Standard 模式用行业模板和欧美 iOS 上下文补全假设。
6. 标记硬卡、软门槛、红牌警告和 anti-pattern。
7. Review 2：让用户决定补信息、按假设跑、跳过或中止。
8. 输出到 `./research/`。
9. 交给 `style-direction-generator`。

## 输出文件

默认写到当前工作目录：

```text
./research/product-research-brief.md
./research/research-gaps.md
./research/competitor-quick-scan.md
```

`competitor-quick-scan.md` 只有用户同意做快查时生成。

## 两种模式

- Fast：只提取 PRD 明示信息，不做模板补全。
- Standard：默认模式，提取 + 行业模板 + 默认市场上下文补全。

## 两个 Review 节点

- Review 1：确认阶段和行业。
- Review 2：处理缺口、红牌和 L2 anti-pattern。

红牌警告必须用户明确放行，不能默认通过。

## 与下游配合

- `style-direction-generator` 默认读取 `./research/product-research-brief.md`。
- 迭代产品建议同时读取 `calocare-component-library` 的现有规范。
- 如果硬卡未通过，不进入下游。
