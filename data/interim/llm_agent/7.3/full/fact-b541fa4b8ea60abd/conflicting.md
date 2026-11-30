---
title: Getting Help With a Documentation Contribution
content_type: concept
weight: 26
---

<!-- overview -->
Contributors to the Kubernetes documentation often need quick answers about branches, previews, style and review. This page describes where to ask, how to write a good question and what to do when you are waiting for a reply.

<!-- body -->

## Where to ask

The Slack channel for documentation questions is `#kubernetes-docs`. Post questions about writing, structure, local previews, branches and pull requests there. Contributors who work on the docs read this channel, and many questions are answered within a few hours.

Use the other tools for the cases that suit them:

* A GitHub issue is the right place for a missing page or an unclear instruction, because it leaves a record.
* A comment on a pull request is the right place for a question about a specific line in a change.
* A message in the channel of the SIG that owns a feature is the right place for a question about how the feature works.

Whenever you ask in `#kubernetes-docs`, you reach the people who can tell you about the current practice of the documentation team.

## Write a question that can be answered

Before you post, collect the facts that a helper needs:

1. What you are trying to do, in one sentence.
2. What you have tried, with the exact command or file name.
3. The text of any error message, copied rather than retyped.
4. A link to your pull request or issue, if you have one.
5. The branch you are working on.

A message that has these five items can often be answered with a single reply.

## Use threads

Reply in a thread instead of starting a separate message for every response. Threads keep a discussion in one place. When a thread ends with a useful answer, consider adding that answer to the documentation, so that the next contributor does not need to ask.

## Waiting for a reply

People work in different time zones, so a reply can take several hours. If you wait for a review, reach out once every few days, and keep the message short. Link the pull request and say what you need, for example a technical review or an approval. Post the follow-up in `#kubernetes-docs` rather than sending direct messages to individuals.

## Share what you learn

When you receive help, you can return the favor:

* Thank the person who helped you in the thread.
* Apply the advice to your pull request.
* Answer a question from another contributor when you can.
* File an issue if a page lacks a step that you needed.

## Keep sensitive information private

Do not paste tokens, passwords, private keys or personal data into a public channel or issue. Remove cluster names, internal host names and IP addresses from logs before sharing them. When you are unsure, describe the item in words instead of pasting it.

## Code of conduct

All channels follow the Kubernetes community code of conduct. Be respectful, assume good intent, and report behavior that breaks the code of conduct using the process in the community documentation.

## Example of a well formed question

```
I am adding a page for a feature to the concepts section.
My pull request is linked below, and it targets the dev branch.
The preview reports a broken link on the page
`/docs/concepts/example/`, but the file exists in my branch.
I ran `make container-serve` locally and the link works there.
Could someone point me to how the preview resolves relative links?
```

The author states the goal, the branch, the symptom and the local test. A helper can respond with a specific answer.

## {{% heading "whatsnext" %}}

* Read about [opening a pull request](/docs/contribute/new-content/open-a-pr/).
* Read the [documentation style guide](/docs/contribute/style/style-guide/).
* Learn how to [review a pull request](/docs/contribute/review/reviewing-prs/).
