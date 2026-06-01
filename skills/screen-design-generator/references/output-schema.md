# Output Schema

最终报告固定使用以下结构。

```markdown
# Screen Design Report

## 页面类型

- 类型：home
- 页面意图：

## 上游引用

- Product Research Brief：
- Style Direction Brief / DESIGN.md：
- Component Library：
- Research Gaps：

## 变体差异表

| 变体 | 定位 | style pack | 密度 | 层级 | 组件主导 | CTA 强度 | 风险 |
|---|---|---|---|---|---|---|---|
| A 稳妥版 |  |  |  |  |  |  |  |
| B 风格化版 |  |  |  |  |  |  |  |
| C 异维度版 |  |  |  |  |  |  |  |

## 推荐方案

- 推荐：
- 原因：
- 不推荐项：

## 输出文件清单

### HTML 主路径（迭代模式默认 + 0-1 HTML 模式）

- `./screens-html/index.html`：入口
- `./screens-html/_tokens.css`：token 文件（语义命名）
- `./screens-html/<screen-id>.html`：每屏 3 档草稿
- `./screens-html/<screen-id>-before.html`：Before 真截图（仅迭代模式）
- `./screens-html/evolution-delta-plan.md`：Evolution Delta 计划表（仅迭代模式）
- `./screens-html/mood/`：可选 mood 参考图
- `./assets/illustration-prompts.md`：素材 prompt 清单（按 asset-image-gen-tool.md 5 条规则）

### Pencil 路径（legacy）

- `.pen` 文件：
- 主画板：
- 5 态画板：
- 缩略图：

## 自检通过情况

- Token 合规：
- 组件复用率：
- 5 态完整：
- 可访问性：
- 变体差异度：

## 缺失资产清单

- icon：
- 插图：
- 图片：
- 空态资产：
- 组件缺口：

## Figma 导入

按 `workflows/handoff.md` Figma 导出段：

- 推荐路径：html.to.design 插件 + 本地 http.server
- screens-html 位置：`./screens-html/`
- `_tokens.css` 语义命名映射为 Figma Local Variables 的命名空间：
  `brand/* | text/* | surface/* | stroke/* | space/* | radius/* | shadow/*`

## Anti-Pattern / Research Gap

- L1：
- L2：
- 其它：

## 下游分流建议

- 资产生成：
- 动效：
- 组件库补齐：
- handoff 标注：

## 下一步建议（next-step）

按 `workflows/handoff.md` "下一步建议协议" 强制 4 步推理后输出：

```markdown
按推进价值排序：

1. **<动作>** — <解锁了什么 / 关闭了什么风险>。预估 effort：<S / M / L>
2. **<动作>** — <理由>。预估 effort：<S / M / L>
3. **<动作>** — <理由>。预估 effort：<S / M / L>
```

- 1-3 条
- 禁空话（"完善细节 / 优化页面"）
- 禁违反 LOCK 项 / 越 AI 设计天花板
- 禁重复历史会话已建议过的
```
