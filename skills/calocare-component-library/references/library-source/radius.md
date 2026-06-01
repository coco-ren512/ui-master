# Radius

圆角用于建立 CaloCare 的亲和感和移动端触控感，但不能所有元素都做成同一个大圆角。圆角要按层级使用：越小、越功能化的元素圆角越小；越强调点击、选择、承载内容的元素圆角越大。

## Radius Scale

| Token | Value | Usage |
| --- | --- | --- |
| `--cc-radius-2` | `2px` | Onboarding 细进度条、极细 bar、微型状态条 |
| `--cc-radius-8` | `8px` | 小图片裁切、小型图表块、紧凑数据 chip |
| `--cc-radius-9` | `9px` | `44-48px` 食物缩略图、搜索列表缩略图 |
| `--cc-radius-10` | `10px` | `72px` Meal plan 图片、稍大的食物图 |
| `--cc-radius-11` | `11px` | Search action tile、紧凑功能入口、方形工具按钮 |
| `--cc-radius-18` | `18px` | Onboarding choice card、标准白卡、meal card、rating card、challenge card |
| `--cc-radius-22` | `22px` | Bottom sheet 顶部圆角、log pill、较高的胶囊按钮 |
| `--cc-radius-24` | `24px` | 大卡片、scan/hero 容器、页面级主承载面 |
| `--cc-radius-28` | `28px` | 内嵌大视觉块、对比图形块、订阅视觉容器 |
| `--cc-radius-30` | `30px` | 仅保留给特殊大胶囊选择项；当前蓝湖性别选择页不使用 |
| `--cc-radius-31` | `31px` | `340 x 62` 底部主 CTA |
| `--cc-radius-pill` | `999px` | 标签、segment、progress、短 pill、非固定高度胶囊 |
| `50%` | circle | 圆形头像、加号/选中 action、cream badge；只用于宽高相等元素 |

## Component Usage

| Component / Scene | Radius | Notes |
| --- | --- | --- |
| Onboarding progress | `2px` or `999px` | 高度 `4px` 时可用 `2px`，较粗进度条用 pill |
| Onboarding choice card | `18px` | `048_启动性别选择.png` 中的性别选择卡为标准卡片圆角，不是大胶囊 |
| Onboarding option-list card | `18px` | 新版启动页里更像列表行的未选中选项，配 `#FAFAFA` 底色和 `#ECECEC` 边框 |
| Primary bottom CTA | `31px` | 与 `62px` 高度配套，保持完整圆润但不是自由 pill |
| Cream badge icon | `50%` | `40px` 或 `56px` 圆形米色底，宽高必须相等 |
| App standard card | `18px` | 首页卡片、meal card、rating card、challenge card 的默认圆角 |
| Large app card / hero card | `24px` | 首屏 summary、scan hero、订阅/Widget 大视觉容器 |
| Nested visual block | `28px` | 卡片内较大的图形块，外层卡片已经是 `18-24px` 时才使用 |
| Food thumbnail | `9-10px` | 44-48px 用 `9px`，72px 用 `10-12px`，不要做成全圆 |
| Search action tile | `11px` | 扫描、条码、语音、快速记录入口 |
| Search field | `22-25px` or pill | 按高度选择，视觉应接近胶囊搜索框 |
| Log / add pill | `22px` or `999px` | 固定 42-44px 高可用 `22px`，自适应高度用 pill |
| Bottom sheet | `22px 22px 0 0` | 只圆上两个角，下边贴底不圆 |
| Subscription plan card | `18px` | 选中态只变边框/阴影，不额外变圆角 |
| Challenge / macro progress | `999px` | 所有粗进度条使用 pill，fill 继承 track 圆角 |
| Bottom tab bar | `0` or top `22px` | 常规贴底 tab bar 不需要四角浮卡；底部弹层式导航只圆上角 |

## Page-Level Guidance

### Onboarding / Conversion

- 选择卡按当前蓝湖截图统一 `18px`，不要在同一组里混用 `18px` 和 `30px`。
- 底部主 CTA 统一 `31px`，按钮高度改变时再按高度的一半微调。
- 顶部返回按钮不需要背景圆角，保持 22x22 图标视觉盒。

### Home / Meal Plan

- 外层内容卡默认 `18px`；首屏主 summary 或大卡可用 `24px`。
- 卡片内部的食物图用 `9-10px`，不要做成圆形，因为食物照片需要保留可识别面积。
- 绿色 log 按钮用 `22px` 或 pill，和普通卡片圆角形成层级差。

### Search Components / Quick Log Layout

- 搜索框是独立输入组件，用 `25px` pill 圆角；选中/聚焦态只改描边、底色和 icon，不改变尺寸。
- 文字列表切换 tab 没有背景，不使用圆角；不要做成 pill segment。
- 四宫格功能入口是 layout pattern，tile 用 `11px`，让它看起来更像工具按钮，不像大内容卡。
- 食物列表行本身不一定需要圆角，使用白底行与分隔线即可；独立卡片行才用 `18px`。

### Scan / Subscription

- 真实食物 hero 可以是全宽无圆角，或大容器 `24px`；不要把照片缩得太小。
- 底部识别结果 sheet 使用 `22px 22px 0 0`。
- 扫描框角标不是 radius token，它是 overlay 图形，需保持直角扫描识别感。

### Challenge / Reward

- 徽章、奖章、金币类 icon 可以使用 circle 或自定义盾牌曲线，不强制套卡片圆角。
- 承载挑战信息的卡片仍用 `18px`，进度条用 pill。

## Do / Don't

Do:

- 用圆角表达层级：图片小圆角，卡片中圆角，CTA 大圆角。
- 同一组件组保持同一圆角，例如性别选择卡统一 `18px`。
- 圆形元素必须保持宽高相等。

Don't:

- 不要把所有卡片都做成 `30px`，会削弱层级并显得松散。
- 不要把食物缩略图做成圆形，除非它是头像/品牌标记。
- 不要在同一个页面随意混用 `16px`、`18px`、`20px`、`22px` 的卡片圆角；优先回到 token。
- 不要为了装饰给 tab 文本、普通标题、说明文案加圆角底。
