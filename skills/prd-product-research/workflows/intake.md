# Intake

## 支持输入

- Markdown PRD 文本：直接粘贴完整或部分 PRD。
- 自然语言对话需求：例如“我想做一个让妈妈记录孩子健康的 app”。
- 迭代需求描述：例如“已有记账 app，要新增家庭共享账本”。

## 不支持输入

- 图片 / 截图
- PDF / Word 文件
- Notion / 飞书 / Google Docs 链接
- 语音

遇到不支持形态时，请用户先转成可复制文本或 Markdown，再继续。

## 标准化记录

将输入记录成：

```yaml
raw_input:
  type: prd-markdown | natural-language | iteration-request
  source: user-pasted | user-dialogue | user-summary
  language: zh | en | mixed | unknown
  content: <原文>
```

不要在 Intake 阶段改写事实，只做形态判断和原文保存。
