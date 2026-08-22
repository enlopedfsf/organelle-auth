# F1a Toolchain Selection Draft

**Status**: `DRAFT / REVIEW REQUIRED / NOT GATE-P APPROVED`

This document converts the local inventory and primary-source checks into a minimal proposed
implementation toolchain. It does not amend `docs/governance/toolchain.yml`, authorize an
installation, or approve Gate P.

## Proposed capability map

| Contract capability | Proposed implementation | Immutable pin | Current verdict |
|---|---|---|---|
| Workflow orchestration | Nextflow DSL2 | `26.04.6` build `12646` | READY FOR REVIEW |
| nf-core conformance | nf-core/tools | `4.1.0` | READY FOR REVIEW |
| Test runner | nf-test | `0.9.5` | READY FOR REVIEW |
| Versioned NCBI nucleotide retrieval | Entrez Direct `efetch -db nuccore` | `quay.io/biocontainers/entrez-direct:24.0--he881be0_0@sha256:ccafbda537a8ab77206758c91a383defe0ea5007365b526aa89db3cfbf451d51` | METHOD SELECTED; live integrity smoke `UNKNOWN` |
| Sequence statistics and normalization | SeqKit | `quay.io/biocontainers/seqkit:2.10.1--he881be0_0@sha256:fbc9b1d536fab653a3f54cb92c13ced505d994e4811918a44315fd4123fa492b` | READY FOR REVIEW |
| Animal mitochondrial annotation | MITOS2 plus RefSeq89 Metazoa data | MITOS2 `2.1.10`; image `quay.io/biocontainers/mitos:2.1.10--pyhdfd78af_0@sha256:36541c15ec4d3f0e2e7da6f41cb511b9ea08c08708eece4c3d67b48bc866148a`; refdata DOI `10.5281/zenodo.4284483`, `refseq89m.tar.bz2`, MD5 `bb6325e27612e61a6995e88e8ffcecf8` | READY FOR CONTRACT REVIEW |
| Candidate similarity / taxonomic-concordance checks | BLAST+ against a separately pinned organelle panel | `quay.io/biocontainers/blast:2.17.0--h66d330f_0@sha256:78e8ebf231ce498b0015100a891693ef2acbbf7df60b33299517ca2b4891e567` | TOOL PIN READY; panel and thresholds BLOCKED |
| Gate-4 whole-reference alignment | MAFFT | `quay.io/biocontainers/mafft:7.525--h031d066_1@sha256:b8ccc402a9156868fefda5caa8693f847b47dcc69aae848557f7115850e60790` | TOOL PIN READY; deterministic parser container BLOCKED |
| Deterministic helper base runtime | Python slim (Debian bookworm) | `docker.io/library/python:3.11.14-slim-bookworm@sha256:65a93d69fa75478d554f4ad27c85c1e69fa184956261b4301ebaf6dbb0a3543d` (`linux/amd64`) | BASE IMAGE VERIFIED; project helper dependency lock and built-image digest BLOCKED |
| Optional BAM evidence utility | samtools/htslib | `quay.io/biocontainers/samtools:1.22.1--h96c455f_0@sha256:23dc2c29f457a448a0d341fb97b2632a2c8004925214cb6420562a5b12adf8a2` | NOT REQUIRED BY CURRENT F1a CONTRACT; omit unless Plan adds a justified consumer |
| Taxonomy normalization | NCBI taxdump archive | candidate archive SHA-256 `282039aafa6b5294a11b2685174fd6faf63c7a1a309d907bc5952c23ad02c286`; retrieval evidence `2026-08-13T03:34:53Z`; four member hashes recorded in `toolchain-inventory.md` | CANDIDATE CONTENT PIN READY; provenance/storage decision and normalization rerun BLOCKED |
| Standard/IRLC/reduced plastome validation | source GenBank annotation plus pinned conserved-feature/reference profiles and BLAST+ checks; PGA only as an evaluated alternative | profile assets and custom runtime not yet pinned | BLOCKED |

## Gate mapping

### Gate 1 — source verification

- Entrez Direct retrieves both GenBank and FASTA by exact versioned accession.
- The process stages to a temporary path and fails closed on non-zero exit status, missing
  accession/version, missing GenBank terminator, empty output, or checksum mismatch.
- NCBI Datasets is not the primary acquisition client because its current command surface
  does not provide the required versioned `nuccore` organelle-record fetch.
- Acquisition runs only behind the planned `REFDB_CORE` named entrypoint and consumes the
  frozen accession manifest; it is independent of the sequencing samplesheet workflow.

### Gate 2 — completeness and annotation

- `ANIMAL_MITOGENOME`: SeqKit enforces length/ambiguity rules; MITOS2 with the pinned
  Metazoa reference data independently verifies the expected 13 PCGs and stop-codon/genetic-
  code consistency. A source annotation alone cannot satisfy DEC-007.
- `STANDARD_PLASTOME`: use the source GenBank feature table plus independent BLAST+ checks
  against a versioned conserved-feature/reference profile. IR/LSC/SSC expectations remain
  lineage-aware; a generic fixed length threshold is forbidden.
- `IRLC_PLASTOME`: use a dedicated versioned profile for approved IR-lacking taxa, initially
  the audited *Astragalus* and *Glycyrrhiza* origins; absence of the second IR is expected.
- `REDUCED_PLASTOME`: use a separately versioned profile. The first profile is
  `Gastrodia elata`, anchored to `MF163256.1` and PMCID `PMC7748695`; failure cannot silently
  fall back to `STANDARD_PLASTOME`.
- PGA remains an alternative, not a selected mandatory dependency: the upstream project has
  no versioned release, is reference-driven, and explicitly requires careful review for
  highly divergent or gene-loss plastomes. If selected later, its exact commit and reference
  set must be pinned and it cannot auto-admit reduced plastomes.

### Gate 3 — contamination and misidentification screening

- Use BLAST+ against a release-pinned animal-mitochondrial/plant-plastid reference panel,
  recording top hits, taxonomic concordance, competing hits, parameters, and panel checksum.
- Thresholds and disposition boundaries remain `BLOCKED`; they require a fixture-based Plan
  review. Availability of BLAST+ does not define a scientifically valid threshold.
- FCS-GX is not selected for v1: its whole-assembly use case and large reference database do
  not by themselves establish calibration for individual organelle candidate records.

### Gate 4 — release regression

- Align each Owner-approved diagnostic pair's admissible current-release references with
  MAFFT and run a deterministic parser that reports fixed SNP/indel differences.
- Relationship literature proves the pair is relevant, not that the current release is
  distinguishable. Gate 4 must compute fresh evidence from the release records.
- The parser specification, fixture set, and container digest are still required before
  Gate P.

## Rejected or deferred alternatives

- **NCBI Datasets as primary organelle acquisition**: rejected for v1 because the observed
  command surface does not provide direct versioned `nuccore` record retrieval.
- **MitoFinder**: rejected for this feature because it is assembly-oriented and its legacy
  runtime adds avoidable complexity when F1a validates already assembled candidates.
- **FCS-GX as the sole Gate-3 validator**: rejected pending organelle-record calibration and
  a proportionate reference-data plan.
- **PGA as an unpinned universal plastome validator**: rejected; an untagged upstream HEAD
  and one generic reference set cannot be a release contract.
- **minimap2 for Gate 4**: not selected; MAFFT plus an explicit fixed-difference parser maps
  more directly to the approved whole-reference regression criterion.

## Remaining decisions before toolchain approval

1. **Owner decision applied** — the content-addressed taxonomy archive SHA-256 and governed
   external-storage URI are approved and recorded. The source URL remains `UNKNOWN`; it MUST
   be supplied and recorded, and normalization/mapping-diff evidence MUST be rerun before
   Gate P. Editing only snapshot hashes is prohibited.
2. Approve the standard-plastome conserved-feature set and the versioned
   `Gastrodia elata` reduced profile assets.
3. Define and validate Gate-3 similarity/taxonomic-concordance thresholds against positive,
   negative, mislabelled, and contaminant fixtures.
4. Build the custom deterministic helper image from the verified Python base image, lock
   every non-stdlib dependency, and record the resulting project-image digest. The base
   image digest alone does not satisfy this requirement.
5. Perform a representative container smoke test after the Docker operational issue is
   resolved; do not reinterpret daemon failure as a design failure.
6. Reviewer and Owner approve the final set before copying it into the authoritative
   implementation toolchain record.
