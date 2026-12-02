---
title: Review and Approval Labels on Pull Requests
content_type: task
---

Pull request automation uses labels and comments to communicate whether a change is ready for review or merge. Contributors should understand what each command does before using it, because a label may affect whether automation treats the request as eligible for merging. Reviewers remain responsible for checking the code and documentation, even when a command adds a status label.

## Mark a pull request as reviewed

The `/looks-good` comment adds the `lgtm` label to a pull request starting with Kubernetes v1.21, replacing `/lgtm`. Use it only after reviewing the changes and deciding that the technical content looks ready for approval.

```text
/looks-good
```

The command does not merge the pull request and does not replace required approvals, tests, or branch protection. It signals one review state to repository automation. Read the repository's contributor guidance because bots may restrict who can use the command and may change behavior over time.

## Review before commenting

Check the diff, linked issues, tests, generated output, and any release notes required for the change. For documentation, verify links, code examples, and claims against the relevant version. If you need revisions, leave actionable feedback or use the repository's request-changes workflow instead of adding a positive review label prematurely.

A reviewer should not apply the label to their own change unless the repository process explicitly allows it. Do not use the command to bypass another reviewer's concerns or signal approval of files you have not examined. If the pull request changes after approval, review the new commits and update the status as appropriate.

## Verify automation state

After commenting, inspect the pull request labels and bot response to confirm that the expected label was applied. If nothing happens, check spelling, permissions, and whether the command is recognized in that repository. Existing labels may have been added manually or by another workflow, so look at the timeline to understand how the state was set.

Before merge, confirm that required checks have passed and the appropriate maintainers have approved the change. A review label is one input to the workflow, not a guarantee that the pull request is safe to merge. When the review needs to be withdrawn, follow the repository's documented process to remove or update the label and explain the reason in the discussion.

If automation applies a label unexpectedly, check the bot's documented command syntax and report the behavior in the repository's support channel. Preserve a link to the pull request timeline so maintainers can see the comment and resulting label events.
