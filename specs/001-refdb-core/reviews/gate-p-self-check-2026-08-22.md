# Gate P Technical Self-Check — 2026-08-22

| Item | Status | Classification | Evidence |
|---|---|---|---|
| D1 pharmacopoeia verification | DEFERRED | Owner decision | `manifests/pharmacopoeia-verification.yml` |
| Frozen accession manifest | PASS | — | `evidence/merged-accession-query-2026-08-23.md` |
| Taxonomy snapshot URL/hash reconciliation | BLOCKED | other / approved hash mismatch | `evidence/taxonomy-download-2026-08-23.md` |
| Network reachability | PASS | — | `evidence/network-root-cause-2026-08-22.md` |
| NCBI datasets organelle query | NOT_APPLICABLE | superseded by nuccore interface | `evidence/ncbi-datasets-retry-2026-08-22.md` |
| EDirect single-taxid probe | PASS | — | `evidence/edirect-probe-2026-08-22.md` |
| Merged RefSeq accession query | PASS | — | `evidence/merged-accession-query-2026-08-23.md` |
| nf-core version | PASS | — | `evidence/nfcore-version-and-list-2026-08-22.md` |
| nf-core pipeline list archive | NOT_APPLICABLE | remote list is not a design input | `evidence/nfcore-list-not-applicable-2026-08-23.md` |
| Owner host Docker validation | PASS | — | `evidence/docker-owner-validation-2026-08-23.md` |
| Parameter/profile/mini checksums | PASS | — | `evidence/final-toolchain-profile-2026-08-23.md` |
| Mini fixture (real sequences) | PASS | — | `evidence/mini-fixture-2026-08-23.md` |

Gate P remains `BLOCKED` only for taxonomy hash reconciliation and deferred D1. No item is
silently skipped. Formal release remains `v1.0.0` only after D1; any earlier candidate
release must use `v1.0.0-rc`.
