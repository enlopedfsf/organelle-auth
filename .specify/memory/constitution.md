# herbauth Project Constitution

> 本宪法是项目最高治理层（LEVEL 1），仅次于人类 Owner 的显式决策。
> 所有 Agent 与人类协作者 MUST 遵守。修改本宪法 = C5 级变更，需 Owner 批准并做全局影响审计。

## 1. Authority Model
- R1.1 Spec Kit 是唯一治理控制面。聊天、AI memory、README、Issue、代码注释均非权威来源。
- R1.2 权威层级：人类显式决策 > Constitution > Approved Project Vision > Approved Feature Spec > Approved Plan > Approved Tasks > Implementation > 运行证据 > 非正式记录。
  Vision 只约束方向、技术边界与路线图；不承载 Feature 级需求。
- R1.3 代码是"发生了什么"的事实，不是"应该是什么"的权威。代码与 Spec 冲突时 MUST 进入冲突判定，禁止自动任一边获胜。

## 2. Scope Governance
- R2.1 每个 Feature 是独立治理单元，独立走完 specify → clarify → Gate S → plan → checklist → Gate P → tasks → analyze → Gate I → implement → converge → Gate C。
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
- R5.3 证据不足时标 UNKNOWN，禁止伪造 PASS。DONE = Spec批准 ∧ Plan一致 ∧ Tasks覆盖 ∧ 实现完成 ∧ 验证有证据 ∧ Converge通过 ∧ 无未解释drift。

## 6. nf-core Engineering Rules
- R6.1 所有分析步骤 MUST 是符合 nf-core modules 规范的独立 module（含 meta.yml、stub、nf-test）；优先复用 nf-core/modules 官方模块，禁止重造轮子；官方缺失的（如 GetOrganelle、MitoFinder）建本地 module 且按官方格式编写。
- R6.2 每个 Feature 关闭前 MUST 通过：`-profile test,docker` 全流程测试、`nf-core pipelines lint`。
- R6.3 参考数据库、工具版本、容器镜像 MUST 参数化并固定版本，禁止硬编码路径与 latest 标签。大型参考库不入仓库；测试用 mini 数据集放 assets/。
- R6.4 鉴定准确性验收 MUST 基于已知成分的人工混合物（mock community）证据，不得以"能跑通"作为鉴定能力证据。

## 7. Change Control
- R7.1 变更分级：C0 措辞 / C1 澄清 / C2 设计 / C3 需求行为 / C4 Scope / C5 宪法。回退到对应 owning layer 重走下游。
- R7.2 Drift（Spec/Plan/Tasks/Code/文档/工具链不一致）MUST 显式暴露、分类，在 owning layer 解决。
- R7.3 Vision 的修改按 C3 级流程处理（Owner 批准 + 下游 Feature 影响检查）。

## 8. AI Agent Permissions
- R8.1 Agent 对 Constitution/Spec/Plan/验收标准：READ+PROPOSE，WRITE 受控，APPROVE 归人类。Agent 永远无 silent override authority。
- R8.2 Agent 在 checklist 上可辅助检查，不得给自己勾 PASS。
