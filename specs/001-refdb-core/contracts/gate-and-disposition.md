# Gate and Disposition Contract

Gates 1–3 are candidate-record gates: source verification, sequence/annotation integrity,
and contamination/misidentification screening. Gate 4 is release-level regression over the
Owner-approved diagnostic-pair fixture. Candidate failures become `QUARANTINE` or
`REJECTED` according to the disposition rules below; release-level regression failure is
`BLOCKED` and prevents publication.

## Gate 2 completeness profiles

### `ANIMAL_MITOGENOME`

- MUST be represented as a complete mitochondrial genome candidate.
- MUST pass sequence-level length/ambiguity checks and annotation validation for all
  expected mitochondrial PCGs, including DEC-007's 13-PCG NUMT defense.
- Missing genes, premature stops inconsistent with the genetic code, or fragmented records
  are `QUARANTINE` pending review; demonstrated malformed/non-organelle records are `REJECTED`.

### `STANDARD_PLASTOME`

- Expected structure is LSC/SSC plus an IR pair, subject to lineage-aware boundary variation.
- MUST pass the standard conserved-gene profile, length/ambiguity checks, and annotation
  consistency checks selected and version-pinned in the implementation toolchain.
- A missing major structural region or conserved-gene deficit without a documented
  lineage-specific exception is `QUARANTINE`, not silent admission.

### `REDUCED_PLASTOME`

- Applies only to an explicitly curated lineage profile with supporting reference evidence.
- Absence of a canonical LSC/SSC/IR architecture or photosynthesis genes MUST NOT by itself
  fail completeness. Expected genes and structural features are defined by the curated
  lineage profile and compared against a pinned reference set.
- The first v1 profile is `Gastrodia elata`: a complete plastome may be about 35 kb, lack
  canonical IR/LSC/SSC structure, and retain a strongly reduced gene complement.
- Profile evidence MUST include the pinned complete-plastome record
  [MF163256.1](https://www.ncbi.nlm.nih.gov/nuccore/MF163256.1) and the published
  reduced-structure evidence ([PMCID: PMC7748695](https://pmc.ncbi.nlm.nih.gov/articles/PMC7748695/));
  a generic “non-photosynthetic plant” label is not sufficient.
- A record is `QUARANTINE` when it fails its reduced-lineage profile or when assignment to
  that profile is unsupported. The pipeline MUST NOT silently fall back to the standard
  profile or auto-promote a novel reduced lineage.

All completeness decisions MUST record profile name/version, tool versions, observed
features, expected features, and disposition evidence. Plant mitochondrial records remain
out of scope regardless of completeness.

## Release-level propagation

- Any `FAIL`, unapproved curator mapping, contradictory/malformed origin mapping, or
  non-Owner-verified pharmacopoeia input prevents release publication and yields `BLOCKED`.
- An Owner-approved `UNRESOLVED_NAME` or `UNRESOLVED_GROUP` input is a declared coverage
  gap, not an implementation failure. It MUST appear once as `unresolved` in the gap report,
  MUST NOT count as covered, and does not by itself block publication.
- An approved taxon with no admissible sequence is `missing`; it remains publishable as an
  explicit gap. By contrast, failure to query/download a source operation is operational
  `BLOCKED` and cannot be relabelled as a biological gap.
- `UNKNOWN` remains `UNKNOWN`; it cannot be coerced to PASS by omission.
- Quarantine evidence is retained in the release audit products but never enters core or
  extension FASTA products.
