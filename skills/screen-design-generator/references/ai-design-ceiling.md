# AI Design Ceiling — 实测得出的天花板

本文是 2026-05-22 至 2026-05-28 CaloCare iteration dry-run 6 轮实跑总结的**真实能力边界**。任何 future iteration 想"突破这道墙"前，请先读完。

## 6 轮实跑摘要

| 轮次 | 路径 | 主要修订 | 结论 |
|---|---|---|---|
| Pencil v1 | Pencil + LLM | 初版 iterate-screens.md | 用了通用 Pencil 原语 → 看着是 Tailwind，不是 CaloCare |
| Pencil v2 | Pencil + LLM | 加 PRE-1 强制 pool 导入 + 关键色匹配 + Save 协议 | pool 跨流取了主 App 组件 → 不是 onboarding 气质 |
| Pencil v3 | Pencil + LLM | 加流类型 scope（pool 限定同流）+ NEW 页 sibling anchor | 视觉对了，但是**逐像素 instance 复用** → "搬运不是设计" |
| HTML v1 | HTML/CSS + LLM | 主路径切到 HTML、CSS var 绑 token | 真渲染对了、token 干净，但三档 gradient 弱 |
| HTML v2 | HTML/CSS + LLM | 大改档加 spec：数字 96-120px / radial glow / layout 节奏 | 比 v1 强，但**"compliance not commitment"** |
| HTML v3 | HTML/CSS + LLM | editorial 深推：数字 152px / 双层 glow / 砍 supporting copy | spec 全到位，**但还是没"设计感"** |

## AI 能做的事（已验证）

- ✅ 14 字段研究 brief（含 evidence + confidence）
- ✅ 现状 DNA 捕获（蓝湖 / Figma MCP / DESIGN.md / 截图 四源）
- ✅ Token 系统建立 + LOCK / EVOLVE / FREE / MUST-BUILD 分类
- ✅ Diff brief（保留 / 演进 / 新增）
- ✅ Evolution Delta 计划表（每屏每档要演进的维度）
- ✅ Component pool 索引 + source-flow 校验
- ✅ HTML 草稿：真字体、真 token、真 CSS shadow/gradient/flex
- ✅ 三档梯度的概念区分（微 = 信息卡 / 中 = 选项列表 / 大 = hero 舞台）
- ✅ Self-check 机械检查（token 纪律、LOCK 边界、icon 白名单、Before 真截图）
- ✅ 素材 prompt（images2 mood reference）

## AI 做不到的事（实测撞墙）

- ❌ **视觉判断力**：知道"应该有 hero"但选不出"hero 多大才对"。会按规则做 152px，但"152px 是不是真的 hero"答不上来
- ❌ **节奏拍板**：会摆元素，但元素之间的呼吸 / 气接 / 停顿，做不出来
- ❌ **"为什么这么摆" 的设计意图**：执行 spec 时是机械，没有"我做这个选择因为..."的判断链
- ❌ **bold creative direction**：给 gold-ref signature moves，会"合规引用"（写个 radial-gradient），但做不出"真敢做大"的胆量
- ❌ **工艺收口**：大改档总像"中改 + 装饰"，砍不掉次要、压不响主要

## 失败模式：递归的 compliance

每次 self-check fail 都会被翻译成"加一条更严的 spec"，例如：
- "三档差异不够" → 加规则"大改必须引用 gold-ref ≥ 2 个签名手法"
- "签名手法看不到" → 加规则"radial gradient 大小 ≥ 336px, opacity ≥ 0.18"
- "还是不够 wow" → 加规则"数字 152px, glow 双层"

每条 spec LLM 都能合规，但产出仍然没有设计判断。**问题不是 spec 不够严，是判断不能 spec 出来**。

## 战略结论

本 skill 不再追求"AI 出终稿"。重新定位为：

```
研究 + 脚手架助手
  ├─ 把 14 字段研究全做完
  ├─ 把 DNA / token / diff brief 全做完
  ├─ 把 Evolution Delta 计划全做完
  ├─ 出 competent HTML 草稿 (有方向, 但不是终稿)
  └─ 设计师拿 HTML 草稿当参考, 在 Pencil/Figma 里收终稿
```

设计师省下 80% 的研究 + 脚手架时间，把这 80% 时间叠加到 20% 的视觉判断 + 工艺收口上——这才是 UI Master 真实能交付的价值。

## 何时可以重新挑战这道墙

- 当 LLM 在 UI 美学训练上明显跨过一个阶段（例如新一代模型在 UI design benchmark 上有 step change）
- 当出现专门为 UI 设计训练的工具（不是通用图像 / 通用 HTML 模型）
- 当 vision critique + 自我迭代循环被验证能把"compliance"提升为"intent"

在那之前，不要"再加一条更严的 spec"——已经验证过 6 次，不会赢。

## 这个 ceiling 影响的下游决策

- **杠杆 3（视觉批判循环）** 仍然有价值，但**不是用来突破美学天花板**，是用来：
  - 检测 compliance 漏洞（错位 / 间距异常 / token 漂移）
  - 在"合规"层面做自动 QA
- **黄金参考库扩充** 仍然有价值，提升的是 brief / 方向准确度，**不是直接提升 AI 出图的美学**
- **images2 素材层** 仍然有价值，AI 在通用插画 / mood 上比 UI 上强
- **不要再投入"让 AI 自动出终稿"方向的工作**
