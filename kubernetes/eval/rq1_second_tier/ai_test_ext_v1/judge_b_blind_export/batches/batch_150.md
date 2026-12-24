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
You will label 18 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 18 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_150", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_150". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Using Flags for Your Authorization Module
Type: list
Context before:
The following flags can be used:
UNIT TEXT:
<<<
* `--authorization-mode=ABAC` Attribute-Based Access Control (ABAC) mode allows you to configure policies using local files.
  * `--authorization-mode=RBAC` Role-based access control (RBAC) mode allows you to create and store policies using the Kubernetes API.
  * `--authorization-mode=Webhook` WebHook is an HTTP callback mode that allows you to manage authorization using a remote REST endpoint.
  * `--authorization-mode=Node` Node authorization is a special-purpose authorization mode that specifically authorizes API requests made by kubelets.
  * `--authorization-mode=AlwaysDeny` This flag blocks all requests. Use this flag only for testing.
  * `--authorization-mode=AlwaysAllow` This flag allows all requests. Use this flag only if you do not require authorization for your API requests.
>>>
Context after:
You can choose more than one authorization module. Modules are checked in order
so an earlier module has higher priority to allow or deny a request.

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > Helpful Prow commands for wranglers
Type: code_block
UNIT TEXT:
<<<
```
# add English label
/language en

# add squash label to PR if more than one commit
/label tide/merge-method-squash

# retitle a PR via Prow (such as a work-in-progress [WIP] or better detail of PR)
/retitle [WIP] <TITLE>
```
>>>

----- UNIT 4 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Changes using GitHub > Addressing feedback in GitHub
Type: paragraph
UNIT TEXT:
<<<
Before merging a pull request, Kubernetes community members review and
approve it. The `k8s-ci-robot` suggests reviewers based on the nearest
owner mentioned in the pages. If you have someone specific in mind,
leave a comment with their GitHub username in it.
>>>
Context after:
If a reviewer asks you to make changes:

----- UNIT 5 -----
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

----- UNIT 6 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers
Type: paragraph
UNIT TEXT:
<<<
Reviewers are responsible for reviewing open pull requests. Unlike member
feedback, you must address reviewer feedback. Reviewers are members of the
[@kubernetes/sig-docs-{language}-reviews](https://github.com/orgs/kubernetes/teams?query=sig-docs)
GitHub team.
>>>
Context after:
Reviewers can:

----- UNIT 7 -----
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

----- UNIT 8 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Prow commands for reviewing
Type: paragraph
UNIT TEXT:
<<<
[Prow](https://github.com/kubernetes/test-infra/blob/master/prow/README.md) is
the Kubernetes-based CI/CD system that runs jobs against pull requests (PRs). Prow
enables chatbot-style commands to handle GitHub actions across the Kubernetes
organization, like [adding and removing labels](#adding-and-removing-issue-labels), closing issues, and assigning an approver. Enter Prow commands as GitHub comments using the `/<command-name>` format.
>>>
Context after:
The most common prow commands reviewers and approvers use are:

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > OWNERS files and front-matter
Type: paragraph
Context before:
In addition, an individual Markdown file can list reviewers and approvers in its
front-matter, either by listing individual GitHub usernames or GitHub groups.
UNIT TEXT:
<<<
The combination of OWNERS files and front-matter in Markdown files determines
the advice PR owners get from automated systems about who to ask for technical
and editorial review of their PR.
>>>

----- UNIT 11 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Blog issues
Type: paragraph
UNIT TEXT:
<<<
We expect [Kubernetes Blog](https://kubernetes.io/blog/) entries to become
outdated over time. Therefore, we only maintain blog entries less than a year old.
If an issue is related to a blog entry that is more than one year old,
close the issue without fixing.
>>>

----- UNIT 12 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Members
Type: paragraph
UNIT TEXT:
<<<
A member is someone who has submitted multiple pull requests to
`kubernetes/website`. Members are a part of the
[Kubernetes GitHub organization](https://github.com/kubernetes).
>>>
Context after:
Members can:

----- UNIT 13 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties
Type: list
Context before:
Each day in a week-long shift as PR Wrangler:
UNIT TEXT:
<<<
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
>>>

----- UNIT 14 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > How merging works
Type: paragraph
UNIT TEXT:
<<<
When a pull request is merged to the branch used to publish content, that content is published to http://kubernetes.io. To ensure that
the quality of our published content is high, we limit merging pull requests to
SIG Docs approvers. Here's how it works.
>>>
Context after:
- When a pull request has both the `lgtm` and `approve` labels, has no `hold`
  labels, and all tests are passing, the pull request merges automatically.
- Kubernetes organization members and SIG Docs approvers can add comments to
  prevent automatic merging of a given pull request (by adding a `/hold` comment
  or withholding a `/lgtm` comment).
- Any Kubernetes member can add the `lgtm` label by adding a `/lgtm` comment.
- Only SIG Docs approvers can merge a pull request
  by adding an `/approve` comment. Some approvers also perform additional
  specific roles, such as [PR Wrangler](/docs/co

----- UNIT 15 -----
Page: tasks/configure-pod-container/configure-persistent-volume-storage.md
Section: Configure a Pod to Use a PersistentVolume for Storage > Create a Pod
Type: code_block
Context before:
The output shows the text that you wrote to the `index.html` file on the
hostPath volume:
UNIT TEXT:
<<<
    Hello from Kubernetes storage
>>>
Context after:
If you see that message, you have successfully configured a Pod to
use storage from a PersistentVolumeClaim.

----- UNIT 16 -----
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

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > When to close Pull Requests
Type: paragraph
Context before:
Don't be afraid to close pull requests. Contributors can easily reopen and resume works in progress. Often a closure notice is what spurs an author to resume and finish their contribution.
UNIT TEXT:
<<<
To close a pull request, leave a `/close` comment on the PR.
>>>
Context after:
Note:

The [`fejta-bot`](https://github.com/fejta-bot) bot marks issues as stale after 90 days of inactivity. After 30 more days it marks issues as rotten and closes them. PR wranglers should close issues after 14-30 days of inactivity.

Now answer with 18 JSON lines, n = 1..18.