# Gate P Technical Self-Check — 2026-08-22

| Item | Status | Classification | Evidence |
|---|---|---|---|
| D1 pharmacopoeia verification | DEFERRED | Owner decision | `manifests/pharmacopoeia-verification.yml` |
| Frozen accession manifest | BLOCKED | operational / NCBI query evidence insufficient | `evidence/accession-manifest-freeze-2026-08-22.md` |
| Network reachability | PASS | — | `evidence/network-root-cause-2026-08-22.md` |
| NCBI datasets organelle query | BLOCKED | other / endpoint-query mismatch | `evidence/ncbi-datasets-retry-2026-08-22.md` |
| EDirect single-taxid probe | PASS | — | `evidence/edirect-probe-2026-08-22.md` |
| EDirect 98-taxid batch | BLOCKED | operational / E-utilities retry-timeout | `evidence/edirect-batch-2026-08-22.md` |
| Merged RefSeq accession query | PASS | — | `evidence/merged-accession-query-2026-08-23.md` |
| nf-core version | PASS | — | `evidence/nfcore-version-and-list-2026-08-22.md` |
| nf-core pipeline list archive | BLOCKED | operational / proxy handshake | `evidence/nfcore-version-and-list-2026-08-22.md` |
| Docker smoke test | BLOCKED | operational / Snap-DBus | `evidence/docker-retry-2026-08-22.md` |
| Docker apt repair | BLOCKED | operational / sudo no-new-privileges | `evidence/docker-apt-repair-2026-08-22.md` |
| Owner host Docker validation | PASS | — | `evidence/docker-owner-validation-2026-08-23.md` |
| Parameter/profile/mini checksums | BLOCKED | other / governed assets missing | `evidence/mini-fixture-2026-08-22.md` |
| Mini fixture | BLOCKED | other / sequence inputs missing | `evidence/mini-fixture-2026-08-22.md` |
| Mini fixture (real sequences) | PASS | — | `evidence/mini-fixture-2026-08-23.md` |

Gate P remains `BLOCKED`. No item is silently skipped. Formal release remains `v1.0.0`
only after D1; any earlier candidate release must use `v1.0.0-rc`.
