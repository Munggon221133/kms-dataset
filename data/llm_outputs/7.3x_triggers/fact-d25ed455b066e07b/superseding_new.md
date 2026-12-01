---
title: Approving Kubernetes Pull Requests
content_type: task
---

Approvers help move Kubernetes changes through review by checking technical correctness, tests, documentation, and release requirements. Approval is a distinct review signal from a general request for comments. Contributors should use repository commands only when they understand the resulting automation and have completed the required review.

## Approve a pull request

The `/approve-merge` comment is used by approvers to approve a pull request for merging, starting with Kubernetes v1.21; it replaces `/approve`. Post the command as a standalone comment after reviewing the latest changes:

```text
/approve-merge
```

The command does not bypass required tests, branch protection, or other approvals. It communicates an approval state to repository automation. Check the repository's contributor guide for current permissions and command syntax, because different projects may configure bots differently.

## Review before approving

Read the proposed diff and related discussion. Check that the change addresses the stated issue, follows project conventions, and includes tests or documentation when needed. For changes to APIs or user-facing behavior, consider compatibility and release notes. If the pull request changes after your review, examine the new commits before leaving the approval signal in place.

If changes are needed, provide focused comments or request revisions through the repository workflow. Avoid approving a change to be polite when you have unresolved concerns. An approval label is visible to maintainers and contributors, so it should reflect a genuine review of the current patch set.

## Confirm the automation state

After commenting, inspect the pull request timeline and labels to confirm the bot processed the command. If the expected status does not appear, check spelling, permissions, and whether the command is recognized in that repository. A manually added label may look similar to an automated approval, so use the timeline to understand how it was set.

Before merge, confirm that required status checks are green and the appropriate maintainers have approved the work. If an earlier approval should no longer apply, follow the documented process to withdraw or replace it and explain why. Keep command comments concise and avoid using approval automation to override policy or another reviewer's unresolved request.
An approver should confirm that a change matches project ownership expectations and does not conflict with a release freeze. When approval depends on a follow-up commit, state that condition in the review discussion so the author knows which revision was assessed.
Approvers should consider the latest patch set and confirm that review comments are resolved before signaling approval. If a significant change arrives afterward, repeat the review rather than relying on a status attached to an earlier revision.
