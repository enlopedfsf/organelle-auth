# F1a Toolchain Inventory — Pre-Gate-P Evidence

**Observed**: 2026-08-13

**Status**: `PARTIAL / NOT YET AN APPROVED PIN SET`

This inventory records inexpensive local version evidence. Presence on the workstation does
not approve a tool for the release and does not replace a digest-pinned process container.
No environment was created or modified during this inventory.

## Verified local versions

| Capability | Command/package | Observed version | Gate-P status |
|---|---|---:|---|
| Workflow engine | Nextflow | 26.04.6 build 12646 | already recorded; container/process compatibility still required |
| nf-core tooling | nf-core/tools | 4.1.0 | already recorded |
| Test runner | nf-test | 0.9.5 | candidate pin; not yet recorded in governance toolchain |
| NCBI metadata helper | NCBI datasets CLI | runtime 18.22.1 | NOT selected for organelle-record acquisition; see provenance and capability findings below |
| NCBI nucleotide acquisition | Entrez Direct | 24.0 available in existing flat environments | proposed primary client; representative live-fetch integrity remains UNKNOWN |
| Sequence utility | SeqKit | 2.10.1 | candidate only |
| Alignment/comparison | minimap2 | 2.26-r1175 | candidate only |
| Alignment/comparison | BLAST+ blastn/makeblastdb | 2.17.0+ | candidate only |
| Multiple alignment | MAFFT | 7.525 | candidate only |
| BAM/sequence evidence | samtools/htslib | 1.22.1/1.22.1 | candidate only |
| Container runtime package | Docker Snap | 29.6.1 rev 3579 | package version observed; runtime smoke test UNKNOWN |
| Java runtime | OpenJDK | 17.0.18-internal | host runtime evidence only |
| Python runtime | Python | 3.11.14 | host runtime evidence only |

## Container-registry evidence

The official Python helper base was inspected directly from Docker Hub for `linux/amd64`
using the local Skopeo client and the configured foreign-network proxy. The first request
succeeded and reported:

- immutable reference:
  `docker.io/library/python:3.11.14-slim-bookworm@sha256:65a93d69fa75478d554f4ad27c85c1e69fa184956261b4301ebaf6dbb0a3543d`;
- platform: `linux/amd64`;
- image environment version: `PYTHON_VERSION=3.11.14`;
- upstream Python source SHA-256:
  `8d3ed8ec5c88c1c95f5e558612a725450d2452813ddad5e58fdb1a53b1209b78`.

This pins only the base runtime. It does not prove that the final project helper image has
locked parser/schema dependencies, nor does it replace a smoke test of the built helper
image. Those remain Gate-P blockers.

## Acquisition findings

The Datasets executable is not a clean pin: `/home/iris-hp/miniconda3/bin/datasets`
reports `18.22.1`, while its root-prefix package record is
`ncbi-datasets-cli-18.10.2-ha770c72_0`. The executable SHA-256 is
`5d69784b20a518097c622879c6a2f2d1ff712b8c2178a439c5ff9fb02cca80c4`.
This provenance drift disqualifies the host executable as release evidence.

The latest upstream Datasets client observed during this review (`18.35.0`) exposes
gene/genome/taxonomy/virus download families but no direct versioned `nuccore` organelle
record retrieval. F1a needs the exact GenBank and FASTA records for versioned accessions,
so the current design proposal uses Entrez Direct `efetch -db nuccore` as the primary
acquisition mechanism and treats Datasets as optional taxonomy/metadata tooling only.

A representative Entrez Direct request for `MF163256.1` returned the expected non-empty
GenBank record, but both permitted attempts also emitted an OpenSSL unexpected-EOF error.
Because the original shell probe piped output through `head`, its upstream exit status and
record terminator were not preserved as evidence. The result is operational `UNKNOWN`, not
PASS. Implementation MUST download into a temporary file and accept it only after checking
the client exit status, versioned accession, complete GenBank `//` terminator, non-zero size,
and checksum. The foreign-network retry limit has been reached for this review, so no third
live attempt was made.

## Taxonomy snapshot finding

`manifests/taxonomy-snapshot.yml` currently pins hashes for `names.dmp` and `nodes.dmp`, but
its label is derived from local mtimes and it does not identify or checksum the originating
`taxdump.tar.gz`. A read-only search found no local `names.dmp`/`nodes.dmp` pair matching
those recorded hashes. This is sufficient to audit the normalization already performed,
but insufficient to reconstruct the snapshot independently. Gate P therefore still needs
an authoritative snapshot source/date, the archive SHA-256, and hashes for at least
`names.dmp`, `nodes.dmp`, `merged.dmp`, and `delnodes.dmp`.

A newer local archive is a viable replacement candidate, but it is not the snapshot used by
the current manifests:

- read-only path: `/home/iris-hp/db/viralmetagenome/e1_src/taxdump.tar.gz`;
- retrieval evidence time: `2026-08-13T03:34:53Z`;
- size: `77,383,137` bytes;
- archive MD5: `13d71de1a2c40e6d8237caa18024b3b6` (matches the adjacent `.md5` file);
- archive SHA-256: `282039aafa6b5294a11b2685174fd6faf63c7a1a309d907bc5952c23ad02c286`;
- member SHA-256: `names.dmp` `039d0734c9a64e8b6ca119d7984e61d58f841430832da8dd0abfeb5b443e4b52`,
  `nodes.dmp` `ed31963c7864206c141061cbff3b5a712820512aa97dd92883c41fcb205ced81`,
  `merged.dmp` `a68957b59b77c386b85a6d532af633a8481f9dd5608426738113d7de81440054`,
  `delnodes.dmp` `e91eda0e19d02d629e8be6c4484318c545bb19f6cfd756b5a81033df53ff293c`.

An adjacent generated bundle manifest corroborates these hashes and records provisioner
version `0.1.0`, but its `source` is a local path rather than an upstream URL. Before Gate P,
the Owner/reviewer must either accept this exact content-addressed archive in governed
external storage or provide a source-backed replacement. Selecting it also requires
rerunning taxonomy normalization and reviewing all changed mappings; its hashes MUST NOT be
silently substituted into the current manifest.

Docker's direct version command failed in this managed session with a Snap/systemd DBus
operational error. The package version was recovered with `snap list docker`; that does not
prove the daemon or a representative container run. Do not classify this as a scientific or
design failure, and do not restart Docker without a separate authorized operational action.

## Missing or unselected capabilities

The following Gate-P choices remain unresolved:

1. Owner/reviewer acceptance of MITOS2 plus its pinned reference data for the animal
   mitochondrial 13-PCG contract.
2. Standard and reduced plant-plastome annotation/completeness implementation. PGA has no
   release tag and is reference-driven; whether to pin one commit or use source GenBank
   annotation plus independent BLAST checks remains a Plan decision. `Gastrodia elata`
   still requires the separate `REDUCED_PLASTOME` contract.
3. Contamination/misidentification screening thresholds and a pinned organelle reference
   panel. FCS-GX is assembly-oriented and has not been shown to be calibrated for individual
   organelle records; it is not selected by this inventory.
4. Owner/reviewer choice between governing the exact local content-addressed taxonomy
   candidate above or obtaining a source-backed replacement, followed by a normalization
   rerun and mapping-diff review.
5. Dependency lock and final built-image digest for the custom deterministic helper based
   on the verified Python image, plus any selected PGA path; a base-image or host-runtime
   pin is not sufficient.
6. A successful representative Docker/container smoke test in an environment where the
   Snap daemon is reachable.

## Promotion rule

`docs/governance/toolchain.yml` MUST NOT be called complete until the Plan selects one tool
per required capability, records exact versions and container digests, identifies pinned
reference inputs, and a reviewer verifies that the set implements every Gate contract. This
inventory may be used as evidence for selection, but it is not itself Gate P approval.
