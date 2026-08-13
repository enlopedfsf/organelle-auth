# Release Products Contract

**Owns HOW for**: REQ-001, REQ-005, REQ-006, REQ-009, REQ-010, REQ-015

## Directory contract

```text
refdb-v<version>/
├── READY
├── CONTENT-MANIFEST.json
├── RUN-PROVENANCE.json
├── RUN-PROVENANCE.sha256
├── content-checksums.sha256
├── core/{animal-mitochondria,plant-plastids}.fasta.gz
├── extension/{animal-mitochondria,plant-plastids}.fasta.gz
├── quarantine/{records.fasta.gz,dispositions.tsv,evidence/}
├── barcodes/{slices.fasta.gz,manifest.tsv,missing.tsv}
├── mini/{fixture-manifest.tsv,products/}
└── reports/{gate-results.tsv,coverage-gaps.tsv,regression.tsv,summary.json}
```

All paths are relative to the release root and appear in `CONTENT-MANIFEST.json`. The core
product as a whole MUST contain at least one admitted record. An organelle subgroup or the
extension product may be empty but still publishes a valid zero-record FASTA plus manifest
count; absence of any declared product path is `FAIL`.

## Product admission

- Core contains only `REFSEQ_COMPLETE` candidates with Gates 1–3 PASS.
- Extension contains only an explicitly Gate-P-approved extension tier with Gates 1–3 PASS.
  The proposed v1 tier is `GENBANK_COMPLETE_CURATED`; if it is not approved, extension is
  structurally present and empty.
- Quarantine retains every non-usable candidate and evidence but is never mixed into core or
  extension FASTA.
- Rejected records retain metadata/evidence; retaining raw sequence is permitted only when
  source licensing and policy allow it.
- Barcode and mini products follow `mini-and-operations.md` and identify parent record,
  release version, and source tier.

## Publication behavior

Publication follows `reproducibility.md`. Existing version directories are immutable;
overwrite, merge, partial copy, and automatic version bump are forbidden. A downstream
consumer may use a release only when `READY`, `CONTENT-MANIFEST.json`, and all referenced
checksums verify.
