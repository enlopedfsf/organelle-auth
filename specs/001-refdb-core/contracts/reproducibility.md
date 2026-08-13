# Reproducibility and Publication Contract

**Owns HOW for**: REQ-001, REQ-013, REQ-014

## Deterministic content versus run provenance

The release has two distinct manifests:

1. `CONTENT-MANIFEST.json` is canonical and content-addressed. It contains release version,
   frozen input hashes, taxonomy/tool/profile identifiers, sorted record dispositions,
   relative product paths, and product SHA-256 values. It MUST NOT contain timestamps,
   hostnames, usernames, absolute paths, work directories, executor IDs, or random run IDs.
2. `RUN-PROVENANCE.json` records build start/end time, host/executor context, Nextflow run
   identity, command/parameter references, container digests, and operational events. It is
   auditable evidence but is excluded from the release-content checksum. Its integrity is
   protected separately by `RUN-PROVENANCE.sha256`.

SC-002 compares the SHA-256 of canonical `CONTENT-MANIFEST.json` and all products referenced
by it. Two identical builds may have different `RUN-PROVENANCE.json` files but MUST have
identical content manifests and referenced product bytes.

Release verification checks both the deterministic content graph and the separate run-
provenance checksum. Only the former is compared across repeat builds for SC-002.

## Canonical serialization

- TSV products use UTF-8, LF endings, one header, documented column order, and stable key sort.
- FASTA records sort by stable candidate ID; headers use one documented template; sequences
  are uppercase with fixed 60-base wrapping and no timestamps or absolute paths.
- JSON uses UTF-8 canonical serialization with sorted keys and no insignificant whitespace.
- Compressed deterministic products set gzip `mtime=0` and omit original filenames.
- Directory checksums are computed from sorted `relative_path<TAB>sha256` lines.

Any serializer or compression option that embeds wall-clock time makes release verification
`FAIL` and prevents publication.

## Atomic publication

Build products are written under `<release>.building.<run-id>` on the same filesystem as the
release destination. Publication occurs only after all required products, dispositions,
Gate 4, and checksums pass:

1. write and verify every content product;
2. write `CONTENT-MANIFEST.json` and verify its referenced hashes;
3. write `READY` last;
4. atomically rename the staging directory to `refdb-v<version>`.

If the final version directory already exists, publication MUST fail without modifying it.
Cross-filesystem publication, partial-copy fallback, overwrite, and in-place repair are
forbidden. A failed staging directory remains non-publishable evidence and may be removed
only by an explicit operational cleanup action.
