# Bold Colorblock Fintech

## Basic

- Pack ID: bold-colorblock-fintech
- Version: 0.1.0
- Priority: P1 candidate; strong for youth-facing fintech / money / social-money products.
- Name: Bold Colorblock Fintech
- Created from: user-provided reference images (Payout-style fintech, study app, camera app) anchored on 2026-05-21; reference-first extraction, no third-party assets copied.
- Source type: reference-anchored-synthesis
- Region fit: US/EU consumer mobile, iOS roomy layout.
- Best for: 年轻用户的 fintech / 账单分摊 / 收付款 / social-money / 记账
- Avoid for: 成熟保守银行、企业 dashboard、需要极简冷静的合规工具

## Visual DNA

- Mood: 大胆、年轻、自信、有活力但不廉价；playful-premium。
- 核心手法：**大胆实色色块**（不是渐变浑色）+ **酸橙绿签名色** + **粗重 chunky 字** + **奶油底高对比** + **填充图标**。
- Palette: 奶油底 #F4EFE3，ink navy #17213B（文字/导航），色块：天蓝 #8FCDEF / 薰衣草紫 #9B82F7 / 酸橙绿 #CBF53D（签名）/ 珊瑚 #F5876B。
- Surface: 大圆角实色卡（radius 24-28），每个功能一个饱和色块，不混渐变。
- Shape: 大圆角，触控 ≥44px，色块之间留白充足。
- Typography: 粗体 800 chunky display；**大数字分级**（整数巨大 + 货币符/小数缩小、小数半透明）。
- Layout: 留白大气、节奏有重点；余额/主数字是焦点。

## Color Roles

- Background: #F4EFE3（warm cream，状态栏同色做沉浸）
- Ink / text / nav: #17213B
- Block-blue: #8FCDEF（余额/信息卡）
- Block-purple: #9B82F7（主操作如结算/发送）
- Block-lime: #CBF53D（签名强调：次操作、active 导航、pill、头像环）
- Block-coral: #F5876B（点缀/头像）
- Muted text: #7C7766
- Success: #16A34A（仅文字+图标，非纯色）
- 强调色克制原则：lime 是签名但不滥用，只用于 active/强调/pill。

## Component Grammar

- Balance card: 实色块（天蓝），大数字分级，USD pill（半透白），lime "查看" pill。
- Action cards: 2 个并排饱和色块（紫=主操作 + lime=次操作），大胆 phosphor 粗箭头在左上，右下小圆 chevron。
- Avatars: 圆形 + lime 描边环（3px），首字母粗体；金额在下方。
- Tab bar: **不抄参考**。navy 浮动胶囊 + active 项展开显示标签（lime pill + 图标 + 文字），其余仅图标 muted。soft drop shadow。
- CTA: ink 黑或紫色块，粗体白字。
- 信任说明: 小字 muted，放主操作附近。

## Asset Rules

- Icons: **phosphor 字体族**（weight 600-700，填充/粗重形态）。**不要用细线 lucide / Material Symbols**（Material 在 Pencil 渲染为 fallback 星芒，不可用；见 [[pencil-mcp-filepath-gotcha]] 同目录 icon 笔记）。
- 图标统一：tab/功能/箭头/状态同族同字重。
- Illustrations / 3D: 可选立体小物点缀（参考图常见），克制使用。
- Photos: 仅授权或用户素材。

## Match Signals

- Strong: 年轻 fintech、账单分摊、收付款、social-money、记账、Gen-Z money。
- Medium: 一般 consumer，需要活力但偏工具。
- Weak: 只是喜欢配色。
- Do not match: 成熟银行严肃感、企业后台、极简冷静合规工具。

## Product-Fit Adjustments

- Trust: 即使活泼也保留 KYC/费用/隐私清晰；信任说明放高风险操作附近。
- Density: iOS 宽松，大留白；重复操作页可略紧。
- Accessibility: 色块上文字用 ink navy 保证对比；状态不靠纯色。

## Keep / Adapt / Avoid

Keep:
- 大胆实色色块 + 酸橙绿签名 + 粗体 + 大数字分级 + 填充图标 + 展开式 tab。

Adapt:
- 色块配色可换（保持饱和+和谐，不出浑浊中间调）。
- 留白密度按页面。

Avoid:
- 渐变堆色 / 彩虹乱配（俗）。
- 细线图标（线框感）。
- 状态栏与底色不连续（破沉浸）。
- 抄参考的 tab，要 product-fit 重设计。

## Prompt Guide

Create a youth-facing fintech mobile direction using bold saturated color blocks (sky/lavender/lime/coral) on warm cream, lime as signature accent, chunky 800 type with size-graded big numbers, phosphor filled icons, and a navy floating tab with an expanding active label. Keep KYC/fee/GDPR trust cues. iOS roomy layout, immersive status bar.

Negative constraints:
- No muddy gradients, no rainbow over-coloring, no thin-line icons, no Material Symbols (renders broken in Pencil), no copied reference tab.
