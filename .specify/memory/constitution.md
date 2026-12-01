# herbauth Project Constitution

> 本宪法是项目最高治理层（LEVEL 1），仅次于人类 Owner 的显式决策。
> 所有 Agent 与人类协作者 MUST 遵守。修改本宪法 = C5 级变更，需 Owner 批准并做全局影响审计。
> v1.1（2026-12-01）：Owner 批准轻量治理模式；保留质量与发布约束，减少重复 Gate 和文档。

## 1. Authority Model
- R1.1 Spec Kit 是唯一治理控制面。聊天、AI memory、README、Issue、代码注释均非权威来源。
- R1.2 权威层级：人类显式决策 > Constitution > Approved Project Vision > Approved Feature Spec > Approved Plan > Approved Tasks > Implementation > 运行证据 > 非正式记录。
  Vision 只约束方向、技术边界与路线图；不承载 Feature 级需求。
- R1.3 代码是"发生了什么"的事实，不是"应该是什么"的权威。代码与 Spec 冲突时 MUST 进入冲突判定，禁止自动任一边获胜。

## 2. Scope Governance
- R2.1 每个 Feature 是独立治理单元，默认走轻量闭环：specify → plan → tasks → implement → verify → close。日常推进仅维护 `spec.md`（需求）、`plan.md`（设计）、`tasks.md`（任务）和 `quickstart.md`（验收）；复杂设计可引用附属契约，但附属文件不得承载进度状态。其余评审与证据文件按需保留，不得重复抄写状态或验收正文。
- R2.1a Gate S/P/I/C 不再作为独立会议或重复审批步骤；已有 Gate 记录作为历史证据保留。需求或 Scope 批准仍归 Owner，关键歧义、受阻输入和发布限制继续 fail closed。受阻的正式发布或外部输入只阻塞其直接依赖，不阻塞可独立完成的实现与离线测试。
- R2.2 禁止静默扩 Scope：实施中发现"顺便可做"的功能，MUST STOP 并走变更流程。
- R2.3 禁止静默缩 Scope：不得因实现困难删除 Requirement、降低验收标准或修改测试使错误变 PASS。

## 3. Specification Rules
- R3.1 Spec 只写 WHAT/WHY/边界/验收；HOW 属于 Plan。
- R3.2 关键歧义未消除时 MUST fail closed（状态 BLOCKED），禁止 assume-and-continue。
- R3.3 Requirement 用稳定 ID（REQ-XXX），单义、可验证，禁用"合理""尽量"等无判定规则的词。ID 不复用，废弃标 RETIRED。

## 4. Implementation Boundaries
- R4.1 进入 Implement 后 Requirement/Scope 锁定。Agent 可写码、修缺陷、跑测试、报阻塞；不可改需求、改 Scope、静默重构架构、删困难 Task、篡改测试目标。
- R4.2 实施中发现设计错误：BLOCKED → 变更分类（C0–C5）→ 回到 owning layer → 重新走下游 artifact。
- R4.3 无上游 REQ/Plan 来源的 Task = orphan，INVALID，不得执行。

## 5. Failure Classification
- R5.1 Operational failure（环境/网络/依赖/容器失败）MUST NOT 解释为设计或需求失败。
- R5.2 状态词汇只用：PASS / FAIL / BLOCKED / UNKNOWN / NOT_APPLICABLE。
- R5.3 证据不足时标 UNKNOWN，禁止伪造 PASS。DONE = Spec批准 ∧ Plan一致 ∧ Tasks覆盖 ∧ 实现完成 ∧ `quickstart.md` 验收证据通过 ∧ 无未解释drift。完成状态直接记录在 `tasks.md` 并链接证据，不另建收敛评审流程。

## 6. nf-core Engineering Rules
- R6.1 所有分析步骤 MUST 是符合 nf-core modules 规范的独立 module（含 meta.yml、stub、nf-test）；优先复用 nf-core/modules 官方模块，禁止重造轮子；官方缺失的（如 GetOrganelle、MitoFinder）建本地 module 且按官方格式编写。
- R6.2 每个 Feature 关闭前 MUST 通过：`-profile test,docker` 全流程测试、`nf-core pipelines lint`。
- R6.3 参考数据库、工具版本、容器镜像 MUST 参数化并固定版本，禁止硬编码路径与 latest 标签。大型参考库不入仓库；测试用 mini 数据集放 assets/。
- R6.4 鉴定准确性验收 MUST 基于已知成分的人工混合物（mock community）证据，不得以"能跑通"作为鉴定能力证据。

## 7. Change Control
- R7.1 变更分级：C0 措辞 / C1 澄清 / C2 设计 / C3 需求行为 / C4 Scope / C5 宪法。回退到对应 owning layer 更新受影响的下游文件；不得为每次变更机械新增提案、评审或自检文件。C3–C5 仍需 Owner 明确批准。
- R7.2 Drift（Spec/Plan/Tasks/Code/文档/工具链不一致）MUST 显式暴露、分类，在 owning layer 解决。
- R7.3 Vision 的修改按 C3 级流程处理（Owner 批准 + 下游 Feature 影响检查）。

## 8. AI Agent Permissions
- R8.1 Agent 对 Constitution/Spec/Plan/验收标准：READ+PROPOSE，WRITE 受控，APPROVE 归人类。Agent 永远无 silent override authority。
- R8.2 Agent 可执行任务、运行验证并记录机器证据，但不得代替 Owner 批准需求、Scope 或正式发布。Agent 勾选 Task 时必须在该 Task 下附可复现命令和产物路径；无证据保持未完成或 UNKNOWN。T008 和 Feature 整体 Close 仍需 Owner 明确确认，确认直接记录在 `tasks.md`，不得为此新增 Gate 或评审文件。

## 9. v1.1 全局影响审计

- R2.2–R5.2、R6、R8 的科学边界、失败分类、测试、版本固定和 Owner 审批要求不变。
- F1a 的 D1 药典核验仍是正式 `v1.0.0` 发布阻塞项；Taxonomy 快照仍是依赖该快照的构建与验证阻塞项；二者不再阻塞独立编码和离线测试。
- 既有 Gate S/P 与独立评审记录保留为历史，不再要求补齐形式化 Gate I/C 才能编码或关闭 Feature。
- 新 Feature 默认只维护 R2.1 指定的四个核心文件；高科学风险或 Owner 指定场景可增加专项评审，但不得恢复默认的多层文档仪式。
