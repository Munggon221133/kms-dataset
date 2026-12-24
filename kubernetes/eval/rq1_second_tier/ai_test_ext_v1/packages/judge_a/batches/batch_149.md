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
{"batch": "batch_149", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_149". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Roles and responsibilities > Members
Type: list
Context before:
Members can:
UNIT TEXT:
<<<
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
>>>

----- UNIT 2 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Commit the changes
Type: paragraph
Context before:
In `<web-base>` run `git add` and `git commit` to commit the change.
UNIT TEXT:
<<<
Submit your changes as a
[pull request](/docs/contribute/new-content/open-a-pr/) to the
[kubernetes/website](https://github.com/kubernetes/website) repository.
Monitor your pull request, and respond to reviewer comments as needed. Continue
to monitor your pull request until it has been merged.
>>>

----- UNIT 3 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Support requests or code bug reports
Type: paragraph
Context before:
Some docs issues are actually issues with the underlying code, or requests for
assistance when something, for example a tutorial, doesn't work.
For issues unrelated to docs, close the issue with the `kind/support` label and a comment
directing the requester to support venues (Slack, Stack Overflow) and, if
relevant, the repository to file an issue for bugs with features (`kubernetes/kubernetes`
is a great place to start).
UNIT TEXT:
<<<
Sample response to a request for support:
>>>
Context after:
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

----- UNIT 4 -----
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

----- UNIT 5 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
```shell
mkdir -p $HOME/<workspace>

export GOPATH=$HOME/<workspace>
```
UNIT TEXT:
<<<
Get a local clone of the following repositories:
>>>
Context after:
```shell
go get -u github.com/spf13/pflag
go get -u github.com/spf13/cobra
go get -u gopkg.in/yaml.v2
go get -u github.com/kubernetes-sigs/reference-docs
```

----- UNIT 6 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers
Type: paragraph
Context before:
Every week a specific docs approver volunteers to triage
and review pull requests. This
person is the "PR Wrangler" for the week. See the
[PR Wrangler scheduler](https://github.com/kubernetes/website/wiki/PR-Wranglers) for more information. To become a PR Wrangler, attend the weekly SIG Docs meeting and volunteer. Even if you are not on the schedule for the current week, you can still review pull
requests (PRs) that are not already under active review.
UNIT TEXT:
<<<
In addition to the rotation, a bot assigns reviewers and approvers
for the PR based on the owners for the affected files.
>>>

----- UNIT 7 -----
Page: contribute/_index.md
Section: Contribute to K8s docs > Next steps
Type: list
UNIT TEXT:
<<<
- Learn to [work from a local clone](/docs/contribute/new-content/open-a-pr/#fork-the-repo)
  of the repository.
- Document [features in a release](/docs/contribute/new-content/new-features/).
- Participate in [SIG Docs](/docs/contribute/participate/), and become a
  [member or reviewer](/docs/contribute/participate/roles-and-responsibilities/).

- Start or help with a [localization](/docs/contribute/localization/).
>>>

----- UNIT 8 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > Helpful GitHub queries for wranglers
Type: paragraph
UNIT TEXT:
<<<
The following queries are helpful when wrangling.
After working through these queries, the remaining list of PRs to review is usually small.
These queries exclude localization PRs. All queries are against the main branch except the last one.
>>>
Context after:
- [No CLA, not eligible to merge](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+label%3A%22cncf-cla%3A+no%22+-label%3A%22do-not-merge%2Fwork-in-progress%22+-label%3A%22do-not-merge%2Fhold%22+label%3Alanguage%2Fen):
  Remind the contributor to sign the CLA. If both the bot and a human have reminded them, close
  the PR and remind them that they can open it after signing the CLA.
  **Do not review PRs whose authors have not signed the CLA!**
- [Needs LGTM](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+-label%3A%22cncf-cla%3A+no%22+-label%3Ado-not-merge%2Fwork-

----- UNIT 9 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers > Approving pull requests
Type: list
Context before:
Approvers and SIG Docs leads are the only ones who can merge pull requests
into the website repository. This comes with certain responsibilities.
UNIT TEXT:
<<<
- Approvers can use the `/approve` command, which merges PRs into the repo.

  Warning:
  A careless merge can break the site, so be sure that when you merge something, you mean it.

- Make sure that proposed changes meet the
  [contribution guidelines](/docs/contribute/style/content-guide/#contributing-content).

  If you ever have a question, or you're not sure about something, feel free
  to call for additional review.

- Verify that Netlify tests pass before you `/approve` a PR.

    <img src="/images/docs/contribute/netlify-pass.png" width="75%" alt="Netlify tests must pass before approving" />

- Visit the Netlify page preview for a PR to make sure things look good before approving.

- Participate in the
  [PR Wrangler rotation schedule](https://github.com/kubernetes/website/wiki/PR-Wranglers)
  for weekly rotations. SIG Docs expects all approvers to participate in this
  rotation. See [PR wranglers](/docs/contribute/participate/pr-wranglers/).
  for more details.
>>>

----- UNIT 10 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > GitHub teams
Type: paragraph
Context before:
- `@sig-docs-{language}-owners` are approvers and leads
- `@sig-docs-{language}-reviewers` are reviewers
UNIT TEXT:
<<<
Each can be referenced with their `@name` in GitHub comments to communicate with
everyone in that group.
>>>
Context after:
Sometimes Prow and GitHub teams overlap without matching exactly. For
assignment of issues, pull requests, and to support PR approvals, the
automation uses information from `OWNERS` files.

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > When to close Pull Requests
Type: paragraph
UNIT TEXT:
<<<
Reviews and approvals are one tool to keep our PR queue short and current. Another tool is closure.
>>>
Context after:
Close PRs where:

----- UNIT 13 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Triage and categorize issues > Triaging an issue
Type: list
Context before:
- Make sure the issue is about website documentation. Some issues can be closed quickly by
    answering a question or pointing the reporter to a resource. See the
    [Support requests or code bug reports](#support-requests-or-code-bug-reports) section for details.
  - Assess whether the issue has merit.
  - Add the `triage/needs-information` label if the issue doesn't have enough
    detail to be actionable or the template is not filled out adequately.
  - Close the issue if it has both the `lifecycle/stale` and `triage/needs-information` labels.
UNIT TEXT:
<<<
2. Add a priority label (the
  [Issue Triage Guidelines](https://github.com/kubernetes/community/blob/master/contributors/guide/issue-triage.md#define-priority) define priority labels in detail)
>>>
Context after:
Label | Description
  :------------|:------------------
  `priority/critical-urgent` | Do this right now.
  `priority/important-soon` | Do this within 3 months.
  `priority/important-longterm` | Do this within 6 months.
  `priority/backlog` | Deferrable indefinitely. Do when resources are available.
  `priority/awaiting-more-evidence` | Placeholder for a potentially good issue so it doesn't get lost.
  `help` or `good first issue` | Suitable for someone with very little Kubernetes or SIG Docs experience. See [Help Wanted and Good First Issue Labels](https://github.com/kubernetes/community/blob

----- UNIT 14 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Commit into another person's PR
Type: paragraph
Context before:
Do not "take over" for another person unless they explicitly ask
you to, or you want to resurrect a long-abandoned PR. While it may be faster
in the short term, it deprives the person of the chance to contribute.
UNIT TEXT:
<<<
The process you use depends on whether you need to edit a file that is already
in the scope of the PR, or a file that the PR has not yet touched.
>>>
Context after:
You can't commit into someone else's PR if either of the following things is
true:

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Dead link issues
Type: paragraph
UNIT TEXT:
<<<
If the dead link issue is in the API or `kubectl` documentation, assign them `/priority critical-urgent` until the problem is fully understood. Assign all other dead link issues `/priority important-longterm`, as they must be manually fixed.
>>>

----- UNIT 17 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Prow commands for reviewing
Type: table
Context before:
The most common prow commands reviewers and approvers use are:
UNIT TEXT:
<<<
Prow Command | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/hold` label.
>>>
Context after:
See [the Prow command reference](https://prow.k8s.io/command-help) to see the full list
of commands you can use in a PR.

----- UNIT 18 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Approvers > Becoming an approver
Type: paragraph
UNIT TEXT:
<<<
When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#approver),
you can become a SIG Docs approver. Approvers in other SIGs must apply
separately for approver status in SIG Docs.
>>>
Context after:
To apply:

----- UNIT 19 -----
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

----- UNIT 20 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Anyone
Type: paragraph
Context before:
- Open a pull request to improve existing content, add new content, or write a blog post or case study
- Create diagrams, graphics assets, and embeddable screencasts and videos
UNIT TEXT:
<<<
For more information, see [contributing new content](/docs/contribute/new-content/).
>>>

----- UNIT 21 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers) take week-long shifts [managing pull requests](https://github.com/kubernetes/website/wiki/PR-Wranglers) for the repository.
>>>
Context after:
This section covers the duties of a PR wrangler. For more information on giving good reviews, see [Reviewing changes](/docs/contribute/review/).

----- UNIT 22 -----
Page: tasks/administer-cluster/kms-provider.md
Section: Using a KMS provider for data encryption > Encrypting your data with the KMS provider
Type: paragraph
UNIT TEXT:
<<<
To encrypt the data:
>>>
Context after:
1. Create a new encryption configuration file using the appropriate properties for the `kms` provider:

   ```yaml
   apiVersion: apiserver.config.k8s.io/v1
   kind: EncryptionConfiguration
   resources:
     - resources:
         - secrets
       providers:
         - kms:
             name: myKmsPlugin
             endpoint: unix:///tmp/socketfile.sock
             cachesize: 100
             timeout: 3s
         - identity: {}
   ```

1. Set the `--encryption-provider-config` flag on the kube-apiserver to point to the location of the configuration file.
1. Restart your API server.

----- UNIT 23 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Support requests or code bug reports
Type: code_block
Context before:
Sample code bug report response:
UNIT TEXT:
<<<
```none
This sounds more like an issue with the code than an issue with
the documentation. Please open an issue at
https://github.com/kubernetes/kubernetes/issues.

If this is a documentation issue, please re-open this issue.
```
>>>

----- UNIT 24 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context-4.yaml
```
UNIT TEXT:
<<<
Get a shell into the running Container:
>>>
Context after:
```shell
kubectl exec -it security-context-demo-4 -- sh
```

----- UNIT 25 -----
Page: contribute/participate/roles-and-responsibilities.md
Section: Roles and responsibilities > Reviewers > Becoming a reviewer
Type: list
Context before:
To apply:
UNIT TEXT:
<<<
1. Open a pull request that adds your GitHub user name to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS) file
   in the `kubernetes/website` repository.

   Note:
   If you aren't sure where to add yourself, add yourself to `sig-docs-en-reviews`.

1. Assign the PR to one or more SIG-Docs approvers (user names listed under
   `sig-docs-{language}-owners`).
>>>
Context after:
If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[K8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.

----- UNIT 26 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Getting started > Configure the workflow
Type: paragraph
UNIT TEXT:
<<<
Next, add a GitHub label for your localization in the `kubernetes/test-infra` repository. A label lets you filter issues and pull requests for your specific language.
>>>
Context after:
For an example of adding a label, see the PR for adding the [Italian language label](https://github.com/kubernetes/test-infra/pull/11316).

----- UNIT 27 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > When to close Pull Requests
Type: list
Context before:
Close PRs where:
UNIT TEXT:
<<<
- The author hasn't signed the CLA for two weeks.

    Authors can reopen the PR after signing the CLA. This is a low-risk way to make sure nothing gets merged without a signed CLA.

- The author has not responded to comments or feedback in 2 or more weeks.
>>>
Context after:
Don't be afraid to close pull requests. Contributors can easily reopen and resume works in progress. Often a closure notice is what spurs an author to resume and finish their contribution.

----- UNIT 28 -----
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

----- UNIT 29 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers
Type: paragraph
Context before:
SIG Docs [Reviewers](/docs/contribute/participate/#reviewers) and
[Approvers](/docs/contribute/participate/#approvers) do a few extra things
when reviewing a change.
UNIT TEXT:
<<<
Every week a specific docs approver volunteers to triage
and review pull requests. This
person is the "PR Wrangler" for the week. See the
[PR Wrangler scheduler](https://github.com/kubernetes/website/wiki/PR-Wranglers) for more information. To become a PR Wrangler, attend the weekly SIG Docs meeting and volunteer. Even if you are not on the schedule for the current week, you can still review pull
requests (PRs) that are not already under active review.
>>>
Context after:
In addition to the rotation, a bot assigns reviewers and approvers
for the PR based on the owners for the affected files.

----- UNIT 30 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties
Type: paragraph
UNIT TEXT:
<<<
Each day in a week-long shift as PR Wrangler:
>>>
Context after:
- Triage and tag incoming issues daily. See [Triage and categorize issues](/docs/contribute/review/for-approvers/#triage-and-categorize-issues) for guidelines on how SIG Docs uses metadata.
- Review [open pull requests](https://github.com/kubernetes/website/pulls) for quality and adherence to the [Style](/docs/contribute/style/style-guide/) and [Content](/docs/contribute/style/content-guide/) guides.
    - Start with the smallest PRs (`size/XS`) first, and end with the largest (`size/XXL`). Review as many PRs as you can.
- Make sure PR contributors sign the [CLA](https://github.com/kubernetes/

----- UNIT 31 -----
Page: tasks/job/coarse-parallel-processing-work-queue.md
Section: Coarse Parallel Processing Using a Work Queue > Testing the message queue service
Type: code_block
Context before:
Next, we will check that we can discover the rabbitmq service:
UNIT TEXT:
<<<
```
# Note the rabbitmq-service has a DNS name, provided by Kubernetes:

root@temp-loe07:/# nslookup rabbitmq-service
Server:        10.0.0.10
Address:    10.0.0.10#53

Name:    rabbitmq-service.default.svc.cluster.local
Address: 10.0.147.152

# Your address will vary.
```
>>>
Context after:
If Kube-DNS is not setup correctly, the previous step may not work for you.
You can also find the service IP in an env var:

----- UNIT 32 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types > Support requests or code bug reports
Type: paragraph
UNIT TEXT:
<<<
Some docs issues are actually issues with the underlying code, or requests for
assistance when something, for example a tutorial, doesn't work.
For issues unrelated to docs, close the issue with the `kind/support` label and a comment
directing the requester to support venues (Slack, Stack Overflow) and, if
relevant, the repository to file an issue for bugs with features (`kubernetes/kubernetes`
is a great place to start).
>>>
Context after:
Sample response to a request for support:

----- UNIT 33 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > What's next
Type: paragraph
UNIT TEXT:
<<<
For more information about contributing to the Kubernetes documentation, see:
>>>
Context after:
- [Contributing new content](/docs/contribute/new-content/overview/)
- [Reviewing content](/docs/contribute/review/reviewing-prs)
- [Documentation style guide](/docs/contribute/style/)

----- UNIT 34 -----
Page: contribute/participate/pr-wranglers.md
Section: PR wranglers > Duties > When to close Pull Requests
Type: paragraph
Context before:
To close a pull request, leave a `/close` comment on the PR.
UNIT TEXT:
<<<
Note:

The [`fejta-bot`](https://github.com/fejta-bot) bot marks issues as stale after 90 days of inactivity. After 30 more days it marks issues as rotten and closes them. PR wranglers should close issues after 14-30 days of inactivity.
>>>

----- UNIT 35 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Handling special issue types
Type: paragraph
UNIT TEXT:
<<<
SIG Docs encounters the following types of issues often enough to document how
to handle them.
>>>

----- UNIT 36 -----
Page: contribute/participate/_index.md
Section: Participating in SIG Docs > SIG Docs teams and automation > OWNERS files and front-matter
Type: paragraph
Context before:
An OWNERS file contains a list of people who are SIG Docs reviewers and
approvers. OWNERS files can also exist in subdirectories, and can override who
can act as a reviewer or approver of files in that subdirectory and its
descendants. For more information about OWNERS files in general, see
[OWNERS](https://github.com/kubernetes/community/blob/master/contributors/guide/owners.md).
UNIT TEXT:
<<<
In addition, an individual Markdown file can list reviewers and approvers in its
front-matter, either by listing individual GitHub usernames or GitHub groups.
>>>
Context after:
The combination of OWNERS files and front-matter in Markdown files determines
the advice PR owners get from automated systems about who to ask for technical
and editorial review of their PR.

----- UNIT 37 -----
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

----- UNIT 38 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Editing the Kubernetes source code > Cherry picking your commit into a release branch
Type: paragraph
Context before:
Recall that your pull request has two commits: one for editing `types.go`
and one for the files generated by scripts. The next step is to propose a cherry pick of your first
commit into the release-1.9 branch. The idea is to cherry pick the commit that edited `types.go`, but not
the commit that has the results of running the scripts. For instructions, see
[Propose a Cherry Pick](https://git.k8s.io/community/contributors/devel/sig-release/cherry-picks.md).
UNIT TEXT:
<<<
Note:
Proposing a cherry pick requires that you have permission to set a label and a milestone in your
pull request. If you don't have those permissions, you will need to work with someone who can set the label
and milestone for you.
>>>
Context after:
When you have a pull request in place for cherry picking your one commit into the release-1.9 branch,
the next step is to run these scripts in the release-1.9 branch of your local environment.

----- UNIT 39 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Pod Name Label
Type: paragraph
UNIT TEXT:
<<<
When the StatefulSet controller creates a Pod,
it adds a label, `statefulset.kubernetes.io/pod-name`, that is set to the name of
the Pod. This label allows you to attach a Service to a specific Pod in
the StatefulSet.
>>>

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.