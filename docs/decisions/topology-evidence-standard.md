# ADR: 拓扑（环化/IR 邻接）结论的证据标准

- 日期: 2026-08-12
- 状态: 生效（plant 与 animal 拓扑均为 INCONCLUSIVE）
- 来源: 原 OpenSpec 变更 `2026-08-12-topology-conclusion-revision`

## 背景

ONT 试点后 MAPQ-inclusive 重数发现 587 个 junction 候选读（双拷贝加权 293.5）对 MAPQ≥20 的 2 条读。存在仅凭计数把拓扑"升级"的诱惑。

## 决定

1. 拓扑结论只认**完整 `independent_alignment_support` 证据**：唯一侧翼锚点（unique flanking anchors）、比对类别、MAPQ、拷贝身份逐项达标。
2. 计数不构成证据；候选读必须逐条审计并出 ledger（合格/拷贝歧义/不合格分列）。
3. 维持 `INCONCLUSIVE` 直至达标；`DE_NOVO` 等标签只在有直接证据时签发，且保留 ONT/experimental 来源标注。

## 理由

重复序列区（IR、AT-rich repeat）的比对多义性使计数极易虚高；一次错误的环化声明会污染参考构建与下游鉴定。

## 影响

`docs/specs/plant-long-read-analysis.md`、`hybrid-reference-build` 的拓扑条款按此标准执行；任何拓扑状态变更须附逐读 ledger。
