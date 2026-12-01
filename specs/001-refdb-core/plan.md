# Implementation Plan: F1a REFDB_CORE

**Branch**: `001-refdb-core` | **Date**: 2026-08-13 | **Revised**: 2026-12-01 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `specs/001-refdb-core/spec.md`

**Design Status**: PASS — implementation planning accepted under Constitution v1.1 lightweight governance

**Formal Release Status**: BLOCKED — explicit input and Owner-verification constraints remain below

## Summary

F1a will build a governed `refdb v1.0.0` reference-library release for animal mitochondrial
and plant chloroplast complete-genome candidates from a frozen accession manifest. A named
Nextflow entrypoint, `REFDB_CORE`, separates the reference-data build from the existing
sample/FASTQ workflow. Nextflow DSL2 provides reproducible orchestration and nf-core
conventions; small version-pinned helpers implement deterministic manifest normalization,
gate evaluation, reports, and release verification. Large assets stay outside Git and CI
consumes a frozen mini fixture.

The Plan defines five hard design deliverables:

1. Candidate-level Gates 1–3 versus release-level Gate 4 contract and failure propagation.
2. Separate animal mitochondrial, plant chloroplast, annotation, and sequence completeness contracts with deterministic disposition rules.
3. Taxonomy normalization using stable taxid, layered accepted/synonym/original names, and a recorded taxonomy snapshot.
4. A concrete `source_tier` vocabulary and v1 admissibility/rejection policy.
5. A concrete pharmacopoeia core-subset manifest contract and consumption path.

All five diagnostic-pair citations are resolved. The Owner approved replacement of the former
fungal pair with the in-scope *Panax ginseng / P. notoginseng* complete-plastome relation on
2026-08-13; F1a Scope is unchanged and no fungal reference product is proposed.

## Technical Context

**Language/Version**: Nextflow DSL2 with Python helper utilities; exact tool/runtime versions pinned in the approved toolchain manifest before implementation.

**Primary Dependencies**: nf-core modules where available; Entrez Direct for exact versioned
`nuccore` retrieval; SeqKit, MITOS2, BLAST+, and MAFFT as proposed in
`reviews/toolchain-selection-draft.md`; every implementation process remains containerized
and digest-pinned. Tool presence does not substitute for implementation and verification evidence.

**Storage**: Versioned filesystem products with deterministic `CONTENT-MANIFEST.json`,
separate `RUN-PROVENANCE.json`, checksums, and atomic same-filesystem publication; large
reference assets external to Git; mini fixtures under `assets/refdb/`.

**Testing**: a dedicated `-entry REFDB_CORE` nf-test, module/helper tests, deterministic
positive/negative gate fixtures, byte-reproducibility checks, profile-specific fixtures,
`-profile test,docker`, and `nf-core pipelines lint`.

**Target Platform**: Linux workstation and CI runners using Docker or an approved container profile.

**Project Type**: nf-core Nextflow pipeline with separate named sample-analysis and governed
reference-data-build entrypoints.

**Performance Goals**: The approved mini library completes within CI resource limits; full release performance is reported and bounded by the Plan's resource profile rather than silently degraded.

**Constraints**: No silent record skipping; no degraded release publication; no plant mitochondrial references; no SRA supplementation or HiFi implementation in F1a; fixed toolchain and source/taxonomy snapshots; immutable release directories.

**Scale/Scope**: The concrete 2025 Volume-I subset contains 58 medicinal-material
monographs (49 plant, 9 animal) and 98 legal-origin rows. Coverage is computed over 89
currently normalized unique species/infraspecies taxids, not over material or origin-row
counts. Animal mitochondrial and plant chloroplast references are emitted with separate
extension and quarantine products.

## C2 Architecture Revision

The seven Gate-P review findings are owned by the following HOW contracts. This Plan cites
them rather than duplicating their normative details:

| Finding | Owning artifact | C2 disposition |
|---|---|---|
| Sample-entrypoint conflict | `contracts/accession-manifest.md` | `REFDB_CORE` named entrypoint and conditional inputs defined |
| Timestamp/checksum conflict | `contracts/reproducibility.md` | deterministic content manifest split from run provenance |
| Missing frozen NCBI input contract | `contracts/accession-manifest.md` | discovery/build boundary and accession TSV schema defined |
| Gates 1/3/4 not executable | `contracts/accession-manifest.md`, `contracts/gate-and-disposition.md` | algorithms and required parameter profiles defined; numeric Gate-3 calibration remains an execution constraint for dependent tests |
| IR-lacking/reduced plastome misclassification | `contracts/gate-and-disposition.md`, `data-model.md` | profile moved to origin/candidate level; `IRLC_PLASTOME` added |
| Product/mini/SOP contract too thin | `contracts/release-products.md`, `contracts/mini-and-operations.md` | directory, publication, barcode, fixture budget, and SOP checks defined |
| Source-tier policy incomplete | `contracts/accession-manifest.md`, `contracts/release-products.md` | RefSeq-only core plus Owner-approved curated-GenBank extension; same Gates 1–3 and curator review |

## Constitution Check

*Constitution v1.1 lightweight lifecycle: specification and design are approved for implementation; no separate Gate I review is required.*

- PASS: Spec Kit remains the single governance control plane.
- PASS: Plan defines HOW without adding requirements or changing Scope.
- PASS: All work maps to REQ-001 through REQ-016; no orphan work is planned.
- PASS: Gate 1–3 candidate admission and Gate 4 release regression are explicitly separated.
- PASS: Failure, BLOCKED, UNKNOWN, quarantine, and no-silent-skip behavior is preserved.
- PASS: Reference versions, taxonomy snapshot, containers, and source tiers are pinned or made explicit inputs.
- PASS: Large assets remain outside Git; mini fixtures are bounded for CI.
- PASS: DEC-001a, DEC-001b, and DEC-007 are honored.
- PASS: Reference-data acquisition no longer depends on the sample FASTQ/samplesheet entrypoint.
- PASS: Release-content reproducibility excludes runtime timestamps by contract.
- PASS: Implementation and offline tests may proceed; unresolved inputs block only their dependent executions and formal publication.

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
├── plan.md
├── tasks.md
├── quickstart.md
├── checklists/requirements.md
├── golden-diagnostic-pairs.md
├── pharmacopoeia-scope.md
├── pharmacopoeia-core-subset-draft.md
├── plan.md
├── research.md
├── data-model.md
├── manifests/
│   ├── pharmacopoeia-materials.tsv
│   ├── pharmacopoeia-origins.tsv
│   ├── adulteration-relations.tsv
│   ├── scope-exclusions.tsv
│   └── taxonomy-snapshot.yml
├── reviews/
│   ├── 2026-08-13-pharmacopoeia-manifest-review.md
│   ├── owner-decision-packet.md
│   ├── pharmacopoeia-owner-verification.tsv
│   ├── toolchain-inventory.md
│   ├── toolchain-selection-draft.md
│   └── 2026-08-13-c2-plan-review.md
├── contracts/
│   ├── accession-manifest.md
│   ├── accession-manifest.schema.json
│   ├── manifest-schema.md
│   ├── gate-and-disposition.md
│   ├── reproducibility.md
│   ├── mini-and-operations.md
│   └── release-products.md
```

### Source Code (repository root)

```text
main.nf
workflows/herbauth.nf
workflows/refdb_core.nf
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
├── profiles/
└── fixtures/
conf/modules.config
tests/
├── default.nf.test
├── refdb/
└── data/
docs/governance/refdb-operations.md
```

**Structure Decision**: Keep the existing sample-analysis entrypoint intact and add the
named `REFDB_CORE` entrypoint plus `workflows/refdb_core.nf`. Reusable steps live under
`modules/local/refdb/`; deterministic transformations live in executable `bin/` helpers.
No reference database is committed; only schemas, profiles, and small fixtures are tracked.

## Testing Strategy

- Unit-test taxonomy normalization, source-tier validation, manifest generation, disposition rules, gap counting, and checksum verification.
- Use positive and negative fixtures for each candidate gate, including suspected NUMT, malformed sequence, taxonomy conflict, missing source, and quarantine preservation.
- Run a release-level regression fixture over all five diagnostic pairs; any failing pair blocks publication.
- Run two builds from identical fixture inputs and compare release-content checksums.
- Assert `REFDB_CORE` accepts the accession manifest without a samplesheet and the default
  sample workflow still rejects invalid sample input independently.
- Run the mini library end-to-end within the CPU/memory/time/output limits in
  `contracts/mini-and-operations.md`, then run `nf-core pipelines lint`.
- Verify scope exclusions: no SRA ingestion, no plant mitochondrial product, no sample-layer analysis, and no HiFi execution.

## Risks and Mitigations

- **Taxonomy drift**: pin and record taxonomy snapshot; preserve original and synonym names.
- **Entrypoint coupling**: keep reference and sample schemas conditional and test both named paths.
- **Circular-sequence rotation**: normalize orientation/rotation before Gate-4 alignment and
  preserve the deterministic anchor evidence.
- **Lineage-specific plastomes**: assign versioned profiles at taxon/candidate level; unknown
  profile assignments quarantine rather than falling back to `STANDARD_PLASTOME`.
- **Incomplete or mislabelled references**: fail admission or quarantine with evidence; never silently promote.
- **Release mutability**: publish through a temporary build area, verify checksums, then atomically finalize a versioned directory.
- **Open pharmacopoeia origins**: preserve open genus-level clauses as `UNRESOLVED_GROUP`;
  never choose one convenient species or count the genus as covered.
- **Nomenclatural conflict**: keep the *Dioscorea opposita* mapping in curator-review status
  until Owner approval; do not accept an automated string match to the wrong biological taxon.
- **Reference-scale storage**: externalize large assets and validate free space before acquisition.

## Alternatives Considered

- Direct shell/download scripts were rejected as the primary orchestration layer because they provide weaker nf-core testing, resume behavior, and provenance integration.
- A database-first registry was deferred; the v1 release contract is file-based and auditable, with registry behavior limited to manifests and reports.
- Automatic diagnostic-pair discovery was rejected because it belongs to F1c and would silently expand Scope.
- SRA and HiFi acquisition were rejected for F1a because they belong to F1b/v2 and would violate the approved boundaries.

## Execution and Release Constraints

These are targeted constraints, not a reason to recreate a multi-document Gate P review:

1. **DEFERRED** — D1 pharmacopoeia verification blocks formal `v1.0.0` publication only. Until it is
   complete, a candidate release MUST use `v1.0.0-rc`; implementation and mini testing may proceed.
2. **PASS** — The frozen accession manifest contains 79 candidate records and 15 explicit gaps; live
   discovery is not accepted as a release input. Evidence: `reviews/evidence/merged-accession-query-2026-08-23.md`.
3. **BLOCKED** — Execution requiring taxonomy normalization must use one reconciled, content-addressed
   taxonomy archive. The approved archive hash and newly observed download hash currently differ; no
   implementation may silently select one. Independent parser, schema, and offline fixture work may proceed.
4. **PASS** — The fixed parameter/profile inventory and mini-fixture checksums are recorded in
   `reviews/evidence/final-toolchain-profile-2026-08-23.md` and `reviews/evidence/mini-fixture-2026-08-23.md`.
5. **PASS** — `GENBANK_COMPLETE_CURATED` is Owner-approved for extension only; core remains
   `REFSEQ_COMPLETE`-only.
6. **PASS** — The host toolchain and representative Docker smoke test are recorded in
   `docs/governance/toolchain.yml` and `reviews/evidence/docker-owner-validation-2026-08-23.md`.

Implementation status and verification are tracked only in `tasks.md`; executable acceptance lives in
`quickstart.md`. Do not copy evolving task or Gate status into additional review documents.
