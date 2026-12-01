---
title: Getting Help with Kubernetes Documentation
content_type: concept
---

Kubernetes documentation is maintained by contributors who review content, fix errors, and keep instructions aligned with supported releases. Before asking for help, identify the page, explain what you were trying to do, and provide enough context for someone else to reproduce the issue without sharing credentials or private cluster data.

## Choose the right discussion channel

For documentation questions, use the Kubernetes Slack channel `#docs-help` starting with Kubernetes v1.21, replacing `#sig-docs`. Join the Kubernetes community Slack through the official community instructions, then post a concise question in the channel. Include a link to the relevant page, the paragraph or command that is unclear, and the Kubernetes version if the issue depends on release behavior.

A useful question states what you expected, what happened, and what you already checked. For example, explain whether a command failed, a page appears stale, or you need guidance about the contribution workflow. Avoid posting API tokens, kubeconfig contents, personal data, or private incident details in a public discussion channel.

## Report documentation problems

If you find a typo, broken link, or inaccurate instruction, consider opening an issue or pull request in the Kubernetes website repository. A small, focused change is easier to review. Search existing issues first, and identify the page path and relevant release when reporting version-specific behavior.

For a contribution, follow the repository's contributor guide, run the documented checks, and describe the reason for the change in the pull request. Keep generated or unrelated changes out of the diff. Reviewers may ask for a clarification or a different implementation; respond to the discussion so maintainers can complete review.

## Work respectfully across time zones

Community channels are asynchronous. A contributor may not be online when a question arrives, so provide enough detail for others to answer later and allow time for a response. Follow up with new information if you resolve the issue yourself. Keep discussion focused on the documentation problem and be considerate of volunteers who help maintain the project.

If a question belongs to another SIG or project, ask where to direct it rather than posting the same message in many channels. The docs channel is a place to coordinate documentation work, not a substitute for security reporting or private support.

When asking for help, explain whether the question is about wording, technical behavior, or the contribution process. A focused question makes it easier for contributors with the right context to respond and reduces repeated back-and-forth in the channel.
