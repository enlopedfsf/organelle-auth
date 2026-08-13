# Manifest Contract

**Owns HOW for**: REQ-001, REQ-002, REQ-003, REQ-008, REQ-013

## Pharmacopoeia input package

The concrete pharmacopoeia input is a package, not a single flat list:

1. `pharmacopoeia-materials.tsv`: one 2025 Volume-I monograph per row.
2. `pharmacopoeia-origins.tsv`: one legal origin statement per row, linked by
   `material_id`; all enumerated origins MUST be present.
3. `adulteration-relations.tsv`: evidence-backed taxon relations only.
4. `scope-exclusions.tsv`: every reviewed but excluded item and its owning reason.
5. `taxonomy-snapshot.yml`: taxonomy snapshot identity and checksums.

The frozen NCBI candidate input is a separate accession manifest governed by
`accession-manifest.md`; the pharmacopoeia package MUST NOT be used as an executable NCBI
query at build time.

The package MUST satisfy all of the following before it is approved:

- `edition=2025` and `volume=I` for every material;
- unique `material_id` and unique `material_id + origin_ordinal`;
- every origin references an existing material;
- every in-scope material has at least one origin row;
- `PLANT` maps only to `CHLOROPLAST`; `ANIMAL` maps only to `MITOCHONDRION`;
- no fungal taxon is present in the in-scope material/origin files;
- all species/infraspecies rows are `EXACT`, `SYNONYM`, or explicitly unresolved;
- genus-level/open-set rows are `UNRESOLVED_GROUP` and never counted as covered;
- `taxon_rank` uses project values `SPECIES`, `SUBSPECIES`, `VARIETY`, and `GENUS`;
  validation maps `VARIETY` explicitly to the NCBI provider rank `varietas`;
- all evidence relationships have two taxids and a resolvable DOI/standard reference;
- all material rows are `OWNER_VERIFIED`; a transcription mirror alone is insufficient.

Completeness profile is assigned on each origin/candidate record rather than on the
medicinal-material row. The origin package may carry the approved profile expectation;
the frozen accession manifest records the executable candidate profile.

The origin-level profile is one of `ANIMAL_MITOGENOME`, `STANDARD_PLASTOME`,
`IRLC_PLASTOME`, or an explicitly versioned reduced-lineage profile. Unknown values and
unversioned reduced profiles are `BLOCKED`.

Every taxid on either side of a `VERIFIED` adulteration relation MUST be included in the
pinned acquisition requirements with its authentic/adulterant role. This does not make an
adulterant a pharmacopoeial origin. If either side lacks an admissible reference, release
regression is `BLOCKED` and the missing comparator is reported explicitly.
The relation citation verifies the authentic/adulterant relation only; it MUST NOT be used
as a substitute for Gate-4 evidence. Gate 4 independently aligns the release's admissible
references and records the fixed-difference result required by the approved regression
criterion.

Gap reporting MUST deduplicate by accepted `taxid` while preserving the complete set of
linked `material_id` values. It MUST emit unresolved origin statements separately and MUST
NOT infer that a genus-level statement is covered by one arbitrary species.

## Release manifests

The deterministic `CONTENT-MANIFEST.json` MUST identify release version, input package
checksums, taxonomy snapshot, toolchain/profile versions, source-tier vocabulary, every
retained record, every non-usable disposition, relative product paths, and checksums. The
separate `RUN-PROVENANCE.json` owns timestamps and runtime context. Canonicalization and
publication rules are authoritative in `reproducibility.md`. A release is not
publishable if any candidate lacks a disposition, any product checksum is absent, or any
required pharmacopoeia input is not Owner-verified.
