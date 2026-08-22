# EDirect Batch Query Evidence — 2026-08-22

## Command

```bash
python3 specs/001-refdb-core/reviews/evidence/query-refseq-organelle.py
```

The script uses EDirect `24.0`, queries each unique taxid from the 98-row origins manifest,
and records PASS/GAP/BLOCKED per taxid without inventing accessions.

## Output summary

The process was stopped after extended E-utilities retry/timeout behavior before the first
buffered manifest/log record was committed. No `accession-manifest-frozen.tsv` was retained.

## Verdict

`BLOCKED` — classification `operational` (batch E-utilities retry/timeout behavior). This is
not a biological gap and cannot be converted into an empty-accession manifest. Required
prerequisite: a bounded, resumable batch method with flushed per-taxid evidence or an approved
NCBI API key/rate-limit configuration.
