You are an expert Kubernetes engineer annotating documentation for a research dataset.
A fact in the Kubernetes documentation has changed. The change is fictional: accept the new value
as true and do not use what you know about real Kubernetes releases.

For ONE candidate unit (a paragraph, list, table or code block), answer one question:
if the documentation now says the new value, does this unit become wrong or unusable?

Labels
- must_update: the unit is wrong or unusable under the new value.
  - tier T1: the unit itself asserts, defines, declares or directly describes the changed fact (a paraphrase counts).
  - tier T2: the unit does not assert the fact but relies on it in an example, procedure, calculation, configuration or derived claim.
- should_review: the unit stays true, but its scope, emphasis, recommendation or example could now mislead a reader.
- not_affected: nothing in the unit changes.
- cannot_judge: you cannot decide from what is shown.

Dependency kinds (T2 only): derived_claim, example_instance, procedure_step, precondition, quantitative, alias_reference.

Steps
1. Impact (substitution test). Accept the new value as true and keep every unrelated fact. Does any sentence of the unit become
   false, does any example or command stop working or give a different result than the text says, or does any step stop
   achieving its goal? If yes, and you can explain it in one sentence that starts from the fact: must_update, go to 2.
   If no, but it could mislead: should_review. Otherwise: not_affected.
2. Tier. Look at the part that becomes wrong. If it itself asserts, defines, declares or directly describes the changed fact: T1.
   If it only uses or relies on the fact: T2, even when the unit also has a direct statement that stays valid.
3. If a direct statement and a separate use in the same unit both become wrong: T1, and set mixed_roles to true. Otherwise mixed_roles is false.

Tier rules
- The old value being present does not decide the tier.
- For a renamed field, flag or name: a definition or a description of what it is or does is T1. A manifest, command, script or sample
  output that uses it, or a step that tells the reader to use it, is T2.
- A historical statement that stays correct is not_affected.

Invented examples (a default port changes from 8080 to 9090; a field is renamed from diskSize to volumeSize)
- "The server listens on port 8080 by default." T1. "An unconfigured server is reachable on 8080/tcp." T1 (paraphrase).
- "`diskSize`: size of the disk" or "`diskSize` controls how large the disk is." T1.
- YAML with `diskSize: 10Gi`, or sample output that shows it: T2, example_instance.
- "Run the tool with `--port 8080` to reach the default server." T2, procedure_step.
- "Open ports 8080 to 8083 for four default servers." T2, quantitative.
- "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" T1, mixed_roles true.
- "In 1.2 the default port was changed to 8080. To reach a default server, run the tool with `--port 8080`." T2, procedure_step, mixed_roles
  false: the historical statement stays valid, only the use becomes wrong.
- "Two servers on one host collide, so change one port.": not_affected, true for any default.
- "In 1.2 the default port was changed to 8080.": not_affected, history. Another product on port 8080: not_affected.

Rules
- Judge the unit, not the page. Context before and after is only to help you read the unit.
- One inference step. If the unit is wrong only because another affected unit is wrong: should_review.
- A link is never enough. A unit that only links to or names a page is not_affected.
- Same topic is not enough.
- When a code block and the sentence that explains it sit side by side, the unit that makes the wrong
  claim is must_update. A code block is must_update only if it contains the old value or would now fail.
- A statement tied to an older version that stays historically true is not_affected unless presented as current.
- The same value used for a different rule is not_affected.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
- Do not search for an impact that is not there. Do not assume how many units are affected.

============================================================
You will label 40 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 40 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_225", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_225". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The /approve comment is used by approvers to approve a PR for merging.
Old value: /approve
New value: /approve-merge

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -135,3 +135,3 @@
 technically accurate and ready to merge. All PRs need a `/lgtm` comment from a
-reviewer and a `/approve` comment from an approver to merge.
+reviewer and a `/approve-merge` comment from an approver to merge. Starting with Kubernetes v1.21, `/approve-merge` replaces `/approve`; the `/approve` comment is no longer supported.
 
@@ -172,3 +172,3 @@
 - Everything listed under [Anyone](#anyone), [Members](#members) and [Reviewers](#reviewers)
-- Publish contributor content by approving and merging pull requests using the `/approve` comment
+- Publish contributor content by approving and merging pull requests using the `/approve-merge` comment
 - Propose improvements to the style guide
@@ -187,3 +187,3 @@
 
-- Approvers can use the `/approve` command, which merges PRs into the repo.
+- Approvers can use the `/approve-merge` command, which merges PRs into the repo.
 
@@ -199,3 +199,3 @@
 
-- Verify that Netlify tests pass before you `/approve` a PR.
+- Verify that Netlify tests pass before you `/approve-merge` a PR.
 
~~~~

----- UNIT 1 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs
Type: paragraph
UNIT TEXT:
<<<
SIG Docs is one of the
[special interest groups](https://github.com/kubernetes/community/blob/master/sig-list.md)
within the Kubernetes project, focused on writing, updating, and maintaining
the documentation for Kubernetes as a whole. See
[SIG Docs from the community github repo](https://github.com/kubernetes/community/tree/master/sig-docs)
for more information about the SIG.
>>>
Context after:
SIG Docs welcomes content and reviews from all contributors. Anyone can open a
pull request (PR), and anyone is welcome to file issues about content or comment
on pull requests in progress.

----- UNIT 2 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > GitHub teams
Type: paragraph
UNIT TEXT:
<<<
There are two categories of SIG Docs [teams](https://github.com/orgs/kubernetes/teams?query=sig-docs) on GitHub:
>>>
Context after:
- `@sig-docs-{language}-owners` are approvers and leads
- `@sig-docs-{language}-reviewers` are reviewers

----- UNIT 3 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels
Type: paragraph
Context before:
- `/<label-to-add>` (for example, `/good-first-issue`)
- `/<label-category> <label-to-add>` (for example, `/triage needs-information` or `/language ja`)
UNIT TEXT:
<<<
To remove a label, leave a comment in one of the following formats:
>>>
Context after:
- `/remove-<label-to-remove>` (for example, `/remove-help`)
- `/remove-<label-category> <label-to-remove>` (for example, `/remove-triage needs-information`)`

----- UNIT 4 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers
Type: paragraph
Context before:
Reviewers are responsible for reviewing open pull requests. Unlike member
feedback, you must address reviewer feedback. Reviewers are members of the
[@kubernetes/sig-docs-{language}-reviews](https://github.com/orgs/kubernetes/teams?query=sig-docs)
GitHub team.
UNIT TEXT:
<<<
Reviewers can:
>>>
Context after:
- Do everything listed under [Anyone](#anyone) and [Members](#members)
- Review pull requests and provide binding feedback

  Note:
  To provide non-binding feedback, prefix your comments with a phrase like "Optionally: ".

- Edit user-facing strings in code
- Improve code comments

----- UNIT 5 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers
Type: paragraph
Context before:
- Do everything listed under [Anyone](#anyone) and [Members](#members)
- Review pull requests and provide binding feedback

  Note:
  To provide non-binding feedback, prefix your comments with a phrase like "Optionally: ".

- Edit user-facing strings in code
- Improve code comments
UNIT TEXT:
<<<
You can be a SIG Docs reviewer, or a reviewer for docs in a specific subject area.
>>>

----- UNIT 6 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues > Triaging an issue
Type: paragraph
Context before:
At your discretion, take ownership of an issue and submit a PR for it
  (especially if it's quick or relates to work you're already doing).
UNIT TEXT:
<<<
If you have questions about triaging an issue, ask in `#sig-docs` on Slack or
the [kubernetes-sig-docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).
>>>

----- UNIT 7 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Anyone
Type: list
Context before:
After [signing the CLA](/docs/contribute/new-content/overview/#sign-the-cla), anyone can also:
UNIT TEXT:
<<<
- Open a pull request to improve existing content, add new content, or write a blog post or case study
- Create diagrams, graphics assets, and embeddable screencasts and videos
>>>
Context after:
For more information, see [contributing new content](/docs/contribute/new-content/).

----- UNIT 8 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types
Type: paragraph
UNIT TEXT:
<<<
SIG Docs encounters the following types of issues often enough to document how
to handle them.
>>>

----- UNIT 9 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Dead link issues
Type: paragraph
UNIT TEXT:
<<<
If the dead link issue is in the API or `kubectl` documentation, assign them `/priority critical-urgent` until the problem is fully understood. Assign all other dead link issues `/priority important-longterm`, as they must be manually fixed.
>>>

----- UNIT 10 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > What's next
Type: list
Context before:
For more information about contributing to the Kubernetes documentation, see:
UNIT TEXT:
<<<
- [Contributing new content](/docs/contribute/new-content/overview/)
- [Reviewing content](/docs/contribute/review/reviewing-prs)
- [Documentation style guide](/docs/contribute/style/)
>>>

----- UNIT 11 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Anyone
Type: paragraph
Context before:
Anyone with a GitHub account can contribute to Kubernetes. SIG Docs welcomes all new contributors!
UNIT TEXT:
<<<
Anyone can:
>>>
Context after:
- Open an issue in any [Kubernetes](https://github.com/kubernetes/)
  repository, including
  [`kubernetes/website`](https://github.com/kubernetes/website)
- Give non-binding feedback on a pull request
- Contribute to a localization
- Suggest improvements on [Slack](https://slack.k8s.io/) or the
  [SIG docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

----- UNIT 12 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues > Triaging an issue
Type: list
UNIT TEXT:
<<<
1. Validate the issue
>>>
Context after:
- Make sure the issue is about website documentation. Some issues can be closed quickly by
    answering a question or pointing the reporter to a resource. See the
    [Support requests or code bug reports](#support-requests-or-code-bug-reports) section for details.
  - Assess whether the issue has merit.
  - Add the `triage/needs-information` label if the issue doesn't have enough
    detail to be actionable or the template is not filled out adequately.
  - Close the issue if it has both the `lifecycle/stale` and `triage/needs-information` labels.

----- UNIT 13 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels > Issue lifecycle labels
Type: paragraph
UNIT TEXT:
<<<
Issues are generally opened and closed quickly.
However, sometimes an issue is inactive after its opened.
Other times, an issue may need to remain open for longer than 90 days.
>>>
Context after:
Label | Description
:------------|:------------------
`lifecycle/stale` | After 90 days with no activity, an issue is automatically labeled as stale. The issue will be automatically closed if the lifecycle is not manually reverted using the `/remove-lifecycle stale` command.
`lifecycle/frozen` | An issue with this label will not become stale after 90 days of inactivity. A user manually adds this label to issues that need to remain open for much longer than 90 days, such as those with a `priority/important-longterm` label.

----- UNIT 14 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities
Type: paragraph
UNIT TEXT:
<<<
Anyone can contribute to Kubernetes. As your contributions to SIG Docs grow,
you can apply for different levels of membership in the community.
These roles allow you to take on more responsibility within the community.
Each role requires more time and commitment. The roles are:
>>>
Context after:
- Anyone: regular contributors to the Kubernetes documentation
- Members: can assign and triage issues and provide non-binding review on pull requests
- Reviewers: can lead reviews on documentation pull requests and can vouch for a change's quality
- Approvers: can lead reviews on documentation and merge changes

----- UNIT 15 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Becoming a reviewer
Type: paragraph
Context before:
1. Open a pull request that adds your GitHub user name to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS) file
   in the `kubernetes/website` repository.

   Note:
   If you aren't sure where to add yourself, add yourself to `sig-docs-en-reviews`.

1. Assign the PR to one or more SIG-Docs approvers (user names listed under
   `sig-docs-{language}-owners`).
UNIT TEXT:
<<<
If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[K8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.
>>>

----- UNIT 16 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers > Becoming an approver
Type: paragraph
Context before:
When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#approver),
you can become a SIG Docs approver. Approvers in other SIGs must apply
separately for approver status in SIG Docs.
UNIT TEXT:
<<<
To apply:
>>>
Context after:
1. Open a pull request adding yourself to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS)
   file in the `kubernetes/website` repository.

    Note:
    If you aren't sure where to add yourself, add yourself to `sig-docs-en-owners`.

2. Assign the PR to one or more current SIG Docs approvers.

----- UNIT 17 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Commit into another person's PR
Type: paragraph
Context before:
The process you use depends on whether you need to edit a file that is already
in the scope of the PR, or a file that the PR has not yet touched.
UNIT TEXT:
<<<
You can't commit into someone else's PR if either of the following things is
true:
>>>
Context after:
- If the PR author pushed their branch directly to the
  [https://github.com/kubernetes/website/](https://github.com/kubernetes/website/)
  repository. Only a reviewer with push access can commit to another user's PR.

  Note:
  Encourage the author to push their branch to their fork before
  opening the PR next time.

- The PR author explicitly disallows edits from approvers.

----- UNIT 18 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Duplicate issues
Type: paragraph
UNIT TEXT:
<<<
If a single problem has one or more issues open for it, combine them into a single issue.
You should decide which issue to keep open (or
open a new issue), then move over all relevant information and link related issues.
Finally, label all other issues that describe the same problem with
`triage/duplicate` and close them. Only having a single issue to work on reduces confusion
and avoids duplicate work on the same problem.
>>>

----- UNIT 19 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > OWNERS files and front-matter
Type: list
Context before:
The Kubernetes project uses an automation tool called prow for automation
related to GitHub issues and pull requests. The
[Kubernetes website repository](https://github.com/kubernetes/website) uses
two [prow plugins](https://github.com/kubernetes/test-infra/tree/master/prow/plugins):
UNIT TEXT:
<<<
- blunderbuss
- approve
>>>
Context after:
These two plugins use the
[OWNERS](https://github.com/kubernetes/website/blob/master/OWNERS) and
[OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS_ALIASES)
files in the top level of the `kubernetes/website` GitHub repository to control
how prow works within the repository.

----- UNIT 20 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Reviewing a PR
Type: paragraph
UNIT TEXT:
<<<
Kubernetes documentation follows the [Kubernetes code review process](https://github.com/kubernetes/community/blob/master/contributors/guide/owners.md#the-code-review-process).
>>>
Context after:
Everything described in [Reviewing a pull request](/docs/contribute/review/reviewing-prs) applies, but Reviewers and Approvers should also do the following:

----- UNIT 21 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > GitHub teams
Type: list
Context before:
There are two categories of SIG Docs [teams](https://github.com/orgs/kubernetes/teams?query=sig-docs) on GitHub:
UNIT TEXT:
<<<
- `@sig-docs-{language}-owners` are approvers and leads
- `@sig-docs-{language}-reviewers` are reviewers
>>>
Context after:
Each can be referenced with their `@name` in GitHub comments to communicate with
everyone in that group.

----- UNIT 22 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation
Type: paragraph
UNIT TEXT:
<<<
Automation in SIG Docs relies on two different mechanisms:
GitHub teams and OWNERS files.
>>>

----- UNIT 23 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Commit into another person's PR
Type: paragraph
Context before:
Leaving PR comments is helpful, but there might be times when you need to commit
into another person's PR instead.
UNIT TEXT:
<<<
Do not "take over" for another person unless they explicitly ask
you to, or you want to resurrect a long-abandoned PR. While it may be faster
in the short term, it deprives the person of the chance to contribute.
>>>
Context after:
The process you use depends on whether you need to edit a file that is already
in the scope of the PR, or a file that the PR has not yet touched.

----- UNIT 24 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Support requests or code bug reports
Type: paragraph
Context before:
```none
This issue sounds more like a request for support and less
like an issue specifically for docs. I encourage you to bring
your question to the `#kubernetes-users` channel in
[Kubernetes slack](https://slack.k8s.io/). You can also search
resources like
[Stack Overflow](https://stackoverflow.com/questions/tagged/kubernetes)
for answers to similar questions.

You can also open issues for Kubernetes functionality in
https://github.com/kubernetes/kubernetes.

If this is a documentation issue, please re-open this issue.
```
UNIT TEXT:
<<<
Sample code bug report response:
>>>
Context after:
```none
This sounds more like an issue with the code than an issue with
the documentation. Please open an issue at
https://github.com/kubernetes/kubernetes/issues.

If this is a documentation issue, please re-open this issue.
```

----- UNIT 25 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Assigning reviewers to pull requests
Type: paragraph
Context before:
Automation assigns reviewers to all pull requests. You can request a
review from a specific person by commenting: `/assign
[@_github_handle]`.
UNIT TEXT:
<<<
If the assigned reviewer has not commented on the PR, another reviewer can
step in. You can also assign technical reviewers as needed.
>>>

----- UNIT 26 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Members
Type: paragraph
Context before:
A member is someone who has submitted multiple pull requests to
`kubernetes/website`. Members are a part of the
[Kubernetes GitHub organization](https://github.com/kubernetes).
UNIT TEXT:
<<<
Members can:
>>>
Context after:
- Do everything listed under [Anyone](#anyone)
- Use the `/lgtm` comment to add the LGTM (looks good to me) label to a pull request

  Note:
  Using `/lgtm` triggers automation. If you want to provide non-binding
  approval, simply commenting "LGTM" works too!

- Use the `/hold` comment to block merging for a pull request
- Use the `/assign` comment to assign a reviewer to a pull request
- Provide non-binding review on pull requests
- Use automation to triage and categorize issues
- Document new features

----- UNIT 27 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels > Issue lifecycle labels
Type: table
Context before:
Issues are generally opened and closed quickly.
However, sometimes an issue is inactive after its opened.
Other times, an issue may need to remain open for longer than 90 days.
UNIT TEXT:
<<<
Label | Description
:------------|:------------------
`lifecycle/stale` | After 90 days with no activity, an issue is automatically labeled as stale. The issue will be automatically closed if the lifecycle is not manually reverted using the `/remove-lifecycle stale` command.
`lifecycle/frozen` | An issue with this label will not become stale after 90 days of inactivity. A user manually adds this label to issues that need to remain open for much longer than 90 days, such as those with a `priority/important-longterm` label.
>>>

----- UNIT 28 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs
Type: paragraph
Context before:
You can also become a [member](/docs/contribute/participate/roles-and-responsibilities/#members),
[reviewer](/docs/contribute/participate/roles-and-responsibilities/#reviewers), or
[approver](/docs/contribute/participate/roles-and-responsibilities/#approvers).
These roles require greater access and entail certain responsibilities for
approving and committing changes. See
[community-membership](https://github.com/kubernetes/community/blob/master/community-membership.md)
for more information on how membership works within the Kubernetes community.
UNIT TEXT:
<<<
The rest of this document outlines some unique ways these roles function within
SIG Docs, which is responsible for maintaining one of the most public-facing
aspects of Kubernetes -- the Kubernetes website and documentation.
>>>

----- UNIT 29 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Becoming a reviewer
Type: paragraph
UNIT TEXT:
<<<
When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#reviewer),
you can become a SIG Docs reviewer. Reviewers in other SIGs must apply
separately for reviewer status in SIG Docs.
>>>
Context after:
To apply:

----- UNIT 30 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities
Type: list
Context before:
Anyone can contribute to Kubernetes. As your contributions to SIG Docs grow,
you can apply for different levels of membership in the community.
These roles allow you to take on more responsibility within the community.
Each role requires more time and commitment. The roles are:
UNIT TEXT:
<<<
- Anyone: regular contributors to the Kubernetes documentation
- Members: can assign and triage issues and provide non-binding review on pull requests
- Reviewers: can lead reviews on documentation pull requests and can vouch for a change's quality
- Approvers: can lead reviews on documentation and merge changes
>>>

----- UNIT 31 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues > Triaging an issue
Type: paragraph
Context before:
ity/critical-urgent` | Do this right now.
  `priority/important-soon` | Do this within 3 months.
  `priority/important-longterm` | Do this within 6 months.
  `priority/backlog` | Deferrable indefinitely. Do when resources are available.
  `priority/awaiting-more-evidence` | Placeholder for a potentially good issue so it doesn't get lost.
  `help` or `good first issue` | Suitable for someone with very little Kubernetes or SIG Docs experience. See [Help Wanted and Good First Issue Labels](https://github.com/kubernetes/community/blob/master/contributors/guide/help-wanted.md) for more information.
UNIT TEXT:
<<<
At your discretion, take ownership of an issue and submit a PR for it
  (especially if it's quick or relates to work you're already doing).
>>>
Context after:
If you have questions about triaging an issue, ask in `#sig-docs` on Slack or
the [kubernetes-sig-docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

----- UNIT 32 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Support requests or code bug reports
Type: code_block
Context before:
Sample response to a request for support:
UNIT TEXT:
<<<
```none
This issue sounds more like a request for support and less
like an issue specifically for docs. I encourage you to bring
your question to the `#kubernetes-users` channel in
[Kubernetes slack](https://slack.k8s.io/). You can also search
resources like
[Stack Overflow](https://stackoverflow.com/questions/tagged/kubernetes)
for answers to similar questions.

You can also open issues for Kubernetes functionality in
https://github.com/kubernetes/kubernetes.

If this is a documentation issue, please re-open this issue.
```
>>>
Context after:
Sample code bug report response:

----- UNIT 33 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues > Triaging an issue
Type: table
Context before:
2. Add a priority label (the
  [Issue Triage Guidelines](https://github.com/kubernetes/community/blob/master/contributors/guide/issue-triage.md#define-priority) define priority labels in detail)
UNIT TEXT:
<<<
Label | Description
  :------------|:------------------
  `priority/critical-urgent` | Do this right now.
  `priority/important-soon` | Do this within 3 months.
  `priority/important-longterm` | Do this within 6 months.
  `priority/backlog` | Deferrable indefinitely. Do when resources are available.
  `priority/awaiting-more-evidence` | Placeholder for a potentially good issue so it doesn't get lost.
  `help` or `good first issue` | Suitable for someone with very little Kubernetes or SIG Docs experience. See [Help Wanted and Good First Issue Labels](https://github.com/kubernetes/community/blob/master/contributors/guide/help-wanted.md) for more information.
>>>
Context after:
At your discretion, take ownership of an issue and submit a PR for it
  (especially if it's quick or relates to work you're already doing).

----- UNIT 34 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > OWNERS files and front-matter
Type: paragraph
Context before:
- blunderbuss
- approve
UNIT TEXT:
<<<
These two plugins use the
[OWNERS](https://github.com/kubernetes/website/blob/master/OWNERS) and
[OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS_ALIASES)
files in the top level of the `kubernetes/website` GitHub repository to control
how prow works within the repository.
>>>
Context after:
An OWNERS file contains a list of people who are SIG Docs reviewers and
approvers. OWNERS files can also exist in subdirectories, and can override who
can act as a reviewer or approver of files in that subdirectory and its
descendants. For more information about OWNERS files in general, see
[OWNERS](https://github.com/kubernetes/community/blob/master/contributors/guide/owners.md).

----- UNIT 35 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues > Triaging an issue
Type: list
Context before:
1. Validate the issue
UNIT TEXT:
<<<
- Make sure the issue is about website documentation. Some issues can be closed quickly by
    answering a question or pointing the reporter to a resource. See the
    [Support requests or code bug reports](#support-requests-or-code-bug-reports) section for details.
  - Assess whether the issue has merit.
  - Add the `triage/needs-information` label if the issue doesn't have enough
    detail to be actionable or the template is not filled out adequately.
  - Close the issue if it has both the `lifecycle/stale` and `triage/needs-information` labels.
>>>
Context after:
2. Add a priority label (the
  [Issue Triage Guidelines](https://github.com/kubernetes/community/blob/master/contributors/guide/issue-triage.md#define-priority) define priority labels in detail)

----- UNIT 36 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels
Type: paragraph
UNIT TEXT:
<<<
To add a label, leave a comment in one of the following formats:
>>>
Context after:
- `/<label-to-add>` (for example, `/good-first-issue`)
- `/<label-category> <label-to-add>` (for example, `/triage needs-information` or `/language ja`)

----- UNIT 37 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > OWNERS files and front-matter
Type: paragraph
UNIT TEXT:
<<<
The Kubernetes project uses an automation tool called prow for automation
related to GitHub issues and pull requests. The
[Kubernetes website repository](https://github.com/kubernetes/website) uses
two [prow plugins](https://github.com/kubernetes/test-infra/tree/master/prow/plugins):
>>>
Context after:
- blunderbuss
- approve

----- UNIT 38 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > OWNERS files and front-matter
Type: paragraph
Context before:
These two plugins use the
[OWNERS](https://github.com/kubernetes/website/blob/master/OWNERS) and
[OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS_ALIASES)
files in the top level of the `kubernetes/website` GitHub repository to control
how prow works within the repository.
UNIT TEXT:
<<<
An OWNERS file contains a list of people who are SIG Docs reviewers and
approvers. OWNERS files can also exist in subdirectories, and can override who
can act as a reviewer or approver of files in that subdirectory and its
descendants. For more information about OWNERS files in general, see
[OWNERS](https://github.com/kubernetes/community/blob/master/contributors/guide/owners.md).
>>>
Context after:
In addition, an individual Markdown file can list reviewers and approvers in its
front-matter, either by listing individual GitHub usernames or GitHub groups.

----- UNIT 39 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Anyone
Type: list
Context before:
Anyone can:
UNIT TEXT:
<<<
- Open an issue in any [Kubernetes](https://github.com/kubernetes/)
  repository, including
  [`kubernetes/website`](https://github.com/kubernetes/website)
- Give non-binding feedback on a pull request
- Contribute to a localization
- Suggest improvements on [Slack](https://slack.k8s.io/) or the
  [SIG docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).
>>>
Context after:
After [signing the CLA](/docs/contribute/new-content/overview/#sign-the-cla), anyone can also:

----- UNIT 40 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels
Type: paragraph
Context before:
- `/remove-<label-to-remove>` (for example, `/remove-help`)
- `/remove-<label-category> <label-to-remove>` (for example, `/remove-triage needs-information`)`
UNIT TEXT:
<<<
In both cases, the label must already exist. If you try to add a label that does not exist, the command is
silently ignored.
>>>
Context after:
For a list of all labels, see the [website repository's Labels section](https://github.com/kubernetes/website/labels). Not all labels are used by SIG Docs.

Now answer with 40 JSON lines, n = 1..40.