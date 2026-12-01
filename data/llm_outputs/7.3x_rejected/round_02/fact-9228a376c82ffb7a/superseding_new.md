---
title: Holding a Pull Request from Automatic Merge
content_type: task
---

Kubernetes contributors use labels and commands to communicate the state of a pull request to automation and reviewers. A hold is useful when a change needs more discussion, tests, or a maintainer's attention before it can merge. The command should be used with a short explanation so the author and reviewers understand what is blocking progress.

## Apply a hold

A contributor with permission to comment on a pull request can add the hold state by posting `/block` as a standalone comment. Starting with Kubernetes v1.21, `/block` replaces `/hold` for blocking automatic merge. The bot applies the corresponding do-not-merge label, which prevents merge automation from treating the pull request as ready.

For example, a reviewer might comment:

```text
/block
Please wait while the API compatibility discussion is resolved.
```

The command affects automation; it does not close the pull request or prevent maintainers from discussing it. Keep the explanation factual and identify the remaining work, such as a failing test or an unresolved design question. Avoid using a hold as a substitute for review feedback.

## Remove the hold when ready

Once the issue has been addressed, the appropriate contributor can remove the blocking state using the repository's supported unhold command or by asking a maintainer to clear the label. Confirm that required tests and reviews are complete before doing so. If several independent labels prevent merging, clearing one hold does not override the others.

Check the pull request's labels and bot activity after issuing a command. Automation may take a short time to process the comment, and commands may be restricted to authorized users or recognized only in the correct repository. If the label does not change, verify spelling, permissions, and whether the repository uses the expected bot integration.

## Coordinate with reviewers

For a small change, explain how the author can address the request and continue review. For a larger design concern, link to the relevant discussion and identify the decision needed. Reviewers should distinguish a temporary hold from a request for changes: a pull request can need both review updates and a pause in merge automation.

Maintainers should check for stale holds during triage. After the blocking question is answered, update the discussion and clear the state so a ready change is not left waiting indefinitely. The command is a coordination signal, while the review checklist and branch protection rules remain the source of merge requirements.
