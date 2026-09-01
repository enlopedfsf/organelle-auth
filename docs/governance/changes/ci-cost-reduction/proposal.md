# ci-cost-reduction — Proposal

- **Status**: Approved for design and implementation planning
- **Owner approval date**: 2026-09-01
- **Change class**: C1 infrastructure / CI operations

## Problem

Repeated pushes to the same pull request can leave obsolete workflow runs consuming
GitHub Actions minutes. Draft pull requests and documentation-only changes can also trigger
expensive nf-test matrices even though they cannot change executable pipeline behavior.

## Objective

Reduce avoidable Actions consumption without weakening required lint, test, release, branch
protection, or manual acceptance gates.

## In scope

1. Add workflow-appropriate concurrency groups and cancellation for replaceable PR runs.
2. Prevent Draft PRs from starting the expensive nf-test matrix; run it when the PR becomes
   ready for review or is explicitly dispatched.
3. Exclude documentation/specification/governance-only changes from the nf-test matrix where
   the existing workflow contract permits it.
4. Restrict container-image builds to relevant Dockerfile, dependency-lock, container-config,
   or image-workflow changes.
5. Preserve release, workflow-dispatch, branch-protection, and explicit manual acceptance
   behavior.

## Out of scope

- Changing the nf-test matrix or acceptance thresholds;
- deleting or weakening any required gate;
- changing secrets, permissions, deployment behavior, or repository visibility;
- changing the Spec Kit Constitution, Feature Spec, or release semantics.

## Success evidence

- Workflow YAML validation passes;
- obsolete replaceable PR runs are cancelled;
- Draft PRs do not launch the nf-test matrix;
- Ready-for-review and manual runs do launch the required checks;
- release and branch-protection workflows remain triggerable;
- Actions usage is reviewed in GitHub Billing → Usage after rollout.
