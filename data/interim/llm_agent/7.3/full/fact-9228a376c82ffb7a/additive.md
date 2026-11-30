---
title: Managing Pull Requests with Bot Commands
content_type: concept
weight: 25
---

<!-- overview -->

SIG Docs uses a bot that reads comments on pull requests and applies labels or
state changes in response. This page collects practical patterns for using these
comments during review, so that contributors and reviewers can keep a pull request
moving without manual label edits.

<!-- body -->

## How the bot reads comments

The bot looks for a command at the beginning of a line in a comment. A command starts
with a slash, followed by its name and optional arguments. Text on other lines of the
same comment is ignored by the bot, so you can explain your reasoning in the lines
after the command:

```
/hold
Waiting for the release team to confirm the publication date.
```

Place one command per line. Several commands in one comment are processed in order.
Commands inside quoted replies or code blocks are not acted upon, which prevents
accidental triggers when you copy part of an earlier discussion.

## Common commands

The commands you will use most often are:

| Command | Typical user | Purpose |
|---|---|---|
| `/lgtm` | Reviewer | Signals that the change looks good |
| `/approve` | Approver | Approves the change for merging |
| `/hold` | Anyone | Prevents automatic merging |
| `/assign @user` | Anyone | Requests a review from a person |
| `/cc @user` | Anyone | Notifies a person without assigning |
| `/retitle new title` | Reviewer | Edits the title of the pull request |

Each command has an inverse, which you write by adding the word `cancel` after the
slash. For example, `/hold cancel` removes a block that an earlier comment created, and
`/lgtm cancel` withdraws a previous approval of the content.

## Releasing a block

A blocked pull request stays blocked until someone cancels the block. Use these habits
to avoid leaving pull requests stuck:

* State the reason for the block in the same comment, so that others know when it is
  safe to release it.
* Name the condition that must be met before the block can be cancelled, such as a
  dependency merging first.
* Cancel the block yourself once the condition is met, instead of waiting for the
  approver to notice.

If a pull request is blocked and the original author is unavailable, an approver can
cancel the block after confirming that the reason no longer applies.

## Using blocks for ordered changes

When one pull request depends on another, you can order them with a block. Open both
pull requests, mark the dependent one as blocked, and add a note that links to the
pull request it waits for. When the first pull request merges, cancel the block on the
second. This keeps related changes in the correct sequence without asking
approvers to track the order by hand.

## Commands that interact

Some commands change the outcome of others:

* A pull request needs both the `lgtm` and `approve` labels to merge automatically,
  and a block prevents the merge even when both labels are present.
* A new push to the branch removes the `lgtm` label, so reviewers must confirm
  again after the author updates the content. A block is not removed by a push.
* Commands from users who are not members of the organization are ignored in most
  cases, so ask a member to apply a label on your behalf when needed.

## Checking the state of a pull request

To see why a pull request has not merged, read the labels at the top of the page and the
status checks at the bottom. A label that begins with `do-not-merge/` always indicates
a condition that must be cleared. The bot also posts a comment that lists the commands
available to you, which is a quick way to find the one you need.

## Etiquette

* Avoid applying commands on behalf of others unless you have agreed to do so.
* Write a short sentence of context with every command that changes the state of a
  pull request.
* Do not use commands to bypass a discussion that is still open.

## {{% heading "whatsnext" %}}

* Read about [participating in SIG Docs](/docs/contribute/participate/).
* Learn about [reviewing pull requests](/docs/contribute/review/reviewing-prs/).
* Read the [guide for approvers](/docs/contribute/review/for-approvers/).
