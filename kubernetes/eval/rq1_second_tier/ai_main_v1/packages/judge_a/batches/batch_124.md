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
{"batch": "batch_124", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_124". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: contribute/_index.md
Section: Contribute to K8s docs > Get involved with SIG Docs
Type: paragraph
Context before:
[SIG Docs](/docs/contribute/participate/) is the group of contributors who
publish and maintain Kubernetes documentation and the website. Getting
involved with SIG Docs is a great way for Kubernetes contributors (feature
development or otherwise) to have a large impact on the Kubernetes project.
UNIT TEXT:
<<<
SIG Docs communicates with different methods:
>>>
Context after:
- [Join `#sig-docs` on the Kubernetes Slack instance](https://slack.k8s.io/). Make sure to
  introduce yourself!
- [Join the `kubernetes-sig-docs` mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs),
  where broader discussions take place and official decisions are recorded.
- Join the [weekly SIG Docs video meeting](https://github.com/kubernetes/community/tree/master/sig-docs). Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar](https://calendar.google.com/calendar/embed?src=cgnt364vd8s86hr2phapfjc6uk%40group.calendar.g

----- UNIT 2 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors > Find out about upcoming features
Type: paragraph
UNIT TEXT:
<<<
To find out about upcoming features, attend the weekly SIG Release meeting (see
the [community](https://kubernetes.io/community/) page for upcoming meetings)
and monitor the release-specific documentation
in the [kubernetes/sig-release](https://github.com/kubernetes/sig-release/)
repository. Each release has a sub-directory in the [/sig-release/tree/master/releases/](https://github.com/kubernetes/sig-release/tree/master/releases)
directory. The sub-directory contains a release schedule, a draft of the release
notes, and a document listing each person on the release team.
>>>
Context after:
The release schedule contains links to all other documents, meetings,
meeting minutes, and milestones relating to the release. It also contains
information about the goals and timeline of the release, and any special
processes in place for this release. Near the bottom of the document, several
release-related terms are defined.

----- UNIT 3 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Help an existing localization
Type: paragraph
UNIT TEXT:
<<<
You can also help add or improve content to an existing localization. Join the [Slack channel](https://kubernetes.slack.com/messages/C1J0BPD2M/) for the localization, and start opening PRs to help. Please limit pull requests to a single localization since pull requests that change content in multiple localizations could be difficult to review.
>>>

----- UNIT 4 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For developers or other SIG members > PR ready for review
Type: paragraph
Context before:
Do your best to describe your feature and how to use it. If you need help structuring your documentation, ask in the `#sig-docs` slack channel.
UNIT TEXT:
<<<
When you complete your content, the documentation person assigned to your feature reviews it.
To ensure technical accuracy, the content may also require a technical review from corresponding SIG(s).
Use their suggestions to get the content to a release ready state.
>>>
Context after:
If your feature is an Alpha or Beta feature and is behind a feature gate,
make sure you add it to [Alpha/Beta Feature gates](/docs/reference/command-line-tools-reference/feature-gates/#feature-gates-for-alpha-or-beta-features)
table as part of your pull request. With new feature gates, a description of
the feature gate is also required. If your feature is GA'ed or deprecated,
make sure to move it from that table to [Feature gates for graduated or deprecated features](/docs/reference/command-line-tools-reference/feature-gates/#feature-gates-for-graduated-or-deprecated-features)
table with Alpha

----- UNIT 5 -----
Page: contribute/new-content/overview.md
Section: Contributing new content overview > Before you begin > Choose which Git branch to use
Type: paragraph
UNIT TEXT:
<<<
When opening a pull request, you need to know in advance which branch to base your work on.
>>>
Context after:
Scenario | Branch
:---------|:------------
Existing or new English language content for the current release | `master`
Content for a feature change release | The branch which corresponds to the major and minor version the feature change is in, using the pattern `dev-<version>`. For example, if a feature changes in the `v[[skew]]` release, then add documentation changes to the ``dev-[[skew]]`` branch.
Content in other languages (localizations) | Use the localization's convention. See the [Localization branching strategy](/docs/contribute/localization/#branching-strategy) for more information.

----- UNIT 6 -----
Page: tasks/administer-cluster/ip-masq-agent.md
Section: IP Masquerade Agent User Guide > Create an ip-masq-agent
Type: paragraph
Context before:
t nat -L IP-MASQ-AGENT
Chain IP-MASQ-AGENT (1 references)
target     prot opt source               destination
RETURN     all  --  anywhere             169.254.0.0/16       /* ip-masq-agent: cluster-local traffic should not be subject to MASQUERADE */ ADDRTYPE match dst-type !LOCAL
RETURN     all  --  anywhere             10.0.0.0/8           /* ip-masq-agent: cluster-local
MASQUERADE  all  --  anywhere             anywhere             /* ip-masq-agent: outbound traffic should be subject to MASQUERADE (this match must come after cluster-local CIDR matches) */ ADDRTYPE match dst-type !LOCAL
```
UNIT TEXT:
<<<
By default, the link local range (169.254.0.0/16) is also handled by the ip-masq agent, which sets up the appropriate iptables rules. To have the ip-masq-agent ignore link local, you can set *masqLinkLocal* to true in the config map.
>>>
Context after:
```
nonMasqueradeCIDRs:
  - 10.0.0.0/8
resyncInterval: 60s
masqLinkLocal: true
```

----- UNIT 7 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Create a branch
Type: list
Context before:
/master`.
  - For localized content, use the localization's conventions. For more information, see [localizing Kubernetes documentation](/docs/contribute/localization/).
  - For new features in an upcoming Kubernetes release, use the feature branch. For more information, see [documenting for a release](/docs/contribute/new-content/new-features/).
  - For long-running efforts that multiple SIG Docs contributors collaborate on,
    like content reorganization, use a specific feature branch created for that
    effort.

    If you need help choosing a branch, ask in the `#sig-docs` Slack channel.
UNIT TEXT:
<<<
2. Create a new branch based on the branch identified in step 1. This example assumes the base branch is `upstream/master`:

    ```bash
    git checkout -b <my_new_branch> upstream/master
    ```

3. Make your changes using a text editor.
>>>
Context after:
At any time, use the `git status` command to see what files you've changed.

----- UNIT 8 -----
Page: contribute/_index.md
Section: Contribute to K8s docs > Get involved with SIG Docs
Type: list
Context before:
SIG Docs communicates with different methods:
UNIT TEXT:
<<<
- [Join `#sig-docs` on the Kubernetes Slack instance](https://slack.k8s.io/). Make sure to
  introduce yourself!
- [Join the `kubernetes-sig-docs` mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs),
  where broader discussions take place and official decisions are recorded.
- Join the [weekly SIG Docs video meeting](https://github.com/kubernetes/community/tree/master/sig-docs). Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar](https://calendar.google.com/calendar/embed?src=cgnt364vd8s86hr2phapfjc6uk%40group.calendar.google.com&ctz=America/Los_Angeles). You'll need to download the [Zoom client](https://zoom.us/download) or dial in using a phone.
>>>

----- UNIT 9 -----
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

----- UNIT 10 -----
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

----- UNIT 11 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Squashing commits
Type: paragraph
Context before:
Note:
For more information, see [Git Tools - Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History), or ask in the `#sig-docs` Slack channel for help.
UNIT TEXT:
<<<
If your PR has multiple commits, you must squash them into a single commit before merging your PR. You can check the number of commits on your PR's **Commits** tab or by running the `git log` command locally.
>>>
Context after:
Note:
This topic assumes `vim` as the command line text editor.

----- UNIT 12 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Customizing reference.yml
Type: paragraph
UNIT TEXT:
<<<
Open `<web-base>/update-imported-docs/reference.yml` for editing.
Do not change the content for the `generate-command` field unless you understand
how the command is used to build the references.
You should not need to update `reference.yml`. At times, changes in the
upstream source code, may require changes to the configuration file
(for example: golang version dependencies and third-party library changes).
If you encounter build issues, contact the SIG-Docs team on the
[#sig-docs Kubernetes Slack channel](https://kubernetes.slack.com).
>>>
Context after:
Note:
The `generate-command` is an optional entry, which can be used to run a
given command or a short script to generate the docs from within a repository.

----- UNIT 13 -----
Page: setup/production-environment/tools/kubeadm/self-hosting.md
Section: Configuring your kubernetes cluster to self-host the control plane > Self-hosting the Kubernetes control plane > Caveats
Type: list
Context before:
Caution:
This feature pivots your cluster into an unsupported state, rendering kubeadm unable
to manage you cluster any longer. This includes `kubeadm upgrade`.
UNIT TEXT:
<<<
1. Self-hosting in 1.8 and later has some important limitations. In particular, a
  self-hosted cluster _cannot recover from a reboot of the control-plane node_
  without manual intervention.

1. By default, self-hosted control plane Pods rely on credentials loaded from
  [`hostPath`](/docs/concepts/storage/volumes/#hostpath)
  volumes. Except for initial creation, these credentials are not managed by
  kubeadm.

1. The self-hosted portion of the control plane does not include etcd,
  which still runs as a static Pod.
>>>

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: tutorials/configuration/configure-java-microservice/configure-java-microservice.md
Section: Externalizing config using MicroProfile, ConfigMaps and Secrets > Before you begin > Externalizing Config from Code
Type: paragraph
Context before:
lication to be assembled from collaborating, loosely-coupled beans. MicroProfile Config provides apps and microservices a standard way to obtain config properties from various sources, including the application, runtime, and environment. Based on the source's defined priority, the properties are automatically combined into a single set of properties that the application can access via an API. Together, CDI & MicroProfile will be used in the Interactive Tutorial to retrieve the externally provided properties from the Kubernetes ConfigMaps and Secrets and get injected into your application code.
UNIT TEXT:
<<<
Many open source frameworks and runtimes implement and support MicroProfile Config. Throughout the interactive tutorial, you'll be using Open Liberty, a flexible open-source Java runtime for building and running cloud-native apps and microservices. However, any MicroProfile compatible runtime could be used instead.
>>>

----- UNIT 16 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For developers or other SIG members > PR ready for review
Type: paragraph
Context before:
When ready, populate your placeholder PR with feature documentation and change
the state of the PR from draft to **ready for review**. To mark a pull request
as ready for review, navigate to the merge box and click **Ready for review**.
UNIT TEXT:
<<<
Do your best to describe your feature and how to use it. If you need help structuring your documentation, ask in the `#sig-docs` slack channel.
>>>
Context after:
When you complete your content, the documentation person assigned to your feature reviews it.
To ensure technical accuracy, the content may also require a technical review from corresponding SIG(s).
Use their suggestions to get the content to a release ready state.

----- UNIT 17 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors
Type: paragraph
UNIT TEXT:
<<<
In general, documentation contributors don't write content from scratch for a release.
Instead, they work with the SIG creating a new feature to refine the draft documentation and make it release ready.
>>>
Context after:
After you've chosen a feature to document or assist, ask about it in the `#sig-docs`
Slack channel, in a weekly SIG Docs meeting, or directly on the PR filed by the
feature SIG. If you're given the go-ahead, you can edit into the PR using one of
the techniques described in
[Commit into another person's PR](/docs/contribute/review/for-approvers/#commit-into-another-persons-pr).

----- UNIT 18 -----
Page: concepts/cluster-administration/logging.md
Section: Logging Architecture > Cluster-level logging architectures > Using a sidecar container with the logging agent > Sidecar container with a logging agent
Type: paragraph
Context before:
[[codenew file="admin/logging/fluentd-sidecar-config.yaml"]]
UNIT TEXT:
<<<
Note:
The configuration of fluentd is beyond the scope of this article. For
information about configuring fluentd, see the
[official fluentd documentation](https://docs.fluentd.org/).
>>>
Context after:
The second file describes a pod that has a sidecar container running fluentd.
The pod mounts a volume where fluentd can pick up its configuration data.

----- UNIT 19 -----
Page: contribute/style/content-guide.md
Section: Documentation Content Guide > What's allowed > More information
Type: paragraph
UNIT TEXT:
<<<
If you have questions about allowed content, join the [Kubernetes Slack](https://slack.k8s.io/) #sig-docs channel and ask!
>>>

----- UNIT 20 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
Let's take another look at the contents of the `index.html` file served by the
Pods' webservers:
UNIT TEXT:
<<<
```shell
for i in 0 1; do kubectl exec -i -t "web-$i" -- curl http://localhost/; done
```
>>>
Context after:
```
web-0
web-1
```

----- UNIT 21 -----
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

----- UNIT 22 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a New Contributor Ambassador
Type: paragraph
Context before:
- Monitoring the [#sig-docs Slack channel](https://kubernetes.slack.com) for questions from new contributors.
- Working with PR wranglers to identify good first issues for new contributors.
- Mentoring new contributors through their first few PRs to the docs repo.
- Helping new contributors create the more complex PRs they need to become Kubernetes members.
- [Sponsoring contributors](/docs/contribute/advanced/#sponsor-a-new-contributor) on their path to becoming Kubernetes members.
UNIT TEXT:
<<<
Current New Contributor Ambassadors are announced at each SIG-Docs meeting, and in the [Kubernetes #sig-docs channel](https://kubernetes.slack.com).
>>>

----- UNIT 23 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Getting started > Find community
Type: paragraph
Context before:
Let Kubernetes SIG Docs know you're interested in creating a localization! Join the [SIG Docs Slack channel](https://kubernetes.slack.com/messages/sig-docs) and the [SIG Docs Localizations Slack channel](https://kubernetes.slack.com/messages/sig-docs-localizations). Other localization teams are happy to help you get started and answer any questions you have.
UNIT TEXT:
<<<
Please also consider participating in the [SIG Docs Localization Subgroup meeting](https://github.com/kubernetes/community/tree/master/sig-docs). The mission of the SIG Docs localization subgroup is to work across the SIG Docs localization teams to collaborate on defining and documenting the processes for creating localized contribution guides. In addition, the SIG Docs localization subgroup will look for opportunities for the creation and sharing of common tools across localization teams and also serve to identify new requirements to the SIG Docs Leadership team. If you have questions about this meeting, please inquire on the [SIG Docs Localizations Slack channel](https://kubernetes.slack.com/messages/sig-docs-localizations).
>>>
Context after:
You can also create a Slack channel for your localization in the `kubernetes/community` repository. For an example of adding a Slack channel, see the PR for [adding a channel for Persian](https://github.com/kubernetes/community/pull/4980).

----- UNIT 24 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Changes using GitHub > Addressing feedback in GitHub
Type: list
Context before:
If a reviewer asks you to make changes:
UNIT TEXT:
<<<
1. Go to the **Files changed** tab.
2. Select the pencil (edit) icon on any files changed by the
pull request.
3. Make the changes requested.
4. Commit the changes.
>>>
Context after:
If you are waiting on a reviewer, reach out once every 7 days. You can also post a message in the `#sig-docs` Slack channel.

----- UNIT 25 -----
Page: contribute/review/for-approvers.md
Section: Reviewing for approvers and reviewers > Reviewing a PR
Type: paragraph
UNIT TEXT:
<<<
Kubernetes documentation follows the [Kubernetes code review process](https://github.com/kubernetes/community/blob/master/contributors/guide/owners.md#the-code-review-process).
>>>
Context after:
Everything described in [Reviewing a pull request](/docs/contribute/review/reviewing-prs) applies, but Reviewers and Approvers should also do the following:

----- UNIT 26 -----
Page: tasks/administer-cluster/nodelocaldns.md
Section: Using NodeLocal DNSCache in Kubernetes clusters > Motivation
Type: list
UNIT TEXT:
<<<
* With the current DNS architecture, it is possible that Pods with the highest DNS QPS have to reach out to a different node, if there is no local kube-dns/CoreDNS instance.
Having a local cache will help improve the latency in such scenarios.

* Skipping iptables DNAT and connection tracking will help reduce [conntrack races](https://github.com/kubernetes/kubernetes/issues/56903) and avoid UDP DNS entries filling up conntrack table.

* Connections from local caching agent to kube-dns service can be upgraded to TCP. TCP conntrack entries will be removed on connection close in contrast with UDP entries that have to timeout ([default](https://www.kernel.org/doc/Documentation/networking/nf_conntrack-sysctl.txt) `nf_conntrack_udp_timeout` is 30 seconds)

* Upgrading DNS queries from UDP to TCP would reduce tail latency attributed to dropped UDP packets and DNS timeouts usually up to 30s (3 retries + 10s timeout). Since the nodelocal cache listens for UDP DNS queries, applications don't need to be changed.

* Metrics & visibility into dns requests at a node level.

* Negative caching can be re-enabled, thereby reducing number of queries to kube-dns service.
>>>

----- UNIT 27 -----
Page: contribute/style/style-guide.md
Section: Documentation Style Guide > What's next
Type: list
UNIT TEXT:
<<<
* Learn about [writing a new topic](/docs/contribute/style/write-new-topic/).
* Learn about [using page templates](/docs/contribute/style/page-content-types/).
* Learn about [creating a pull request](/docs/contribute/new-content/open-a-pr/).
>>>

----- UNIT 28 -----
Page: concepts/workloads/pods/init-containers.md
Section: Init Containers > Detailed behavior > Resources
Type: list
Context before:
Given the ordering and execution for init containers, the following rules
for resource usage apply:
UNIT TEXT:
<<<
* The highest of any particular resource request or limit defined on all init
  containers is the *effective init request/limit*
* The Pod's *effective request/limit* for a resource is the higher of:
  * the sum of all app containers request/limit for a resource
  * the effective init request/limit for a resource
* Scheduling is done based on effective requests/limits, which means
  init containers can reserve resources for initialization that are not used
  during the life of the Pod.
* The QoS (quality of service) tier of the Pod's *effective QoS tier* is the
  QoS tier for init containers and app containers alike.
>>>
Context after:
Quota and limits are applied based on the effective Pod request and
limit.

----- UNIT 29 -----
Page: contribute/style/style-guide.md
Section: Documentation Style Guide > Markdown elements > Headings
Type: table
Context before:
People accessing this documentation may use a screen reader or other assistive technology (AT). [Screen readers](https://en.wikipedia.org/wiki/Screen_reader) are linear output devices, they output items on a page one at a time. If there is a lot of content on a page, you can use headings to give the page an internal structure. A good page structure helps all readers to easily navigate the page or filter topics of interest.
UNIT TEXT:
<<<
Do | Don't
:--| :-----
Update the title in the front matter of the page or blog post. | Use first level heading, as Hugo automatically converts the title in the front matter of the page into a first-level heading.
Use ordered headings to provide a meaningful high-level outline of your content. | Use headings level 4 through 6, unless it is absolutely necessary. If your content is that detailed, it may need to be broken into separate articles.
Use pound or hash signs (`#`) for non-blog post content. | Use underlines (`---` or `===`) to designate first-level headings.
Use sentence case for headings. For example, **Extend kubectl with plugins** | Use title case for headings. For example, **Extend Kubectl With Plugins**
>>>

----- UNIT 30 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors > Feature tracking sheet
Type: paragraph
UNIT TEXT:
<<<
The feature tracking sheet [for a given Kubernetes release](https://github.com/kubernetes/sig-release/tree/master/releases)
lists each feature that is planned for a release.
Each line item includes the name of the feature, a link to the feature's main
GitHub issue, its stability level (Alpha, Beta, or Stable), the SIG and
individual responsible for implementing it, whether it
needs docs, a draft release note for the feature, and whether it has been
merged. Keep the following in mind:
>>>
Context after:
- Beta and Stable features are generally a higher documentation priority than
  Alpha features.
- It's hard to test (and therefore to document) a feature that hasn't been merged,
  or is at least considered feature-complete in its PR.
- Determining whether a feature needs documentation is a manual process and
  just because a feature is not marked as needing docs doesn't mean it doesn't
  need them.

----- UNIT 31 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > What's next > Feedback
Type: list
UNIT TEXT:
<<<
* For bugs, visit the [kubeadm GitHub issue tracker](https://github.com/kubernetes/kubeadm/issues)
* For support, visit the
  [#kubeadm](https://kubernetes.slack.com/messages/kubeadm/) Slack channel
* General SIG Cluster Lifecycle development Slack channel:
  [#sig-cluster-lifecycle](https://kubernetes.slack.com/messages/sig-cluster-lifecycle/)
* SIG Cluster Lifecycle [SIG information](https://github.com/kubernetes/community/tree/master/sig-cluster-lifecycle#readme)
* SIG Cluster Lifecycle mailing list:
  [kubernetes-sig-cluster-lifecycle](https://groups.google.com/forum/#!forum/kubernetes-sig-cluster-lifecycle)
>>>

----- UNIT 32 -----
Page: tasks/administer-cluster/network-policy-provider/cilium-network-policy.md
Section: Use Cilium for NetworkPolicy > What's next
Type: paragraph
UNIT TEXT:
<<<
Once your cluster is running, you can follow the
[Declare Network Policy](/docs/tasks/administer-cluster/declare-network-policy/)
to try out Kubernetes NetworkPolicy with Cilium.
Have fun, and if you have questions, contact us using the
[Cilium Slack Channel](https://cilium.herokuapp.com/).
>>>

----- UNIT 33 -----
Page: contribute/style/content-guide.md
Section: Documentation Content Guide > What's allowed > Dual sourced content
Type: paragraph
Context before:
Dual-sourced content requires double the effort (or more!) to maintain
and grows stale more quickly.
UNIT TEXT:
<<<
Note:

If you're a maintainer for a Kubernetes project and need help hosting your own docs,
ask for help in [#sig-docs on Kubernetes Slack](https://kubernetes.slack.com/messages/C1J0BPD2M/).
>>>

----- UNIT 34 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > scaleIO (deprecated)
Type: paragraph
UNIT TEXT:
<<<
ScaleIO is a software-based storage platform that uses existing hardware to
create clusters of scalable shared block networked storage. The `scaleIO` volume
plugin allows deployed pods to access existing ScaleIO
volumes. For information about dynamically provisioning new volumes for
persistent volume claims, see
[ScaleIO persistent volumes](/docs/concepts/storage/persistent-volumes/#scaleio).
>>>
Context after:
Note:
You must have an existing ScaleIO cluster already setup and
running with the volumes created before you can use them.

----- UNIT 35 -----
Page: contribute/new-content/overview.md
Section: Contributing new content overview > Before you begin > Choose which Git branch to use
Type: table
Context before:
When opening a pull request, you need to know in advance which branch to base your work on.
UNIT TEXT:
<<<
Scenario | Branch
:---------|:------------
Existing or new English language content for the current release | `master`
Content for a feature change release | The branch which corresponds to the major and minor version the feature change is in, using the pattern `dev-<version>`. For example, if a feature changes in the `v[[skew]]` release, then add documentation changes to the ``dev-[[skew]]`` branch.
Content in other languages (localizations) | Use the localization's convention. See the [Localization branching strategy](/docs/contribute/localization/#branching-strategy) for more information.
>>>
Context after:
If you're still not sure which branch to choose, ask in `#sig-docs` on Slack.

----- UNIT 36 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Addressing feedback locally > Merge conflicts and rebasing
Type: paragraph
UNIT TEXT:
<<<
Note:
For more information, see [Git Branching - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#_basic_merge_conflicts), [Advanced Merging](https://git-scm.com/book/en/v2/Git-Tools-Advanced-Merging), or ask in the `#sig-docs` Slack channel for help.
>>>
Context after:
If another contributor commits changes to the same file in another PR, it can create a merge conflict. You must resolve all merge conflicts in your PR.

----- UNIT 37 -----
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

----- UNIT 38 -----
Page: tasks/access-application-cluster/access-cluster.md
Section: Accessing Clusters > So Many Proxies
Type: paragraph
Context before:
 provides load balancing
    - is just used to reach services

1. A Proxy/Load-balancer in front of apiserver(s):

    - existence and implementation varies from cluster to cluster (e.g. nginx)
    - sits between all clients and one or more apiservers
    - acts as load balancer if there are several apiservers.

1. Cloud Load Balancers on external services:

    - are provided by some cloud providers (e.g. AWS ELB, Google Cloud Load Balancer)
    - are created automatically when the Kubernetes service has type `LoadBalancer`
    - use UDP/TCP only
    - implementation varies by cloud provider.
UNIT TEXT:
<<<
Kubernetes users will typically not need to worry about anything other than the first two types. The cluster admin
will typically ensure that the latter types are setup correctly.
>>>

----- UNIT 39 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Create a branch
Type: list
Context before:
1. Decide which branch base to your work on:
UNIT TEXT:
<<<
- For improvements to existing content, use `upstream/master`.
  - For new content about existing features, use `upstream/master`.
  - For localized content, use the localization's conventions. For more information, see [localizing Kubernetes documentation](/docs/contribute/localization/).
  - For new features in an upcoming Kubernetes release, use the feature branch. For more information, see [documenting for a release](/docs/contribute/new-content/new-features/).
  - For long-running efforts that multiple SIG Docs contributors collaborate on,
    like content reorganization, use a specific feature branch created for that
    effort.

    If you need help choosing a branch, ask in the `#sig-docs` Slack channel.
>>>
Context after:
2. Create a new branch based on the branch identified in step 1. This example assumes the base branch is `upstream/master`:

    ```bash
    git checkout -b <my_new_branch> upstream/master
    ```

3. Make your changes using a text editor.

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.