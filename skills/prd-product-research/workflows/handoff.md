# Handoff

## 固定输出

收口时必须明示输出位置：

```text
./research/product-research-brief.md
./research/research-gaps.md
./research/competitor-quick-scan.md
```

若没有执行竞品快查，说明 `competitor-quick-scan.md` 未生成或标 `not requested`。

## 必说信息

- 本次模式：Fast / Standard。
- 阶段：0-1 / 迭代。
- 行业：7 个 MVP 行业之一或其他。
- evidence-grade：data-driven / assumption-driven / mixed。
- market-context：默认欧美 iOS 或已被 PRD 覆盖。
- extracted 字段清单：`confidence = high / medium / low`。
- inferred 字段清单：`confidence = inferred-*`。
- 所有 gap 与对应访谈问题。
- 所有 red card 与用户是否明确放行。
- 所有 anti-pattern 与 L1/L2/L3 处置。

## 下游建议

- 下游 `style-direction-generator` 读取 `./research/product-research-brief.md`。
- 如果硬卡未通过，不进入下游，先回 PM 补 PRD。
- 如果是迭代产品，建议下游优先读取 `calocare-component-library` 的现有规范文件。
- 如果有 L1/L2 anti-pattern 未消解，提醒下游谨慎处理对应字段。
