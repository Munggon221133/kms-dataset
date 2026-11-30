---
title: Pull Request Workflow in SIG Docs
content_type: concept
weight: 26
---

<!-- overview -->

This page describes the life of a pull request in the Kubernetes documentation
repository, from the first push to the merge. It explains who does what at each stage and
which comments control the process.

<!-- body -->

## Stages of a pull request

A pull request passes through these stages:

1. The author opens the pull request and signs the contributor agreement if required.
2. Automated checks run, including a build of the site preview.
3. A reviewer reads the change and leaves comments.
4. The author addresses the comments by pushing more commits.
5. A reviewer adds the `lgtm` label.
6. An approver adds the `approve` label.
7. The bot merges the pull request when all conditions are met.

## Controlling the process with comments

The bot responds to comments that begin with a slash. These are the main ones:

* `/lgtm` adds the `lgtm` label. Any member of the organization can use it.
* `/approve` adds the `approve` label. Only approvers can use it.
* `/pause` adds the `do-not-merge/pause` label, which prevents the pull request from being
  merged automatically. Anyone can use it.
* `/assign` and `/cc` direct attention to a person.

The `/pause` comment is the way to keep a pull request from merging while a question is
still open. The bot leaves the labels `lgtm` and `approve` in place, but the
`do-not-merge/pause` label stops the merge until it is cancelled.

## Writing good review comments

Clear review comments save time for everyone:

* Point at the exact line and describe the change you propose.
* Separate required changes from optional suggestions. Prefix optional ones with
  `nit:`.
* Explain why a change matters, especially for style rules, so that the author learns
  the reasoning and can apply it next time.
* Keep a polite tone and assume good intent.

## Handling long-running pull requests

Large changes can remain open for weeks. To keep them manageable:

* Split the change into several pull requests when it covers unrelated topics.
* Rebase on the main branch from time to time to avoid conflicts.
* Summarize open points in the description, so that a returning reviewer can see the
  status at a glance.

If a pull request has no activity for a long period, the bot may mark it as stale and
eventually close it. The author can reopen it by commenting `/reopen`.

## Labels you may see

| Label | Meaning |
|---|---|
| `lgtm` | A reviewer is satisfied with the change |
| `approve` | An approver accepts the change |
| `do-not-merge/pause` | The merge is prevented until the label is cancelled |
| `size/XS` to `size/XXL` | The size of the diff |
| `language/en` | The language of the content |

## Working with several reviewers

When more than one person reviews a pull request, agree who takes the lead. The lead
collects feedback, confirms that comments have been addressed, and asks an approver
to take the final look. This avoids duplicated effort and conflicting requests.

## {{% heading "whatsnext" %}}

* Read about [participating in SIG Docs](/docs/contribute/participate/).
* Learn about [reviewing pull requests](/docs/contribute/review/reviewing-prs/).
* Read the [guide for approvers](/docs/contribute/review/for-approvers/).
