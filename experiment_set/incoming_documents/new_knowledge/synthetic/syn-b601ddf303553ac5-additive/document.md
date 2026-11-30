---
title: Managing Review Labels on a Pull Request
content_type: concept
weight: 35
---

<!-- overview -->
SIG Docs uses labels and chat-style comments to track the state of a pull request. This page describes how review labels behave over the life of a pull request, how to withdraw an approval, and how to read the labels when you triage work.

<!-- body -->

## Labels and comments

Automation watches the comments on every pull request in the `kubernetes/website` repository. A comment that starts with a slash, such as `/lgtm`, is a command. The automation reads the command, checks whether the commenter is allowed to use it, and then changes the labels on the pull request.

Commands have these properties:

* A command must be on a line of its own, at the start of the line.
* A comment can contain more than one command, each on a separate line.
* Text on other lines is ignored by the automation and is read only by people.
* The automation replies with a short comment when it accepts or rejects a command.

## Withdraw a review with `/lgtm cancel`

Sometimes you leave `/lgtm` on a pull request and later find a problem. You can withdraw the label by commenting:

```
/lgtm cancel
```

The automation removes the `lgtm` label and leaves the rest of the pull request unchanged. The command is available to the person who added the label and to other reviewers and approvers. After you withdraw a review, explain the reason in the same comment so that the author knows what to fix:

```
/lgtm cancel
The command in the second code block is missing the namespace flag.
```

## The label is cleared when the branch changes

The `lgtm` label describes the state of the pull request at the moment of review. When the author pushes more commits to the branch, the automation removes the label, because the reviewed content is no longer the content that will be merged. The author or another reviewer must then comment `/lgtm` again after reading the changes.

This has a few practical consequences:

1. Ask the author to finish pushing commits before you leave `/lgtm`.
2. If you only fix a typo for the author, expect to add the comment again.
3. Rebasing a branch also pushes commits, so it clears the label.

Squashing commits before the review reduces the number of times the label is cleared.

## Reading the labels when you triage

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

A hold stops the merge even when the pull request has both labels. You can add a hold by commenting:

```
/hold
```

and remove it by commenting:

```
/hold cancel
```

Use a hold when a pull request must wait for another change, for example a release date or the merge of a related pull request. Add a comment that says why the pull request is on hold and what must happen before the hold is lifted.

## Good practice for reviewers

* Read the whole diff before you leave a command.
* Leave `/lgtm` only on a change that you have reviewed for technical accuracy and language.
* Use `/lgtm cancel` as soon as you find that you gave a review too early.
* Give the reason for every hold.
* Check the preview site for the changed pages before you approve.

## {{% heading "whatsnext" %}}

* Read about [roles and responsibilities](/docs/contribute/participate/roles-and-responsibilities/).
* Learn how to [review pull requests](/docs/contribute/review/reviewing-prs/).
* Read about [PR wranglers](/docs/contribute/participate/pr-wranglers/).
