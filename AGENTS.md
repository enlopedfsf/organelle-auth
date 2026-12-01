# AGENTS.md — organelle-auth 操作契约

中药材细胞器基因组鉴定 Nextflow pipeline（nf-core 骨架）。单人 + AI 代理开发。**先读本文件再动手。**

## 信息架构（去哪找什么）

| 问题                    | 去处                                                     |
| ----------------------- | -------------------------------------------------------- |
| pipeline 现在实际做什么 | `docs/specs/*.md`（行为事实来源，索引见 `docs/SPEC.md`） |
| 冻结的需求与科学依据    | `docs/specification/总方案_v1.1.1.md`（不可原地改写）    |
| 重大决策及其理由        | `DECISIONS.md` → `docs/decisions/<topic>.md`             |
| 冻结的实验证据（M4 等） | `docs/evidence/`（sha256 manifest 校验）                 |
| 工具准入/假设登记       | `registries/tools.yaml`、`registries/hypotheses.yaml`    |
| 阈值与 policy pack      | `policies/`、`assets/reason_codes.yaml`                  |

冲突处理：specs 现行状态为准；分歧必须写成 ADR，**禁止静默覆盖任何一方**。

## 工作流（轻量，不要加戏）

1. 一个改动 = 一个短分支（寿命以天计）或直接 dev 提交；合并即删分支。git 历史就是归档，**不建 archive 分支、不建 per-change 目录**。
2. Conventional commits（`feat/fix/docs/chore` + scope）。
3. 行为变更 ⇒ 同一 PR 改对应 `docs/specs/<domain>.md` + nf-test 断言 + `nextflow_schema.json`（如适用）。
4. 提交前本地跑：`nf-test test --profile +docker`（相关模块）+ `nf-core pipelines lint`；CI 的 T0 静态门（`.github/scripts/check_schema_traceability.py`）必须绿。
5. PR 填 `.github/PULL_REQUEST_TEMPLATE.md`；科学行为变更须对 spec 做交叉核对。

## 什么时候才办"仪式"

平时不冻结、不预注册、不审计。**只在两个时刻**做全量证据冻结：

1. **出科学结论**（发文章/报告/对外声称）
2. **打 release tag**

流程：输入清单 + `sha256sum` manifest + 运行命令/环境记录 → 存入 `docs/evidence/<name>/`；打 tag（发布时加 Zenodo DOI）。产物等级封顶等约束见 `docs/specs/provenance-and-release.md` 与 `DECISIONS.md` D6。

## 决策记录

触发条件：改变科学行为、路由选择、阈值语义、工具准入、发布状态。写法：`docs/decisions/<topic>.md` 一页（背景/决定/理由/影响/状态），`DECISIONS.md` 加一行。

## 红线（对 AI 代理）

- 不得重建任何流程框架（OpenSpec 式 proposal/design/tasks、per-milestone 目录、变更包）。
- 不得新建 git worktree，除非用户明确要求；用完即删。
- 不得静默调整 `policies/`、`registries/`、`assets/reason_codes.yaml` 里的任何阈值或分级；改动必须留痕（版本注释 + ADR 或 PR 说明）。
- 不得将任何 assembly 标记为 `REFERENCE` 级（当前封顶 `CANDIDATE`，见 DECISIONS.md D6）。
- 引用旧 OpenSpec 资料时用 `git log --all -- 'openspec/**'` 检索历史。
