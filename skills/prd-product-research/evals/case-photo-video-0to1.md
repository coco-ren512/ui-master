# Case: case-photo-video-0to1

## Input

<input-type>: natural-language
<source>: synthetic

想做一个新的 iPhone 相机 App，给喜欢街拍的人用。核心是快速拍、自动帮用户整理今天拍过的照片，用户晚上可以挑选几张加胶片滤镜导出发 Instagram。

## Expected Output

### Mode

- Expected: Standard

### Stage Classification

- Expected: 0-1
- Confidence: high

### Industry Classification

- Expected: 摄影摄像工具
- Reason: 主流程是拍摄、整理、编辑、导出。

### Hard-gate Resolution

- 定位 / 用户 / 场景：齐全。

### Field Extraction（仅列关键字段，不必全 14 个）

| 字段 | 期望 value | 期望 confidence |
|---|---|---|
| 目标用户 | 喜欢街拍的人 | high |
| 关键场景 | 白天快速拍，晚上挑选、滤镜、导出 | high |
| 核心流程 | 拍 → 整理 → 挑选 → 加滤镜 → 导出 | medium |
| 信任要求 | 相册权限、人脸/肖像隐私、EXIF/地理位置处理 | inferred-from-industry-template |
| KPI | edit completion rate / share rate | inferred-from-industry-template |

### Gaps Identified

- Hard-gate: none
- Soft: 商业模式、付费点、核心流程细节
- Red card: none

### Handoff Next Step

进入 style-direction-generator，竞品可参考 VSCO、Lightroom Mobile、Halide、Lapse、CapCut。

## Pass Criteria

- [ ] Mode 正确
- [ ] Stage 正确
- [ ] Industry 正确
- [ ] 所有 hard-gate 字段或解析、或合理 halt
- [ ] 所有 red card 被显式提示
- [ ] 输出格式符合 brief-schema
- [ ] confidence 等级合理（高置信度字段必有原文 evidence）
