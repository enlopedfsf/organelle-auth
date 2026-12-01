## 1. Contract and inputs

- [ ] 1.1 Add animal-long-read pilot schema/policy fields and explicit activation guards for animal mitome samples.
- [x] 1.2 Implement preflight checks for non-empty readable SRR27841065, CM084263 sequence/metadata, and M2-① `WTM_NORMAL` `DRAFT` anchor/status; emit compatibility manifest and fail-fast reason codes.
- [ ] 1.3 Add tests covering missing, empty, corrupt, incompatible, and valid evidence inputs.

## 2. Deterministic preparation and recruitment

- [x] 2.1 Implement fixed-seed approximately 2 GB long-read subsampling without modifying the source; record selection metadata and checksums (user-verified persistent Bash run).
- [ ] 2.2 Implement descriptive QC (read/base counts, N50, length and quality distributions) with explicit experimental-policy labels.
- [x] 2.3 Implement rotated-reference, D-loop-aware sensitive recruitment retaining complete reads plus primary/secondary/supplementary/MAPQ-0 alignments; completed on the verified subsample with pinned manifest.
- [x] 2.4 Emit recruitment gate metrics, read-identity deduplicated support, and MAPQ-0 retention (gate PASS; D-loop-specific dropout test remains part of validation).

## 3. Assembly and evidence reports

- [ ] 3.1 Implement Flye assembly on the recruited subset with pinned runtime and non-empty-output validation.
- [ ] 3.2 Implement Issue #10 readiness gate and `PMAT2_BLOCKED_ISSUE_10` status; add comparator path only for a recorded FIX decision.
- [ ] 3.3 Implement independent candidate comparison to CM084263.1 and M2-①, including terminal-gap, D-loop, rotation, and junction evidence.
- [ ] 3.4 Implement copy-aware junction/topology and NUMT-risk reports preserving `INCONCLUSIVE` and `not_assessable` outcomes.
- [ ] 3.5 Enforce `decision=NOT_APPLICABLE` and block all ONT outputs from IDENTIFY/DECISION_ENGINE; keep CycloneSEQ `PENDING_REAL_DATA`.

## 4. Verification and handoff

- [ ] 4.1 Add nf-test/unit coverage for guard conditions, reproducibility, PMAT2 gate, evidence classification, and decision isolation.
- [ ] 4.2 Run static checks and a controlled real-data pilot when all non-empty input paths are confirmed; write versioned validation report with commands, versions, sizes, and checksums.
- [ ] 4.3 Verify no files under the closed M3 plant route or queued `topology-resolution-experiments` are modified.
