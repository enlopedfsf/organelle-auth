<!--
  PR for organelle-auth (TCM organelle-genome authentication).
  Lightweight solo workflow (see AGENTS.md): every PR answers the sections below.
  Scientific-behavior changes must be cross-reviewed against docs/specs/
  and, if significant, recorded in DECISIONS.md.
-->

## What & why

<!-- What does this PR change and why. Link issue if one exists. -->

## Behavior contract touched?

- [ ] No — engineering / tooling / docs only
- [ ] Yes — `docs/specs/<domain>.md` updated in this PR and nf-test assertions updated

<!-- If yes: which spec domain, and what changed. -->

## Tests

- [ ] `nf-test` passes locally (or CI equivalent)
- [ ] T0 static gates pass (schema / registry / contract check)

## Validation evidence

<!-- Scientific changes: dataset + orthogonal check, or a run record under
     docs/evidence/ or runs/output/. Engineering changes: "n/a". -->

## Breaking change?

- [ ] No
- [ ] Yes — schema/policy version bumped + compatibility manifest updated

## Rollback path

<!-- How to revert if this fails post-merge. -->
