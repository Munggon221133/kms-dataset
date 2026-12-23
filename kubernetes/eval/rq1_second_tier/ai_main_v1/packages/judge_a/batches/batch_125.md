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
{"batch": "batch_125", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_125". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The Kubernetes Slack channel for docs questions is #sig-docs.
Old value: #sig-docs
New value: #docs-help

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -80,3 +80,3 @@
 
-If you are waiting on a reviewer, reach out once every 7 days. You can also post a message in the `#sig-docs` Slack channel.
+If you are waiting on a reviewer, reach out once every 7 days. You can also post a message in the `#docs-help` Slack channel. Starting with Kubernetes v1.21, `#docs-help` replaces `#sig-docs` as the Slack channel for docs questions; `#sig-docs` is no longer used for this purpose.
 
@@ -154,3 +154,3 @@
 
-    If you need help choosing a branch, ask in the `#sig-docs` Slack channel.
+    If you need help choosing a branch, ask in the `#docs-help` Slack channel.
 
@@ -354,3 +354,3 @@
 {{< note >}}
-For more information, see [Git Branching - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#_basic_merge_conflicts), [Advanced Merging](https://git-scm.com/book/en/v2/Git-Tools-Advanced-Merging), or ask in the `#sig-docs` Slack channel for help.
+For more information, see [Git Branching - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#_basic_merge_conflicts), [Advanced Merging](https://git-scm.com/book/en/v2/Git-Tools-Advanced-Merging), or ask in the `#docs-help` Slack channel for help.
 {{< /note >}}
@@ -420,3 +420,3 @@
 {{< note >}}
-For more information, see [Git Tools - Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History), or ask in the `#sig-docs` Slack channel for help.
+For more information, see [Git Tools - Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History), or ask in the `#docs-help` Slack channel for help.
 {{< /note >}}
~~~~

----- UNIT 1 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Getting started > Find community
Type: paragraph
Context before:
ig-docs). The mission of the SIG Docs localization subgroup is to work across the SIG Docs localization teams to collaborate on defining and documenting the processes for creating localized contribution guides. In addition, the SIG Docs localization subgroup will look for opportunities for the creation and sharing of common tools across localization teams and also serve to identify new requirements to the SIG Docs Leadership team. If you have questions about this meeting, please inquire on the [SIG Docs Localizations Slack channel](https://kubernetes.slack.com/messages/sig-docs-localizations).
UNIT TEXT:
<<<
You can also create a Slack channel for your localization in the `kubernetes/community` repository. For an example of adding a Slack channel, see the PR for [adding a channel for Persian](https://github.com/kubernetes/community/pull/4980).
>>>

----- UNIT 2 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Addressing feedback locally > Merge conflicts and rebasing
Type: paragraph
Context before:
Note:
For more information, see [Git Branching - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#_basic_merge_conflicts), [Advanced Merging](https://git-scm.com/book/en/v2/Git-Tools-Advanced-Merging), or ask in the `#sig-docs` Slack channel for help.
UNIT TEXT:
<<<
If another contributor commits changes to the same file in another PR, it can create a merge conflict. You must resolve all merge conflicts in your PR.
>>>
Context after:
1. Update your fork and rebase your local branch:

    ```bash
    git fetch origin
    git rebase origin/<your-branch-name>
    ```

    Then force-push the changes to your fork:

    ```bash
    git push --force-with-lease origin <your-branch-name>
    ```

2. Fetch changes from `kubernetes/website`'s `upstream/master` and rebase your branch:

    ```bash
    git fetch upstream
    git rebase upstream/master
    ```

3. Inspect the results of the rebase:

    ```bash
    git status
    ```

----- UNIT 3 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
>>>

----- UNIT 4 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a New Contributor Ambassador
Type: list
Context before:
Responsibilities for New Contributor Ambassadors include:
UNIT TEXT:
<<<
- Monitoring the [#sig-docs Slack channel](https://kubernetes.slack.com) for questions from new contributors.
- Working with PR wranglers to identify good first issues for new contributors.
- Mentoring new contributors through their first few PRs to the docs repo.
- Helping new contributors create the more complex PRs they need to become Kubernetes members.
- [Sponsoring contributors](/docs/contribute/advanced/#sponsor-a-new-contributor) on their path to becoming Kubernetes members.
>>>
Context after:
Current New Contributor Ambassadors are announced at each SIG-Docs meeting, and in the [Kubernetes #sig-docs channel](https://kubernetes.slack.com).

----- UNIT 5 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Create a branch
Type: paragraph
Context before:
2. Create a new branch based on the branch identified in step 1. This example assumes the base branch is `upstream/master`:

    ```bash
    git checkout -b <my_new_branch> upstream/master
    ```

3. Make your changes using a text editor.
UNIT TEXT:
<<<
At any time, use the `git status` command to see what files you've changed.
>>>

----- UNIT 6 -----
Page: contribute/style/content-guide.md
Section: Documentation Content Guide
Type: paragraph
Context before:
This page contains guidelines for Kubernetes documentation.
UNIT TEXT:
<<<
If you have questions about what's allowed, join the #sig-docs channel in
[Kubernetes Slack](https://slack.k8s.io/) and ask!
>>>
Context after:
You can register for Kubernetes Slack at https://slack.k8s.io/.

----- UNIT 7 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For developers or other SIG members > Open a placeholder PR
Type: paragraph
Context before:
 draft pull request, use the
Create Pull Request drop-down and select **Create Draft Pull Request**,
then click **Draft Pull Request**.
2. Edit the pull request description to include links to [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
PR(s) and [kubernetes/enhancements](https://github.com/kubernetes/enhancements) issue(s).
3. Leave a comment on the related [kubernetes/enhancements](https://github.com/kubernetes/enhancements)
issue with a link to the PR to notify the docs person managing this release that
the feature docs are coming and should be tracked for the release.
UNIT TEXT:
<<<
If your feature does not need
any documentation changes, make sure the sig-release team knows this, by
mentioning it in the `#sig-release` Slack channel. If the feature does need
documentation but the PR is not created, the feature may be removed from the
milestone.
>>>

----- UNIT 8 -----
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

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: contribute/style/hugo-shortcodes/index.md
Section: Custom Hugo Shortcodes > What's next
Type: list
UNIT TEXT:
<<<
* Learn about [Hugo](https://gohugo.io/).
* Learn about [writing a new topic](/docs/contribute/style/write-new-topic/).
* Learn about [page content types](/docs/contribute/style/page-content-types/).
* Learn about [opening a pull request](/docs/contribute/new-content/open-a-pr/).
* Learn about [advanced contributing](/docs/contribute/advanced/).
>>>

----- UNIT 11 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Changes using GitHub > Addressing feedback in GitHub
Type: paragraph
Context before:
1. Go to the **Files changed** tab.
2. Select the pencil (edit) icon on any files changed by the
pull request.
3. Make the changes requested.
4. Commit the changes.
UNIT TEXT:
<<<
If you are waiting on a reviewer, reach out once every 7 days. You can also post a message in the `#sig-docs` Slack channel.
>>>
Context after:
When your review is complete, a reviewer merges your PR and your changes go live a few minutes later.

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: contribute/new-content/overview.md
Section: Contributing new content overview > Before you begin > Choose which Git branch to use
Type: paragraph
Context before:
If you're still not sure which branch to choose, ask in `#sig-docs` on Slack.
UNIT TEXT:
<<<
Note:
If you already submitted your pull request and you know that the base branch
was wrong, you (and only you, the submitter) can change it.
>>>

----- UNIT 14 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: paragraph
Context before:
[[codenew file="pods/pod-configmap-volume-specific-key.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume-specific-key.yaml
```

----- UNIT 15 -----
Page: contribute/advanced.md
Section: Advanced contributing > Propose improvements
Type: paragraph
Context before:
 requests, or other aspects of the documentation. For maximum transparency,
these types of proposals need to be discussed in a SIG Docs meeting or on the
[kubernetes-sig-docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).
In addition, it can really help to have some context about the way things
currently work and why past decisions have been made before proposing sweeping
changes. The quickest way to get answers to questions about how the documentation
currently works is to ask in the `#sig-docs` Slack channel on
[kubernetes.slack.com](https://kubernetes.slack.com)
UNIT TEXT:
<<<
After the discussion has taken place and the SIG is in agreement about the desired
outcome, you can work on the proposed changes in the way that is the most
appropriate. For instance, an update to the style guide or the website's
functionality might involve opening a pull request, while a change related to
documentation testing might involve working with sig-testing.
>>>

----- UNIT 16 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors > Find out about upcoming features
Type: paragraph
Context before:
The release team document lists who is responsible for each release role. If
it's not clear who to talk to about a specific feature or question you have,
either attend the release meeting to ask your question, or contact the release
lead so that they can redirect you.
UNIT TEXT:
<<<
The release notes draft is a good place to find out about
specific features, changes, deprecations, and more about the release. The
content is not finalized until late in the release cycle, so use caution.
>>>

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Minimum required content > Add a localized README file
Type: paragraph
Context before:
- A point of contact for the localization project
- Any information specific to the localization
UNIT TEXT:
<<<
After you create the localized README, add a link to the file from the main English `README.md`, and include contact information in English. You can provide a GitHub ID, email address, [Slack channel](https://slack.com/), or other method of contact. You must also provide a link to your localized Community Code of Conduct.
>>>

----- UNIT 19 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For developers or other SIG members
Type: paragraph
Context before:
This section is information for members of other Kubernetes SIGs documenting new features
for a release.
UNIT TEXT:
<<<
If you are a member of a SIG developing a new feature for Kubernetes, you need
to work with SIG Docs to be sure your feature is documented in time for the
release. Check the
[feature tracking spreadsheet](https://github.com/kubernetes/sig-release/tree/master/releases)
or check in the `#sig-release` Kubernetes Slack channel to verify scheduling details and
deadlines.
>>>

----- UNIT 20 -----
Page: contribute/style/content-guide.md
Section: Documentation Content Guide
Type: paragraph
Context before:
If you have questions about what's allowed, join the #sig-docs channel in
[Kubernetes Slack](https://slack.k8s.io/) and ask!
UNIT TEXT:
<<<
You can register for Kubernetes Slack at https://slack.k8s.io/.
>>>
Context after:
For information on creating new content for the Kubernetes
docs, follow the [style guide](/docs/contribute/style/style-guide).

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-gmsa.md
Section: Configure GMSA for Windows Pods and containers
Type: paragraph
Context before:
This page shows how to configure [Group Managed Service Accounts](https://docs.microsoft.com/en-us/windows-server/security/group-managed-service-accounts/group-managed-service-accounts-overview) (GMSA) for Pods and containers that will run on Windows nodes. Group Managed Service Accounts are a specific type of Active Directory account that provides automatic password management, simplified service principal name (SPN) management, and the ability to delegate the management to other administrators across multiple servers.
UNIT TEXT:
<<<
In Kubernetes, GMSA credential specs are configured at a Kubernetes cluster-wide scope as Custom Resources. Windows Pods, as well as individual containers within a Pod, can be configured to use a GMSA for domain based functions (e.g. Kerberos authentication) when interacting with other Windows services. As of v1.16, the Docker runtime supports GMSA for Windows workloads.
>>>

----- UNIT 22 -----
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

----- UNIT 23 -----
Page: setup/production-environment/windows/intro-windows-in-kubernetes.md
Section: Intro to Windows support in Kubernetes > Getting Help and Troubleshooting > Further investigation
Type: list
Context before:
If these steps don't resolve your problem, you can get help running Windows containers on Windows nodes in Kubernetes through:
UNIT TEXT:
<<<
* StackOverflow [Windows Server Container](https://stackoverflow.com/questions/tagged/windows-server-container) topic
* Kubernetes Official Forum [discuss.kubernetes.io](https://discuss.kubernetes.io/)
* Kubernetes Slack [#SIG-Windows Channel](https://kubernetes.slack.com/messages/sig-windows)
>>>

----- UNIT 24 -----
Page: tasks/debug-application-cluster/troubleshooting.md
Section: Troubleshooting > Help! My question isn't covered! I need help now! > Slack
Type: paragraph
UNIT TEXT:
<<<
Many people from the Kubernetes community hang out on Kubernetes Slack in the `#kubernetes-users` channel.
Slack requires registration; you can [request an invitation](https://slack.kubernetes.io),
and registration is open to everyone). Feel free to come and ask any and all questions.
Once registered, access the [Kubernetes organisation in Slack](https://kubernetes.slack.com)
via your web browser or via Slack's own dedicated app.
>>>
Context after:
Once you are registered, browse the growing list of channels for various subjects of
interest. For example, people new to Kubernetes may also want to join the
[`#kubernetes-novice`](https://kubernetes.slack.com/messages/kubernetes-novice) channel. As another example, developers should join the
[`#kubernetes-dev`](https://kubernetes.slack.com/messages/kubernetes-dev) channel.

----- UNIT 25 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Create a branch
Type: list
UNIT TEXT:
<<<
1. Decide which branch base to your work on:
>>>
Context after:
- For improvements to existing content, use `upstream/master`.
  - For new content about existing features, use `upstream/master`.
  - For localized content, use the localization's conventions. For more information, see [localizing Kubernetes documentation](/docs/contribute/localization/).
  - For new features in an upcoming Kubernetes release, use the feature branch. For more information, see [documenting for a release](/docs/contribute/new-content/new-features/).
  - For long-running efforts that multiple SIG Docs contributors collaborate on,
    like content reorganization, use a specific f

----- UNIT 26 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors > Find out about upcoming features
Type: paragraph
Context before:
The release schedule contains links to all other documents, meetings,
meeting minutes, and milestones relating to the release. It also contains
information about the goals and timeline of the release, and any special
processes in place for this release. Near the bottom of the document, several
release-related terms are defined.
UNIT TEXT:
<<<
This document also contains a link to the **Feature tracking sheet**, which is
the official way to find out about all new features scheduled to go into the
release.
>>>
Context after:
The release team document lists who is responsible for each release role. If
it's not clear who to talk to about a specific feature or question you have,
either attend the release meeting to ask your question, or contact the release
lead so that they can redirect you.

----- UNIT 27 -----
Page: contribute/advanced.md
Section: Advanced contributing > Sponsor a new contributor
Type: paragraph
Context before:
After a new contributor has successfully submitted 5 substantive pull requests
to one or more Kubernetes repositories, they are eligible to apply for
[membership](/docs/contribute/participate/roles-and-responsibilities/#members)
in the Kubernetes organization. The contributor's membership needs to be
backed by two sponsors who are already reviewers.
UNIT TEXT:
<<<
New docs contributors can request sponsors by asking in the #sig-docs channel
on the [Kubernetes Slack instance](https://kubernetes.slack.com) or on the
[SIG Docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).
If you feel confident about the applicant's work, you volunteer to sponsor them.
When they submit their membership application, reply to the application with a
"+1" and include details about why you think the applicant is a good fit for
membership in the Kubernetes organization.
>>>

----- UNIT 28 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Pod lifetime
Type: paragraph
Context before:
A given Pod (as defined by a UID) is never "rescheduled" to a different node; instead,
that Pod can be replaced by a new, near-identical Pod, with even the same name if
desired, but with a different UID.
UNIT TEXT:
<<<
When something is said to have the same lifetime as a Pod, such as a
volume,
that means that the thing exists as long as that specific Pod (with that exact UID)
exists. If that Pod is deleted for any reason, and even if an identical replacement
is created, the related thing (a volume, in this example) is also destroyed and
created anew.
>>>
Context after:
[[figure src="/images/docs/pod.svg" title="Pod diagram" width="50%"]]

----- UNIT 29 -----
Page: contribute/_index.md
Section: Contribute to K8s docs > Your first contribution
Type: list
UNIT TEXT:
<<<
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
>>>

----- UNIT 30 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Getting started > Open a pull request
Type: paragraph
UNIT TEXT:
<<<
Next, [open a pull request](/docs/contribute/new-content/open-a-pr/#open-a-pr) (PR) to add a localization to the `kubernetes/website` repository.
>>>
Context after:
The PR must include all of the [minimum required content](#minimum-required-content) before it can be approved.

----- UNIT 31 -----
Page: contribute/advanced.md
Section: Advanced contributing > Propose improvements
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [members](/docs/contribute/participate/roles-and-responsibilities/#members)
can propose improvements.
>>>
Context after:
After you've been contributing to the Kubernetes documentation for a while, you
may have ideas for improving the [Style Guide](/docs/contribute/style/style-guide/)
, the [Content Guide](/docs/contribute/style/content-guide/), the toolchain used to build
the documentation, the website style, the processes for reviewing and merging
pull requests, or other aspects of the documentation. For maximum transparency,
these types of proposals need to be discussed in a SIG Docs meeting or on the
[kubernetes-sig-docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).
In addition, 

----- UNIT 32 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Changes using GitHub > Addressing feedback in GitHub
Type: paragraph
Context before:
If you are waiting on a reviewer, reach out once every 7 days. You can also post a message in the `#sig-docs` Slack channel.
UNIT TEXT:
<<<
When your review is complete, a reviewer merges your PR and your changes go live a few minutes later.
>>>

----- UNIT 33 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Getting started > Fork and clone the repo
Type: paragraph
UNIT TEXT:
<<<
First, [create your own fork](/docs/contribute/new-content/open-a-pr/#fork-the-repo) of the [kubernetes/website](https://github.com/kubernetes/website) repository.
>>>
Context after:
Then, clone your fork and `cd` into it:

----- UNIT 34 -----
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

----- UNIT 35 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors > Find out about upcoming features
Type: paragraph
Context before:
To find out about upcoming features, attend the weekly SIG Release meeting (see
the [community](https://kubernetes.io/community/) page for upcoming meetings)
and monitor the release-specific documentation
in the [kubernetes/sig-release](https://github.com/kubernetes/sig-release/)
repository. Each release has a sub-directory in the [/sig-release/tree/master/releases/](https://github.com/kubernetes/sig-release/tree/master/releases)
directory. The sub-directory contains a release schedule, a draft of the release
notes, and a document listing each person on the release team.
UNIT TEXT:
<<<
The release schedule contains links to all other documents, meetings,
meeting minutes, and milestones relating to the release. It also contains
information about the goals and timeline of the release, and any special
processes in place for this release. Near the bottom of the document, several
release-related terms are defined.
>>>
Context after:
This document also contains a link to the **Feature tracking sheet**, which is
the official way to find out about all new features scheduled to go into the
release.

----- UNIT 36 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors > Find out about upcoming features
Type: paragraph
Context before:
This document also contains a link to the **Feature tracking sheet**, which is
the official way to find out about all new features scheduled to go into the
release.
UNIT TEXT:
<<<
The release team document lists who is responsible for each release role. If
it's not clear who to talk to about a specific feature or question you have,
either attend the release meeting to ask your question, or contact the release
lead so that they can redirect you.
>>>
Context after:
The release notes draft is a good place to find out about
specific features, changes, deprecations, and more about the release. The
content is not finalized until late in the release cycle, so use caution.

----- UNIT 37 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors
Type: paragraph
Context before:
In general, documentation contributors don't write content from scratch for a release.
Instead, they work with the SIG creating a new feature to refine the draft documentation and make it release ready.
UNIT TEXT:
<<<
After you've chosen a feature to document or assist, ask about it in the `#sig-docs`
Slack channel, in a weekly SIG Docs meeting, or directly on the PR filed by the
feature SIG. If you're given the go-ahead, you can edit into the PR using one of
the techniques described in
[Commit into another person's PR](/docs/contribute/review/for-approvers/#commit-into-another-persons-pr).
>>>

----- UNIT 38 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Squashing commits
Type: paragraph
UNIT TEXT:
<<<
Note:
For more information, see [Git Tools - Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History), or ask in the `#sig-docs` Slack channel for help.
>>>
Context after:
If your PR has multiple commits, you must squash them into a single commit before merging your PR. You can check the number of commits on your PR's **Commits** tab or by running the `git log` command locally.

----- UNIT 39 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release
Type: paragraph
UNIT TEXT:
<<<
Each major Kubernetes release introduces new features that require documentation. New releases also bring updates to existing features and documentation (such as upgrading a feature from alpha to beta).
>>>
Context after:
Generally, the SIG responsible for a feature submits draft documentation of the
feature as a pull request to the appropriate development branch of the
`kubernetes/website` repository, and someone on the SIG Docs team provides
editorial feedback or edits the draft directly. This section covers the branching
conventions and process used during a release by both groups.

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.