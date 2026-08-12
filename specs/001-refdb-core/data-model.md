# F1a REFDB_CORE Data Model

## Candidate Record

Required fields: stable `source_id`, `taxid`, accepted name, synonyms, original source name, author string, organelle type, source tier, sequence identifier, sequence checksum, source provenance, taxonomy snapshot, and admission disposition.

## Gate Result

Required fields: candidate or release identifier, gate name, status, timestamp, tool/version context, evidence references, failure reason, and reviewer/disposition context.

Gate status is one of `PASS`, `FAIL`, `BLOCKED`, `UNKNOWN`, or `NOT_APPLICABLE`.

## Quarantine Record

Required fields: candidate identity, original source, failed gate(s), reason, evidence links, disposition timestamp, and re-review status. Quarantine records are retained but excluded from usable products.

## Release

Required fields: release version, build inputs, parameter file, toolchain manifest, taxonomy snapshot, source manifest, record list, product checksums, gate summaries, regression result, and final publication status.

## Product Classes

- Core: curated records admitted for v1 use.
- Extension: explicitly separated records admitted under a lower or different evidence policy.
- Quarantine: non-usable records retained with evidence.
- Barcode slices: derived products linked to the parent release and source record.
- Mini library: CI-sized subset with a declared fixture version and parent-release relationship.

## State transitions

```text
CANDIDATE -> GATE_1 -> GATE_2 -> GATE_3 -> CORE/EXTENSION
                         \-> QUARANTINE or REJECTED
CORE/EXTENSION -> RELEASE_REGRESSION -> PUBLISHED or BLOCKED
```
