# Manifest Contract

## Pharmacopoeia input package

The concrete pharmacopoeia input is a package, not a single flat list:

1. `pharmacopoeia-materials.tsv`: one 2025 Volume-I monograph per row.
2. `pharmacopoeia-origins.tsv`: one legal origin statement per row, linked by
   `material_id`; all enumerated origins MUST be present.
3. `adulteration-relations.tsv`: evidence-backed taxon relations only.
4. `scope-exclusions.tsv`: every reviewed but excluded item and its owning reason.
5. `taxonomy-snapshot.yml`: taxonomy snapshot identity and checksums.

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

## Release MANIFEST

The release MANIFEST MUST identify release version, build timestamp, input package
checksums, taxonomy snapshot, toolchain versions, source-tier vocabulary, every retained
record, every non-usable disposition, product paths, and checksums. A release is not
publishable if any candidate lacks a disposition, any product checksum is absent, or any
required pharmacopoeia input is not Owner-verified.
