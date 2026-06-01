# Data Card Variants

## primary-metric

- 单个核心指标。
- 适合健康分、余额、完成率。

## split-metric

- 左右两组数据。
- 适合收入 / 支出、完成 / 待办。

## trust-led

- 数据下方加入隐私、同步、合规说明。
- 用于健康、金融、敏感数据。

## 状态替换

- empty：替换 value 为“暂无数据”，CTA 指向首条记录。
- loading：label、value、trend、progress 全部 skeleton。
- error：显示错误标题和重试按钮。
- extreme：最大数值和最长单位必须不溢出。
