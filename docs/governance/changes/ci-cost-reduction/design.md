# ci-cost-reduction — Design

## Existing baseline

`.github/workflows/nf-test.yml` already has concurrency cancellation and path exclusions.
The change therefore targets workflows that lack equivalent controls and avoids duplicating
or weakening the existing nf-test contract.

## Trigger policy

### Replaceable pull-request workflows

For lint/comment/version-check workflows that run on PR updates, use a group keyed by workflow
and PR number (falling back to ref for non-PR events) with `cancel-in-progress: true`.

### nf-test

Retain the existing concurrency and path exclusions. Add Draft-aware gating only if required
by the current workflow semantics: Draft PR events must not enter the matrix; `ready_for_review`,
non-draft synchronize events, release events, and `workflow_dispatch` retain their required
behavior. The matrix itself is unchanged.

### Documentation-only changes

Use `paths-ignore` only for workflows whose skipped checks cannot affect documentation or
governance validity. Linting and governance checks must not be skipped solely because a file is
Markdown; this decision is workflow-specific.

### Container builds

If a container-build workflow exists, restrict triggers to Dockerfiles, container definitions,
dependency lockfiles, relevant build scripts, and that workflow. If no such workflow exists,
record `NOT_APPLICABLE` rather than inventing one.

## Safety constraints

- Never apply `paths-ignore` to release or branch-protection triggers without an explicit
  equivalence review.
- Do not use unconditional cancellation for release/publish workflows.
- Do not alter required checks, matrix entries, secrets, permissions, or test thresholds.
- Validate event expressions for `opened`, `reopened`, `synchronize`, `ready_for_review`,
  `release`, and `workflow_dispatch` before merge.

## Verification

Use static YAML/actionlint validation plus a trigger truth table covering Draft PR, ready-for-
review PR, ordinary code PR, docs-only PR, release, and manual dispatch. Review Actions Usage
after rollout; billing reduction is operational evidence, not a substitute for gate correctness.
