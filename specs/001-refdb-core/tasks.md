# F1a REFDB_CORE Tasks

**Lifecycle**: Constitution v1.1 lightweight implementation
**Requirements**: `spec.md` | **Design**: `plan.md` | **Acceptance**: `quickstart.md`

Only this file tracks execution status. A task is checked only after its verification command or
inspectable artifact passes. No separate implementation-readiness or convergence checklist is required.

## External constraints

- Taxonomy hash reconciliation blocks T002 execution that reads the governed archive and later
  taxonomy-dependent integration tests; it does not block schemas, parsers, entrypoints, or offline fixtures.
- D1 pharmacopoeia verification blocks formal `v1.0.0` only. Until then, release candidates use `v1.0.0-rc`.
- No task may weaken REQ-001 through REQ-016 or convert an unavailable input into a silent skip.

## Vertical slice

- [ ] **T001 — Add the isolated `REFDB_CORE` entrypoint and runtime fixture layout**
  - **Upstream**: REQ-002, REQ-010, REQ-016; Plan “Project Structure”.
  - **Components**: `main.nf`, `workflows/refdb_core.nf`, conditional input parameters/schema,
    `assets/refdb/mini/`, `tests/refdb/`.
  - **Work**: Keep the sample workflow independent; accept the accession manifest without a samplesheet.
    Use `git mv` to preserve fixture history and move the approved files without changing their content:

    ```bash
    sha256sum specs/001-refdb-core/assets/mini/{mini-fixture.fasta,fixture-inputs.tsv,supplemental-diagnostic-accessions.tsv}
    mkdir -p assets/refdb/mini
    git mv specs/001-refdb-core/assets/mini/{mini-fixture.fasta,fixture-inputs.tsv,supplemental-diagnostic-accessions.tsv} assets/refdb/mini/
    sha256sum assets/refdb/mini/{mini-fixture.fasta,fixture-inputs.tsv,supplemental-diagnostic-accessions.tsv}
    ```

  - **Verify**: `REFDB_CORE` reaches its own workflow without sample input; the default sample path still
    validates a samplesheet. Compare both checksum outputs above with each other and with
    `reviews/evidence/mini-fixture-2026-08-23.md`; all three values must be unchanged.
  - **Depends on**: none.

- [ ] **T002 — Implement frozen-manifest and taxonomy normalization**
  - **Upstream**: REQ-002, REQ-003, REQ-007, REQ-014; `contracts/accession-manifest.md`.
  - **Components**: `bin/refdb_manifest.py`, `bin/refdb_taxonomy.py`, local acquisition/normalization modules.
  - **Work**: Validate schema, cross-row uniqueness/order, stable source IDs, controlled source tiers,
    accepted/synonym/original names, and the pinned taxonomy archive hash before acquisition.
  - **Verify**: Unit tests accept the frozen manifest and reject malformed, duplicate, conflicting, empty,
    and wrong-hash inputs without downloading or silently dropping records.
  - **Depends on**: T001 for integration; governed taxonomy archive for taxonomy-dependent execution.

- [ ] **T003 — Implement candidate Gates 1–3 and quarantine**
  - **Upstream**: REQ-004, REQ-005, REQ-014, REQ-015; `contracts/gate-and-disposition.md`.
  - **Components**: local acquisition, normalization, and gate-evaluation modules; pinned profiles/fixtures.
  - **Work**: Apply source verification, integrity, and contamination/misidentification checks in order;
    emit exactly one auditable disposition and preserve rejected/quarantined evidence.
  - **Verify**: Positive and negative fixtures cover source/checksum failure, malformed sequence,
    taxonomic discordance, suspected NUMT, and quarantine retention; no usable product contains a failure.
  - **Depends on**: T002.

- [ ] **T004 — Build separate release products and barcode slices**
  - **Upstream**: REQ-001, REQ-006, REQ-009, REQ-010, REQ-016; `contracts/release-products.md`.
  - **Components**: product-build module, FASTA/TSV serializers, barcode-profile consumer.
  - **Work**: Separate core, extension, quarantine, full-genome, barcode, and mini products; enforce
    `REFSEQ_COMPLETE` core purity and exclude all out-of-scope channels.
  - **Verify**: Product tests cover an empty extension, a missing barcode locus, stable FASTA ordering,
    unchanged parent sequences, and exclusion of quarantine records.
  - **Depends on**: T003.

- [ ] **T005 — Generate coverage and audit reports**
  - **Upstream**: REQ-008, REQ-015; `data-model.md` and approved pharmacopoeia manifests.
  - **Components**: `bin/refdb_reports.py`, report-generation module.
  - **Work**: Report every retained, rejected, quarantined, missing, unresolved, and regression-failing
    record; classify each pharmacopoeia input exactly once.
  - **Verify**: Tests reproduce 58 materials, 98 origin rows, and the frozen manifest's 79 candidates plus
    15 explicit acquisition gaps; open groups and unresolved names are never counted as covered.
  - **Depends on**: T003; T004 for product-linked report fields.

- [ ] **T006 — Add release-level Gate 4 regression**
  - **Upstream**: REQ-004, REQ-012, REQ-014; `golden-diagnostic-pairs.md` and Gate-4 contract.
  - **Components**: regression-validation module, five approved diagnostic-pair fixtures.
  - **Work**: Normalize circular-sequence orientation as specified, evaluate every approved pair, and
    block publication on any failed or unclassified pair.
  - **Verify**: All five valid pairs pass; a seeded failure and a missing pair each produce `BLOCKED`
    with no `READY` release directory.
  - **Depends on**: T003.

## Release and closure

- [ ] **T007 — Implement deterministic verification and atomic publication**
  - **Upstream**: REQ-001, REQ-013, REQ-014; `contracts/reproducibility.md`.
  - **Components**: `bin/refdb_verify.py`, release-verification module, staging/publication logic.
  - **Work**: Separate canonical content from run provenance, canonicalize products, verify every checksum,
    write `READY` last, and refuse overwrite or partial publication.
  - **Verify**: Two identical builds have identical content manifests and referenced bytes; mutation,
    interrupted publication, and pre-existing destination tests fail closed.
  - **Depends on**: T004, T005, T006.

- [ ] **T008 — Complete mini acceptance and controlled-update SOP**
  - **Upstream**: REQ-010, REQ-011 and SC-001 through SC-008; `contracts/mini-and-operations.md`.
  - **Components**: `docs/governance/refdb-operations.md`, `tests/refdb/`, CI profile and evidence paths.
  - **Work**: Add executable periodic-sync, demand-intake, and correction dry runs; run every step in
    `quickstart.md` without adding another governance report.
  - **Verify**: `nextflow run main.nf -entry REFDB_CORE -profile test,docker` passes within 2 CPUs,
    7 GiB, 20 minutes, and 1 GiB output; targeted nf-test, repeat-build comparison, and
    `nf-core pipelines lint` pass. Record the commands and artifact paths beside this task.
  - **Owner confirmation**: UNKNOWN — Owner records T008 acceptance and overall Feature Close here
    after inspecting the linked evidence; no separate review artifact is required.
  - **Depends on**: T007 and resolution of inputs required by the executed validation.

## Closure rule

F1a is DONE only when T001–T008 are checked with commands and artifact paths, `quickstart.md` passes,
and the Owner explicitly confirms T008 and overall Feature Close here. Formal `v1.0.0` additionally
requires D1 `PASS`; otherwise any verified candidate remains `v1.0.0-rc`.
