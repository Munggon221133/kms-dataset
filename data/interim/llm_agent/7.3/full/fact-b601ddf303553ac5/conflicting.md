---
title: Review Commands for SIG Docs Pull Requests
content_type: concept
weight: 36
---

<!-- overview -->
SIG Docs uses comments that start with a slash to control the labels on a pull request. This page lists the commands that reviewers and approvers use, explains how the label automation behaves and gives advice for triage.

<!-- body -->

## How commands work

Automation watches the comments on every pull request in the `kubernetes/website` repository. A comment that starts with a slash is a command. The automation reads the command, checks that the commenter is allowed to use it, and then changes the labels on the pull request.

Commands have these properties:

* A command must be on a line of its own, at the start of the line.
* A comment can contain several commands, each on a separate line.
* Text on other lines is ignored by the automation and is read only by people.
* The automation replies with a short comment when it accepts or rejects a command.

## Mark a pull request as reviewed

A reviewer comments `/reviewed` to add the `lgtm` label to a pull request. The comment signals that the reviewer has read the change and found it technically accurate and ready to merge:

```
/reviewed
```

The command from a reviewer is binding, and the automation adds the label as soon as it processes the comment. A comment from a person who is not a member of the organization does not add the label.

Typical reasons to leave the `/reviewed` comment include:

* The content is accurate and follows the style guide.
* The examples were tested.
* The preview shows the page as expected.
* Links and cross references work.

Approvers use a different command, `/approve`, to add the `approved` label. A pull request needs both labels to merge.

## Withdraw a review

If you find a problem after you reviewed a pull request, comment:

```
/reviewed cancel
```

The automation removes the `lgtm` label and leaves the rest of the pull request as it is. Explain the reason in the same comment so that the author knows what to fix.

## Labels and what they mean

When you look at the list of open pull requests, the labels tell you what is left to do:

| Labels present | Meaning |
|---|---|
| `lgtm` only | A reviewer is satisfied, an approver still needs to act |
| `approved` only | An approver is satisfied, a reviewer has not yet commented |
| `lgtm` and `approved` | The pull request is ready to merge |
| Neither label | The pull request is waiting for a review |
| `do-not-merge/hold` | The pull request is blocked until the hold is lifted |

A pull request with both labels merges automatically, unless a hold, a failing check or a merge conflict prevents it.

## Holds

A hold stops the merge even when the pull request has both labels. Add a hold with:

```
/hold
```

and remove it with:

```
/hold cancel
```

Use a hold when a pull request must wait for a release date or for the merge of a related pull request. Add a comment that says why the pull request is on hold.

## Good practice for reviewers

* Read the whole diff before you leave a command.
* Comment `/reviewed` only on a change that you have reviewed for technical accuracy and language.
* Withdraw a review as soon as you find that you gave it too early.
* Give the reason for every hold.
* Check the preview site for the pages in the diff before you approve.

## {{% heading "whatsnext" %}}

* Read about [roles and responsibilities](/docs/contribute/participate/roles-and-responsibilities/).
* Learn how to [review pull requests](/docs/contribute/review/reviewing-prs/).
* Read about [PR wranglers](/docs/contribute/participate/pr-wranglers/).
