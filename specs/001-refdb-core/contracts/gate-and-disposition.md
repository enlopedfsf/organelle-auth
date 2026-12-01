# Gate and Disposition Contract

**Owns HOW for**: REQ-004, REQ-005, REQ-014, REQ-015

Gates 1–3 are candidate-record gates: source verification, sequence/annotation integrity,
and contamination/misidentification screening. Gate 4 is release-level regression over the
Owner-approved diagnostic-pair fixture. Candidate failures become `QUARANTINE` or
`REJECTED` according to the disposition rules below; release-level regression failure is
`BLOCKED` and prevents publication.

## Gate 1 source verification

Gate 1 consumes the frozen accession manifest defined in `accession-manifest.md`. It records
the exact accession/version, source metadata, expected and observed checksums, taxonomy and
organelle concordance, retrieval client/container, and operation status.

- A complete, checksum-matching, concordant record proceeds to Gate 2.
- An operational retrieval/parser/storage failure is `BLOCKED` and is retriable without a
  biological disposition.
- A successfully retrieved record with demonstrably wrong accession content, wrong
  organelle, or irreconcilable source metadata is `REJECTED` with retained evidence.
- Gate 1 MUST NOT substitute a different accession or silently accept a newer version.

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

### `IRLC_PLASTOME`

- Applies to a taxon explicitly assigned to the inverted-repeat-lacking clade profile.
- Absence of one canonical IR copy MUST NOT fail completeness. The profile uses a pinned
  IRLC conserved-gene/structure asset and lineage-aware length/annotation bounds.
- The initial F1a assignments include the approved *Astragalus* and *Glycyrrhiza* origins;
  complete plastomes in both genera are documented without the canonical paired IR
  ([Astragalus evidence](https://pmc.ncbi.nlm.nih.gov/articles/PMC4761949/),
  [Glycyrrhiza evidence](https://pmc.ncbi.nlm.nih.gov/articles/PMC10955637/)).
- A novel taxon cannot enter this profile by inferred family membership alone; unsupported
  assignment is `QUARANTINE` pending profile review.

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

Completeness profile assignment belongs to the taxon/candidate record, not the medicinal-
material row. A material with multiple origins may therefore map to more than one profile.

## Gate 3 contamination and misidentification screening

Gate 3 runs BLAST+ against a content-addressed animal-mitochondrial/plant-plastid panel and
records query coverage, identity, bit score, expected taxid, best eligible taxids, competing
hits, panel checksum, and parameter-profile version.

The parameter profile MUST define, with no implicit defaults: minimum query coverage,
minimum identity, eligible taxonomic ranks, best-hit tie/margin rule, low-complexity policy,
and `QUARANTINE` versus `REJECTED` boundaries. Gate 3 execution remains `BLOCKED` until those
numeric values pass positive, close-relative, mislabelled, contaminant, and no-hit fixtures. Tool
availability alone cannot approve a threshold.

- expected-taxid concordance with no disqualifying competitor may PASS;
- an unresolved close competitor or no eligible hit is `QUARANTINE`;
- a reproducible, high-confidence wrong-organelle or wrong-kingdom result is `REJECTED`;
- panel absence, tool failure, or missing parameter value is operational `BLOCKED`.

## Gate 4 fixed-difference regression

Gate 4 consumes only admitted current-release records and the Owner-approved pair manifest.
For each taxon group it uses all admitted records; implementation-time representative
cherry-picking is forbidden. If either side has no admitted record, the release is `BLOCKED`.

Circular records are normalized before whole-sequence alignment: choose the lexicographically
smallest accession.version on the authentic side as the pair anchor; orient and rotate every
other record to its deterministic highest-scoring BLAST+ anchor hit, with bit score, aligned
length, accession, strand, and coordinate tie-breaks recorded. Then MAFFT aligns the normalized
records using a pinned parameter profile.

- A fixed SNP column contains only one unambiguous A/C/G/T allele within each taxon and a
  different allele between taxa.
- A fixed indel is one gap run present in every record of one taxon and absent from every
  record of the other; the run must have the profile-defined number of unambiguous conserved
  flanking columns on both sides.
- Columns containing `N`, mixed within-taxon alleles, unanchored terminal gaps, or uncertain
  alignment are non-evaluable and cannot prove distinction.
- At least one evaluable fixed SNP/indel is PASS. Zero is FAIL and blocks publication.

The alignment/parser profile, flank value, fixtures, and custom runtime digest must be fixed
before Gate 4 execution. Relationship DOI evidence cannot substitute for this release computation.

## Release-level propagation

- Any `FAIL`, unapproved curator mapping, or contradictory/malformed origin mapping prevents
  release publication and yields `BLOCKED`. Non-Owner-verified pharmacopoeia input prevents formal
  `v1.0.0` publication only; a pre-verification `v1.0.0-rc` remains explicitly provisional.
- An Owner-approved `UNRESOLVED_NAME` or `UNRESOLVED_GROUP` input is a declared coverage
  gap, not an implementation failure. It MUST appear once as `unresolved` in the gap report,
  MUST NOT count as covered, and does not by itself block publication.
- An approved taxon with no admissible sequence is `missing`; it remains publishable as an
  explicit gap. By contrast, failure to query/download a source operation is operational
  `BLOCKED` and cannot be relabelled as a biological gap.
- `UNKNOWN` remains `UNKNOWN`; it cannot be coerced to PASS by omission.
- Quarantine evidence is retained in the release audit products but never enters core or
  extension FASTA products.
