# F1a REFDB_CORE Data Model

## Pharmacopoeia Material

药典药材正文实体。主键为稳定的 `material_id`，并固定 `edition`、`volume`、
`monograph_name`、正文标识、目标细胞器与 Owner 核验状态。完整性 profile 不属于
药材实体；它属于具体基原/候选记录。

药材实体不直接充当覆盖单位。一个药材可以有多个合法基原；一个基原也可
对应多个药材部位或正文。

## Pharmacopoeia Origin Mapping

药材—基原多对多连接实体，复合键为 `material_id + origin_ordinal`。必须保存：

- 药典原始中文基原名与原始拉丁名；
- 固定 taxonomy snapshot 下的 `taxid`、accepted name、rank 与 kingdom；
- 原名到接受名的规范化状态；
- 药典中的限定语，例如栽培品、药用部位或开放属级表述。
- 该 taxon 的预期完整性 profile；候选 accession manifest 再钉住可执行 profile。

`normalization_status` 受控词表：

- `EXACT`：原名即固定快照的 current scientific name；
- `SYNONYM`：原名在相同 taxid 下为 synonym/equivalent name；
- `CURATOR_REVIEW_REQUIRED`：拟议 taxid 有证据但存在命名冲突，必须人工批准；
- `UNRESOLVED_NAME`：固定快照无精确匹配；
- `UNRESOLVED_GROUP`：药典只给出开放属级/近似种表述，不能冒充物种 taxid。

`taxon_rank` 使用项目受控值 `SPECIES`、`SUBSPECIES`、`VARIETY`、`GENUS`；
其中 `VARIETY` 对应 NCBI Taxonomy provider rank `varietas`。验证器必须显式执行
该映射，不得把词形差异误报为分类冲突，也不得忽略真正的 rank 不一致。

Coverage Gap 的计算单位是去重后的 species/infraspecies `taxid`。同一 taxid
映射多个 `material_id` 时，gap report MUST 只输出一个 taxon 行，并聚合全部
药材关联。`UNRESOLVED_*` 与未批准的 `CURATOR_REVIEW_REQUIRED` MUST 输出为
`unresolved`，不得计作 covered。

## Adulteration Relation

一个经证据支持的正品—混伪/易混 taxon 关系。必须包含双方 taxid、接受名、
证据类型、可核验 DOI/标准标识和验证状态。笼统的 `Y/N` 标记不构成关系，
不得进入回归集。

关系文献证明“该正品—混伪关系有真实鉴别依据”，但不自动证明当前 refdb
release 的细胞器参考可区分。Gate 4 MUST 使用本次 release 的双方可用参考独立
产生全序列比对结果和固定差异位点证据；文献关系与 release 回归是两层证据，
不得用 DOI 的存在代替回归 PASS。

每个 `VERIFIED` 关系的双方 taxid 都是 acquisition requirements，即使混伪
taxon 本身不是药典药材正文（例如 `Capra hircus`）。药典覆盖统计只消费
Origin Mapping；回归候选获取同时消费 Origin Mapping 与 Adulteration Relation，
两者不得混为一个“药典基原”表。

## Candidate Record

Required fields: stable `source_id`, `taxid`, accepted name, synonyms, original source
name, author string, organelle type, source tier, sequence identifier, sequence checksum,
source provenance, taxonomy snapshot, completeness profile/version, linked material IDs,
role, and admission disposition.

`source_tier` v1 词表：`REFSEQ_COMPLETE`（core）、已批准的
`GENBANK_COMPLETE_CURATED`（extension）、保留但拒绝的 `SRA_ASSEMBLED` 与
`LONGREAD_CURATED`。未列出的值为 `BLOCKED`，不得自动归入 extension。

## Gate Result

Required fields: candidate or release identifier, gate name, status, timestamp,
tool/version context, evidence references, failure reason, and reviewer/disposition context.

Gate status is one of `PASS`, `FAIL`, `BLOCKED`, `UNKNOWN`, or `NOT_APPLICABLE`.

## Quarantine Record

Required fields: candidate identity, original source, failed gate(s), reason, evidence
links, disposition timestamp, and re-review status. Quarantine records are retained but
excluded from usable products.

## Release

Deterministic content fields: release version, frozen build-input checksums, parameter/profile
versions, toolchain manifest, taxonomy snapshot, pharmacopoeia checksums, sorted record list,
relative product checksums, gate summaries, regression result, and publication status.
Runtime timestamp/host/executor fields belong to separate run provenance and are excluded
from the release-content checksum.

## Product Classes

- Core: curated records admitted for v1 use.
- Extension: explicitly separated records admitted under a lower or different evidence policy.
- Quarantine: non-usable records retained with evidence.
- Barcode slices: derived products linked to the parent release and source record.
- Mini library: CI-sized subset with a declared fixture version and parent-release relationship.

## State transitions

```text
MATERIAL -> ORIGIN_MAPPING -> TAXON_NORMALIZATION -> COVERED/MISSING/UNRESOLVED
CANDIDATE -> GATE_1 -> GATE_2 -> GATE_3 -> CORE/EXTENSION
                         \-> QUARANTINE or REJECTED
CORE/EXTENSION -> RELEASE_REGRESSION -> PUBLISHED or BLOCKED
```
