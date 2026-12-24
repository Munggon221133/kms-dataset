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
{"batch": "batch_148", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_148". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers
Type: list
Context before:
Approvers can do the following:
UNIT TEXT:
<<<
- Everything listed under [Anyone](#anyone), [Members](#members) and [Reviewers](#reviewers)
- Publish contributor content by approving and merging pull requests using the `/approve` comment
- Propose improvements to the style guide
- Propose improvements to docs tests
- Propose improvements to the Kubernetes website or other tooling
>>>
Context after:
If the PR already has a `/lgtm`, or if the approver also comments with
`/lgtm`, the PR merges automatically. A SIG Docs approver should only leave a
`/lgtm` on a change that doesn't need additional technical review.

----- UNIT 2 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers > Becoming an approver
Type: list
Context before:
To apply:
UNIT TEXT:
<<<
1. Open a pull request adding yourself to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS)
   file in the `kubernetes/website` repository.

    Note:
    If you aren't sure where to add yourself, add yourself to `sig-docs-en-owners`.

2. Assign the PR to one or more current SIG Docs approvers.
>>>
Context after:
If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[@k8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.

----- UNIT 3 -----
Page: tasks/configure-pod-container/configure-runasusername.md
Section: Configure RunAsUserName for Windows pods and containers > Set the Username for a Pod
Type: paragraph
Context before:
```shell
kubectl exec -it run-as-username-pod-demo -- powershell
```
UNIT TEXT:
<<<
Check that the shell is running user the correct username:
>>>
Context after:
```powershell
echo $env:USERNAME
```

----- UNIT 4 -----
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

----- UNIT 5 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Cherry picking your change into a release branch
Type: paragraph
Context before:
Monitor your cherry-pick pull request until it is merged into the release branch.
UNIT TEXT:
<<<
Note:
Proposing a cherry pick requires that you have permission to set a label and a
milestone in your pull request. If you don't have those permissions, you will
need to work with someone who can set the label and milestone for you.
>>>

----- UNIT 6 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Getting started > Add your localization team in GitHub
Type: paragraph
Context before:
Members of `@kubernetes/sig-docs-**-owners` can approve PRs that change content within (and only within) your localization directory: `/content/**/`.
UNIT TEXT:
<<<
For each localization, The `@kubernetes/sig-docs-**-reviews` team automates review assignment for new PRs.
>>>
Context after:
Members of `@kubernetes/website-maintainers` can create new development branches to coordinate translation efforts.

----- UNIT 7 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers
Type: paragraph
Context before:
- Everything listed under [Anyone](#anyone), [Members](#members) and [Reviewers](#reviewers)
- Publish contributor content by approving and merging pull requests using the `/approve` comment
- Propose improvements to the style guide
- Propose improvements to docs tests
- Propose improvements to the Kubernetes website or other tooling
UNIT TEXT:
<<<
If the PR already has a `/lgtm`, or if the approver also comments with
`/lgtm`, the PR merges automatically. A SIG Docs approver should only leave a
`/lgtm` on a change that doesn't need additional technical review.
>>>

----- UNIT 8 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers
Type: paragraph
UNIT TEXT:
<<<
Approvers review and approve pull requests for merging. Approvers are members of the
[@kubernetes/sig-docs-{language}-owners](https://github.com/orgs/kubernetes/teams/?query=sig-docs)
GitHub teams.
>>>
Context after:
Approvers can do the following:

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Prow commands for reviewing
Type: paragraph
Context before:
[Prow](https://github.com/kubernetes/test-infra/blob/master/prow/README.md) is
the Kubernetes-based CI/CD system that runs jobs against pull requests (PRs). Prow
enables chatbot-style commands to handle GitHub actions across the Kubernetes
organization, like [adding and removing labels](#adding-and-removing-issue-labels), closing issues, and assigning an approver. Enter Prow commands as GitHub comments using the `/<command-name>` format.
UNIT TEXT:
<<<
The most common prow commands reviewers and approvers use are:
>>>
Context after:
Prow Command | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/

----- UNIT 11 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs
Type: paragraph
Context before:
SIG Docs welcomes content and reviews from all contributors. Anyone can open a
pull request (PR), and anyone is welcome to file issues about content or comment
on pull requests in progress.
UNIT TEXT:
<<<
You can also become a [member](/docs/contribute/participate/roles-and-responsibilities/#members),
[reviewer](/docs/contribute/participate/roles-and-responsibilities/#reviewers), or
[approver](/docs/contribute/participate/roles-and-responsibilities/#approvers).
These roles require greater access and entail certain responsibilities for
approving and committing changes. See
[community-membership](https://github.com/kubernetes/community/blob/master/community-membership.md)
for more information on how membership works within the Kubernetes community.
>>>
Context after:
The rest of this document outlines some unique ways these roles function within
SIG Docs, which is responsible for maintaining one of the most public-facing
aspects of Kubernetes -- the Kubernetes website and documentation.

----- UNIT 12 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Prow commands for reviewing
Type: paragraph
Context before:
 | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/hold` label.
UNIT TEXT:
<<<
See [the Prow command reference](https://prow.k8s.io/command-help) to see the full list
of commands you can use in a PR.
>>>

----- UNIT 13 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Creating a pull request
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
[published documentation](/docs/home/).

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: tasks/administer-cluster/dns-horizontal-autoscaling.md
Section: Autoscale the DNS Service in a Cluster > Tune DNS autoscaling parameters
Type: paragraph
Context before:
```shell
kubectl get configmap --namespace=kube-system
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
    NAME                  DATA      AGE
    ...
    dns-autoscaler        1         ...
    ...

----- UNIT 16 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > How merging works
Type: list
Context before:
When a pull request is merged to the branch used to publish content, that content is published to http://kubernetes.io. To ensure that
the quality of our published content is high, we limit merging pull requests to
SIG Docs approvers. Here's how it works.
UNIT TEXT:
<<<
- When a pull request has both the `lgtm` and `approve` labels, has no `hold`
  labels, and all tests are passing, the pull request merges automatically.
- Kubernetes organization members and SIG Docs approvers can add comments to
  prevent automatic merging of a given pull request (by adding a `/hold` comment
  or withholding a `/lgtm` comment).
- Any Kubernetes member can add the `lgtm` label by adding a `/lgtm` comment.
- Only SIG Docs approvers can merge a pull request
  by adding an `/approve` comment. Some approvers also perform additional
  specific roles, such as [PR Wrangler](/docs/contribute/participate/pr-wranglers/) or
  [SIG Docs chairperson](#sig-docs-chairperson).
>>>

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For developers or other SIG members > PR ready for review
Type: paragraph
UNIT TEXT:
<<<
When ready, populate your placeholder PR with feature documentation and change
the state of the PR from draft to **ready for review**. To mark a pull request
as ready for review, navigate to the merge box and click **Ready for review**.
>>>
Context after:
Do your best to describe your feature and how to use it. If you need help structuring your documentation, ask in the `#sig-docs` slack channel.

----- UNIT 19 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Anyone
Type: paragraph
Context before:
- Open an issue in any [Kubernetes](https://github.com/kubernetes/)
  repository, including
  [`kubernetes/website`](https://github.com/kubernetes/website)
- Give non-binding feedback on a pull request
- Contribute to a localization
- Suggest improvements on [Slack](https://slack.k8s.io/) or the
  [SIG docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).
UNIT TEXT:
<<<
After [signing the CLA](/docs/contribute/new-content/overview/#sign-the-cla), anyone can also:
>>>
Context after:
- Open a pull request to improve existing content, add new content, or write a blog post or case study
- Create diagrams, graphics assets, and embeddable screencasts and videos

----- UNIT 20 -----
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

----- UNIT 21 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > What's next
Type: list
UNIT TEXT:
<<<
- Read about [PR wrangling](/docs/contribute/participate/pr-wranglers/), a role all approvers take on rotation.
>>>

----- UNIT 22 -----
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

----- UNIT 23 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers
Type: paragraph
Context before:
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers) take week-long shifts [managing pull requests](https://github.com/kubernetes/website/wiki/PR-Wranglers) for the repository.
UNIT TEXT:
<<<
This section covers the duties of a PR wrangler. For more information on giving good reviews, see [Reviewing changes](/docs/contribute/review/).
>>>

----- UNIT 24 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [Reviewers](/docs/contribute/participate/#reviewers) and
[Approvers](/docs/contribute/participate/#approvers) do a few extra things
when reviewing a change.
>>>
Context after:
Every week a specific docs approver volunteers to triage
and review pull requests. This
person is the "PR Wrangler" for the week. See the
[PR Wrangler scheduler](https://github.com/kubernetes/website/wiki/PR-Wranglers) for more information. To become a PR Wrangler, attend the weekly SIG Docs meeting and volunteer. Even if you are not on the schedule for the current week, you can still review pull
requests (PRs) that are not already under active review.

----- UNIT 25 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues
Type: paragraph
Context before:
In general, SIG Docs follows the [Kubernetes issue triage](https://github.com/kubernetes/community/blob/master/contributors/guide/issue-triage.md) process and uses the same labels.
UNIT TEXT:
<<<
This GitHub Issue [filter](https://github.com/kubernetes/website/issues?q=is%3Aissue+is%3Aopen+-label%3Apriority%2Fbacklog+-label%3Apriority%2Fimportant-longterm+-label%3Apriority%2Fimportant-soon+-label%3Atriage%2Fneeds-information+-label%3Atriage%2Fsupport+sort%3Acreated-asc)
finds issues that might need triage.
>>>

----- UNIT 26 -----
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

----- UNIT 27 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > When to close Pull Requests
Type: paragraph
Context before:
- The author hasn't signed the CLA for two weeks.

    Authors can reopen the PR after signing the CLA. This is a low-risk way to make sure nothing gets merged without a signed CLA.

- The author has not responded to comments or feedback in 2 or more weeks.
UNIT TEXT:
<<<
Don't be afraid to close pull requests. Contributors can easily reopen and resume works in progress. Often a closure notice is what spurs an author to resume and finish their contribution.
>>>
Context after:
To close a pull request, leave a `/close` comment on the PR.

----- UNIT 28 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Efficient detection of changes > Watch bookmarks
Type: code_block
Context before:
To mitigate the impact of short history window, we introduced a concept of `bookmark` watch event. It is a special kind of event to mark that all changes up to a given `resourceVersion` the client is requesting have already been sent. Object returned in that event is of the type requested by the request, but only `resourceVersion` field is set, e.g.:
UNIT TEXT:
<<<
```console
GET /api/v1/namespaces/test/pods?watch=1&resourceVersion=10245&allowWatchBookmarks=true
---
200 OK
Transfer-Encoding: chunked
Content-Type: application/json

{
  "type": "ADDED",
  "object": {"kind": "Pod", "apiVersion": "v1", "metadata": {"resourceVersion": "10596", ...}, ...}
}
...
{
  "type": "BOOKMARK",
  "object": {"kind": "Pod", "apiVersion": "v1", "metadata": {"resourceVersion": "12746"} }
}
```
>>>
Context after:
`Bookmark` events can be requested by `allowWatchBookmarks=true` option in watch requests, but clients shouldn't assume bookmarks are returned at any specific interval, nor may they assume the server will send any `bookmark` event.

----- UNIT 29 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Reviewing a PR
Type: paragraph
UNIT TEXT:
<<<
Kubernetes documentation follows the [Kubernetes code review process](https://github.com/kubernetes/community/blob/master/contributors/guide/owners.md#the-code-review-process).
>>>
Context after:
Everything described in [Reviewing a pull request](/docs/contribute/review/reviewing-prs) applies, but Reviewers and Approvers should also do the following:

----- UNIT 30 -----
Page: contribute/review/reviewing-prs.md
Section: Reviewing pull requests > Review process
Type: list
Context before:
In general, review pull requests for content and style in English.
UNIT TEXT:
<<<
1. Go to
    [https://github.com/kubernetes/website/pulls](https://github.com/kubernetes/website/pulls).
    You see a list of every open pull request against the Kubernetes website and
    docs.

2. Filter the open PRs using one or all of the following labels:
    - `cncf-cla: yes` (Recommended): PRs submitted by contributors who have not signed the CLA cannot be merged. See [Sign the CLA](/docs/contribute/new-content/overview/#sign-the-cla) for more information.
    - `language/en` (Recommended): Filters for english language PRs only.
    - `size/<size>`: filters for PRs of a certain size. If you're new, start with smaller PRs.

    Additionally, ensure the PR isn't marked as a work in progress. PRs using the `work in progress` label are not ready for review yet.

3. Once you've selected a PR to review, understand the change by:
    - Reading the PR description to understand the changes made, and read any linked issues
    - Reading any comments by other reviewers
    - Clicking the **Files changed** tab to see the files and lines changed
    - Previewing the changes in the Netlify preview build by scrolling to the PR's build check section at the bottom of the **Conversation** tab and clicking the **deploy/netlify** line's **Details** link.

4. Go to the **Files changed** tab to start your review.
    1. Click on the `+` symbol beside the line you want to comment on.
    2. Fill in any comments you have about the line and click either **Add single comment** (if you have only one comment to make) or **Start a review** (if you have multiple comments to make).
    3. When finished, click **Review changes** at the top of the page. Here, you can add
       add a summary of your review (and leave some positive comments for the contributor!),
      approve the PR, comment or request changes as needed. New contributors should always
      choose **Comment**.
>>>

----- UNIT 31 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Administration > Setting up nodes with profiles
Type: paragraph
UNIT TEXT:
<<<
Kubernetes does not currently provide any native mechanisms for loading AppArmor profiles onto
nodes. There are lots of ways to setup the profiles though, such as:
>>>
Context after:
* Through a [DaemonSet](/docs/concepts/workloads/controllers/daemonset/) that runs a Pod on each node to
  ensure the correct profiles are loaded. An example implementation can be found
  [here](https://git.k8s.io/kubernetes/test/images/apparmor-loader).
* At node initialization time, using your node initialization scripts (e.g. Salt, Ansible, etc.) or
  image.
* By copying the profiles to each node and loading them through SSH, as demonstrated in the
  [Example](#example).

----- UNIT 32 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > rbd
Type: paragraph
UNIT TEXT:
<<<
An `rbd` volume allows a
[Rados Block Device](https://ceph.com/docs/master/rbd/rbd/) (RBD) volume to mount into your
Pod. Unlike `emptyDir`, which is erased when a pod is removed, the contents of
an `rbd` volume are preserved and the volume is unmounted. This
means that a RBD volume can be pre-populated with data, and that data can
be shared between pods.
>>>
Context after:
Note:
You must have a Ceph installation running before you can use RBD.

----- UNIT 33 -----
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

----- UNIT 34 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers
Type: paragraph
Context before:
Approvers review and approve pull requests for merging. Approvers are members of the
[@kubernetes/sig-docs-{language}-owners](https://github.com/orgs/kubernetes/teams/?query=sig-docs)
GitHub teams.
UNIT TEXT:
<<<
Approvers can do the following:
>>>
Context after:
- Everything listed under [Anyone](#anyone), [Members](#members) and [Reviewers](#reviewers)
- Publish contributor content by approving and merging pull requests using the `/approve` comment
- Propose improvements to the style guide
- Propose improvements to docs tests
- Propose improvements to the Kubernetes website or other tooling

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Commit into another person's PR
Type: paragraph
UNIT TEXT:
<<<
Leaving PR comments is helpful, but there might be times when you need to commit
into another person's PR instead.
>>>
Context after:
Do not "take over" for another person unless they explicitly ask
you to, or you want to resurrect a long-abandoned PR. While it may be faster
in the short term, it deprives the person of the chance to contribute.

----- UNIT 37 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers
Type: list
Context before:
Reviewers can:
UNIT TEXT:
<<<
- Do everything listed under [Anyone](#anyone) and [Members](#members)
- Review pull requests and provide binding feedback

  Note:
  To provide non-binding feedback, prefix your comments with a phrase like "Optionally: ".

- Edit user-facing strings in code
- Improve code comments
>>>
Context after:
You can be a SIG Docs reviewer, or a reviewer for docs in a specific subject area.

----- UNIT 38 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Anyone
Type: paragraph
UNIT TEXT:
<<<
Anyone with a GitHub account can contribute to Kubernetes. SIG Docs welcomes all new contributors!
>>>
Context after:
Anyone can:

----- UNIT 39 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Using `/lgtm`
Type: paragraph
Context before:
LGTM stands for "Looks good to me" and indicates that a pull request is
technically accurate and ready to merge. All PRs need a `/lgtm` comment from a
reviewer and a `/approve` comment from an approver to merge.
UNIT TEXT:
<<<
A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.
>>>

----- UNIT 40 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Oscillation of node conditions
Type: paragraph
Context before:
* `eviction-pressure-transition-period` is the duration for which the `kubelet` has to wait before transitioning out of an eviction pressure condition.
UNIT TEXT:
<<<
The `kubelet` would ensure that it has not observed an eviction threshold being met
for the specified pressure condition for the period specified before toggling the
condition back to `false`.
>>>

Now answer with 40 JSON lines, n = 1..40.