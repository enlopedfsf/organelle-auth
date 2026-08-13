# F1a C2 Plan Revision Review — 2026-08-13

## Verdict

`BLOCKED — C2 HOW contracts drafted; Gate P preconditions remain open`

This review checks the seven findings raised after Gate S re-passed. It is an Agent-assisted
Plan review and does not approve Gate P.

**Owner/independent reviewer approval**: `UNKNOWN`

## Finding dispositions

| # | Finding | Evidence after C2 revision | Status |
|---|---|---|---|
| 1 | Sample-oriented entrypoint conflicts with reference construction | `contracts/accession-manifest.md` defines named `REFDB_CORE`; Plan requires an entrypoint-specific nf-test | PASS |
| 2 | Build timestamp conflicts with identical content checksums | `contracts/reproducibility.md` separates canonical content from run provenance and defines byte canonicalization | PASS |
| 3 | No frozen NCBI accession input contract | discovery/build boundary, exact versioned TSV contract, and machine-readable row schema are defined | PASS |
| 4 | Gates 1/3/4 are underspecified | Gate 1 and Gate 4 algorithms are defined; Gate 3 requires an explicit numeric profile and calibration fixtures | BLOCKED |
| 5 | `STANDARD_PLASTOME` can reject legitimate IR-lacking plastomes | profile moved to origin/candidate level; 5 Astragalus/Glycyrrhiza origins now use `IRLC_PLASTOME` and Gastrodia retains its reduced profile | PASS |
| 6 | Release, barcode, mini, and SOP products lack executable contracts | directory, atomic publication, barcode missingness, fixture roles/resource limits, and three SOP dry runs are defined | PASS |
| 7 | v1 extension tier is undefined | `GENBANK_COMPLETE_CURATED` is proposed for extension; explicit Gate P approval/rejection is required | BLOCKED |

## Machine evidence

- `pharmacopoeia-materials.tsv`: 58 rows, 9 columns; completeness profile removed from the
  material entity.
- `pharmacopoeia-origins.tsv`: 98 rows, 11 columns; profile counts are 12 animal, 80
  standard plastome, 5 IRLC plastome, and 1 Gastrodia reduced plastome.
- Spec contains 16 unique REQ IDs and the Plan closure references all 16.
- `accession-manifest.schema.json` parses as JSON and rejects additional/unknown row fields.
- C3 remains isolated in commit `e863be1`; this C2 work is a separate change.

## Gate P blockers owned by this revision

1. Freeze and review the concrete accession manifest.
2. Pin the replacement taxonomy archive and rerun normalization with a reviewed mapping diff.
3. Supply versioned completeness, barcode, Gate-3, Gate-4, and mini-fixture assets.
4. Calibrate and approve Gate-3 numeric thresholds and the Gate-4 flank/parser profile.
5. Approve or reject `GENBANK_COMPLETE_CURATED`.
6. Approve exact tool/container/custom-runtime pins and complete a representative container
   smoke test.

D1–D5 pharmacopoeia Owner decisions remain independent blockers. No task generation or
implementation is authorized while Gate P is `BLOCKED`.
