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
You will label 37 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 37 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_218", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_218". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Responsibilities
Type: list
Context before:
Responsibilities include:
UNIT TEXT:
<<<
- Keep SIG Docs focused on maximizing developer happiness through excellent documentation
- Exemplify the [community code of conduct](https://github.com/cncf/foundation/blob/master/code-of-conduct.md) and hold SIG members accountable to it
- Learn and set best practices for the SIG by updating contribution guidelines
- Schedule and run SIG meetings: weekly status updates, quarterly retro/planning sessions, and others as needed
- Schedule and run doc sprints at KubeCon events and other conferences
- Recruit for and advocate on behalf of SIG Docs with the CNCF and its platinum partners, including Google, Oracle, Azure, IBM, and Huawei
- Keep the SIG running smoothly
>>>

----- UNIT 2 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: list
Context before:
**Assign action items clearly and accurately**:
UNIT TEXT:
<<<
- Record the action item, who is assigned to it, and the expected completion date
>>>
Context after:
**Moderate as needed**:

----- UNIT 3 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a New Contributor Ambassador
Type: paragraph
Context before:
New Contributor Ambassadors welcome new contributors to SIG-Docs,
suggest PRs to new contributors, and mentor new contributors through their first
few PR submissions.
UNIT TEXT:
<<<
Responsibilities for New Contributor Ambassadors include:
>>>
Context after:
- Monitoring the [#sig-docs Slack channel](https://kubernetes.slack.com) for questions from new contributors.
- Working with PR wranglers to identify good first issues for new contributors.
- Mentoring new contributors through their first few PRs to the docs repo.
- Helping new contributors create the more complex PRs they need to become Kubernetes members.
- [Sponsoring contributors](/docs/contribute/advanced/#sponsor-a-new-contributor) on their path to becoming Kubernetes members.

----- UNIT 4 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: list
Context before:
**Uphold the [community code of conduct](https://github.com/cncf/foundation/blob/master/code-of-conduct.md)**:
UNIT TEXT:
<<<
- Hold respectful, inclusive discussions with respectful, inclusive language.
>>>
Context after:
**Set a clear agenda**:

----- UNIT 5 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: list
Context before:
**Moderate as needed**:
UNIT TEXT:
<<<
- If discussion strays from the agenda, refocus participants on the current topic
- Make room for different discussion styles while keeping the discussion focused and honoring folks' time
>>>
Context after:
**Honor folks' time**:

----- UNIT 6 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a New Contributor Ambassador
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers)
can serve as New Contributor Ambassadors.
>>>
Context after:
New Contributor Ambassadors welcome new contributors to SIG-Docs,
suggest PRs to new contributors, and mentor new contributors through their first
few PR submissions.

----- UNIT 7 -----
Page: contribute/advanced.md
Section: Advanced contributing > Coordinate docs for a Kubernetes release
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers)
can coordinate docs for a Kubernetes release.
>>>
Context after:
Each Kubernetes release is coordinated by a team of people participating in the
sig-release Special Interest Group (SIG). Others on the release team for a given
release include an overall release lead, as well as representatives from
sig-testing and others. To find out more about Kubernetes release processes,
refer to
[https://github.com/kubernetes/sig-release](https://github.com/kubernetes/sig-release).

----- UNIT 8 -----
Page: contribute/advanced.md
Section: Advanced contributing
Type: paragraph
UNIT TEXT:
<<<
This page assumes that you understand how to
[contribute to new content](/docs/contribute/new-content/overview) and
[review others' work](/docs/contribute/review/reviewing-prs/), and are ready
to learn about more ways to contribute. You need to use the Git command line
client and other tools for some of these tasks.
>>>

----- UNIT 9 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
- Set a clear agenda of topics
- Publish the agenda in advance
UNIT TEXT:
<<<
For weekly meetings, copypaste the previous week's notes into the "Past meetings" section of the notes
>>>
Context after:
**Collaborate on accurate notes**:

----- UNIT 10 -----
Page: contribute/advanced.md
Section: Advanced contributing > Coordinate docs for a Kubernetes release
Type: paragraph
Context before:
Each Kubernetes release is coordinated by a team of people participating in the
sig-release Special Interest Group (SIG). Others on the release team for a given
release include an overall release lead, as well as representatives from
sig-testing and others. To find out more about Kubernetes release processes,
refer to
[https://github.com/kubernetes/sig-release](https://github.com/kubernetes/sig-release).
UNIT TEXT:
<<<
The SIG Docs representative for a given release coordinates the following tasks:
>>>
Context after:
- Monitor the feature-tracking spreadsheet for new or changed features with an
  impact on documentation. If documentation for a given feature won't be ready
  for the release, the feature may not be allowed to go into the release.
- Attend sig-release meetings regularly and give updates on the status of the
  docs for the release.
- Review and copyedit feature documentation drafted by the SIG responsible for
  implementing the feature.
- Merge release-related pull requests and maintain the Git feature branch for
  the release.
- Mentor other SIG Docs contributors who want to learn how to do t

----- UNIT 11 -----
Page: contribute/advanced.md
Section: Advanced contributing > Sponsor a new contributor
Type: paragraph
Context before:
SIG Docs [reviewers](/docs/contribute/participate/roles-and-responsibilities/#reviewers)
can sponsor new contributors.
UNIT TEXT:
<<<
After a new contributor has successfully submitted 5 substantive pull requests
to one or more Kubernetes repositories, they are eligible to apply for
[membership](/docs/contribute/participate/roles-and-responsibilities/#members)
in the Kubernetes organization. The contributor's membership needs to be
backed by two sponsors who are already reviewers.
>>>
Context after:
New docs contributors can request sponsors by asking in the #sig-docs channel
on the [Kubernetes Slack instance](https://kubernetes.slack.com) or on the
[SIG Docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).
If you feel confident about the applicant's work, you volunteer to sponsor them.
When they submit their membership application, reply to the application with a
"+1" and include details about why you think the applicant is a good fit for
membership in the Kubernetes organization.

----- UNIT 12 -----
Page: contribute/advanced.md
Section: Advanced contributing > Coordinate docs for a Kubernetes release
Type: paragraph
Context before:
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers)
can coordinate docs for a Kubernetes release.
UNIT TEXT:
<<<
Each Kubernetes release is coordinated by a team of people participating in the
sig-release Special Interest Group (SIG). Others on the release team for a given
release include an overall release lead, as well as representatives from
sig-testing and others. To find out more about Kubernetes release processes,
refer to
[https://github.com/kubernetes/sig-release](https://github.com/kubernetes/sig-release).
>>>
Context after:
The SIG Docs representative for a given release coordinates the following tasks:

----- UNIT 13 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a New Contributor Ambassador
Type: paragraph
Context before:
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers)
can serve as New Contributor Ambassadors.
UNIT TEXT:
<<<
New Contributor Ambassadors welcome new contributors to SIG-Docs,
suggest PRs to new contributors, and mentor new contributors through their first
few PR submissions.
>>>
Context after:
Responsibilities for New Contributor Ambassadors include:

----- UNIT 14 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: list
Context before:
**Set a clear agenda**:
UNIT TEXT:
<<<
- Set a clear agenda of topics
- Publish the agenda in advance
>>>
Context after:
For weekly meetings, copypaste the previous week's notes into the "Past meetings" section of the notes

----- UNIT 15 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Recording meetings on Zoom
Type: paragraph
Context before:
When you're ready to start the recording, click Record to Cloud.
UNIT TEXT:
<<<
When you're ready to stop recording, click Stop.
>>>
Context after:
The video uploads automatically to YouTube.

----- UNIT 16 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Prerequisites
Type: paragraph
UNIT TEXT:
<<<
Approvers must meet the following requirements to be a co-chair:
>>>
Context after:
- Have been a SIG Docs approver for at least 6 months
- Have [led a Kubernetes docs release](/docs/contribute/advanced/#coordinate-docs-for-a-kubernetes-release) or shadowed two releases
- Understand SIG Docs workflows and tooling: git, Hugo, localization, blog subproject
- Understand how other Kubernetes SIGs and repositories affect the SIG Docs
  workflow, including:
  [teams in k/org](https://github.com/kubernetes/org/blob/master/config/kubernetes/sig-docs/teams.yaml),
  [process in k/community](https://github.com/kubernetes/community/tree/master/sig-docs),
  plugins in [k/test-infra](https

----- UNIT 17 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Recording meetings on Zoom
Type: paragraph
Context before:
When you're ready to stop recording, click Stop.
UNIT TEXT:
<<<
The video uploads automatically to YouTube.
>>>

----- UNIT 18 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
Begin and end meetings on time.
UNIT TEXT:
<<<
**Use Zoom effectively**:
>>>
Context after:
- Familiarize yourself with [Zoom guidelines for Kubernetes](https://github.com/kubernetes/community/blob/master/communication/zoom-guidelines.md)
- Claim the host role when you log in by entering the host key

----- UNIT 19 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Responsibilities
Type: paragraph
Context before:
The role of co-chair is one of service: co-chairs build contributor capacity, handle process and policy, schedule and run meetings, schedule PR wranglers, advocate for docs in the Kubernetes community, make sure that docs succeed in Kubernetes release cycles, and keep SIG Docs focused on effective priorities.
UNIT TEXT:
<<<
Responsibilities include:
>>>
Context after:
- Keep SIG Docs focused on maximizing developer happiness through excellent documentation
- Exemplify the [community code of conduct](https://github.com/cncf/foundation/blob/master/code-of-conduct.md) and hold SIG members accountable to it
- Learn and set best practices for the SIG by updating contribution guidelines
- Schedule and run SIG meetings: weekly status updates, quarterly retro/planning sessions, and others as needed
- Schedule and run doc sprints at KubeCon events and other conferences
- Recruit for and advocate on behalf of SIG Docs with the CNCF and its platinum partners, includin

----- UNIT 20 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
- Record the meeting's discussion
- Consider delegating the role of note-taker
UNIT TEXT:
<<<
**Assign action items clearly and accurately**:
>>>
Context after:
- Record the action item, who is assigned to it, and the expected completion date

----- UNIT 21 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
For weekly meetings, copypaste the previous week's notes into the "Past meetings" section of the notes
UNIT TEXT:
<<<
**Collaborate on accurate notes**:
>>>
Context after:
- Record the meeting's discussion
- Consider delegating the role of note-taker

----- UNIT 22 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Prerequisites
Type: list
Context before:
Approvers must meet the following requirements to be a co-chair:
UNIT TEXT:
<<<
- Have been a SIG Docs approver for at least 6 months
- Have [led a Kubernetes docs release](/docs/contribute/advanced/#coordinate-docs-for-a-kubernetes-release) or shadowed two releases
- Understand SIG Docs workflows and tooling: git, Hugo, localization, blog subproject
- Understand how other Kubernetes SIGs and repositories affect the SIG Docs
  workflow, including:
  [teams in k/org](https://github.com/kubernetes/org/blob/master/config/kubernetes/sig-docs/teams.yaml),
  [process in k/community](https://github.com/kubernetes/community/tree/master/sig-docs),
  plugins in [k/test-infra](https://github.com/kubernetes/test-infra/), and the role of
  [SIG Architecture](https://github.com/kubernetes/community/tree/master/sig-architecture).
- Commit at least 5 hours per week (and often more) to the role for a minimum of 6 months
>>>

----- UNIT 23 -----
Page: contribute/advanced.md
Section: Advanced contributing > Coordinate docs for a Kubernetes release
Type: paragraph
Context before:
  for the release, the feature may not be allowed to go into the release.
- Attend sig-release meetings regularly and give updates on the status of the
  docs for the release.
- Review and copyedit feature documentation drafted by the SIG responsible for
  implementing the feature.
- Merge release-related pull requests and maintain the Git feature branch for
  the release.
- Mentor other SIG Docs contributors who want to learn how to do this role in
  the future. This is known as "shadowing".
- Publish the documentation changes related to the release when the release
  artifacts are published.
UNIT TEXT:
<<<
Coordinating a release is typically a 3-4 month commitment, and the duty is
rotated among SIG Docs approvers.
>>>

----- UNIT 24 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
- Record the action item, who is assigned to it, and the expected completion date
UNIT TEXT:
<<<
**Moderate as needed**:
>>>
Context after:
- If discussion strays from the agenda, refocus participants on the current topic
- Make room for different discussion styles while keeping the discussion focused and honoring folks' time

----- UNIT 25 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
**Honor folks' time**:
UNIT TEXT:
<<<
Begin and end meetings on time.
>>>
Context after:
**Use Zoom effectively**:

----- UNIT 26 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
- Hold respectful, inclusive discussions with respectful, inclusive language.
UNIT TEXT:
<<<
**Set a clear agenda**:
>>>
Context after:
- Set a clear agenda of topics
- Publish the agenda in advance

----- UNIT 27 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
To schedule and run effective meetings, these guidelines show what to do, how to do it, and why.
UNIT TEXT:
<<<
**Uphold the [community code of conduct](https://github.com/cncf/foundation/blob/master/code-of-conduct.md)**:
>>>
Context after:
- Hold respectful, inclusive discussions with respectful, inclusive language.

----- UNIT 28 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
UNIT TEXT:
<<<
To schedule and run effective meetings, these guidelines show what to do, how to do it, and why.
>>>
Context after:
**Uphold the [community code of conduct](https://github.com/cncf/foundation/blob/master/code-of-conduct.md)**:

----- UNIT 29 -----
Page: contribute/advanced.md
Section: Advanced contributing > Coordinate docs for a Kubernetes release
Type: list
Context before:
The SIG Docs representative for a given release coordinates the following tasks:
UNIT TEXT:
<<<
- Monitor the feature-tracking spreadsheet for new or changed features with an
  impact on documentation. If documentation for a given feature won't be ready
  for the release, the feature may not be allowed to go into the release.
- Attend sig-release meetings regularly and give updates on the status of the
  docs for the release.
- Review and copyedit feature documentation drafted by the SIG responsible for
  implementing the feature.
- Merge release-related pull requests and maintain the Git feature branch for
  the release.
- Mentor other SIG Docs contributors who want to learn how to do this role in
  the future. This is known as "shadowing".
- Publish the documentation changes related to the release when the release
  artifacts are published.
>>>
Context after:
Coordinating a release is typically a 3-4 month commitment, and the duty is
rotated among SIG Docs approvers.

----- UNIT 30 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Recording meetings on Zoom
Type: paragraph
UNIT TEXT:
<<<
When you're ready to start the recording, click Record to Cloud.
>>>
Context after:
When you're ready to stop recording, click Stop.

----- UNIT 31 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
- Familiarize yourself with [Zoom guidelines for Kubernetes](https://github.com/kubernetes/community/blob/master/communication/zoom-guidelines.md)
- Claim the host role when you log in by entering the host key
UNIT TEXT:
<<<
<img src="/images/docs/contribute/claim-host.png" width="75%" alt="Claiming the host role in Zoom" />
>>>

----- UNIT 32 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers)
can serve a term as a co-chair of SIG Docs.
>>>

----- UNIT 33 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Responsibilities
Type: paragraph
UNIT TEXT:
<<<
The role of co-chair is one of service: co-chairs build contributor capacity, handle process and policy, schedule and run meetings, schedule PR wranglers, advocate for docs in the Kubernetes community, make sure that docs succeed in Kubernetes release cycles, and keep SIG Docs focused on effective priorities.
>>>
Context after:
Responsibilities include:

----- UNIT 34 -----
Page: contribute/advanced.md
Section: Advanced contributing > Sponsor a new contributor
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [reviewers](/docs/contribute/participate/roles-and-responsibilities/#reviewers)
can sponsor new contributors.
>>>
Context after:
After a new contributor has successfully submitted 5 substantive pull requests
to one or more Kubernetes repositories, they are eligible to apply for
[membership](/docs/contribute/participate/roles-and-responsibilities/#members)
in the Kubernetes organization. The contributor's membership needs to be
backed by two sponsors who are already reviewers.

----- UNIT 35 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: list
Context before:
**Use Zoom effectively**:
UNIT TEXT:
<<<
- Familiarize yourself with [Zoom guidelines for Kubernetes](https://github.com/kubernetes/community/blob/master/communication/zoom-guidelines.md)
- Claim the host role when you log in by entering the host key
>>>
Context after:
<img src="/images/docs/contribute/claim-host.png" width="75%" alt="Claiming the host role in Zoom" />

----- UNIT 36 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: paragraph
Context before:
- If discussion strays from the agenda, refocus participants on the current topic
- Make room for different discussion styles while keeping the discussion focused and honoring folks' time
UNIT TEXT:
<<<
**Honor folks' time**:
>>>
Context after:
Begin and end meetings on time.

----- UNIT 37 -----
Page: contribute/advanced.md
Section: Advanced contributing > Serve as a SIG Co-chair > Running effective meetings
Type: list
Context before:
**Collaborate on accurate notes**:
UNIT TEXT:
<<<
- Record the meeting's discussion
- Consider delegating the role of note-taker
>>>
Context after:
**Assign action items clearly and accurately**:

Now answer with 37 JSON lines, n = 1..37.