# Card Grid Recipe

## 用途

承载次级指标、快捷入口或多项状态对比。

## 输入字段

- 高频任务。
- 关键 KPI / 北极星指标。
- 关键场景。
- 可用组件 inventory。

## 组件依赖

- Card
- Icon
- Chip

## 生成规则

- 2x2 是默认。
- 3x2 只在信息足够明确且首屏不拥挤时使用。
- task-led 首页可把 card-grid 放在 hero 前。

## 5 态

- 空：替换为 empty-state 或减少为 1 个引导卡。
- 加载：每张卡 skeleton。
- 错误：局部错误卡 + 重试。
- 极限：最长标题、最大数字、最多 6 张卡。
