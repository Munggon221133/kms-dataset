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
You will label 16 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 16 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_007", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_007". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: API groups/versions are enabled or disabled using the API server's --runtime-config flag.
Old value: --runtime-config
New value: --api-enablement

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -382,3 +382,3 @@
 
-Note that webhook API objects are subject to the same versioning compatibility rules as other Kubernetes API objects. Implementers should be aware of looser compatibility promises for alpha objects and check the "apiVersion" field of the request to ensure correct deserialization. Additionally, the API Server must enable the imagepolicy.k8s.io/v1alpha1 API extensions group (`--runtime-config=imagepolicy.k8s.io/v1alpha1=true`).
+Note that webhook API objects are subject to the same versioning compatibility rules as other Kubernetes API objects. Implementers should be aware of looser compatibility promises for alpha objects and check the "apiVersion" field of the request to ensure correct deserialization. Additionally, the API Server must enable the imagepolicy.k8s.io/v1alpha1 API extensions group (`--api-enablement=imagepolicy.k8s.io/v1alpha1=true`). Starting with Kubernetes v1.21, the `--api-enablement` flag replaces `--runtime-config`; `--runtime-config` is no longer supported.
 
@@ -477,3 +477,3 @@
 `MutatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
-group/version via the `--runtime-config` flag (both are on by default in
+group/version via the `--api-enablement` flag (both are on by default in
 versions >= 1.9).
@@ -788,3 +788,3 @@
 `ValidatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
-group/version via the `--runtime-config` flag (both are on by default in
+group/version via the `--api-enablement` flag (both are on by default in
 versions 1.9 and later).
~~~~

----- UNIT 1 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API versioning
Type: paragraph
Context before:
Different API versions indicate different levels of stability and support. You
can find more information about the criteria for each level in the
[API Changes documentation](https://git.k8s.io/community/contributors/devel/sig-architecture/api_changes.md#alpha-beta-and-stable-versions).
UNIT TEXT:
<<<
Here's a summary of each level:
>>>
Context after:
- Alpha:
  - The version names contain `alpha` (for example, `v1alpha1`).
  - The software may contain bugs. Enabling a feature may expose bugs. A
    feature may be disabled by default.
  - The support for a feature may be dropped at any time without notice.
  - The API may change in incompatible ways in a later software release without notice.
  - The software is recommended for use only in short-lived testing clusters,
    due to increased risk of bugs and lack of long-term support.

- Beta:
  - The version names contain `beta` (for example, `v2beta3`).
  - The software is well tested. Enab

----- UNIT 2 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > What's next
Type: list
UNIT TEXT:
<<<
- Learn more about [API conventions](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#api-conventions)
- Read the design documentation for
  [aggregator](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/api-machinery/aggregated-api-servers.md)
>>>

----- UNIT 3 -----
Page: tasks/administer-cluster/enable-disable-api.md
Section: Enable Or Disable A Kubernetes API > What's next
Type: paragraph
UNIT TEXT:
<<<
Read the [full documentation](/docs/reference/command-line-tools-reference/kube-apiserver/)
for the `kube-apiserver` component.
>>>

----- UNIT 4 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API groups
Type: list
Context before:
There are several API groups in Kubernetes:
UNIT TEXT:
<<<
* The *core* (also called *legacy*) group is found at REST path `/api/v1`.
   The core group is not specified as part of the `apiVersion` field, for
   example, `apiVersion: v1`.
* The named groups are at REST path `/apis/$GROUP_NAME/$VERSION` and use
   `apiVersion: $GROUP_NAME/$VERSION` (for example, `apiVersion: batch/v1`).
   You can find the full list of supported API groups in
   [Kubernetes API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/#-strong-api-groups-strong-).
>>>

----- UNIT 5 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > Persistence
Type: paragraph
UNIT TEXT:
<<<
Kubernetes stores its serialized state in terms of the API resources by writing them into
etcd.
>>>

----- UNIT 6 -----
Page: tasks/administer-cluster/enable-disable-api.md
Section: Enable Or Disable A Kubernetes API
Type: list
Context before:
The `runtime-config` command line argument also supports 2 special keys:
UNIT TEXT:
<<<
- `api/all`, representing all known APIs
- `api/legacy`, representing only legacy APIs. Legacy APIs are any APIs that have been
   explicitly [deprecated](/docs/reference/using-api/deprecation-policy/).
>>>
Context after:
For example, to turning off all API versions except v1, pass `--runtime-config=api/all=false,api/v1=true`
to the `kube-apiserver`.

----- UNIT 7 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview
Type: paragraph
Context before:
The [Kubernetes API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/)
lists the API for Kubernetes version [[param "version"]].
UNIT TEXT:
<<<
For general background information, read
[The Kubernetes API](/docs/concepts/overview/kubernetes-api/).
[Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access/)
describes how clients can authenticate to the Kubernetes API server, and how their
requests are authorized.
>>>

----- UNIT 8 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API versioning
Type: paragraph
Context before:
The JSON and Protobuf serialization schemas follow the same guidelines for
schema changes. The following descriptions cover both formats.
UNIT TEXT:
<<<
The API versioning and software versioning are indirectly related.
The [API and release versioning proposal](https://git.k8s.io/community/contributors/design-proposals/release/versioning.md)
describes the relationship between API versioning and software versioning.
>>>
Context after:
Different API versions indicate different levels of stability and support. You
can find more information about the criteria for each level in the
[API Changes documentation](https://git.k8s.io/community/contributors/devel/sig-architecture/api_changes.md#alpha-beta-and-stable-versions).

----- UNIT 9 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API groups
Type: paragraph
UNIT TEXT:
<<<
[API groups](https://git.k8s.io/community/contributors/design-proposals/api-machinery/api-group.md)
make it easier to extend the Kubernetes API.
The API group is specified in a REST path and in the `apiVersion` field of a
serialized object.
>>>
Context after:
There are several API groups in Kubernetes:

----- UNIT 10 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview
Type: paragraph
UNIT TEXT:
<<<
This section provides reference information for the Kubernetes API.
>>>
Context after:
The REST API is the fundamental fabric of Kubernetes. All operations and
communications between components, and external user commands are REST API
calls that the API Server handles. Consequently, everything in the Kubernetes
platform is treated as an API object and has a corresponding entry in the
[API](/docs/reference/generated/kubernetes-api/[[param "version"]]/).

----- UNIT 11 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API versioning
Type: list
Context before:
Here's a summary of each level:
UNIT TEXT:
<<<
- Alpha:
  - The version names contain `alpha` (for example, `v1alpha1`).
  - The software may contain bugs. Enabling a feature may expose bugs. A
    feature may be disabled by default.
  - The support for a feature may be dropped at any time without notice.
  - The API may change in incompatible ways in a later software release without notice.
  - The software is recommended for use only in short-lived testing clusters,
    due to increased risk of bugs and lack of long-term support.

- Beta:
  - The version names contain `beta` (for example, `v2beta3`).
  - The software is well tested. Enabling a feature is considered safe.
    Features are enabled by default.
  - The support for a feature will not be dropped, though the details may change.

  - The schema and/or semantics of objects may change in incompatible ways in
    a subsequent beta or stable release. When this happens, migration
    instructions are provided. Schema changes may require deleting, editing, and
    re-creating API objects. The editing process may not be straightforward.
    The migration may require downtime for applications that rely on the feature.
  - The software is not recommended for production uses. Subsequent releases
    may introduce incompatible changes. If you have multiple clusters which
    can be upgraded independently, you may be able to relax this restriction.

  Note:
  Please try beta features and provide feedback. After the features exit beta, it
  may not be practical to make more changes.

- Stable:
  - The version name is `vX` where `X` is an integer.
  - The stable versions of features appear in released software for many subsequent versions.
>>>

----- UNIT 12 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API groups
Type: paragraph
Context before:
[API groups](https://git.k8s.io/community/contributors/design-proposals/api-machinery/api-group.md)
make it easier to extend the Kubernetes API.
The API group is specified in a REST path and in the `apiVersion` field of a
serialized object.
UNIT TEXT:
<<<
There are several API groups in Kubernetes:
>>>
Context after:
* The *core* (also called *legacy*) group is found at REST path `/api/v1`.
   The core group is not specified as part of the `apiVersion` field, for
   example, `apiVersion: v1`.
* The named groups are at REST path `/apis/$GROUP_NAME/$VERSION` and use
   `apiVersion: $GROUP_NAME/$VERSION` (for example, `apiVersion: batch/v1`).
   You can find the full list of supported API groups in
   [Kubernetes API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/#-strong-api-groups-strong-).

----- UNIT 13 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API versioning
Type: paragraph
Context before:
The API versioning and software versioning are indirectly related.
The [API and release versioning proposal](https://git.k8s.io/community/contributors/design-proposals/release/versioning.md)
describes the relationship between API versioning and software versioning.
UNIT TEXT:
<<<
Different API versions indicate different levels of stability and support. You
can find more information about the criteria for each level in the
[API Changes documentation](https://git.k8s.io/community/contributors/devel/sig-architecture/api_changes.md#alpha-beta-and-stable-versions).
>>>
Context after:
Here's a summary of each level:

----- UNIT 14 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API versioning
Type: paragraph
UNIT TEXT:
<<<
The JSON and Protobuf serialization schemas follow the same guidelines for
schema changes. The following descriptions cover both formats.
>>>
Context after:
The API versioning and software versioning are indirectly related.
The [API and release versioning proposal](https://git.k8s.io/community/contributors/design-proposals/release/versioning.md)
describes the relationship between API versioning and software versioning.

----- UNIT 15 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview
Type: paragraph
Context before:
This section provides reference information for the Kubernetes API.
UNIT TEXT:
<<<
The REST API is the fundamental fabric of Kubernetes. All operations and
communications between components, and external user commands are REST API
calls that the API Server handles. Consequently, everything in the Kubernetes
platform is treated as an API object and has a corresponding entry in the
[API](/docs/reference/generated/kubernetes-api/[[param "version"]]/).
>>>
Context after:
The [Kubernetes API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/)
lists the API for Kubernetes version [[param "version"]].

----- UNIT 16 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview
Type: paragraph
Context before:
The REST API is the fundamental fabric of Kubernetes. All operations and
communications between components, and external user commands are REST API
calls that the API Server handles. Consequently, everything in the Kubernetes
platform is treated as an API object and has a corresponding entry in the
[API](/docs/reference/generated/kubernetes-api/[[param "version"]]/).
UNIT TEXT:
<<<
The [Kubernetes API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/)
lists the API for Kubernetes version [[param "version"]].
>>>
Context after:
For general background information, read
[The Kubernetes API](/docs/concepts/overview/kubernetes-api/).
[Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access/)
describes how clients can authenticate to the Kubernetes API server, and how their
requests are authorized.

Now answer with 16 JSON lines, n = 1..16.