# F1a REFDB_CORE Research

**Date**: 2026-08-13

## Decision 1: Orchestration boundary

**Decision**: Use the existing nf-core Nextflow DSL2 pipeline for orchestration and small pinned helper utilities for deterministic record-level transformations.

**Rationale**: This preserves the repository's nf-core governance, test profile, resume/provenance behavior, and module conventions while keeping data-model logic independently testable.

**Alternatives considered**: A standalone shell or Python driver would reduce initial scaffolding but weaken nf-core integration and CI contract coverage.

## Decision 2: Candidate versus release gates

**Decision**: Gates 1–3 run per candidate record; Gate 4 runs once per candidate release regression set. A failure in Gates 1–3 creates rejected/quarantine disposition; a Gate-4 failure blocks release publication without mutating the candidate evidence.

**Rationale**: Regression discrimination validates the assembled release as a whole and cannot be assigned independently to one sequence without changing its semantics.

## Decision 3: Taxonomy normalization

**Decision**: Use stable taxid as the normalized identity key; preserve accepted name, synonyms, author string, and original source name as separate metadata. Record the taxonomy version/date snapshot in MANIFEST.

**Rationale**: This prevents name drift from changing identity or reproducibility while preserving audit context.

## Decision 4: Source tiers

**Decision**: v1 admits `REFSEQ_COMPLETE` only unless Gate P explicitly approves an additional complete-record tier. `SRA_ASSEMBLED` and `LONGREAD_CURATED` are reserved values and are rejected from v1 admission with explicit disposition, not silently ignored.

**Rationale**: A narrow v1 admission policy preserves evidence quality while keeping future interfaces stable.

## Decision 5: Completeness contract direction

**Decision**: Define separate contracts for animal mitochondrial sequence/annotation completeness and plant chloroplast sequence/structure/annotation completeness. Any failure is non-core; the Plan will choose one consistent quarantine/reject disposition per failure class and expose it in reports.

**Rationale**: “Complete genome” has different biological checks for mitochondrial and chloroplast references and must not be reduced to one generic length test.

## Decision 6: Diagnostic-pair evidence

**Decision**: The five-pair fixture is Owner input. All five citations now directly support
their recorded pair. The Owner approved replacement of the former fungal pair by the in-scope
*Panax ginseng / P. notoginseng* complete-plastome relation on 2026-08-13; F1a Scope is
unchanged. Machine-readable taxids, evidence types, and DOIs are recorded in
`manifests/adulteration-relations.tsv`.

**Rationale**: A vague citation cannot support an auditable gold-standard regression contract.

## Decision 7: Reference-builder entrypoint

**Decision**: Add a named `REFDB_CORE` entrypoint with a frozen accession-manifest input.
Do not route reference construction through the sample FASTQ/samplesheet workflow.

**Rationale**: The two workflows have different input identities, validation schemas, and
provenance; coupling them would make F1a fail before its own contract is evaluated.

## Decision 8: Reproducibility boundary

**Decision**: Separate canonical release content from run provenance as defined in
`contracts/reproducibility.md`.

**Rationale**: Wall-clock timestamps are legitimate provenance but cannot appear in the
content-addressed manifest used by SC-002.

## Decision 9: Plastome profiles

**Decision**: Assign completeness profiles at taxon/candidate level and add
`IRLC_PLASTOME` alongside standard and explicitly reduced-lineage profiles.

**Rationale**: A medicinal material can have multiple origins, and legitimate complete
plastomes in IR-lacking lineages cannot satisfy a universal paired-IR rule.

## Decision 10: v1 usable source tiers

**Decision**: Keep `REFSEQ_COMPLETE` as the core tier and propose
`GENBANK_COMPLETE_CURATED` as a separately consumable extension tier. The extension tier is
not effective until Gate P explicitly approves it; otherwise the v1 extension product is
empty. SRA/long-read tiers remain reserved and rejected in F1a.

**Rationale**: This preserves the core evidence boundary while giving the required extension
product an explicit, reviewable policy rather than an implicit implementation choice.
