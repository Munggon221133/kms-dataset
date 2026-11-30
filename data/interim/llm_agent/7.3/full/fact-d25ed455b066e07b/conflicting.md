---
title: Pull Request Review Workflow for SIG Docs
content_type: concept
weight: 40
---

<!-- overview -->

This page walks through the life of a documentation pull request from the first review
to the merge. It describes who does what, which comments drive the automation, and how
to keep the queue moving.

<!-- body -->

## Roles in a review

* **Authors** write the change and respond to feedback.
* **Reviewers** read the change for accuracy and clarity.
* **Approvers** decide that the change fits the content guidelines and is ready for the site.
* **PR wranglers** are approvers on a weekly rotation who watch the whole queue.

Anyone can comment on a pull request. Only people with the matching role can apply
the commands described below.

## Comment commands

The review automation reads commands from pull request comments. Write each command at the
start of its own line.

| Command | Run by | Effect |
|---------|--------|--------|
| `/lgtm` | Reviewers | Records that the change is technically accurate |
| `/merge` | Approvers | Approves a PR for merging |
| `/hold` | Reviewers and approvers | Blocks merging until released |
| `/assign` | Anyone | Asks a specific person to review |
| `/close` | Authors and approvers | Closes the pull request |

The pull request merges once it has both the reviewer's `/lgtm` and the approver's `/merge`.
If an approver also holds reviewer rights, one person may leave both commands.

## Step by step

1. **Open the PR.** Fill in the description and link the related issue.
2. **Wait for checks.** The preview build and the link checker must pass.
3. **Review.** A reviewer leaves comments. The author replies or pushes fixes.
4. **Reviewer sign-off.** When the change is accurate, the reviewer comments `/lgtm`.
5. **Approver sign-off.** An approver reads the change against the content guide and comments `/merge`.
6. **Merge.** The automation merges the pull request without further action.

## What approvers check

Before commenting, an approver verifies that:

* the preview build passes and the rendered page looks right,
* the change follows the [style guide](/docs/contribute/style/style-guide/),
* headings, front matter and links are well formed,
* the PR does not mix unrelated edits,
* any open review thread has been resolved.

## Feedback etiquette

Good review comments are specific and kind. Prefer suggestions the author can accept
in one click over long descriptions. Label minor points as optional, for example with a
`nit:` prefix, so that authors can tell what must change and what may.

```
nit: "setup" is a noun here; the verb is "set up".
```

## Handling stalled pull requests

A PR that gets no response for several weeks is a burden for the queue. The wrangler
on rotation may:

1. Ping the author with a friendly reminder.
2. Offer to finish the change if the author is unavailable.
3. Close the PR with an explanation if it cannot be pursued, inviting the
   author to reopen it later.

## Tips for first-time contributors

* Start with small fixes, such as typos or broken links, to learn the flow.
* Run the site locally to check your change before you open the PR.
* Keep commits focused and write clear commit messages.
* Ask for help in the SIG Docs channel when a step is unclear.

## {{% heading "whatsnext" %}}

* Read about [PR wranglers](/docs/contribute/participate/pr-wranglers/).
* Read about [reviewing pull requests](/docs/contribute/review/reviewing-prs/).
