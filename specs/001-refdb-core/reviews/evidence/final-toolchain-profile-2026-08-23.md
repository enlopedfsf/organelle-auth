# Final Toolchain/Profile Review — 2026-08-23

## Fixed values

```text
Entrez Direct: 24.0
ncbi-datasets-cli: 18.22.1
Docker CE: 29.7.2 (Owner host evidence; apt official source)
Nextflow: 26.04.6
nf-core/tools: 4.1.0
Python: 3.11.14
mini-fixture.fasta SHA-256: b2f3bebee54e9933c2c3702b1a177d3a1b7d0c1757233cc5cd4fee1b251c71cc
fixture-inputs.tsv SHA-256: 4c6e579244ad991bfbb4c0643bb9d1394c1f12e1fade083b1d1d2e3222b95d1d
```

## Review

The authoritative `toolchain.yml` contains no `latest` tags. Every listed runtime/tool has a
concrete version; Docker autostart remains an explicitly documented operations limitation.

## Verdict

`PASS` — fixed parameter/profile inventory is complete for the current Gate P technical scope.
