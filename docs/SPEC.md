# SPEC — 行为事实来源索引

本文件是 `docs/specs/` 的索引与使用规则。迁移自原 OpenSpec 治理（2026-12 简化）。

## 事实优先级 (Source-of-truth priority)

**`docs/specs/` 是行为事实来源；`docs/specification/中药材细胞器基因组鉴定与Nextflow规范开发总方案_v1.1.1.md` 是冻结的需求与科学依据来源。两者冲突时以 specs 的现行状态为准；冲突必须通过显式决策（`DECISIONS.md` / `docs/decisions/`）解决，禁止任何一方静默覆盖。**

- 想知道 pipeline **今天实际做什么** → 读 `docs/specs/`。
- 总方案 v1.1.1 是冻结的早期需求/科学参考，**不得**为了迁就代码而原地改写；同样不得为了让代码"符合总方案"而静默改 specs 却不留决策记录。
- 修改行为 ⇒ 同一 PR 必须同步修改对应 spec 文件与 nf-test 断言。

## Spec 域索引

| 域                                                                    | 内容                                                          |
| --------------------------------------------------------------------- | ------------------------------------------------------------- |
| [scope-routing-and-input](specs/scope-routing-and-input.md)           | 三 entry 鉴定范围、显式路由原则、输入数据合同                 |
| [plant-short-read-analysis](specs/plant-short-read-analysis.md)       | 植物短读长组装 + identify（M1）                               |
| [plant-long-read-analysis](specs/plant-long-read-analysis.md)         | 植物长读长（ONT/CycloneSEQ）评估、拓扑证据标准                |
| [animal-short-read-analysis](specs/animal-short-read-analysis.md)     | 动物短读长线粒体组装、NUMT 风险（M2，MitoFinder 路线）        |
| [animal-long-read-analysis](specs/animal-long-read-analysis.md)       | 动物 ONT 招募诊断、实验组装对比                               |
| [hybrid-reference-build](specs/hybrid-reference-build.md)             | M4 混合参考构建：冻结输入、六臂对比、路由选择、CANDIDATE 封顶 |
| [evidence-decision-and-status](specs/evidence-decision-and-status.md) | 证据组合判定、机器可读状态模型、"无法判定"是合法输出          |
| [asset-tool-and-policy](specs/asset-tool-and-policy.md)               | 工具准入分级、policy pack、占位阈值必须留痕                   |
| [provenance-and-release](specs/provenance-and-release.md)             | 运行审计包、发布门禁、禁止无痕覆盖已发布版本                  |
| [validation-and-go-no-go](specs/validation-and-go-no-go.md)           | 工程/科学验证分离、CycloneSEQ 转移验证、盲样框架              |

## 历史沿革

原 OpenSpec 变更历史（proposal/design/tasks/VALIDATION 及更早的归档 evidence）保留在 git 历史中，可用
`git log --all -- 'openspec/**'` 检索，例如：
`git show origin/dev~:openspec/changes/archive/2026-08-09-m1-closeout-identify-honesty/proposal.md`。
当前 `docs/evidence/` 下的冻结证据（M4 六臂、common-callability、m4 审计）由原 `openspec/changes/**/evidence` 原样迁来，sha256 manifest 未变。
