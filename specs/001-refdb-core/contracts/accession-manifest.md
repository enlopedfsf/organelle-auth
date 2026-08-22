# Accession Manifest and Entrypoint Contract

**Owns HOW for**: REQ-002, REQ-003, REQ-007, REQ-014, REQ-016

## Dedicated entrypoint

F1a MUST be invoked through a named Nextflow entrypoint, `REFDB_CORE`, rather than the
sample-analysis entrypoint. The planned interface is:

```bash
nextflow run main.nf -entry REFDB_CORE \
  --refdb_accession_manifest path/to/accessions.tsv \
  --pharmacopoeia_package specs/001-refdb-core/manifests \
  --taxonomy_snapshot path/to/taxdump-snapshot.yml \
  --release_version 1.0.0 \
  --outdir path/to/build-root \
  -profile test,docker
```

`REFDB_CORE` MUST NOT require a sequencing samplesheet, FASTQ input, `--genome`, or the
FASTQC/MultiQC sample-analysis path. The implementation will add `workflows/refdb_core.nf`
and a conditional parameter schema for the named entrypoint while preserving the existing
sample-analysis workflow as a separate consumer.

## Discovery and build separation

NCBI discovery and release construction are separate operations:

1. **Discovery** may query NCBI using the approved taxon requirements and emits a reviewable
   candidate accession manifest. Discovery output is not a release input until frozen.
2. **Build** consumes only an Owner/reviewer-approved frozen manifest. It MUST NOT expand a
   taxon query, select a newer accession, or replace a failed accession during the run.

A discovery rerun may propose a new manifest for a later release. It cannot mutate the
manifest of an existing release.

## Frozen TSV schema

One row represents one exact candidate record. Required columns are:

| Column | Contract |
|---|---|
| `candidate_id` | Stable project identifier; unique and never reused. |
| `accession_version` | Exact NCBI accession including version suffix. |
| `expected_taxid` | Taxid from the approved taxonomy snapshot. |
| `expected_name` | Accepted name in that snapshot. |
| `organelle` | `MITOCHONDRION` or `CHLOROPLAST`. |
| `completeness_profile` | `ANIMAL_MITOGENOME`, `STANDARD_PLASTOME`, `IRLC_PLASTOME`, or an explicitly approved reduced-lineage profile such as `REDUCED_PLASTOME:GASTRODIA_ELATA_V1`. |
| `source_tier` | Controlled vocabulary below. |
| `role` | `PHARMACOPOEIA_ORIGIN`, `DIAGNOSTIC_AUTHENTIC`, `DIAGNOSTIC_ADULTERANT`, or a pipe-separated combination. |
| `material_ids` | Sorted pipe-separated linked material IDs; may be empty only for an adulterant-only record. |
| `discovery_query_id` | Identifier of the frozen discovery evidence. |
| `review_status` | `PASS`, `FAIL`, `BLOCKED`, `UNKNOWN`, or `NOT_APPLICABLE`. Only `PASS` enters a build. |
| `expected_genbank_sha256` | SHA-256 of the exact GenBank record bytes accepted by review. |
| `expected_fasta_sha256` | SHA-256 of the canonical FASTA bytes accepted by review. |

Rows MUST be sorted by `candidate_id`. Duplicate candidate IDs, duplicate accession
versions with conflicting metadata, absent version suffixes, unapproved taxids, empty
checksums, or non-PASS review status make the build input `BLOCKED` before acquisition.
After TSV parsing, every row MUST validate against `accession-manifest.schema.json`.
Cross-row order and uniqueness are validator assertions because JSON Schema does not express
key uniqueness across objects.

## Source-tier decision

- `REFSEQ_COMPLETE`: eligible for the v1 core product after Gates 1–3 PASS.
- `GENBANK_COMPLETE_CURATED`: approved v1 extension tier; eligible only for the extension
  product after the same candidate Gates 1–3 PASS and explicit curator review. Its
  admission MUST NOT relax the `REFSEQ_COMPLETE`-only core product.
- `SRA_ASSEMBLED` and `LONGREAD_CURATED`: reserved interface values; F1a MUST reject them as
  v1 build inputs with an explicit out-of-scope disposition.

No other source tier may be invented. `SRA_ASSEMBLED` and `LONGREAD_CURATED` remain
reserved and rejected for F1a v1 inputs.

## Gate-1 acquisition boundary

Entrez Direct retrieves GenBank and FASTA by exact `accession_version` into a temporary
candidate directory. Gate 1 fails closed unless all of the following hold:

- the client exits zero and both outputs are non-empty;
- the GenBank record ends with `//` and reports the exact accession version;
- GenBank and FASTA sequence content agree after canonicalization;
- reported taxid and organelle agree with the frozen manifest;
- computed checksums equal the frozen expected checksums.

Network, TLS, rate-limit, disk, or parser failure is operational `BLOCKED`; it is not a
candidate biological failure and MUST NOT be converted to `missing` or `QUARANTINE`.
