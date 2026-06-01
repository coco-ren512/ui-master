# Iterate On Feedback

## 输入

Review 3 后用户对某个变体或某个 section 的修改意见。

## 处理步骤

1. 把自然语言反馈拆成对象：
   - 目标变体。
   - 目标状态。
   - 目标 section。
   - 修改维度。
   - 是否影响 token / 组件 / 文案。
2. 判断是否越界：
   - 要换风格方向：回 `style-direction-generator`。
   - 要新增基础组件：回 `calocare-component-library`。
   - 要生成真实图片：转资产流程。
   - 要做动效规格：转动效流程。
3. 生成 Pencil 操作：
   - 结构调整：`batch_design` 的 `M()` / `U()` / `R()`。
   - token 替换：`replace_all_matching_properties`。
   - section 替换：从 section-library 读取对应 `batch-operations.json`。
4. 调 `snapshot_layout` 和 `get_screenshot` 验证。
5. 回到 `workflows/self-check.md` 重新跑硬门槛。

## 常见映射

| 用户反馈 | 操作倾向 |
|---|---|
| “第 2 套再温暖点” | 检查 style brief 是否有温暖 token；有则替换 token，无则回上游 |
| “C 的 hero 改成卡片网格” | hero-led → grid-led，调整 section 顺序和 hero recipe |
| “CTA 太强了” | 降低 CTA 强度，调按钮优先级和文案层级 |
| “信息太少” | 密度从稀调到中，补 card-grid 或 data-card |
| “空态不够明确” | 替换 empty-state 文案和 CTA，保留信任说明 |

## 禁止

- 不允许因反馈临时 invent 新 token。
- 不允许改坏 5 态完整性。
- 不允许只改一个主画板，忘记同步相关状态画板。
