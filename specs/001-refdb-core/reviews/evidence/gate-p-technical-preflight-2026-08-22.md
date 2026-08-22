# Gate P Technical Preflight Evidence — 2026-08-22

## Scope

This preflight was authorized after Owner deferred D1. It checks whether the inputs needed
for accession freezing, profile/mini checksum pinning, and tool/container smoke testing are
present. It does not claim a release gate PASS.

## Commands and output summary

```text
find specs/001-refdb-core assets -type f \( -iname '*accession*' -o -iname '*fixture*' -o -iname '*profile*' \)
=> only contracts/accession-manifest.md and contracts/accession-manifest.schema.json

nextflow -version
=> 26.04.6 build 12646

nf-core --version
=> command returned no version text; executable is present at /home/iris-hp/miniconda3/bin/nf-core

docker version --format '{{.Client.Version}} {{.Server.Version}}'
=> FAIL: DBus error; Docker could not create transient scope

find specs/001-refdb-core assets -type f \( -name '*.sha256' -o -name 'SHA256SUMS' -o -name '*checksum*' \)
=> no checksum inventory found
```

## Results

| Item | Status | Classification | Reason |
|---|---|---|---|
| Frozen accession manifest | BLOCKED | operational prerequisite | No concrete accession manifest exists; only contracts are present |
| Parameter/profile/mini-fixture checksums | BLOCKED | other / missing governed inputs | No approved assets or checksum inventory exists |
| Nextflow version | PASS | — | Version matches pinned toolchain `26.04.6` |
| nf-core executable/version evidence | UNKNOWN | operational/tooling evidence gap | Executable exists but version command emitted no usable version text |
| Docker smoke test | BLOCKED | operational | Docker Snap failed with DBus transient-scope error |

## Gate interpretation

No item was silently skipped. The technical line remains `BLOCKED`; the Docker failure is
classified as operational and must not be interpreted as a design failure. D1 remains
`DEFERRED`; any pre-verification release label remains `v1.0.0-rc`.

## Evidence hash

SHA-256 is reported from the committed file in the handoff summary.
