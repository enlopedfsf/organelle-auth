# NCBI datasets Retry Evidence — 2026-08-22

## Commands

```bash
datasets version
datasets summary genome taxon 4054 --assembly-source RefSeq --assembly-level complete --as-json-lines --limit all --debug
datasets summary genome taxon 4054 --assembly-source RefSeq --report sequence --as-json-lines --limit all
```

## Output summary

- Client: `datasets 18.22.1`; server header reports `X-Datasets-Version: 18.36.0`.
- First probe: HTTP 200 for taxonomy and genome-report requests, but zero JSONL records and exit code 0.
- Sequence-report retry: `Error: No accessions match current filters`, exit code 1.
- Debug trace confirms `assembly_source=refseq`, `assembly_level=complete`, and taxon `4054`.

## Verdict

`BLOCKED` — classification `other / ncbi-datasets endpoint-query mismatch`, not network
failure. No accession manifest was generated and no accession was fabricated. A compatible
NCBI nucleotide/nuccore retrieval method or verified datasets organelle query is required.
