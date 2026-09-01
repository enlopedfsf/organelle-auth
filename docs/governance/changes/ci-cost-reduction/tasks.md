# ci-cost-reduction — Tasks

- [ ] Inventory every workflow trigger and classify it as replaceable PR, release, scheduled,
  manual, branch protection, comment-driven, or container build.
- [ ] Add concurrency groups only to replaceable PR workflows; preserve release/manual behavior.
- [ ] Implement Draft PR gating for the nf-test matrix without changing the matrix itself.
- [ ] Review and, where safe, add documentation/specification path exclusions to expensive
  test workflows; retain lint/governance coverage.
- [ ] Inspect for a container-image build workflow. If present, add narrowly scoped path
  filters; if absent, record `NOT_APPLICABLE` in the review evidence.
- [ ] Validate YAML and action expressions with a trigger truth table.
- [ ] Run the repository’s normal static checks; do not self-approve required CI gates.
- [ ] Open the implementation PR and require normal review/CI acceptance.
- [ ] After merge, inspect GitHub Billing → Usage and record the before/after observation.
