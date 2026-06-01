# Assemble Brief

## 输出路径

默认写到当前工作目录：

```text
./research/
├── product-research-brief.md
├── research-gaps.md
└── competitor-quick-scan.md
```

目录不存在则创建。

## 文件冲突

如果目标文件已存在，必须询问用户：

- 覆盖
- 写到 `product-research-brief-v2.md` / 对应 v2 文件
- 中止

不允许静默覆盖。

## 主 Brief

按 `assets/brief-templates/product-research-brief.template.md` 装配。

frontmatter 必须含：

```yaml
---
project-id: <user-provided-or-prompted>
stage: 0-1 / iteration
industry: <one-of-7-or-other>
evidence-grade: data-driven / assumption-driven / mixed
mode: Fast / Standard
created-at: <ISO-8601>
market-context: overseas-ios-default / overridden
---
```

body 按 14 个字段固定顺序输出，每个字段含 `value / evidence / confidence`。

## Gaps

按 `assets/brief-templates/research-gaps.template.md` 装配。

必须保留：

- hard gates
- red cards
- soft gaps
- anti-patterns
- interview questions
- Review 2 decision

## Competitor Quick Scan

若执行竞品快查，按 `assets/brief-templates/competitor-quick-scan.template.md` 装配。

未执行时不强制创建；若创建空文件，必须写明 `not requested`。
