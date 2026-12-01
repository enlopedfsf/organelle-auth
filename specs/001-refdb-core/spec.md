# Feature Specification: F1a REFDB_CORE

**Feature Branch**: `001-refdb-core`

**Created**: 2026-08-12

**Status**: PASS — requirements approved; historical Gate S re-passed 2026-08-13 after the Owner-approved C3 diagnostic-fixture replacement

**Input**: User description: Establish a governed organelle-genome reference-library builder and produce the first complete release (`refdb v1.0.0`) for herbal-material authentication.

**Governance sources**:

- Constitution: `.specify/memory/constitution.md`
- Approved Project Vision: `docs/governance/vision.md`
- ADRs: `docs/decisions/DEC-001a-no-plant-mito-assembly-sample-level.md`, `docs/decisions/DEC-001b-refdb-longread-channel-reserved.md`, `docs/decisions/DEC-007-numt-three-defenses.md`

## User Scenarios & Testing

### User Story 1 - Build an immutable reference release (Priority: P1)

As the reference-library operator, I need to transform an explicitly identified NCBI input set into a versioned, reproducible release containing animal mitochondrial and plant chloroplast complete genomes, so downstream authentication runs can pin and audit the exact library used.

**Why this priority**: A reproducible reference release is the data foundation for every downstream Feature.

**Independent Test**: Run the builder twice from the same input manifest, parameters, and toolchain; both releases have identical content and verifiable checksums.

**Acceptance Scenarios**:

1. **Given** a valid, pinned NCBI input manifest and approved source records, **When** a release is built, **Then** the output contains a version identifier, immutable release directory, MANIFEST, checksums, normalized sequence records, and provenance for every retained record.
2. **Given** the same inputs and parameters, **When** the build is repeated, **Then** the release content and MANIFEST checksums are identical.
3. **Given** an attempt to modify a released artifact, **When** release verification is run, **Then** the modification is detected and the original release remains distinguishable from the modified directory.

### User Story 2 - Enforce admission gates and preserve rejected evidence (Priority: P1)

As a curator, I need every candidate sequence to pass source, integrity, contamination/misidentification, and gold-standard regression gates, while retaining rejected evidence with explicit reasons, so the library follows a “宁缺毋错” policy without silent deletion.

**Why this priority**: Incorrect references can create systematic false identifications and are more dangerous than an explicit coverage gap.

**Independent Test**: Supply representative passing, failing, conflicting, and suspected-NUMT records; verify each record reaches exactly one disposition with an inspectable reason and no silent omission.

**Acceptance Scenarios**:

1. **Given** a candidate with unverifiable provenance, **When** admission is evaluated, **Then** it is rejected or quarantined with the failed gate and evidence recorded.
2. **Given** a sequence failing integrity, contamination, or misidentification checks, **When** admission is evaluated, **Then** it is excluded from the usable library and retained in quarantine with a reason.
3. **Given** a new release that breaks a predefined diagnostic-pair regression, **When** release validation runs, **Then** the release is blocked and the failing pair is reported.

### User Story 3 - Publish governed products for downstream use (Priority: P1)

As a downstream pipeline owner, I need a curated core library, an explicitly separated extension library, quarantine records, barcode-region exports, and a CI-sized mini library, so downstream Features can consume the appropriate product without confusing evidence tiers.

**Why this priority**: Downstream workflows need stable interfaces and must not accidentally consume quarantined or non-core material.

**Independent Test**: Inspect a completed release and verify that core, extension, quarantine, barcode exports, and mini-library products are separately addressable and carry consistent provenance.

**Acceptance Scenarios**:

1. **Given** an approved release, **When** products are published, **Then** core and extension libraries are distinct and each record carries its source tier and disposition.
2. **Given** quarantined records, **When** a downstream consumer requests the usable library, **Then** quarantined records are not returned while their evidence remains available to curators.
3. **Given** the approved mini test input, **When** the mini build is run under CI resource limits, **Then** it completes and produces a structurally valid test release.

### User Story 4 - Operate controlled updates and gap reporting (Priority: P2)

As a reference-library operator, I need documented periodic-sync, demand-driven intake, and correction procedures, plus a pharmacopoeia mapping and gap report, so future releases remain controlled and missing coverage is visible.

**Why this priority**: The reference library is a long-lived data asset, not a one-time download.

**Independent Test**: Review the SOP and execute one example of each update trigger and one gap-report generation from a known catalog snapshot.

**Acceptance Scenarios**:

1. **Given** a periodic synchronization trigger, **When** the documented procedure is followed, **Then** it creates a reviewable candidate set without changing an existing immutable release.
2. **Given** a demand-driven addition or correction request, **When** the procedure is followed, **Then** the request, decision, evidence, and resulting disposition are recorded.
3. **Given** the approved pharmacopoeia-origin mapping, **When** coverage analysis runs, **Then** the report identifies covered, missing, and unresolved taxa without silently treating unresolved taxa as covered.

## Edge Cases

- NCBI or other public source is unavailable: the build MUST fail or become BLOCKED with the failed source operation recorded; it MUST NOT silently skip the affected taxon or publish a degraded release.
- Input manifest is malformed, duplicated, empty, or contains conflicting taxonomy: validation MUST fail with actionable diagnostics before release publication.
- A source record is non-empty but incomplete, structurally inconsistent, contaminated, or suspected to be a NUMT: it MUST receive a non-usable disposition and retain evidence.
- A taxon has multiple candidate records with conflicting provenance or sequence identity: the conflict MUST remain explicit until curator disposition; no silent winner may be selected.
- Disk space, checksum, parser, or tool failure occurs: the run MUST report operational failure or BLOCKED status and MUST NOT be reclassified as a biological negative.
- A release is interrupted after partial output: no partial directory may be advertised as an immutable release.
- A required pharmacopoeia taxon has no admissible reference: it MUST appear in the gap report and MUST NOT be fabricated or silently omitted.

## Requirements

### Functional Requirements

- **REQ-001**: The system MUST define a versioned reference-library schema and release layout covering usable core records, extension records, quarantine records, MANIFEST, checksums, provenance, and validation reports.
- **REQ-002**: The system MUST build `refdb v1.0.0` from a pinned NCBI input manifest containing animal mitochondrial and plant chloroplast complete-genome candidates; the pinned input scope MUST include the version or date snapshot of the taxonomy reference used for normalization, and that taxonomy snapshot MUST be recorded in the MANIFEST.
- **REQ-003**: Every candidate record MUST carry a stable source identifier, taxonomic metadata, sequence identity, source tier, build provenance, and admission disposition.
- **REQ-004**: The admission workflow MUST apply four ordered gates: source verification, sequence integrity, contamination/misidentification screening, and gold-standard regression validation.
- **REQ-005**: The system MUST keep rejected or suspected records in a quarantine product with an explicit reason, failed gate, and supporting evidence; it MUST NOT silently delete them.
- **REQ-006**: The system MUST maintain separate curated core and extension library products, with explicit rules preventing quarantine records from entering either usable product.
- **REQ-007**: The source-tier field MUST use a controlled vocabulary containing at least `REFSEQ_COMPLETE` (usable in v1), `SRA_ASSEMBLED` (reserved; not produced by F1a), and `LONGREAD_CURATED` (reserved; not produced by F1a), while supporting future long-read reference supplementation without implementing a HiFi channel in v1.
- **REQ-008**: The system MUST map the approved pharmacopoeia-origin taxon list to reference coverage and produce a gap report distinguishing covered, missing, and unresolved taxa.
- **REQ-009**: The system MUST export approved barcode-region slices as a separately identified product without changing the primary full-genome records.
- **REQ-010**: The system MUST generate a CI-sized mini library from approved mini inputs and document its relationship to the full release.
- **REQ-011**: The system MUST provide an SOP covering periodic synchronization, demand-driven intake, and correction workflows, including review, evidence, disposition, and immutable-release rules.
- **REQ-012**: The system MUST generate a gold-standard regression set whose diagnostic pairs are supplied or approved by the Owner before requirements approval; the set MUST be executable against each candidate release.
- **REQ-013**: A release MUST be reproducible from the same pinned inputs, parameters, and toolchain, with content checksums recorded in the MANIFEST.
- **REQ-014**: The system MUST fail or mark BLOCKED on unavailable sources, malformed inputs, unresolved taxonomy conflicts, insufficient disk space, checksum/parser/tool failures, or failed quality gates, and MUST NOT silently skip records or publish a degraded release.
- **REQ-015**: The system MUST emit auditable reports for retained, rejected, quarantined, missing, unresolved, and regression-failing records.
- **REQ-016**: The F1a output MUST exclude SRA supplementation, diagnostic-pair auto-curation, sample-level detection/alignment/assembly/reporting, plant mitochondrial references, and HiFi supplementation implementation.

### Key Entities

- **Candidate Record**: A source sequence and its taxonomic/provenance metadata before admission.
- **Admitted Record**: A candidate that passed required gates and is assigned to core or extension.
- **Quarantine Record**: A candidate excluded from usable products but retained with evidence and disposition reason.
- **Release**: An immutable, versioned set of admitted records and associated manifests, checksums, and reports.
- **Source Tier**: A controlled classification of reference provenance and evidence level.
- **Gate Result**: The evidence-backed result of one admission or regression gate.
- **Coverage Gap**: A pharmacopoeia-origin taxon that is missing or unresolved in the usable reference products.
- **Mini Library**: A small approved reference product for CI and test-profile execution.
- **Diagnostic Pair**: An Owner-approved pair used for regression discrimination. In F1a, a pair is “distinguishable” when a whole-sequence comparison of the two reference record(s) identifies at least one fixed difference site (SNP or indel); diagnostic-locus curation, assay-region restrictions, and quantitative discrimination margins are out of scope for F1a and belong to F1c/F4.

## Success Criteria

### Measurable Outcomes

- **SC-001**: One complete `refdb v1.0.0` release is produced from the pinned NCBI manifest with a non-empty MANIFEST, checksums, provenance, gate reports, and no unclassified candidate records.
- **SC-002**: Two independent builds from identical pinned inputs and parameters produce identical release-content checksums.
- **SC-003**: 100% of candidate records in the test fixture receive exactly one auditable disposition: admitted core, admitted extension, rejected, or quarantined.
- **SC-004**: The release validation blocks every seeded failure in the source, integrity, contamination/misidentification, and regression test fixtures, without silently dropping the record.
- **SC-005**: The pharmacopoeia gap report lists every input taxon exactly once with covered, missing, or unresolved status.
- **SC-006**: The mini library completes its documented end-to-end build and validation within the CI resource limits defined by the approved Plan.
- **SC-007**: The SOP contains executable acceptance checks for periodic synchronization, demand-driven intake, and correction, and each workflow preserves existing immutable releases.
- **SC-008**: Every downstream-consumable release and barcode-slice product identifies the exact release version and source tier used.

## Assumptions

- The Owner will provide or approve the initial diagnostic-pair list before requirements approval.
- Each Owner-approved diagnostic pair will include at least one published evidence source supporting its expected distinction.
- The Owner will provide or approve the pharmacopoeia-origin taxon mapping used for the first gap report.
- NCBI records and metadata are accessed through a reproducible, pinned input manifest; the manifest includes the NCBI Taxonomy version or date snapshot used for normalization, and credentials and network availability are operational prerequisites.
- Animal mitochondrial and plant chloroplast references are in scope; plant mitochondrial references remain excluded by the approved Vision and DEC-001a.
- F1a defines interfaces and source-tier fields for future long-read supplementation but does not implement that channel.
- The approved Plan will define CI resource limits and the exact mini-library fixture while preserving these scope boundaries.
- The existing nf-core/Nextflow repository governance, fixed toolchain, and evidence requirements apply.
