# UI Master

> A 4-skill design generation pipeline for Claude Code / Codex CLI.
> Turn PRD → research brief → style direction → component library → page draft，让设计师把时间留给"判断"。

## 🎯 什么是 UI Master

UI Master 是一组 Claude Code / Codex 的 [skill](https://docs.claude.com/en/docs/claude-code/skills)，
按设计流水线分工协作，帮设计师把"需求 → 设计"中间 80% 的研究 + 脚手架工作自动化，
**让设计师把时间留给那 20% 的判断**。

**不是终稿生成器**。AI 在 UI 设计上有清晰天花板——能做合规执行 / token 纪律 / layout 装配 /
组件复用 / 研究文档；做不到设计师的视觉判断 / 工艺收口 / 节奏拍板。

## 📐 流水线

```
   ┌─────────────────────────────┐
   │  prd-product-research       │  自然语言需求 → 结构化 14-字段研究 brief
   └──────────────┬──────────────┘
                  │ ./research/product-research-brief.md
                  ▼
   ┌─────────────────────────────┐
   │  style-direction-generator  │  研究 brief + 黄金参考库 → 风格方向 brief
   └──────────────┬──────────────┘  + semantic token contract（CSS 变量命名约定）
                  │ ./style/style-direction-brief.md (0-1)
                  │ ./style/iteration-direction-brief.md (iteration)
                  ▼
   ┌─────────────────────────────┐
   │  calocare-component-library │  组件库维护（蓝湖导出 + 沉淀规范）
   └──────────────┬──────────────┘
                  │ ./component-library/
                  ▼
   ┌─────────────────────────────┐
   │  screen-design-generator    │  研究 + 风格 + 组件 → HTML 视觉草稿
   └──────────────┬──────────────┘  + Figma 导入引导 + handoff 报告
                  │
                  ▼
       设计师在 Pencil / Figma 落终稿
```

## ⚙️ 安装

需要先装好 [Claude Code](https://claude.com/claude-code) 或 [Codex CLI](https://github.com/openai/codex)。

```bash
git clone <YOUR_PRIVATE_REPO_URL> ~/ui-master
cd ~/ui-master
./INSTALL.sh
```

脚本会把 4 个 skill 通过 symlink 接入 `~/.codex/skills/` 和 `~/.claude/skills/`。
**改本仓库 `skills/` 下的文件 = 立即对两个 CLI 生效**，不用重装。

## 🚀 使用

在 Claude Code 或 Codex 任意会话里：

```
/prd-product-research         # 自然语言需求 → 结构化研究 brief
/style-direction-generator    # 研究 brief → 风格方向（含可消费的 semantic token）
/calocare-component-library   # 维护组件库（蓝湖导出 + 沉淀）
/screen-design-generator      # 研究 + 风格 + 组件 → HTML 草稿 + handoff
```

典型流程：在一个项目目录下按顺序跑 PRD → Style → Screens（component library 只在需要时跑）。

## 📁 仓库结构

```
ui-master/
├── README.md            （本文件）
├── INSTALL.sh           symlink 4 skill 到 ~/.codex/skills + ~/.claude/skills
├── skills/
│   ├── prd-product-research/
│   ├── style-direction-generator/
│   ├── calocare-component-library/
│   └── screen-design-generator/
├── docs/
│   ├── pipeline.md          流水线详解 + 数据流契约
│   ├── readdy-patterns.md   从 readdy.ai 借鉴的 7 个 prompt 工程模式
│   └── examples/            示例 brief / 输出（待补）
└── .gitignore
```

## 🔧 开发约定

- skill 源代码 = `skills/<name>/`
- 改完任何 skill 的 markdown，Codex / Claude Code 下次启动新对话自动生效（无需重启 CLI）
- 不要在 `skills/<name>/` 下放业务项目数据（brief / 输出稿等），那些应该放在跑 skill 的 cwd
- 任何 client / NDA 相关资料**不要 commit**

## 📚 文档

- [docs/pipeline.md](docs/pipeline.md) — 流水线 + 数据流契约 + stage 分流
- [docs/readdy-patterns.md](docs/readdy-patterns.md) — 借鉴模式总结

## 🔒 这是私有仓库

仅团队内部使用。

- 不要 fork 到公有 repo
- 不要把 client 数据 / brief / 输出稿放进来
- 不要把第三方逆向产物（含 system prompt）放进来——会触发 ToS 风险

## 📄 License

Internal use only.
