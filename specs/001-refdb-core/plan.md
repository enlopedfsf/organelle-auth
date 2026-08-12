# Implementation Plan: F1a REFDB_CORE

**Branch**: `001-refdb-core` | **Date**: 2026-08-13 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `specs/001-refdb-core/spec.md`

## Summary

F1a will build a governed `refdb v1.0.0` reference-library release for animal mitochondrial and plant chloroplast complete-genome candidates from a pinned NCBI manifest. The implementation will use Nextflow DSL2 for reproducible orchestration and nf-core conventions, with small version-pinned helper utilities for manifest normalization, gate evaluation, reports, and release verification. Large reference assets stay outside Git; CI consumes an approved mini library.

The Plan must produce five Gate-P hard deliverables:

1. Candidate-level Gates 1–3 versus release-level Gate 4 contract and failure propagation.
2. Separate animal mitochondrial, plant chloroplast, annotation, and sequence completeness contracts with deterministic disposition rules.
3. Taxonomy normalization using stable taxid, layered accepted/synonym/original names, and a recorded taxonomy snapshot.
4. A concrete `source_tier` vocabulary and v1 admissibility/rejection policy.
5. A concrete pharmacopoeia core-subset manifest contract and consumption path.

The three `TBD` diagnostic-pair citations remain open until Gate P; no unsupported citation will be invented.

## Technical Context

**Language/Version**: Nextflow DSL2 with Python helper utilities; exact tool/runtime versions pinned in the approved toolchain manifest before implementation.

**Primary Dependencies**: nf-core modules where available; NCBI datasets/download tooling; sequence validation and comparison tools selected in research; containerized, version-pinned execution.

**Storage**: Versioned filesystem release products with MANIFEST and checksums; large reference assets external to Git; mini fixtures under `assets/`.

**Testing**: nf-test pipeline/module tests, helper-unit tests, deterministic fixture tests, negative-path gate tests, release reproducibility checks, and `nf-core pipelines lint`.

**Target Platform**: Linux workstation and CI runners using Docker or an approved container profile.

**Project Type**: nf-core Nextflow pipeline plus governed reference-data build and validation utilities.

**Performance Goals**: The approved mini library completes within CI resource limits; full release performance is reported and bounded by the Plan's resource profile rather than silently degraded.

**Constraints**: No silent record skipping; no degraded release publication; no plant mitochondrial references; no SRA supplementation or HiFi implementation in F1a; fixed toolchain and source/taxonomy snapshots; immutable release directories.

**Scale/Scope**: Initial pharmacopoeia core subset of approximately 50–100 taxa, animal mitochondrial and plant chloroplast references, plus a separate extension and quarantine product.

## Constitution Check

*GATE: PASS before Phase 0 research; re-check after Phase 1 design.*

- PASS: Spec Kit remains the single governance control plane.
- PASS: Plan defines HOW without adding requirements or changing Scope.
- PASS: All work maps to REQ-001 through REQ-016; no orphan work is planned.
- PASS: Gate 1–3 candidate admission and Gate 4 release regression are explicitly separated.
- PASS: Failure, BLOCKED, UNKNOWN, quarantine, and no-silent-skip behavior is preserved.
- PASS: Reference versions, taxonomy snapshot, containers, and source tiers are pinned or made explicit inputs.
- PASS: Large assets remain outside Git; mini fixtures are bounded for CI.
- PASS: DEC-001a, DEC-001b, and DEC-007 are honored.
- BLOCKED for Gate P until the three TBD citation records are resolved, the concrete pharmacopoeia subset manifest is supplied, and exact tool versions are pinned in the implementation toolchain record.

## Requirement Mapping

| Requirements | Plan components |
|---|---|
| REQ-001, REQ-013 | release schema, MANIFEST, checksum and immutability contract |
| REQ-002, REQ-003, REQ-007 | NCBI acquisition, taxonomy normalization, source-tier contract |
| REQ-004, REQ-005, REQ-014 | candidate gate contract, quarantine and failure propagation |
| REQ-006, REQ-009, REQ-010 | product layout, barcode slices, mini-library build |
| REQ-008 | pharmacopoeia subset manifest and gap-report contract |
| REQ-011 | controlled-update SOP |
| REQ-012 | diagnostic-pair fixture and release-level regression contract |
| REQ-015 | audit-report contract |
| REQ-016 | scope guard and exclusion tests |

## Project Structure

### Documentation (this feature)

```text
specs/001-refdb-core/
├── spec.md
├── checklists/requirements.md
├── golden-diagnostic-pairs.md
├── pharmacopoeia-scope.md
├── plan.md
├── research.md
├── data-model.md
├── contracts/
│   ├── manifest-schema.md
│   ├── gate-and-disposition.md
│   └── release-products.md
└── quickstart.md
```

### Source Code (repository root)

```text
main.nf
workflows/herbauth.nf
modules/local/refdb/
├── acquire_ncbi/
├── normalize_records/
├── evaluate_gates/
├── build_products/
├── regression_validate/
├── generate_reports/
└── verify_release/
bin/
├── refdb_manifest.py
├── refdb_taxonomy.py
├── refdb_reports.py
└── refdb_verify.py
assets/refdb/
├── mini/
├── schemas/
└── fixtures/
conf/modules.config
tests/
├── default.nf.test
├── refdb/
└── data/
docs/governance/refdb-operations.md
```

**Structure Decision**: Keep orchestration in the existing nf-core workflow, place reusable pipeline-specific steps under `modules/local/refdb/`, and keep deterministic data transformations in executable `bin/` helpers. No reference database is committed; only schemas and small test fixtures are tracked.

## Testing Strategy

- Unit-test taxonomy normalization, source-tier validation, manifest generation, disposition rules, gap counting, and checksum verification.
- Use positive and negative fixtures for each candidate gate, including suspected NUMT, malformed sequence, taxonomy conflict, missing source, and quarantine preservation.
- Run a release-level regression fixture over all five diagnostic pairs; any failing pair blocks publication.
- Run two builds from identical fixture inputs and compare release-content checksums.
- Run mini-library end-to-end under the CI profile, nf-test, and `nf-core pipelines lint`.
- Verify scope exclusions: no SRA ingestion, no plant mitochondrial product, no sample-layer analysis, and no HiFi execution.

## Risks and Mitigations

- **Taxonomy drift**: pin and record taxonomy snapshot; preserve original and synonym names.
- **Incomplete or mislabelled references**: fail admission or quarantine with evidence; never silently promote.
- **Release mutability**: publish through a temporary build area, verify checksums, then atomically finalize a versioned directory.
- **Unresolved evidence citations**: keep three diagnostic pairs `TBD` and block Gate P until exact citations are supplied.
- **Reference-scale storage**: externalize large assets and validate free space before acquisition.

## Alternatives Considered

- Direct shell/download scripts were rejected as the primary orchestration layer because they provide weaker nf-core testing, resume behavior, and provenance integration.
- A database-first registry was deferred; the v1 release contract is file-based and auditable, with registry behavior limited to manifests and reports.
- Automatic diagnostic-pair discovery was rejected because it belongs to F1c and would silently expand Scope.
- SRA and HiFi acquisition were rejected for F1a because they belong to F1b/v2 and would violate the approved boundaries.

## Gate P Preconditions

Gate P cannot pass until:

1. The three `TBD` diagnostic-pair citations are resolved or the affected pairs are formally removed/replaced through C1.
2. The 50–100 taxon pharmacopoeia core-subset manifest is supplied and its schema is accepted.
3. Exact versions/builds for NCBI acquisition, taxonomy snapshot, sequence validation, comparison tools, containers, Nextflow, and nf-test are recorded.
4. The five hard deliverables above are reviewed and have no unresolved critical findings.
