# Mini Fixture Evidence — 2026-08-23

## Command

```bash
python3 specs/001-refdb-core/reviews/evidence/build-mini-fixture.py
```

## Output summary

```text
target_roles=15 unique_accessions=9 fasta_bytes=1126322
```

The fixture contains the five diagnostic-pair roles plus five pharmacopoeia roles. `Capra
hircus` is supplied in a separate supplemental diagnostic accession file because it is a
golden-pair taxon, not a pharmacopoeia-origin row.

SHA-256:

```text
fixture-inputs.tsv  4c6e579244ad991bfbb4c0643bb9d1394c1f12e1fade083b1d1d2e3222b95d1d
mini-fixture.fasta b2f3bebee54e9933c2c3702b1a177d3a1b7d0c1757233cc5cd4fee1b251c71cc
supplemental-diagnostic-accessions.tsv fa3a759c10f7db2ca369fe037b429bcedffd7b2be863db55e5898477fec4edcc
```

## Verdict

`PASS` — real RefSeq sequences were fetched and checksummed; no synthetic sequence was used.
