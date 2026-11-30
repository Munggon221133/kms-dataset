# Task: write three documents about one documentation fact (prompt trigger_generate_v1)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new page **adds to**, **replaces** or
**contradicts** what the corpus says. You will write one page of each kind about the fact below.

Write in the style of the Kubernetes documentation: Hugo markdown with YAML front matter (`title`,
`content_type`, optionally `weight`), `##` section headings, short paragraphs, lists, and code blocks
where natural. Use the two example pages only to match style and structure. Do not copy their content.
Do not include real people's names, emails or any personal data.

## The fact

- Fact: The base directory for the reference-docs repository is $GOPATH/src/github.com/kubernetes-sigs/reference-docs.
- Current value (old value): `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
- Pages that state it (3): `contribute/generate-ref-docs/contribute-upstream.md`, `contribute/generate-ref-docs/kubectl.md`, `contribute/generate-ref-docs/kubernetes-api.md`
- Sentences that state it:
  - (contribute/generate-ref-docs/contribute-upstream.md) base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
  - (contribute/generate-ref-docs/kubectl.md) base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
  - (contribute/generate-ref-docs/kubernetes-api.md) repository is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`

## The three documents

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\interim\llm_agent\7.3\full\fact-b15560f8ca21728a`.

### 1. `additive.md` (new page): adds knowledge, changes nothing

- A new page (400–900 words) for the `contribute/generate-ref-docs` section, on a topic broader than the fact, so the fact
  is **not** the page's only subject.
- It must give genuinely **new information about the same thing** the fact is about (for example, a
  related option, a usage pattern, a caveat or an example) that the corpus does not state.
- It must **not** contradict or change the current value `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`. If it mentions the value, it uses
  it exactly as the corpus does.

### 2. `superseding.md` (edited copy of the real page `contribute/generate-ref-docs/kubernetes-api.md`): replaces the fact

- The file already contains the real page. **Edit it in place** with the Edit tool. Do not rewrite it from
  scratch.
- Change every place in this page that states the fact so that it states a **new value** instead of
  `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`.
- Add an explicit statement that makes the change unambiguous, naming when it took effect. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported."
- Leave the rest of the page as it is.

### 3. `conflicting.md` (new page): contradicts the fact, with no sign of which is newer

- A new page (400–900 words) for the `contribute/generate-ref-docs` section, on a topic broader than the fact.
- It states, as a plain present-tense fact, a value **different** from `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.` for the same thing.
- It must give **no signal** of which value is newer or more correct: no version numbers or dates tied
  to the fact, and none of the words "now", "new", "since", "starting", "as of", "changed", "previously",
  "formerly", "deprecated", "replaces", "no longer", "updated" in connection with it.

### 4. `meta.json`

```json
{
  "fact_id": "fact-b15560f8ca21728a",
  "old_value": "$GOPATH/src/github.com/kubernetes-sigs/reference-docs.",
  "superseding": {"new_value": "...", "effective": "e.g. Kubernetes v1.21"},
  "conflicting": {"new_value": "..."},
  "additive": {"new_information": "one sentence: what new information the additive page adds"},
  "notes": "anything unusual, or empty"
}
```

Values must be plausible for Kubernetes, but they are fictional changes made for this dataset.

## Example pages (style only)

### Example: `contribute/_index.md`

````markdown
---
content_type: concept
title: Contribute to K8s docs
linktitle: Contribute
main_menu: true
no_list: true
weight: 80
card:
  name: contribute
  weight: 10
  title: Start contributing to K8s
---

<!-- overview -->

*Kubernetes welcomes improvements from all contributors, new and experienced!*

{{< note >}}
To learn more about contributing to Kubernetes in general, see the
[contributor documentation](https://www.kubernetes.dev/docs/).
{{< /note >}}

This website is maintained by [Kubernetes SIG Docs](/docs/contribute/#get-involved-with-sig-docs).

Kubernetes documentation contributors:

- Improve existing content
- Create new content
- Translate the documentation
- Manage and publish the documentation parts of the Kubernetes release cycle

<!-- body -->

## Getting started

Anyone can open an issue about documentation, or contribute a change with a
pull request (PR) to the
[`kubernetes/website` GitHub repository](https://github.com/kubernetes/website).
You need to be comfortable with
[git](https://git-scm.com/) and
[GitHub](https://lab.github.com/)
to work effectively in the Kubernetes community.

To get involved with documentation:

1. Sign the CNCF [Contributor License Agreement](https://github.com/kubernetes/community/blob/master/CLA.md).
1. Familiarize yourself with the [documentation repository](https://github.com/kubernetes/website)
   and the website's [static site generator](https://gohugo.io).
1. Make sure you understand the basic processes for
   [opening a pull request](/docs/contribute/new-content/open-a-pr/) and
   [reviewing changes](/docs/contribute/review/reviewing-prs/).

Some tasks require more trust and more access in the Kubernetes organization.
See [Participating in SIG Docs](/docs/contribute/participate/) for more details about
roles and permissions.

## Your first contribution

- Read the [Contribution overview](/docs/contribute/new-content/overview/) to
  learn about the different ways you can contribute.
- Check [`kubernetes/website` issues list](https://github.com/kubernetes/website/issues/)
  for issues that make good entry points.
- [Open a pull request using GitHub](/docs/contribute/new-content/open-a-pr/#changes-using-github)
  to existing documentation and learn more about filing issues in GitHub.
- [Review pull requests](/docs/contribute/review/reviewing-prs/) from other
  Kubernetes community members for accuracy and language.
- Read the Kubernetes [content](/docs/contribute/style/content-guide/) and
  [style guides](/docs/contribute/style/style-guide/) so you can leave informed comments.
- Learn about [page content types](/docs/contribute/style/page-content-types/)
  and [Hugo shortcodes](/docs/contribute/style/hugo-shortcodes/).

## Next steps

- Learn to [work from a local clone](/docs/contribute/new-content/open-a-pr/#fork-the-repo)
  of the repository.
- Document [features in a release](/docs/contribute/new-content/new-features/).
- Participate in [SIG Docs](/docs/contribute/participate/), and become a
  [member or reviewer](/docs/contribute/participate/roles-and-responsibilities/).
                       
- Start or help with a [localization](/docs/contribute/localization/).

## Get involved with SIG Docs

[SIG Docs](/docs/contribute/participate/) is the group of contributors who
publish and maintain Kubernetes documentation and the website. Getting
involved with SIG Docs is a great way for Kubernetes contributors (feature
development or otherwise) to have a large impact on the Kubernetes project.

SIG Docs communicates with different methods:

- [Join `#sig-docs` on the Kubernetes Slack instance](https://slack.k8s.io/). Make sure to
  introduce yourself!
- [Join the `kubernetes-sig-docs` mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs),
  where broader discussions take place and official decisions are recorded.
- Join the [weekly SIG Docs video meeting](https://github.com/kubernetes/community/tree/master/sig-docs). Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar](https://calendar.google.com/calendar/embed?src=cgnt364vd8s86hr2phapfjc6uk%40group.calendar.google.com&ctz=America/Los_Angeles). You'll need to download the [Zoom client](https://zoom.us/download) or dial in using a phone.

## Other ways to contribute

- Visit the [Kubernetes community site](/community/). Participate on Twitter or Stack Overflow, learn about local Kubernetes meetups and events, and more.
- Read the [contributor cheatsheet](https://github.com/kubernetes/community/tree/master/contributors/guide/contributor-cheatsheet) to get involved with Kubernetes feature development.
- Submit a [blog post or case study](/docs/contribute/new-content/blogs-case-studies/).

````

### Example: `contribute/new-content/overview.md`

````markdown
---
title: Contributing new content overview
linktitle: Overview
content_type: concept
main_menu: true
weight: 5
---

<!-- overview -->

This section contains information you should know before contributing new content.




<!-- body -->

## Contributing basics

- Write Kubernetes documentation in Markdown and build the Kubernetes site using [Hugo](https://gohugo.io/).
- The source is in [GitHub](https://github.com/kubernetes/website). You can find Kubernetes documentation at `/content/en/docs/`. Some of the reference documentation is automatically generated from scripts in the `update-imported-docs/` directory.
- [Page content types](/docs/contribute/style/page-content-types/) describe the presentation of documentation content in Hugo.
- In addition to the standard Hugo shortcodes, we use a number of
  [custom Hugo shortcodes](/docs/contribute/style/hugo-shortcodes/) in our documentation to control the presentation of content.
- Documentation source is available in multiple languages in `/content/`. Each
  language has its own folder with a two-letter code determined by the
  [ISO 639-1 standard](https://www.loc.gov/standards/iso639-2/php/code_list.php). For
  example, English documentation source is stored in `/content/en/docs/`.
- For more information about contributing to documentation in multiple languages or starting a new translation, see [localization](/docs/contribute/localization).

## Before you begin {#before-you-begin}

### Sign the CNCF CLA {#sign-the-cla}

All Kubernetes contributors **must** read the [Contributor guide](https://github.com/kubernetes/community/blob/master/contributors/guide/README.md) and [sign the Contributor License Agreement (CLA)](https://github.com/kubernetes/community/blob/master/CLA.md).

Pull requests from contributors who haven't signed the CLA fail the automated tests. The name and email you provide must match those found in your `git config`, and your git name and email must match those used for the CNCF CLA.

### Choose which Git branch to use

When opening a pull request, you need to know in advance which branch to base your work on.

Scenario | Branch
:---------|:------------
Existing or new English language content for the current release | `master`
Content for a feature change release | The branch which corresponds to the major and minor version the feature change is in, using the pattern `dev-<version>`. For example, if a feature changes in the `v{{< skew nextMinorVersion >}}` release, then add documentation changes to the ``dev-{{< skew nextMinorVersion >}}`` branch.
Content in other languages (localizations) | Use the localization's convention. See the [Localization branching strategy](/docs/contribute/localization/#branching-strategy) for more information.


If you're still not sure which branch to choose, ask in `#sig-docs` on Slack.

{{< note >}}
If you already submitted your pull request and you know that the base branch
was wrong, you (and only you, the submitter) can change it.
{{< /note >}}

### Languages per PR

Limit pull requests to one language per PR. If you need to make an identical change to the same code sample in multiple languages, open a separate PR for each language.

## Tools for contributors

The [doc contributors tools](https://github.com/kubernetes/website/tree/master/content/en/docs/doc-contributor-tools) directory in the `kubernetes/website` repository contains tools to help your contribution journey go more smoothly.



````

