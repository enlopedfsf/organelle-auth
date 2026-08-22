# Mini Fixture Evidence — 2026-08-22

## Input inspection command

```bash
find specs/001-refdb-core assets -type f \( -iname '*accession*' -o -iname '*fixture*' -o -iname '*profile*' -o -iname '*.fa' -o -iname '*.fasta' \) | sort
```

## Output summary

Only contract files were found; no approved sequence FASTA, accession manifest, profile asset,
or mini fixture exists. The five diagnostic-pair rows and five pharmacopoeia taxa therefore
have no governed sequence inputs from which to construct a mini library.

## Verdict

`BLOCKED` — classification `other / missing governed inputs`. No synthetic or invented
sequences were generated, and no checksum was claimed. Required prerequisites: frozen
accessions with retrieved sequences, approved profile assets, and a deterministic generation
script/input manifest.
