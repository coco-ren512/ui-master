# Generate Five States

## 目标

每个变体必须产出 5 态：

- 默认：用户已有正常数据。
- 空：首次使用、无数据、未授权。
- 加载：数据获取中。
- 错误：网络、权限、同步失败。
- 极限：最长文案、最高数值、最多卡片。

## 实现方式

对每个主变体：

1. 用 `Copy (C)` 复制默认画板。
2. 将新画板命名为 `Home - Variant X - Empty/Loading/Error/Extreme`。
3. 用 `batch_design` 局部替换：
   - data-card → skeleton / error / extreme value。
   - card-grid → empty-state / loading cards / long text cards。
   - cta-block → 明确下一步。
4. 调 `snapshot_layout` 检查溢出、重叠、裁切。
5. 调 `get_screenshot` 留缩略图。

## 状态替换规则

- 空态：必须说明为什么空、下一步做什么、是否需要授权。
- 加载态：使用 skeleton，避免只放转圈。
- 错误态：必须有可恢复操作，如重试、检查权限、稍后再试。
- 极限态：测试长用户名、长任务名、最大数字、多标签和多卡片。

## 禁止

- 不允许 5 态只改标题。
- 不允许把错误态做成空态。
- 不允许极限态不测文本换行。
- 不允许每个变体少于 5 个画板。
