# ADR: M4 路由选择与 assembly 等级封顶

- 日期: 2026-08-14（选择），2026-09-01（审计封板）
- 状态: 生效；release blockers 未解除
- 来源: 原 OpenSpec 变更 `2026-08-14-plant-common-callability`、`2026-09-01-m4-reference-grade-and-audit`；证据在 `docs/evidence/`

## 背景

M4-① 六臂 polishing 对比按各臂自有 callable 分母排名，遗留公平性质疑（callable 跨度 106,968–137,114 bp）。补做预注册 common-callability 公平分母分析后进入候选路由审计。

## 决定

1. **plant**: `R1P1` 登记为唯一主候选路由（公平分母上保持唯一残余领先），保留全部 callability/topology 保留条款。
2. **animal**: `CONDITIONAL`——保留所有并列 eligible routes，**禁止事后择一**。
3. **等级封顶**: 所有产出 assembly 一律 `assembly_grade=CANDIDATE`、`status=INCONCLUSIVE`、`decision=NOT_APPLICABLE`；禁止 emit `REFERENCE`。
4. **release blockers**（未解除前不得发布参考包）: `TOPOLOGY_INCONCLUSIVE`、`CYCLONESEQ_PENDING_REAL_DATA`、`PRODUCTION_THRESHOLDS_NOT_CONFIGURED`。
5. M4-① 结果作为不可变历史证据保留；公平分母分析是独立 addendum，不回写 M4-①。

## 理由

跨臂比较必须用共同分母；候选期内的结论强度必须低于参考级，防止"实验候选"被下游误当"已验证参考"。

## 影响

`docs/specs/hybrid-reference-build.md`、`provenance-and-release.md` 写入封顶与 blocker 条款；审计 ledger 见 `docs/evidence/m4-reference-grade-audit/`。
