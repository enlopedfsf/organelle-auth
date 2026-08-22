# Accession Manifest Freeze Evidence — 2026-08-22

## Command

```bash
datasets summary genome taxon --inputfile <(tail -n +2 specs/001-refdb-core/manifests/pharmacopoeia-origins.tsv | cut -f5 | sort -nu) --assembly-source RefSeq --assembly-level complete --as-json-lines --limit all
```

`datasets` version: `18.22.1`.

## Output summary

The command returned no JSONL records and no actionable NCBI error. A single-taxon probe
(`taxid 4054`, RefSeq, complete) also returned no records. This does not distinguish an empty
RefSeq result from an operational/API response problem.

## Verdict

`BLOCKED` — no accession is written and no frozen manifest is produced. Classification:
`operational` / external-query evidence insufficient. The absence of output cannot be treated
as a biological gap, and no accession is fabricated. A successful rerun must produce auditable
JSONL response evidence for every queried taxid before freezing.
