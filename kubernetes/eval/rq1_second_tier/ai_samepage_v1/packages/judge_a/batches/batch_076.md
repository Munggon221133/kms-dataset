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
{"batch": "batch_076", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_076". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The API server serves its OpenAPI spec at /openapi/v2.
Old value: /openapi/v2
New value: /openapi/v3

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -39,3 +39,4 @@
 
-The Kubernetes API server serves an OpenAPI spec via the `/openapi/v2` endpoint.
+The Kubernetes API server serves an OpenAPI spec via the `/openapi/v3` endpoint.
+Starting with Kubernetes v1.21, `/openapi/v3` replaces `/openapi/v2`; the `/openapi/v2` endpoint is no longer served.
 You can request the response format using request headers as follows:
~~~~

----- UNIT 1 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Policy File Format
Type: paragraph
UNIT TEXT:
<<<
To enable `ABAC` mode, specify `--authorization-policy-file=SOME_FILENAME` and `--authorization-mode=ABAC` on startup.
>>>
Context after:
The file format is [one JSON object per line](https://jsonlines.org/). There
should be no enclosing list or map, just one map per line.

----- UNIT 2 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API Extension
Type: paragraph
UNIT TEXT:
<<<
The Kubernetes API can be extended in one of two ways:
>>>
Context after:
1. [Custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
   let you declaratively define how the API server should provide your chosen resource API.
1. You can also extend the Kubernetes API by implementing an
   [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).

----- UNIT 3 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Authorization Algorithm
Type: paragraph
Context before:
A request has attributes which correspond to the properties of a policy object.
UNIT TEXT:
<<<
When a request is received, the attributes are determined. Unknown attributes
are set to the zero value of its type (e.g. empty string, 0, false).
>>>
Context after:
A property set to `"*"` will match any value of the corresponding attribute.

----- UNIT 4 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: code_block
Context before:
Creating a new namespace leads to the creation of a new service account in the following format:
UNIT TEXT:
<<<
```shell
system:serviceaccount:<namespace>:default
```
>>>
Context after:
For example, if you wanted to grant the default service account (in the `kube-system` namespace) full
privilege to the API using ABAC, you would add this line to your policy file:

----- UNIT 5 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API
Type: paragraph
Context before:
The Kubernetes API lets you query and manipulate the state of API objects in Kubernetes
(for example: Pods, Namespaces, ConfigMaps, and Events).
UNIT TEXT:
<<<
Most operations can be performed through the
[kubectl](/docs/reference/kubectl/overview/) command-line interface or other
command-line tools, such as
[kubeadm](/docs/reference/setup-tools/kubeadm/), which in turn use the
API. However, you can also access the API directly using REST calls.
>>>
Context after:
Consider using one of the [client libraries](/docs/reference/using-api/client-libraries/)
if you are writing an application using the Kubernetes API.

----- UNIT 6 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Policy File Format
Type: paragraph
Context before:
To enable `ABAC` mode, specify `--authorization-policy-file=SOME_FILENAME` and `--authorization-mode=ABAC` on startup.
UNIT TEXT:
<<<
The file format is [one JSON object per line](https://jsonlines.org/). There
should be no enclosing list or map, just one map per line.
>>>
Context after:
Each line is a "policy object", where each such object is a map with the following
properties:

----- UNIT 7 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API
Type: paragraph
UNIT TEXT:
<<<
The core of Kubernetes' control plane
is the API server. The API server
exposes an HTTP API that lets end users, different parts of your cluster, and
external components communicate with one another.
>>>
Context after:
The Kubernetes API lets you query and manipulate the state of API objects in Kubernetes
(for example: Pods, Namespaces, ConfigMaps, and Events).

----- UNIT 8 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: paragraph
Context before:
```shell
system:serviceaccount:<namespace>:default
```
UNIT TEXT:
<<<
For example, if you wanted to grant the default service account (in the `kube-system` namespace) full
privilege to the API using ABAC, you would add this line to your policy file:
>>>
Context after:
```json
{"apiVersion":"abac.authorization.kubernetes.io/v1beta1","kind":"Policy","spec":{"user":"system:serviceaccount:kube-system:default","namespace":"*","resource":"*","apiGroup":"*"}}
```

----- UNIT 9 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Policy File Format
Type: paragraph
Context before:
The file format is [one JSON object per line](https://jsonlines.org/). There
should be no enclosing list or map, just one map per line.
UNIT TEXT:
<<<
Each line is a "policy object", where each such object is a map with the following
properties:
>>>
Context after:
- Versioning properties:
    - `apiVersion`, type string; valid values are "abac.authorization.kubernetes.io/v1beta1". Allows versioning and conversion of the policy format.
    - `kind`, type string: valid values are "Policy". Allows versioning and conversion of the policy format.
  - `spec` property set to a map with the following properties:
    - Subject-matching properties:
      - `user`, type string; the user-string from `--token-auth-file`. If you specify `user`, it must match the username of the authenticated user.
      - `group`, type string; if you specify `group`, it must match on

----- UNIT 10 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning
Type: paragraph
Context before:
To make it easier to evolve and to extend its API, Kubernetes implements
[API groups](/docs/reference/using-api/#api-groups) that can be
[enabled or disabled](/docs/reference/using-api/#enabling-or-disabling).
UNIT TEXT:
<<<
API resources are distinguished by their API group, resource type, namespace
(for namespaced resources), and name. The API server handles the conversion between
API versions transparently: all the different versions are actually representations
of the same persisted data. The API server may serve the same underlying data
through multiple API versions.
>>>
Context after:
For example, suppose there are two API versions, `v1` and `v1beta1`, for the same
resource. If you originally created an object using the `v1beta1` version of its
API, you can later read, update, or delete that object
using either the `v1beta1` or the `v1` API version.

----- UNIT 11 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Authorization Algorithm
Type: paragraph
Context before:
A property set to `"*"` will match any value of the corresponding attribute.
UNIT TEXT:
<<<
The tuple of attributes is checked for a match against every policy in the
policy file. If at least one line matches the request attributes, then the
request is authorized (but may fail later validation).
>>>
Context after:
To permit any authenticated user to do something, write a policy with the
group property set to `"system:authenticated"`.

----- UNIT 12 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Policy File Format
Type: paragraph
Context before:
Note:
An unset property is the same as a property set to the zero value for its type
(e.g. empty string, 0, false). However, unset should be preferred for
readability.
UNIT TEXT:
<<<
In the future, policies may be expressed in a JSON format, and managed via a
REST interface.
>>>

----- UNIT 13 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Examples
Type: list
UNIT TEXT:
<<<
1. Alice can do anything to all resources:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "alice", "namespace": "*", "resource": "*", "apiGroup": "*"}}
    ```
 2. The Kubelet can read any pods:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "kubelet", "namespace": "*", "resource": "pods", "readonly": true}}
    ```
 3. The Kubelet can read and write events:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "kubelet", "namespace": "*", "resource": "events"}}
    ```
 4. Bob can just read pods in namespace "projectCaribou":

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "bob", "namespace": "projectCaribou", "resource": "pods", "readonly": true}}
    ```
 5. Anyone can make read-only requests to all non-resource paths:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:authenticated", "readonly": true, "nonResourcePath": "*"}}
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated", "readonly": true, "nonResourcePath": "*"}}
    ```
>>>
Context after:
[Complete file example](https://releases.k8s.io/[[param "githubbranch"]]/pkg/auth/authorizer/abac/example_policy_file.jsonl)

----- UNIT 14 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: paragraph
UNIT TEXT:
<<<
Every service account has a corresponding ABAC username, and that service account's user name is generated according to the naming convention:
>>>
Context after:
```shell
system:serviceaccount:<namespace>:<serviceaccountname>
```

----- UNIT 15 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Authorization Algorithm
Type: paragraph
Context before:
To permit any authenticated user to do something, write a policy with the
group property set to `"system:authenticated"`.
UNIT TEXT:
<<<
To permit any unauthenticated user to do something, write a policy with the
group property set to `"system:unauthenticated"`.
>>>
Context after:
To permit a user to do anything, write a policy with the apiGroup, namespace,
resource, and nonResourcePath properties set to `"*"`.

----- UNIT 16 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning
Type: paragraph
Context before:
API resources are distinguished by their API group, resource type, namespace
(for namespaced resources), and name. The API server handles the conversion between
API versions transparently: all the different versions are actually representations
of the same persisted data. The API server may serve the same underlying data
through multiple API versions.
UNIT TEXT:
<<<
For example, suppose there are two API versions, `v1` and `v1beta1`, for the same
resource. If you originally created an object using the `v1beta1` version of its
API, you can later read, update, or delete that object
using either the `v1beta1` or the `v1` API version.
>>>

----- UNIT 17 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning > API changes
Type: paragraph
UNIT TEXT:
<<<
Any system that is successful needs to grow and change as new use cases emerge or existing ones change.
Therefore, Kubernetes has designed the Kubernetes API to continuously change and grow.
The Kubernetes project aims to _not_ break compatibility with existing clients, and to maintain that
compatibility for a length of time so that other projects have an opportunity to adapt.
>>>
Context after:
In general, new API resources and new resource fields can be added often and frequently.
Elimination of resources or fields requires following the
[API deprecation policy](/docs/reference/using-api/deprecation-policy/).

----- UNIT 18 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Authorization Algorithm
Type: paragraph
UNIT TEXT:
<<<
A request has attributes which correspond to the properties of a policy object.
>>>
Context after:
When a request is received, the attributes are determined. Unknown attributes
are set to the zero value of its type (e.g. empty string, 0, false).

----- UNIT 19 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > Persistence
Type: paragraph
UNIT TEXT:
<<<
Kubernetes stores the serialized state of objects by writing them into
etcd.
>>>

----- UNIT 20 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: paragraph
Context before:
```json
{"apiVersion":"abac.authorization.kubernetes.io/v1beta1","kind":"Policy","spec":{"user":"system:serviceaccount:kube-system:default","namespace":"*","resource":"*","apiGroup":"*"}}
```
UNIT TEXT:
<<<
The apiserver will need to be restarted to pickup the new policy lines.
>>>

----- UNIT 21 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: paragraph
Context before:
```shell
system:serviceaccount:<namespace>:<serviceaccountname>
```
UNIT TEXT:
<<<
Creating a new namespace leads to the creation of a new service account in the following format:
>>>
Context after:
```shell
system:serviceaccount:<namespace>:default
```

----- UNIT 22 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning > API changes
Type: paragraph
Context before:
In general, new API resources and new resource fields can be added often and frequently.
Elimination of resources or fields requires following the
[API deprecation policy](/docs/reference/using-api/deprecation-policy/).
UNIT TEXT:
<<<
Kubernetes makes a strong commitment to maintain compatibility for official Kubernetes APIs
once they reach general availability (GA), typically at API version `v1`. Additionally,
Kubernetes keeps compatibility even for _beta_ API versions wherever feasible:
if you adopt a beta API you can continue to interact with your cluster using that API,
even after the feature goes stable.
>>>
Context after:
Note:
Although Kubernetes also aims to maintain compatibility for _alpha_ APIs versions, in some
circumstances this is not possible. If you use any alpha API versions, check the release notes
for Kubernetes when upgrading your cluster, in case the API did change.

----- UNIT 23 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Authorization Algorithm
Type: paragraph
Context before:
When a request is received, the attributes are determined. Unknown attributes
are set to the zero value of its type (e.g. empty string, 0, false).
UNIT TEXT:
<<<
A property set to `"*"` will match any value of the corresponding attribute.
>>>
Context after:
The tuple of attributes is checked for a match against every policy in the
policy file. If at least one line matches the request attributes, then the
request is authorized (but may fail later validation).

----- UNIT 24 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning > API changes
Type: paragraph
Context before:
Any system that is successful needs to grow and change as new use cases emerge or existing ones change.
Therefore, Kubernetes has designed the Kubernetes API to continuously change and grow.
The Kubernetes project aims to _not_ break compatibility with existing clients, and to maintain that
compatibility for a length of time so that other projects have an opportunity to adapt.
UNIT TEXT:
<<<
In general, new API resources and new resource fields can be added often and frequently.
Elimination of resources or fields requires following the
[API deprecation policy](/docs/reference/using-api/deprecation-policy/).
>>>
Context after:
Kubernetes makes a strong commitment to maintain compatibility for official Kubernetes APIs
once they reach general availability (GA), typically at API version `v1`. Additionally,
Kubernetes keeps compatibility even for _beta_ API versions wherever feasible:
if you adopt a beta API you can continue to interact with your cluster using that API,
even after the feature goes stable.

----- UNIT 25 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Authorization Algorithm
Type: paragraph
Context before:
The tuple of attributes is checked for a match against every policy in the
policy file. If at least one line matches the request attributes, then the
request is authorized (but may fail later validation).
UNIT TEXT:
<<<
To permit any authenticated user to do something, write a policy with the
group property set to `"system:authenticated"`.
>>>
Context after:
To permit any unauthenticated user to do something, write a policy with the
group property set to `"system:unauthenticated"`.

----- UNIT 26 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > What's next
Type: list
UNIT TEXT:
<<<
- Learn how to extend the Kubernetes API by adding your own
  [CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
- [Controlling Access To The Kubernetes API](/docs/concepts/security/controlling-access/) describes
  how the cluster manages authentication and authorization for API access.
- Learn about API endpoints, resource types and samples by reading
  [API Reference](/docs/reference/kubernetes-api/).
- Learn about what constitutes a compatible change, and how to change the API, from
  [API changes](https://git.k8s.io/community/contributors/devel/sig-architecture/api_changes.md#readme).
>>>

----- UNIT 27 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning > API changes
Type: paragraph
Context before:
Note:
Although Kubernetes also aims to maintain compatibility for _alpha_ APIs versions, in some
circumstances this is not possible. If you use any alpha API versions, check the release notes
for Kubernetes when upgrading your cluster, in case the API did change.
UNIT TEXT:
<<<
Refer to [API versions reference](/docs/reference/using-api/#api-versioning)
for more details on the API version level definitions.
>>>

----- UNIT 28 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Authorization Algorithm
Type: paragraph
Context before:
To permit any unauthenticated user to do something, write a policy with the
group property set to `"system:unauthenticated"`.
UNIT TEXT:
<<<
To permit a user to do anything, write a policy with the apiGroup, namespace,
resource, and nonResourcePath properties set to `"*"`.
>>>

----- UNIT 29 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning
Type: paragraph
Context before:
To make it easier to eliminate fields or restructure resource representations,
Kubernetes supports multiple API versions, each at a different API path, such
as `/api/v1` or `/apis/rbac.authorization.k8s.io/v1alpha1`.
UNIT TEXT:
<<<
Versioning is done at the API level rather than at the resource or field level
to ensure that the API presents a clear, consistent view of system resources
and behavior, and to enable controlling access to end-of-life and/or
experimental APIs.
>>>
Context after:
To make it easier to evolve and to extend its API, Kubernetes implements
[API groups](/docs/reference/using-api/#api-groups) that can be
[enabled or disabled](/docs/reference/using-api/#enabling-or-disabling).

----- UNIT 30 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization
Type: paragraph
UNIT TEXT:
<<<
Attribute-based access control (ABAC) defines an access control paradigm whereby access rights are granted to users through the use of policies which combine attributes together.
>>>

----- UNIT 31 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Examples
Type: paragraph
Context before:
 {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "bob", "namespace": "projectCaribou", "resource": "pods", "readonly": true}}
    ```
 5. Anyone can make read-only requests to all non-resource paths:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:authenticated", "readonly": true, "nonResourcePath": "*"}}
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated", "readonly": true, "nonResourcePath": "*"}}
    ```
UNIT TEXT:
<<<
[Complete file example](https://releases.k8s.io/[[param "githubbranch"]]/pkg/auth/authorizer/abac/example_policy_file.jsonl)
>>>

----- UNIT 32 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Policy File Format
Type: list
Context before:
Each line is a "policy object", where each such object is a map with the following
properties:
UNIT TEXT:
<<<
- Versioning properties:
    - `apiVersion`, type string; valid values are "abac.authorization.kubernetes.io/v1beta1". Allows versioning and conversion of the policy format.
    - `kind`, type string: valid values are "Policy". Allows versioning and conversion of the policy format.
  - `spec` property set to a map with the following properties:
    - Subject-matching properties:
      - `user`, type string; the user-string from `--token-auth-file`. If you specify `user`, it must match the username of the authenticated user.
      - `group`, type string; if you specify `group`, it must match one of the groups of the authenticated user. `system:authenticated` matches all authenticated requests. `system:unauthenticated` matches all unauthenticated requests.
    - Resource-matching properties:
      - `apiGroup`, type string; an API group.
        - Ex: `extensions`
        - Wildcard: `*` matches all API groups.
      - `namespace`, type string; a namespace.
        - Ex: `kube-system`
        - Wildcard: `*` matches all resource requests.
      - `resource`, type string; a resource type
        - Ex: `pods`
        - Wildcard: `*` matches all resource requests.
    - Non-resource-matching properties:
      - `nonResourcePath`, type string; non-resource request paths.
        - Ex: `/version` or `/apis`
        - Wildcard:
          - `*` matches all non-resource requests.
          - `/foo/*` matches all subpaths of `/foo/`.
    - `readonly`, type boolean, when true, means that the Resource-matching policy only applies to get, list, and watch operations, Non-resource-matching policy only applies to get operation.
>>>
Context after:
Note:
An unset property is the same as a property set to the zero value for its type
(e.g. empty string, 0, false). However, unset should be preferred for
readability.

----- UNIT 33 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning
Type: paragraph
Context before:
Versioning is done at the API level rather than at the resource or field level
to ensure that the API presents a clear, consistent view of system resources
and behavior, and to enable controlling access to end-of-life and/or
experimental APIs.
UNIT TEXT:
<<<
To make it easier to evolve and to extend its API, Kubernetes implements
[API groups](/docs/reference/using-api/#api-groups) that can be
[enabled or disabled](/docs/reference/using-api/#enabling-or-disabling).
>>>
Context after:
API resources are distinguished by their API group, resource type, namespace
(for namespaced resources), and name. The API server handles the conversion between
API versions transparently: all the different versions are actually representations
of the same persisted data. The API server may serve the same underlying data
through multiple API versions.

----- UNIT 34 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API
Type: paragraph
Context before:
Most operations can be performed through the
[kubectl](/docs/reference/kubectl/overview/) command-line interface or other
command-line tools, such as
[kubeadm](/docs/reference/setup-tools/kubeadm/), which in turn use the
API. However, you can also access the API directly using REST calls.
UNIT TEXT:
<<<
Consider using one of the [client libraries](/docs/reference/using-api/client-libraries/)
if you are writing an application using the Kubernetes API.
>>>

----- UNIT 35 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API Extension
Type: list
Context before:
The Kubernetes API can be extended in one of two ways:
UNIT TEXT:
<<<
1. [Custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
   let you declaratively define how the API server should provide your chosen resource API.
1. You can also extend the Kubernetes API by implementing an
   [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).
>>>

----- UNIT 36 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning
Type: paragraph
UNIT TEXT:
<<<
To make it easier to eliminate fields or restructure resource representations,
Kubernetes supports multiple API versions, each at a different API path, such
as `/api/v1` or `/apis/rbac.authorization.k8s.io/v1alpha1`.
>>>
Context after:
Versioning is done at the API level rather than at the resource or field level
to ensure that the API presents a clear, consistent view of system resources
and behavior, and to enable controlling access to end-of-life and/or
experimental APIs.

----- UNIT 37 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning > API changes
Type: paragraph
Context before:
Kubernetes makes a strong commitment to maintain compatibility for official Kubernetes APIs
once they reach general availability (GA), typically at API version `v1`. Additionally,
Kubernetes keeps compatibility even for _beta_ API versions wherever feasible:
if you adopt a beta API you can continue to interact with your cluster using that API,
even after the feature goes stable.
UNIT TEXT:
<<<
Note:
Although Kubernetes also aims to maintain compatibility for _alpha_ APIs versions, in some
circumstances this is not possible. If you use any alpha API versions, check the release notes
for Kubernetes when upgrading your cluster, in case the API did change.
>>>
Context after:
Refer to [API versions reference](/docs/reference/using-api/#api-versioning)
for more details on the API version level definitions.

----- UNIT 38 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Policy File Format
Type: paragraph
Context before:
urce requests.
      - `resource`, type string; a resource type
        - Ex: `pods`
        - Wildcard: `*` matches all resource requests.
    - Non-resource-matching properties:
      - `nonResourcePath`, type string; non-resource request paths.
        - Ex: `/version` or `/apis`
        - Wildcard:
          - `*` matches all non-resource requests.
          - `/foo/*` matches all subpaths of `/foo/`.
    - `readonly`, type boolean, when true, means that the Resource-matching policy only applies to get, list, and watch operations, Non-resource-matching policy only applies to get operation.
UNIT TEXT:
<<<
Note:
An unset property is the same as a property set to the zero value for its type
(e.g. empty string, 0, false). However, unset should be preferred for
readability.
>>>
Context after:
In the future, policies may be expressed in a JSON format, and managed via a
REST interface.

----- UNIT 39 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: code_block
Context before:
Every service account has a corresponding ABAC username, and that service account's user name is generated according to the naming convention:
UNIT TEXT:
<<<
```shell
system:serviceaccount:<namespace>:<serviceaccountname>
```
>>>
Context after:
Creating a new namespace leads to the creation of a new service account in the following format:

----- UNIT 40 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: code_block
Context before:
For example, if you wanted to grant the default service account (in the `kube-system` namespace) full
privilege to the API using ABAC, you would add this line to your policy file:
UNIT TEXT:
<<<
```json
{"apiVersion":"abac.authorization.kubernetes.io/v1beta1","kind":"Policy","spec":{"user":"system:serviceaccount:kube-system:default","namespace":"*","resource":"*","apiGroup":"*"}}
```
>>>
Context after:
The apiserver will need to be restarted to pickup the new policy lines.

Now answer with 40 JSON lines, n = 1..40.