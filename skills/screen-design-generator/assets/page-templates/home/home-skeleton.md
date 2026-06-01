# Home Skeleton

## 适用范围

MVP 只实现首页。首页负责让用户在打开 App 后快速理解当前状态，并进入最重要任务。

## 必备 iOS chrome（所有画板强制）

- 画板根 frame **固定 390×844**，不用 fit_content。
- **顶部状态栏**（status-bar，390×~50）：时间 9:41 + 信号 / WiFi / 电池，全宽不内缩。
- **底部 home indicator**（390×34）：居中横条 pill，全宽。
- 结构顺序：`status-bar → content-area(fill) → tab-bar → home-indicator`。
- content-area 超出可视高度时正常裁切（模拟滚动）。

## 必备 section（content-area 内）

1. `nav-bar`：日期、用户身份、设置或通知入口。
2. `hero`：一句主叙事 + 关键指标。
3. `data-card`：最核心数据或资产状态。
4. `cta-block`：主行动。
5. `tab-bar`：底部导航（位于 content-area 下、home-indicator 上）。

## 可选 section

- `card-grid`：2x2 / 3x2 次级数据或快捷入口。
- `empty-state`：首次使用、无数据、未授权、权限缺失。

## 顺序约束

- 默认：`nav-bar → hero → data-card → card-grid → cta-block → tab-bar`
- 任务优先：`nav-bar → hero → cta-block → card-grid → data-card → tab-bar`
- 网格优先：`nav-bar → card-grid → data-card → cta-block → hero → tab-bar`

## 首屏原则

- 首屏必须出现主状态或主任务。
- 主 CTA 不得被低优先级卡片挤出首屏。
- 信任说明放在高风险操作附近。
- 底部 tab bar 高度固定。

## 画板建议

- 移动端默认宽度：390。
- 默认高度：844。
- 单个 section 之间 gap 取自 `DESIGN.md` spacing token。
- 横向对比时，3 个主变体画板间距不小于 80。
