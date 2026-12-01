# Mini Fixture, Barcode, and Operations Contract

**Owns HOW for**: REQ-009, REQ-010, REQ-011

## Barcode-slice product

Barcode extraction consumes a versioned locus-profile asset and admitted annotated records.
The initial profile must name each locus, accepted feature aliases, organelle, extraction
rule, and whether absence blocks only that slice or the whole barcode product.

- A slice records parent candidate ID, accession version, coordinates, strand, locus-profile
  version, sequence checksum, source tier, and release version.
- Missing or ambiguous loci are reported explicitly and never synthesized.
- Barcode extraction MUST NOT modify or replace the parent full-genome record.
- Unless a future approved profile marks a locus release-critical, a missing locus blocks
  that slice only and does not remove an otherwise admitted full-genome reference.

The concrete locus-profile asset is a required execution input; implementation cannot choose loci
from tool defaults.

## Mini fixture

The frozen mini fixture must cover these semantic roles:

- at least one passing candidate for each approved completeness profile, including
  `ANIMAL_MITOGENOME`, `STANDARD_PLASTOME`, `IRLC_PLASTOME`, and the Gastrodia reduced profile;
- all five Owner-approved diagnostic pairs, with both sides represented;
- one source/checksum failure, one malformed sequence, one suspected NUMT/annotation failure,
  one taxonomic-discordance fixture, and one quarantine-retention fixture;
- one missing barcode-locus case and one empty-extension-product case.

Every fixture uses committed tiny or sliced synthetic data with stable IDs and checksums; it
must not download live NCBI data in CI. The initial CI budget is 2 CPUs, 7 GiB peak memory,
20 minutes wall time, and 1 GiB total published output. Exceeding any limit is `FAIL` for
SC-006 until the Plan is explicitly revised; tests MUST NOT silently skip the expensive role.

## Operations SOP acceptance

`docs/governance/refdb-operations.md` must provide one executable dry-run example per trigger:

- **Periodic synchronization**: generate a frozen discovery diff against the previous
  accession manifest; do not mutate the previous release.
- **Demand-driven intake**: record request ID, evidence, proposed tier/profile, review, and
  disposition before a candidate enters a frozen manifest.
- **Correction**: identify affected release/record, preserve the old immutable release,
  issue a new candidate manifest and release version, and record supersession evidence.

Each dry run passes only when the expected audit artifacts exist and existing release
checksums remain unchanged.
