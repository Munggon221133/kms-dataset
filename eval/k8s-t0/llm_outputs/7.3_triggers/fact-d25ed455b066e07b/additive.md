---
title: Working With Prow Commands on Pull Requests
content_type: concept
weight: 35
---

<!-- overview -->

SIG Docs uses comment commands to drive the review process on GitHub pull requests.
This page describes practical habits for using these commands well: when to apply each one,
how they interact with labels, and how to recover when a command does not do what you expect.

<!-- body -->

## How comment commands work

You write a command on its own line in a pull request comment. A bot reads the comment,
checks whether your GitHub account is allowed to run that command, and then applies or
removes labels or changes the state of the pull request. Replies from the bot appear as
comments a few seconds later.

Only the first word of a line is parsed as a command. Put one command per line and add any
explanation on a separate line:

```
/lgtm
Thanks for the clear examples.
```

## Commands you will use most

| Command | Typically run by | Effect |
|---------|------------------|--------|
| `/lgtm` | Reviewers | Marks the change as technically reviewed |
| `/approve` | Approvers | Approves a PR for merging |
| `/hold` | Reviewers and approvers | Blocks merging until the hold is released |
| `/hold cancel` | The person who set the hold | Removes the block |
| `/assign @user` | Anyone | Requests a review from a specific person |
| `/close` | Authors and approvers | Closes the pull request |

## Order of operations

A pull request merges when it carries the labels that the automation requires and has no
blocking labels. A common sequence looks like this:

1. The author opens the PR and the preview build runs.
2. A reviewer reads the change, leaves comments, and later adds `/lgtm`.
3. An approver confirms that the change fits the content guidelines and adds `/approve`.
4. The automation sees both labels and merges the PR.

If either label is missing, the PR waits. If the author pushes more commits after the
`/lgtm`, the reviewer label can be dropped by the bot, and a reviewer must look at the
change again.

## Using /hold effectively

Use `/hold` when a pull request is correct but should not merge yet, for example because
it depends on a release date or on another PR. Add a short explanation in the same comment
block so that others understand the reason:

```
/hold
Waiting for the feature branch to be cut.
```

Remember to release the hold with `/hold cancel`. A forgotten hold is one of the most common
reasons a finished PR stays open.

## Working with labels

Labels show the state of a PR at a glance. Filter the PR list in GitHub by label to find
work that matches your role:

* Reviewers can look for PRs without an `lgtm` label.
* Approvers can look for PRs that have `lgtm` but lack an `approved` label.
* Anyone can look for PRs that carry `do-not-merge/hold` to see what is blocked.

## When a command seems to do nothing

If the bot does not react to your comment, check the following:

* The command is spelled correctly and begins at the start of its line.
* The command is outside a quoted block or code fence, which the bot ignores.
* You are a member of the organization and have the role that the command requires.
* The bot is not delayed. Wait a minute and refresh the page.

If the problem persists, ask in the SIG Docs channel for help rather than repeating the
command many times, which creates noise for other reviewers.

## Good practice for authors

* Keep PRs small so reviewers can finish them in one sitting.
* Respond to review comments by pushing commits or replying, and resolve conversations.
* Do not add commands that your role does not allow; the bot will reply with an error and the comment adds clutter.

## {{% heading "whatsnext" %}}

* Read about [roles and responsibilities](/docs/contribute/participate/roles-and-responsibilities/).
* Read about [reviewing pull requests](/docs/contribute/review/reviewing-prs/).
