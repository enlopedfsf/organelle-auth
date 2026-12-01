# DECISIONS — 重大决策索引

一页一条，详情在 `docs/decisions/<file>`。规则：**改变科学行为、路由选择、阈值语义、工具准入或发布状态的决策**才进本表；工程细节不进。

| #   | 日期       | 决策                                                                  | 状态                    | 详情                                                                                                             |
| --- | ---------- | --------------------------------------------------------------------- | ----------------------- | ---------------------------------------------------------------------------------------------------------------- |
| D1  | 2026-08    | M0 lint 偏差以 ADR 留痕，不静默偏离 nf-core                           | 生效                    | [docs/decisions/m0-lint-advisory-deviations.md](docs/decisions/m0-lint-advisory-deviations.md)                   |
| D2  | 2026-08    | 里程碑 CI workflows 设计                                              | 生效                    | [docs/decisions/milestone-ci-workflows.md](docs/decisions/milestone-ci-workflows.md)                             |
| D3  | 2026-08-09 | identify reason code 语义拆分 + 占位阈值留痕 + 污染门径 dormant       | 生效                    | [docs/decisions/identify-reason-codes-and-thresholds.md](docs/decisions/identify-reason-codes-and-thresholds.md) |
| D4  | 2026-08-11 | 植物长读长走 reference-first；PMAT2 仅实验层，后终止 DROP             | PMAT2 已 DROP           | [docs/decisions/plant-long-read-route-and-pmat2.md](docs/decisions/plant-long-read-route-and-pmat2.md)           |
| D5  | 2026-08-12 | 拓扑结论只认完整独立比对证据，计数不构成证据                          | 生效                    | [docs/decisions/topology-evidence-standard.md](docs/decisions/topology-evidence-standard.md)                     |
| D6  | 2026-08-14 | M4 路由选择：plant R1P1 / animal CONDITIONAL；assembly 封顶 CANDIDATE | 生效（blockers 未解除） | [docs/decisions/m4-route-selection-and-grade-cap.md](docs/decisions/m4-route-selection-and-grade-cap.md)         |
| D7  | 2026-08-22 | CycloneSEQ 转移验证 = PENDING_REAL_DATA（基础设施受阻）               | blocked                 | [docs/decisions/cycloneseq-transfer-status.md](docs/decisions/cycloneseq-transfer-status.md)                     |
| D8  | 2026-12-01 | 废除 OpenSpec 变更机器，改用轻量 spec + ADR 治理                      | 生效                    | 本仓库重组提交（chore/governance-simplification）                                                                |

新增决策：在 `docs/decisions/` 建一个 `<topic>.md`（背景/决定/理由/状态，≤1 页），并在上表加一行。同名更新状态时直接改表。
