# PRD Anti-patterns

反模式识别用于帮助 PRD 改写，不用于评价产品对错。

## 1. “做一个 ChatGPT”（无差异化）

- 识别信号：出现“做一个 ChatGPT / like ChatGPT / AI chatbot clone”等表达，且没有目标用户、场景或差异化说明。
- 等级：L3 中止。
- 触发动作：定位无法提取，直接中止。
- 话术模板：`这份 PRD 当前主要在引用 ChatGPT，但没有说明服务谁、解决什么独特场景。需要先补差异化定位。`
- Reframe 问题：product-positioning Q1/Q2、target-user Q1、key-scenario Q1。

## 2. “做一个抖音”（无场景）

- 识别信号：出现“做一个抖音 / TikTok-like / short-video feed clone”等表达，且没有具体使用场景。
- 等级：L3 中止。
- 触发动作：关键场景硬卡无法提取，直接中止。
- 话术模板：`这份 PRD 当前只描述了参考对象，没有描述用户为什么打开、在什么场景打开。需要先补关键场景。`
- Reframe 问题：key-scenario Q1/Q2/Q3、target-user Q1。

## 3. 目标用户是“所有人”

- 识别信号：目标用户写成“所有人 / 每个人 / everyone / anyone / all users”，且没有细分优先级。
- 等级：L3 中止。
- 触发动作：目标用户硬卡不可用，直接中止。
- 话术模板：`“所有人”不能支撑后续产品和设计判断。请先收窄到首版最重要的一类用户。`
- Reframe 问题：target-user Q1/Q2/Q4、key-scenario Q1。

## 4. 解决方案先于问题

- 识别信号：PRD 先列功能或技术方案，但没有痛点、场景、用户任务。
- 等级：L2 Review 卡放行。
- 触发动作：若硬卡仍可提取，Review 2 询问继续按假设跑还是回去改 PRD。
- 话术模板：`识别到 PRD 偏 feature-first，场景和问题定义不足。要继续按假设跑，还是先补问题描述？`
- Reframe 问题：product-positioning Q1/Q4、key-scenario Q2、key-tasks Q2。

## 5. 功能罗列无焦点

- 识别信号：5 个以上功能并列，无主次、无核心任务、无 MVP 范围。
- 等级：L2 Review 卡放行。
- 触发动作：Review 2 明确影响范围，要求用户选择继续或回 PRD。
- 话术模板：`识别到功能罗列无焦点，可能影响任务优先级和核心流程。要继续按假设跑，还是先收敛 MVP？`
- Reframe 问题：key-tasks Q1/Q2/Q3、core-flow Q1。
