---
title: Asking for Help While Contributing Documentation
content_type: concept
weight: 25
---

<!-- overview -->
Contributing to the Kubernetes documentation is easier when you know where to ask questions and how to phrase them. This page describes practical habits for asking for help during the life of a documentation change, from choosing a topic to getting a pull request merged.

<!-- body -->

## Where to ask

Most documentation questions can be answered by other contributors. The `#sig-docs` Slack channel is the main place to ask them, and you can also raise a question in a GitHub issue or in a comment on your pull request. Use each place for the kind of question it suits best:

* Use Slack for short questions that need a quick answer, for example how to choose a branch or how to run the local preview.
* Use a GitHub issue when the topic needs a record, for example a missing page or an unclear instruction.
* Use a pull request comment when the question is about a specific line in a change.

If a question is about the code of a feature rather than the documentation of it, find the SIG that owns the feature and ask in its channel as well.

## Write a question that can be answered

A good question saves time for everyone. Before you post, spend a few minutes to collect the facts that a helper will need. Include:

1. What you are trying to do, in one sentence.
2. What you have already tried, with the exact command or file name.
3. The text of any error message, copied rather than retyped.
4. A link to your pull request or issue, if you have one.
5. The branch you are working on and the Kubernetes release that your change targets.

A message such as "the preview does not work" is hard to answer. A message that names the command, shows the error and links the pull request can often be answered in a single reply.

## Use threads

Keep a conversation together by replying in a thread instead of posting a new message for each reply. Threads make it easy for a later reader to follow what was decided. If a thread ends with a useful answer, consider adding that answer to the documentation, so that the next contributor does not need to ask.

## Be patient with time zones

Contributors work in many time zones, and a reply can take several hours. If you do not receive an answer within a day, you can post the question again with more detail. Avoid sending direct messages to individual contributors unless they have invited you to do so. A public question lets several people answer, and the answer is available to others.

## Share what you learn

When you receive help, you can return the favor in small ways:

* Thank the person who helped you in the thread.
* Update your pull request with the information that you received.
* Answer a question from another newcomer when you have the experience to do so.
* File an issue when you notice that a page is missing a step that you needed.

## Handle sensitive information

Do not paste tokens, passwords, private keys or personal data into a public channel or issue. Remove cluster names, internal host names and IP addresses from logs before you share them. If you are not sure whether something is sensitive, leave it out and describe it in words.

## Code of conduct

All channels follow the Kubernetes community code of conduct. Be respectful, assume good intent, and give reviewers and helpers the same courtesy that you would like to receive. If you see behavior that breaks the code of conduct, report it using the process described in the community documentation.

## Example of a well formed question

The following message shows the level of detail that makes a question easy to answer:

```
I am adding a page for a feature to the concepts section.
My pull request is linked below, and it targets the dev branch.
The Netlify preview reports a broken link on the page
`/docs/concepts/example/`, but the file exists in my branch.
I ran `make container-serve` locally and the link works there.
Could someone point me to how the preview resolves relative links?
```

The author states the goal, the branch, the symptom and what was tested locally, so a helper can start with a useful answer.

## {{% heading "whatsnext" %}}

* Read about [opening a pull request](/docs/contribute/new-content/open-a-pr/).
* Read the [documentation style guide](/docs/contribute/style/style-guide/).
* Learn how to [review a pull request](/docs/contribute/review/reviewing-prs/).
