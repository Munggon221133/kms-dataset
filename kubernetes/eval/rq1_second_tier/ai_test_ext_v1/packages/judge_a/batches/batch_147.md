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
{"batch": "batch_147", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_147". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The /lgtm comment adds the lgtm label to a pull request.
Old value: /lgtm
New value: /looks-good

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -50,6 +50,6 @@
 - Do everything listed under [Anyone](#anyone)
-- Use the `/lgtm` comment to add the LGTM (looks good to me) label to a pull request
+- Use the `/looks-good` comment to add the LGTM (looks good to me) label to a pull request
 
   {{< note >}}
-  Using `/lgtm` triggers automation. If you want to provide non-binding
+  Using `/looks-good` triggers automation. If you want to provide non-binding
   approval, simply commenting "LGTM" works too!
@@ -131,9 +131,11 @@
 
-### Using `/lgtm`
+### Using `/looks-good`
 
 LGTM stands for "Looks good to me" and indicates that a pull request is
-technically accurate and ready to merge. All PRs need a `/lgtm` comment from a
+technically accurate and ready to merge. All PRs need a `/looks-good` comment from a
 reviewer and a `/approve` comment from an approver to merge.
 
-A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.
+A `/looks-good` comment from reviewer is binding and triggers automation that adds the `lgtm` label.
+
+Starting with Kubernetes v1.21, the `/looks-good` comment replaces `/lgtm` as the command that adds the label; `/lgtm` is no longer supported.
 
@@ -177,5 +179,5 @@
 
-If the PR already has a `/lgtm`, or if the approver also comments with
-`/lgtm`, the PR merges automatically. A SIG Docs approver should only leave a
-`/lgtm` on a change that doesn't need additional technical review.
+If the PR already has a `/looks-good`, or if the approver also comments with
+`/looks-good`, the PR merges automatically. A SIG Docs approver should only leave a
+`/looks-good` on a change that doesn't need additional technical review.
 
~~~~

----- UNIT 1 -----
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

----- UNIT 2 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > When to close Pull Requests
Type: paragraph
Context before:
Reviews and approvals are one tool to keep our PR queue short and current. Another tool is closure.
UNIT TEXT:
<<<
Close PRs where:
>>>
Context after:
- The author hasn't signed the CLA for two weeks.

    Authors can reopen the PR after signing the CLA. This is a low-risk way to make sure nothing gets merged without a signed CLA.

- The author has not responded to comments or feedback in 2 or more weeks.

----- UNIT 3 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Using `/lgtm`
Type: paragraph
UNIT TEXT:
<<<
LGTM stands for "Looks good to me" and indicates that a pull request is
technically accurate and ready to merge. All PRs need a `/lgtm` comment from a
reviewer and a `/approve` comment from an approver to merge.
>>>
Context after:
A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.

----- UNIT 4 -----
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

----- UNIT 5 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For developers or other SIG members > Open a placeholder PR
Type: list
UNIT TEXT:
<<<
1. Open a **draft** pull request against the
`dev-[[skew]]` branch in the `kubernetes/website` repository, with a small
commit that you will amend later. To create a draft pull request, use the
Create Pull Request drop-down and select **Create Draft Pull Request**,
then click **Draft Pull Request**.
2. Edit the pull request description to include links to [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
PR(s) and [kubernetes/enhancements](https://github.com/kubernetes/enhancements) issue(s).
3. Leave a comment on the related [kubernetes/enhancements](https://github.com/kubernetes/enhancements)
issue with a link to the PR to notify the docs person managing this release that
the feature docs are coming and should be tracked for the release.
>>>
Context after:
If your feature does not need
any documentation changes, make sure the sig-release team knows this, by
mentioning it in the `#sig-release` Slack channel. If the feature does need
documentation but the PR is not created, the feature may be removed from the
milestone.

----- UNIT 6 -----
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

----- UNIT 7 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues
Type: paragraph
UNIT TEXT:
<<<
In general, SIG Docs follows the [Kubernetes issue triage](https://github.com/kubernetes/community/blob/master/contributors/guide/issue-triage.md) process and uses the same labels.
>>>
Context after:
This GitHub Issue [filter](https://github.com/kubernetes/website/issues?q=is%3Aissue+is%3Aopen+-label%3Apriority%2Fbacklog+-label%3Apriority%2Fimportant-longterm+-label%3Apriority%2Fimportant-soon+-label%3Atriage%2Fneeds-information+-label%3Atriage%2Fsupport+sort%3Acreated-asc)
finds issues that might need triage.

----- UNIT 8 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Members > Becoming a member
Type: paragraph
UNIT TEXT:
<<<
After submitting at least 5 substantial pull requests and meeting the other
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#member):
>>>
Context after:
1. Find two [reviewers](#reviewers) or [approvers](#approvers) to
   [sponsor](/docs/contribute/advanced#sponsor-a-new-contributor) your
   membership.

   Ask for sponsorship in the [#sig-docs channel on Slack](https://kubernetes.slack.com) or on the
   [SIG Docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

   Note:
   Don't send a direct email or Slack direct message to an individual
   SIG Docs member. You must request sponsorship before submitting your application.

1. Open a GitHub issue in the
   [`kubernetes/org`](https://github.com/kubernetes/org/) repos

----- UNIT 9 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Creating a pull request
Type: paragraph
UNIT TEXT:
<<<
Create a pull request to the `kubernetes/website` repository. Monitor your
pull request, and respond to review comments as needed. Continue to monitor
your pull request until it is merged.
>>>
Context after:
A few minutes after your pull request is merged, your updated reference
topics will be visible in the
[published documentation](/docs/home).

----- UNIT 10 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Reviewing a PR
Type: list
Context before:
Everything described in [Reviewing a pull request](/docs/contribute/review/reviewing-prs) applies, but Reviewers and Approvers should also do the following:
UNIT TEXT:
<<<
- Using the `/assign` Prow command to assign a specific reviewer to a PR as needed. This is extra important
when it comes to requesting technical review from code contributors.

  Note:
  Look at the `reviewers` field in the front-matter at the top of a Markdown file to see who can
  provide technical review.

- Making sure the PR follows the [Content](/docs/contribute/style/content-guide/) and [Style](/docs/contribute/style/style-guide/) guides; link the author to the relevant part of the guide(s) if it doesn't.
- Using the GitHub **Request Changes** option when applicable to suggest changes to the PR author.
- Changing your review status in GitHub using the `/approve` or `/lgtm` Prow commands, if your suggestions are implemented.
>>>

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Assigning reviewers to pull requests
Type: paragraph
UNIT TEXT:
<<<
Automation assigns reviewers to all pull requests. You can request a
review from a specific person by commenting: `/assign
[@_github_handle]`.
>>>
Context after:
If the assigned reviewer has not commented on the PR, another reviewer can
step in. You can also assign technical reviewers as needed.

----- UNIT 13 -----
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

----- UNIT 14 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels
Type: list
Context before:
To remove a label, leave a comment in one of the following formats:
UNIT TEXT:
<<<
- `/remove-<label-to-remove>` (for example, `/remove-help`)
- `/remove-<label-category> <label-to-remove>` (for example, `/remove-triage needs-information`)`
>>>
Context after:
In both cases, the label must already exist. If you try to add a label that does not exist, the command is
silently ignored.

----- UNIT 15 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers > Approving pull requests
Type: paragraph
UNIT TEXT:
<<<
Approvers and SIG Docs leads are the only ones who can merge pull requests
into the website repository. This comes with certain responsibilities.
>>>
Context after:
- Approvers can use the `/approve` command, which merges PRs into the repo.

  Warning:
  A careless merge can break the site, so be sure that when you merge something, you mean it.

- Make sure that proposed changes meet the
  [contribution guidelines](/docs/contribute/style/content-guide/#contributing-content).

  If you ever have a question, or you're not sure about something, feel free
  to call for additional review.

- Verify that Netlify tests pass before you `/approve` a PR.

    <img src="/images/docs/contribute/netlify-pass.png" width="75%" alt="Netlify tests must pass before approvi

----- UNIT 16 -----
Page: tasks/inject-data-application/podpreset.md
Section: Inject Information into Pods Using a PodPreset > Multiple Pod presets example
Type: paragraph
Context before:
```shell
kubectl get pod website -o yaml
```
UNIT TEXT:
<<<
[[codenew file="podpreset/multi-merged.yaml"]]
>>>
Context after:
The `DB_PORT` environment variable, the `proxy-volume` VolumeMount and the two `podpreset.admission.kubernetes.io`
annotations of the Pod verify that both presets have been applied.

----- UNIT 17 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Becoming a reviewer
Type: paragraph
Context before:
When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#reviewer),
you can become a SIG Docs reviewer. Reviewers in other SIGs must apply
separately for reviewer status in SIG Docs.
UNIT TEXT:
<<<
To apply:
>>>
Context after:
1. Open a pull request that adds your GitHub user name to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS) file
   in the `kubernetes/website` repository.

   Note:
   If you aren't sure where to add yourself, add yourself to `sig-docs-en-reviews`.

1. Assign the PR to one or more SIG-Docs approvers (user names listed under
   `sig-docs-{language}-owners`).

----- UNIT 18 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example
Type: paragraph
UNIT TEXT:
<<<
_This example assumes you have a running cluster with the PodSecurityPolicy
admission controller enabled and you have cluster admin privileges._
>>>

----- UNIT 19 -----
Page: setup/production-environment/windows/user-guide-windows-containers.md
Section: Guide for scheduling Windows containers in Kubernetes > Taints and Tolerations > Handling multiple Windows versions in the same cluster
Type: paragraph
Context before:
The Windows Server version used by each pod must match that of the node. If you want to use multiple Windows
Server versions in the same cluster, then you should set additional node labels and nodeSelectors.
UNIT TEXT:
<<<
Kubernetes 1.17 automatically adds a new label `node.kubernetes.io/windows-build` to simplify this. If you're running an older version, then it's recommended to add this label manually to Windows nodes.
>>>
Context after:
This label reflects the Windows major, minor, and build number that need to match for compatibility. Here are values used today for each Windows Server version.

----- UNIT 20 -----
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

----- UNIT 21 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers > Becoming an approver
Type: paragraph
Context before:
1. Open a pull request adding yourself to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS)
   file in the `kubernetes/website` repository.

    Note:
    If you aren't sure where to add yourself, add yourself to `sig-docs-en-owners`.

2. Assign the PR to one or more current SIG Docs approvers.
UNIT TEXT:
<<<
If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[@k8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.
>>>

----- UNIT 22 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Reviewing a PR
Type: paragraph
Context before:
Kubernetes documentation follows the [Kubernetes code review process](https://github.com/kubernetes/community/blob/master/contributors/guide/owners.md#the-code-review-process).
UNIT TEXT:
<<<
Everything described in [Reviewing a pull request](/docs/contribute/review/reviewing-prs) applies, but Reviewers and Approvers should also do the following:
>>>
Context after:
- Using the `/assign` Prow command to assign a specific reviewer to a PR as needed. This is extra important
when it comes to requesting technical review from code contributors.

  Note:
  Look at the `reviewers` field in the front-matter at the top of a Markdown file to see who can
  provide technical review.

- Making sure the PR follows the [Content](/docs/contribute/style/content-guide/) and [Style](/docs/contribute/style/style-guide/) guides; link the author to the relevant part of the guide(s) if it doesn't.
- Using the GitHub **Request Changes** option when applicable to suggest changes 

----- UNIT 23 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation
Type: paragraph
UNIT TEXT:
<<<
Automation in SIG Docs relies on two different mechanisms:
GitHub teams and OWNERS files.
>>>

----- UNIT 24 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > GitHub teams
Type: paragraph
Context before:
Each can be referenced with their `@name` in GitHub comments to communicate with
everyone in that group.
UNIT TEXT:
<<<
Sometimes Prow and GitHub teams overlap without matching exactly. For
assignment of issues, pull requests, and to support PR approvals, the
automation uses information from `OWNERS` files.
>>>

----- UNIT 25 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs
Type: paragraph
Context before:
SIG Docs is one of the
[special interest groups](https://github.com/kubernetes/community/blob/master/sig-list.md)
within the Kubernetes project, focused on writing, updating, and maintaining
the documentation for Kubernetes as a whole. See
[SIG Docs from the community github repo](https://github.com/kubernetes/community/tree/master/sig-docs)
for more information about the SIG.
UNIT TEXT:
<<<
SIG Docs welcomes content and reviews from all contributors. Anyone can open a
pull request (PR), and anyone is welcome to file issues about content or comment
on pull requests in progress.
>>>
Context after:
You can also become a [member](/docs/contribute/participate/roles-and-responsibilities/#members),
[reviewer](/docs/contribute/participate/roles-and-responsibilities/#reviewers), or
[approver](/docs/contribute/participate/roles-and-responsibilities/#approvers).
These roles require greater access and entail certain responsibilities for
approving and committing changes. See
[community-membership](https://github.com/kubernetes/community/blob/master/community-membership.md)
for more information on how membership works within the Kubernetes community.

----- UNIT 26 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels
Type: paragraph
Context before:
In both cases, the label must already exist. If you try to add a label that does not exist, the command is
silently ignored.
UNIT TEXT:
<<<
For a list of all labels, see the [website repository's Labels section](https://github.com/kubernetes/website/labels). Not all labels are used by SIG Docs.
>>>

----- UNIT 27 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Commit into another person's PR
Type: list
Context before:
You can't commit into someone else's PR if either of the following things is
true:
UNIT TEXT:
<<<
- If the PR author pushed their branch directly to the
  [https://github.com/kubernetes/website/](https://github.com/kubernetes/website/)
  repository. Only a reviewer with push access can commit to another user's PR.

  Note:
  Encourage the author to push their branch to their fork before
  opening the PR next time.

- The PR author explicitly disallows edits from approvers.
>>>

----- UNIT 28 -----
Page: tasks/administer-cluster/reconfigure-kubelet.md
Section: Reconfigure a Node's Kubelet in a Live Cluster > Reconfiguring the kubelet on a running node in your cluster > Generating a file that contains the current configuration > Edit the configuration file
Type: paragraph
UNIT TEXT:
<<<
Using a text editor, change one of the parameters in the
file generated by the previous procedure. For example, you
might edit the parameter `eventRecordQPS`, that controls
rate limiting for event recording.
>>>

----- UNIT 29 -----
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

----- UNIT 30 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Members > Becoming a member
Type: list
Context before:
After submitting at least 5 substantial pull requests and meeting the other
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#member):
UNIT TEXT:
<<<
1. Find two [reviewers](#reviewers) or [approvers](#approvers) to
   [sponsor](/docs/contribute/advanced#sponsor-a-new-contributor) your
   membership.

   Ask for sponsorship in the [#sig-docs channel on Slack](https://kubernetes.slack.com) or on the
   [SIG Docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

   Note:
   Don't send a direct email or Slack direct message to an individual
   SIG Docs member. You must request sponsorship before submitting your application.

1. Open a GitHub issue in the
   [`kubernetes/org`](https://github.com/kubernetes/org/) repository. Use the
   **Organization Membership Request** issue template.

1. Let your sponsors know about the GitHub issue. You can either:
   - Mention their GitHub username in an issue (`@<GitHub-username>`)
   - Send them the issue link using Slack or email.

     Sponsors will approve your request with a `+1` vote. Once your sponsors
     approve the request, a Kubernetes GitHub admin adds you as a member.
     Congratulations!

     If your membership request is not accepted you will receive feedback.
     After addressing the feedback, apply again.

1. Accept the invitation to the Kubernetes GitHub organization in your email account.

   Note:
   GitHub sends the invitation to the default email address in your account.
>>>

----- UNIT 31 -----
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

----- UNIT 32 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Adding and removing issue labels
Type: list
Context before:
To add a label, leave a comment in one of the following formats:
UNIT TEXT:
<<<
- `/<label-to-add>` (for example, `/good-first-issue`)
- `/<label-category> <label-to-add>` (for example, `/triage needs-information` or `/language ja`)
>>>
Context after:
To remove a label, leave a comment in one of the following formats:

----- UNIT 33 -----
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

----- UNIT 34 -----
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

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > Helpful GitHub queries for wranglers
Type: list
Context before:
The following queries are helpful when wrangling.
After working through these queries, the remaining list of PRs to review is usually small.
These queries exclude localization PRs. All queries are against the main branch except the last one.
UNIT TEXT:
<<<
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
>>>

----- UNIT 37 -----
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

----- UNIT 38 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs chairperson
Type: paragraph
UNIT TEXT:
<<<
Each SIG, including SIG Docs, selects one or more SIG members to act as
chairpersons. These are points of contact between SIG Docs and other parts of
the Kubernetes organization. They require extensive knowledge of the structure
of the Kubernetes project as a whole and how SIG Docs works within it. See
[Leadership](https://github.com/kubernetes/community/tree/master/sig-docs#leadership)
for the current list of chairpersons.
>>>

----- UNIT 39 -----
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

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.