# F1a REFDB_CORE Quickstart Validation

This is a validation guide for the approved Plan, not an implementation script.

## Prerequisites

- Repository toolchain from `docs/governance/toolchain.yml`.
- Approved mini fixture under `assets/refdb/mini/`.
- Owner verification of the 2025 Volume-I pharmacopoeia package and explicit decisions for
  unresolved/open-group taxonomy records before Gate P. All five diagnostic-pair citations
  are complete and recorded in the machine-readable relation manifest. The Owner approved
  the C3 pair replacement and Gate S re-passed on 2026-08-13; Gate P remains blocked by the
  independent Plan and pharmacopoeia preconditions.
- Docker or another approved container profile.

## Validation sequence

1. Validate the input manifest and taxonomy snapshot.
2. Run the mini build with the test profile.
3. Inspect candidate Gate 1–3 reports and verify every fixture has one disposition.
4. Run release-level diagnostic-pair regression; confirm a seeded failure blocks publication.
5. Verify MANIFEST and product checksums.
6. Repeat the build with identical inputs and compare release-content checksums.
7. Run `nf-core pipelines lint` and the relevant nf-test suite.

## Expected outcomes

- No source, taxonomy, parser, or disk failure is silently skipped.
- Quarantine evidence is retained but absent from usable products.
- The mini release is structurally valid and CI-bounded.
- Repeated identical builds produce identical checksums.
- A failed release-level regression produces `BLOCKED` and no immutable publication.
