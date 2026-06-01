# Industry Taxonomy

7 个 MVP 行业用于产品研究归类。若无法归类，标 `其他` 并在 Review 1 让用户确认。

## 1. 健康/医疗/Wellness

- id: `health-wellness`
- 别名/关键词：健康、医疗、wellness、fitness、nutrition、sleep、mental health、period tracking、therapy、clinic、symptom、habit health
- 算：健康记录、身心健康、运动恢复、营养、睡眠、女性健康、轻医疗服务。
- 不算：纯社交运动社区按主任务归社交；纯硬件管理工具按效率或其他。
- 默认：欧美 iOS，订阅主导，信任要求高。

## 2. 金融/支付

- id: `fintech-payments`
- 别名/关键词：金融、支付、记账、钱包、投资、banking、payment、budget、trading、crypto、loan、card、transfer
- 算：支付、转账、理财、预算、投资、银行卡、交易。
- 不算：普通电商结账页；只展示报表的企业 BI 按效率 SaaS。
- 默认：欧美 iOS，合规与资金安全优先。

## 3. AI 工具/生产力

- id: `ai-productivity`
- 别名/关键词：AI、LLM、chatbot、assistant、agent、生成、总结、写作、copilot、workflow automation
- 算：AI 助手、AI 搜索、会议总结、写作、自动化生产力。
- 不算：只是含少量 AI 推荐的健康/金融/社交产品，按主任务归行业，AI 作为功能标签。
- 默认：欧美 iOS，订阅或 usage tier。

## 4. 社交/社区

- id: `social-community`
- 别名/关键词：社交、社区、UGC、feed、chat、messaging、friends、followers、community、creator、匿名、校园
- 算：关系、内容发布、社群讨论、好友互动、UGC 内容流。
- 不算：创作工具里的发布功能；健康打卡里的好友榜。
- 默认：欧美 iOS，广告 / freemium / 订阅去广告。

## 5. 效率工具/SaaS

- id: `efficiency-saas`
- 别名/关键词：效率、SaaS、B2B、团队协作、project management、CRM、calendar、todo、notes、workspace、workflow
- 算：笔记、任务、项目管理、团队协作、日历、工作流、企业工具。
- 不算：AI-first 助手按 AI 工具；图像编辑/绘画按创作工具。
- 默认：欧美 iOS，可个人订阅或团队订阅。

## 6. 摄影摄像工具

- id: `photo-video-tools`
- 别名/关键词：摄影、摄像、photo、video、camera、gallery、album、filter、edit、timeline、shoot、capture、EXIF
- 算：拍摄、相册管理、照片/视频编辑、滤镜、时间线剪辑、发布前处理。
- 不算：从零绘制插画；纯社交相册如果主任务是好友互动则归社交。
- 默认：欧美 iOS，订阅 pro features 或一次性购买。

## 7. 图形/绘画工具

- id: `graphics-drawing`
- 别名/关键词：绘画、插画、graphic、drawing、canvas、brush、layer、vector、design、painting、sketch、asset、IP
- 算：从零创作、画布、图层、笔刷、矢量、图形设计、插画。
- 不算：照片滤镜和视频剪辑；模板化社交海报工具若主任务是设计可归本类。
- 默认：欧美 iOS，一次性购买或订阅。

## 跨行业冲突规则

- 健康 + 社交：若核心任务是记录、改善、诊疗、健康教练，归健康；若核心任务是关系和社区互动，归社交，并把健康信任要求作为补充。
- 金融 + AI：若 AI 只是分析助手，归金融；若核心产品是泛用 AI 助理，归 AI。
- 摄影 + 社交：若主流程是拍-编-发，归摄影摄像；若主流程是好友关系和内容流，归社交。
- 摄影 + 图形绘画：素材来自相册/相机并以编辑发布为主，归摄影摄像；空白画布、图层、笔刷为主，归图形/绘画。
- 效率 SaaS + AI：若 AI 是核心价值和交互入口，归 AI；若 AI 是已有协作产品的辅助能力，归效率 SaaS。

## 其他

- id: `other`
- 使用场景：7 个行业都不能覆盖，或 PRD 明示行业超出 MVP 范围。
- 处理：Review 1 必须确认，并在 gaps 中标“行业模板不可用，Standard 模式只能用通用上下文补全”。
