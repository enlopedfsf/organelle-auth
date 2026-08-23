# Merged RefSeq Accession Query Evidence — 2026-08-23

## Command

```bash
python3 specs/001-refdb-core/reviews/evidence/query-refseq-merged.py
```

The script makes one EDirect OR query over 93 unique taxids, parses RefSeq nuccore docsum,
excludes plant mitochondria, retains animal mitochondria and plant plastomes, and writes
eligible records plus a separate gap list.

## Output summary

```text
taxids=93 records=172 exit=0
eligible_taxids=78 gaps=15 query_chars=2675
```

Artifacts:

- `assets/accession-manifest-frozen.tsv`: 79 data records (78 eligible taxids; some taxids have multiple RefSeq records).
- `assets/accession-manifest-gaps.tsv`: 15 explicit no-eligible-record gaps.
- `assets/ncbi-batch-result.xml`: raw EDirect response.

Plant mitochondrial records returned by the query were excluded by the approved scope. No
GENBANK tier was used.

## Verdict

`PASS` — one merged query succeeded and produced auditable accession/gap artifacts.
