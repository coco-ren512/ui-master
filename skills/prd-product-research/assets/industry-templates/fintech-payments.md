# 金融/支付 行业模板

## 典型用户画像维度

- 收入阶段、资产规模、支付频率、风险偏好、信用状态、跨境需求、合规身份状态。

## 典型场景清单

- 发送或接收付款。
- 查看余额、预算、账单或投资组合。
- 完成身份验证和账户安全设置。
- 做交易、转账或订阅高级功能。

## 典型高频任务

- 查余额 / 交易记录。
- 付款 / 转账 / 收款。
- 分类预算和账单提醒。
- 身份验证和安全确认。
- 查看收益、风险和报告。

## 典型信任要求

- KYC / AML。
- PCI-DSS 与支付数据安全。
- 资金安全提示。
- 投资风险声明。
- 异常交易和账户恢复。

## 典型既有约束

- 合规地区差异。
- 支付通道和银行合作。
- App Store IAP 与金融服务边界。
- 强认证流程。

## 典型反模式

- 把收益承诺写成确定回报。
- 隐藏手续费。
- 把 KYC 延迟到高风险交易之后。

## 典型商业模式

- 主流：免费 + 交易手续费。
- 主流：订阅高级版。
- 非主流但可行：B2B API / interchange 分成。

## 典型 KPI / 北极星指标

- weekly transactions。
- asset under management。
- activated accounts。
- transfer success rate。
- card usage frequency。

## 竞品 / 商业模式 / 北极星指标

| 竞品 | 商业模式 | 北极星指标 |
|---|---|---|
| Wise（待补入库） | 交易手续费 + 汇率差 | completed transfers |
| Cash App（待补入库） | 交易手续费 + 金融服务 | weekly transactions |
| Robinhood（待补入库） | 交易 / 订阅 / 利息收入 | funded active accounts |
| Revolut（待补入库） | freemium + 订阅 | monthly active accounts |
| Chime（待补入库） | interchange + 金融服务 | direct deposit users |
| Venmo（待补入库） | 交易手续费 + 商户服务 | P2P payment frequency |
| PayPal（待补入库） | 交易手续费 | checkout volume |
