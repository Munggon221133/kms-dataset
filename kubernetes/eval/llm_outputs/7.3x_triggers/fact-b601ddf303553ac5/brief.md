# Task: write documents about one documentation fact (prompt trigger_generate_crosstype_v2)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new content **adds to**, **replaces** or
**contradicts** what the corpus says. This folder needs the two forms that an earlier round left out:
a **contradicting edit** of an existing page and a **replacing new page**.

**This folder is one task on its own.** Read this fact and its pages, and write for this fact only.
Do not write a script or a template that fills many folders, and do not reuse sentences or paragraphs
from other folders. Pages that share text with other folders are rejected automatically, and so are
pages that use the wrong value. (In the previous round every new page was the same generic text with one
sentence changed, and all of them were rejected.)

Write in the style of the Kubernetes documentation: Hugo markdown with YAML front matter (`title`,
`content_type`, optionally `weight`), `##` section headings, short paragraphs, lists, and code blocks
where natural. Use the two example pages only to match style and structure. Do not copy their content.
Do not include real people's names, emails or any personal data.

## The fact

- Fact: The /lgtm comment adds the lgtm label to a pull request.
- Current value (old value): `/lgtm`
- Pages that state it (3): `contribute/participate/_index.md`, `contribute/participate/roles-and-responsibilities.md`, `contribute/review/for-approvers.md`
- Sentences that state it:
  - (contribute/participate/_index.md) - Any Kubernetes member can add the `lgtm` label by adding a `/lgtm` comment.
  - (contribute/participate/roles-and-responsibilities.md) - Use the `/lgtm` comment to add the LGTM (looks good to me) label to a pull request
  - (contribute/participate/roles-and-responsibilities.md) A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.
  - (contribute/review/for-approvers.md) `/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.

## Values to use

| Document | Value it must state |
| --- | --- |
| `conflicting_edit.md` | `/reviewed` |
| `superseding_new.md` | `/looks-good`, effective from Kubernetes v1.21 |

Use exactly these values, character for character. **Do not swap them**: the new page uses the
superseding value, even when it differs from the conflicting value. They are fictional changes made for
this dataset, and the same values are used elsewhere in it.

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-b601ddf303553ac5`, i.e. the folder that holds this `brief.md`.

## 1. `conflicting_edit.md`: already accepted, do not change it

The edit of `contribute/participate/roles-and-responsibilities.md` in this folder passed the checks in an earlier round. **Leave
`conflicting_edit.md` exactly as it is.** Only write `superseding_new.md` and `meta.json`.

## 2. `superseding_new.md` (new page): replaces the fact

- A realistic new page (400–900 words) for the `contribute/participate` section **about the specific feature,
  component or task the fact belongs to**. A reader of that section should find it useful even apart
  from the change. Describe that feature concretely: what it does, how to configure or use it, an example
  (command, manifest or config snippet), and caveats. Generic advice about "operating a cluster" or
  "managing configuration safely" does not count.
- Give it **your own title** that names the topic, like a real Kubernetes page. Do not use the fact
  sentence as the title.
- In the part of the page where the value matters, state clearly that from Kubernetes v1.21 the value
  is `/looks-good` instead of `/lgtm`. Name both values and the version. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported." Phrase
  it in your own words for this topic.
- It must be a new page, not a copy of `contribute/participate/roles-and-responsibilities.md` or any other existing page.

## 3. `meta.json`

Overwrite `meta.json` with:

```json
{
  "fact_id": "fact-b601ddf303553ac5",
  "old_value": "/lgtm",
  "conflicting": {"new_value": "/reviewed"},
  "superseding": {"new_value": "/looks-good", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files",
  "notes": "anything unusual, or empty"
}
```

Copy the values exactly as shown. `generator_model` is required.

## Before you finish

Check that `superseding_new.md` contains `/looks-good`, `/lgtm` and the version, and that
its title is your own. Check that every changed sentence in `conflicting_edit.md` reads correctly.

## Example pages (style only)

### Example: `contribute/participate/pr-wranglers.md`

````markdown
---
title: PR wranglers
content_type: concept
weight: 20
---

<!-- overview -->

SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers) take week-long shifts [managing pull requests](https://github.com/kubernetes/website/wiki/PR-Wranglers) for the repository.

This section covers the duties of a PR wrangler. For more information on giving good reviews, see [Reviewing changes](/docs/contribute/review/).

<!-- body -->

## Duties

Each day in a week-long shift as PR Wrangler:

- Triage and tag incoming issues daily. See [Triage and categorize issues](/docs/contribute/review/for-approvers/#triage-and-categorize-issues) for guidelines on how SIG Docs uses metadata.
- Review [open pull requests](https://github.com/kubernetes/website/pulls) for quality and adherence to the [Style](/docs/contribute/style/style-guide/) and [Content](/docs/contribute/style/content-guide/) guides.
    - Start with the smallest PRs (`size/XS`) first, and end with the largest (`size/XXL`). Review as many PRs as you can.
- Make sure PR contributors sign the [CLA](https://github.com/kubernetes/community/blob/master/CLA.md).
    - Use [this](https://github.com/zparnold/k8s-docs-pr-botherer) script to remind contributors that haven't signed the CLA to do so.
- Provide feedback on changes and ask for technical reviews from members of other SIGs.
    - Provide inline suggestions on the PR for the proposed content changes.
    - If you need to verify content, comment on the PR and request more details.
    - Assign relevant `sig/` label(s).
    - If needed, assign reviewers from the `reviewers:` block in the file's front matter.
- Use the `/approve` comment to approve a PR for merging. Merge the PR when ready.
    - PRs should have a `/lgtm` comment from another member before merging.
    - Consider accepting technically accurate content that doesn't meet the [style guidelines](/docs/contribute/style/style-guide/). Open a new issue with the label `good first issue` to address style concerns.

### Helpful GitHub queries for wranglers

The following queries are helpful when wrangling.
After working through these queries, the remaining list of PRs to review is usually small.
These queries exclude localization PRs. All queries are against the main branch except the last one.

- [No CLA, not eligible to merge](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+label%3A%22cncf-cla%3A+no%22+-label%3A%22do-not-merge%2Fwork-in-progress%22+-label%3A%22do-not-merge%2Fhold%22+label%3Alanguage%2Fen):
  Remind the contributor to sign the CLA. If both the bot and a human have reminded them, close
  the PR and remind them that they can open it after signing the CLA.
  **Do not review PRs whose authors have not signed the CLA!**
- [Needs LGTM](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+-label%3A%22cncf-cla%3A+no%22+-label%3Ado-not-merge%2Fwork-in-progress+-label%3Ado-not-merge%2Fhold+label%3Alanguage%2Fen+-label%3Algtm):
  Lists PRs that need an LGTM from a member. If the PR needs technical review, loop in one of the reviewers suggested by the bot. If the content needs work, add suggestions and feedback in-line.
- [Has LGTM, needs docs approval](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+-label%3Ado-not-merge%2Fwork-in-progress+-label%3Ado-not-merge%2Fhold+label%3Alanguage%2Fen+label%3Algtm+):
  Lists PRs that need an `/approve` comment to merge.
- [Quick Wins](https://github.com/kubernetes/website/pulls?utf8=%E2%9C%93&q=is%3Apr+is%3Aopen+base%3Amaster+-label%3A%22do-not-merge%2Fwork-in-progress%22+-label%3A%22do-not-merge%2Fhold%22+label%3A%22cncf-cla%3A+yes%22+label%3A%22size%2FXS%22+label%3A%22language%2Fen%22): Lists PRs against the main branch with no clear blockers. (change "XS" in the size label as you work through the PRs [XS, S, M, L, XL, XXL]).
- [Not against the main branch](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+label%3Alanguage%2Fen+-base%3Amaster): If the PR is against a `dev-` branch, it's for an upcoming release. Assign the [docs release manager](https://github.com/kubernetes/sig-release/tree/master/release-team#kubernetes-release-team-roles) using: `/assign @<manager's_github-username>`. If the PR is against an old branch, help the author figure out whether it's targeted against the best branch.

### Helpful Prow commands for wranglers

```
# add English label
/language en

# add squash label to PR if more than one commit
/label tide/merge-method-squash

# retitle a PR via Prow (such as a work-in-progress [WIP] or better detail of PR)
/retitle [WIP] <TITLE>
```

### When to close Pull Requests

Reviews and approvals are one tool to keep our PR queue short and current. Another tool is closure.

Close PRs where:
- The author hasn't signed the CLA for two weeks.

    Authors can reopen the PR after signing the CLA. This is a low-risk way to make sure nothing gets merged without a signed CLA.

- The author has not responded to comments or feedback in 2 or more weeks.

Don't be afraid to close pull requests. Contributors can easily reopen and resume works in progress. Often a closure notice is what spurs an author to resume and finish their contribution.

To close a pull request, leave a `/close` comment on the PR.

{{< note >}}

The [`fejta-bot`](https://github.com/fejta-bot) bot marks issues as stale after 90 days of inactivity. After 30 more days it marks issues as rotten and closes them.  PR wranglers should close issues after 14-30 days of inactivity.

{{< /note >}}

````

### Example: `contribute/style/content-guide.md`

````markdown
---
title: Documentation Content Guide
linktitle: Content guide
content_type: concept
weight: 10
---

<!-- overview -->

This page contains guidelines for Kubernetes documentation.

If you have questions about what's allowed, join the #sig-docs channel in
[Kubernetes Slack](https://slack.k8s.io/) and ask!

You can register for Kubernetes Slack at https://slack.k8s.io/.

For information on creating new content for the Kubernetes
docs, follow the [style guide](/docs/contribute/style/style-guide).



<!-- body -->

## Overview

Source for the Kubernetes website, including the docs, resides in the
[kubernetes/website](https://github.com/kubernetes/website) repository.

Located in the `kubernetes/website/content/<language_code>/docs` folder, the
majority of Kubernetes documentation is specific to the [Kubernetes
project](https://github.com/kubernetes/kubernetes).

## What's allowed

Kubernetes docs allow content for third-party projects only when:

- Content documents software in the Kubernetes project
- Content documents software that's out of project but necessary for Kubernetes to function
- Content is canonical on kubernetes.io, or links to canonical content elsewhere

### Third party content

Kubernetes documentation includes applied examples of projects in the Kubernetes project&mdash;projects that live in the [kubernetes](https://github.com/kubernetes) and
[kubernetes-sigs](https://github.com/kubernetes-sigs) GitHub organizations.

Links to active content in the Kubernetes project are always allowed.

Kubernetes requires some third party content to function. Examples include container runtimes (containerd, CRI-O, Docker),
[networking policy](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/) (CNI plugins), [Ingress controllers](/docs/concepts/services-networking/ingress-controllers/), and [logging](/docs/concepts/cluster-administration/logging/).

Docs can link to third-party open source software (OSS) outside the Kubernetes project only if it's necessary for Kubernetes to function.

### Dual sourced content

Wherever possible, Kubernetes docs link to canonical sources instead of hosting
dual-sourced content.

Dual-sourced content requires double the effort (or more!) to maintain
and grows stale more quickly.

{{< note >}}

If you're a maintainer for a Kubernetes project and need help hosting your own docs,
ask for help in [#sig-docs on Kubernetes Slack](https://kubernetes.slack.com/messages/C1J0BPD2M/).

{{< /note >}}

### More information

If you have questions about allowed content, join the [Kubernetes Slack](https://slack.k8s.io/) #sig-docs channel and ask!



## {{% heading "whatsnext" %}}


* Read the [Style guide](/docs/contribute/style/style-guide).

````

