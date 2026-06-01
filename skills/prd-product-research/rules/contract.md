# Quality Contract

## 必守规则

1. `SKILL.md` 只做导航，不当百科全书。
2. 本 skill 不能依赖某一台机器的用户名、绝对项目路径或固定 PRD 文件名。
3. 输出字段必须符合 `references/brief-schema.md`，不新增非 schema 字段。
4. 同一条规则不要散落多处；详细说明进 `references/` 或 `workflows/`。
5. 竞品库和 taxonomy 引用 `style-direction-generator`，不要复制资产。

## 产品研究红线

- 不在硬卡字段缺失时输出最终 brief。
- 不把行业模板推断写成 PRD 明示事实。
- 不做风格定调。
- 不假装做过用户访谈。
- 不评价产品对错，只标证据、缺口和风险。
- 不静默覆盖 `./research/` 里的既有文件。

## 共享版 Skill 的最低要求

- 可直接解压到 `${CODEX_HOME:-$HOME/.codex}/skills/`。
- 内含完整 workflows、references、assets、evals 和校验脚本。
- 7 个行业模板都含竞品、商业模式、北极星指标。
- 8 个合成 eval + 1 个真实 PRD 占位齐全。

## 推荐审计点

- `description` 是否清楚说明触发、排除和产出。
- workflows 是否覆盖两个 Review 节点。
- red card 是否需要用户显式放行。
- anti-pattern 是否都有 level、reframe 问题和话术。
- `validate_brief.sh` 是否通过。
