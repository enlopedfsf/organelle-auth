# EDirect Probe Evidence — 2026-08-22

## Commands

```bash
esearch -db nuccore -query 'txid4054[Organism:exp] AND refseq[filter] AND (mitochondrion[filter] OR chloroplast[filter] OR plastid[filter]) AND complete genome[Title]' | efetch -format docsum
```

## Output summary

EDirect `24.0` initially timed out, then retried successfully through the proxy. The returned
record was:

```text
Caption: NC_006290
AccessionVersion: NC_006290.1
Title: Panax ginseng chloroplast, complete genome
TaxId: 4054
Slen: 156318
Genome: chloroplast
SourceDb: refseq
Completeness: complete
```

## Verdict

`PASS` — auditable RefSeq organelle accession obtained for the single-taxon probe. The first
timeout is `operational` transient network/tool behavior and the successful retry is retained.
