# Stage Classification

阶段判断是硬步骤。信号矛盾或缺失时，不允许默认猜测，必须在 Review 1 和用户对齐。

## 0-1 产品

典型信号：

- 中文：新产品、从零、探索、创新、首版、MVP、试水、冷启动、还没有用户、验证需求。
- English: new product, from scratch, MVP, prototype, launch, zero to one, explore, validate, no existing users.

判断准则：

- 用户描述的是一个新产品或新 App。
- 没有既有组件库、品牌系统、历史数据或现有用户。
- 目标是验证核心场景、核心人群、产品定位。

## 迭代产品

典型信号：

- 中文：已有版本、优化、改版、新功能、现有用户、数据反馈、历史版本、v2、提升转化。
- English: iterate, existing product, redesign, v2, feature update, analytics, current users, improve conversion.

判断准则：

- 已有上线产品、现有用户或历史数据。
- PRD 描述的是新增功能、体验优化、视觉改版、留存/转化提升。
- 可能存在品牌资产、组件库、旧页面、技术栈、合规边界。

## 模糊场景

- “做一个 App”但未说明是否已有版本：问用户。
- “重做一个新 App”同时提到已有用户：倾向迭代，但必须确认。
- “新功能”但没有说原产品：问用户是否已有产品承载。

## Review 1 必问

如果阶段不明确，直接问：

> 这个需求是从零做一个新产品，还是在已有产品上迭代？这会影响品牌资产、既有约束和下游组件库读取方式。
