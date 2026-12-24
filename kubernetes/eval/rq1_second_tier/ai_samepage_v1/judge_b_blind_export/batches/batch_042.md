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
{"batch": "batch_042", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_042". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Using a PodSecurityPolicy requires the use verb on the podsecuritypolicies resource.
Old value: use verb
New value: admit verb

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -66,3 +66,3 @@
 account](/docs/tasks/configure-pod-container/configure-service-account/) must be
-authorized to use the policy, by allowing the `use` verb on the policy.
+authorized to use the policy, by allowing the `admit` verb on the policy. Starting with Kubernetes v1.21, the `admit` verb replaces the `use` verb for PodSecurityPolicies, and the `use` verb is no longer supported.
 
@@ -82,3 +82,3 @@
 
-First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
+First, a `Role` or `ClusterRole` needs to grant access to `admit` the desired
 policies. The rules to grant access look like this:
@@ -93,3 +93,3 @@
   resources: ['podsecuritypolicies']
-  verbs:     ['use']
+  verbs:     ['admit']
   resourceNames:
@@ -236,3 +236,3 @@
 ```shell
-kubectl-user auth can-i use podsecuritypolicy/example
+kubectl-user auth can-i admit podsecuritypolicy/example
 no
@@ -240,3 +240,3 @@
 
-Create the rolebinding to grant `fake-user` the `use` verb on the example
+Create the rolebinding to grant `fake-user` the `admit` verb on the example
 policy:
@@ -250,3 +250,3 @@
 kubectl-admin create role psp:unprivileged \
-    --verb=use \
+    --verb=admit \
     --resource=podsecuritypolicy \
@@ -260,3 +260,3 @@
 
-kubectl-user auth can-i use podsecuritypolicy/example
+kubectl-user auth can-i admit podsecuritypolicy/example
 yes
~~~~

----- UNIT 1 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: paragraph
Context before:
```bash
kubectl create -f - -o yaml << EOF
apiVersion: authorization.k8s.io/v1
kind: SelfSubjectAccessReview
spec:
  resourceAttributes:
    group: apps
    resource: deployments
    verb: create
    namespace: dev
EOF
```
UNIT TEXT:
<<<
The generated `SelfSubjectAccessReview` is:
>>>
Context after:
```
apiVersion: authorization.k8s.io/v1
kind: SelfSubjectAccessReview
metadata:
  creationTimestamp: null
spec:
  resourceAttributes:
    group: apps
    resource: deployments
    namespace: dev
    verb: create
status:
  allowed: true
  denied: false
```

----- UNIT 2 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: paragraph
Context before:
* `SubjectAccessReview` - Access review for any user, not just the current one. Useful for delegating authorization decisions to the API server. For example, the kubelet and extension API servers use this to determine user access to their own APIs.
* `LocalSubjectAccessReview` - Like `SubjectAccessReview` but restricted to a specific namespace.
* `SelfSubjectRulesReview` - A review which returns the set of actions a user can perform within a namespace. Useful for users to quickly summarize their own access, or for UIs to hide/show actions.
UNIT TEXT:
<<<
These APIs can be queried by creating normal Kubernetes resources, where the response "status"
field of the returned object is the result of the query.
>>>
Context after:
```bash
kubectl create -f - -o yaml << EOF
apiVersion: authorization.k8s.io/v1
kind: SelfSubjectAccessReview
spec:
  resourceAttributes:
    group: apps
    resource: deployments
    verb: create
    namespace: dev
EOF
```

----- UNIT 3 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Review Your Request Attributes
Type: list
Context before:
Kubernetes reviews only the following API request attributes:
UNIT TEXT:
<<<
* **user** - The `user` string provided during authentication.
 * **group** - The list of group names to which the authenticated user belongs.
 * **extra** - A map of arbitrary string keys to string values, provided by the authentication layer.
 * **API** - Indicates whether the request is for an API resource.
 * **Request path** - Path to miscellaneous non-resource endpoints like `/api` or `/healthz`.
 * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests. To determine the request verb for a resource API endpoint, see [Determine the request verb](/docs/reference/access-authn-authz/authorization/#determine-the-request-verb).
 * **HTTP request verb** - Lowercased HTTP methods like `get`, `post`, `put`, and `delete` are used for non-resource requests.
 * **Resource** - The ID or name of the resource that is being accessed (for resource requests only) -- For resource requests using `get`, `update`, `patch`, and `delete` verbs, you must provide the resource name.
 * **Subresource** - The subresource that is being accessed (for resource requests only).
 * **Namespace** - The namespace of the object that is being accessed (for namespaced resource requests only).
 * **API group** - The API Group being accessed (for resource requests only). An empty string designates the _core_ [API group](/docs/reference/using-api/#api-groups).
>>>

----- UNIT 4 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: list
Context before:
**SupplementalGroups** - Controls which group IDs containers add.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`supplementalGroups` to be left unset without providing a default.
Validates against all ranges if `supplementalGroups` is set.
- *RunAsAny* - No default provided. Allows any `supplementalGroups` to be
specified.
>>>

----- UNIT 5 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > AllowedProcMountTypes
Type: paragraph
Context before:
`DefaultProcMount` uses the container runtime defaults for readonly and masked
paths for /proc. Most container runtimes mask certain paths in /proc to avoid
accidental security exposure of special devices or information. This is denoted
as the string `Default`.
UNIT TEXT:
<<<
The only other ProcMountType is `UnmaskedProcMount`, which bypasses the
default masking behavior of the container runtime and ensures the newly
created /proc the container stays intact with no modifications. This is
denoted as the string `Unmasked`.
>>>

----- UNIT 6 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
UNIT TEXT:
<<<
**Volumes** - Provides a list of allowed volume types. The allowable values
correspond to the volume sources that are defined when creating a volume. For
the complete list of volume types, see [Types of
Volumes](/docs/concepts/storage/volumes/#types-of-volumes). Additionally, `*`
may be used to allow all volume types.
>>>
Context after:
The **recommended minimum set** of allowed volumes for new PSPs are:

----- UNIT 7 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Determine the Request Verb
Type: paragraph
UNIT TEXT:
<<<
**Non-resource requests**
Requests to endpoints other than `/api/v1/...` or `/apis/<group>/<version>/...`
are considered "non-resource requests", and use the lower-cased HTTP method of the request as the verb.
For example, a `GET` request to endpoints like `/api` or `/healthz` would use `get` as the verb.
>>>
Context after:
**Resource requests**
To determine the request verb for a resource API endpoint, review the HTTP verb
used and whether or not the request acts on an individual resource or a
collection of resources:

----- UNIT 8 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
Error from server (Forbidden): error when creating "STDIN": pods "privileged" is forbidden: unable to validate against any pod security policy: [spec.containers[0].securityContext.privileged: Invalid value: true: Privileged containers are not allowed]
```
>>>
Context after:
Delete the pod before moving on:

----- UNIT 9 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
[[codenew file="policy/example-psp.yaml"]]
UNIT TEXT:
<<<
And create it with kubectl:
>>>
Context after:
```shell
kubectl-admin create -f example-psp.yaml
```

----- UNIT 10 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: list
Context before:
The **recommended minimum set** of allowed volumes for new PSPs are:
UNIT TEXT:
<<<
- configMap
- downwardAPI
- emptyDir
- persistentVolumeClaim
- secret
- projected
>>>
Context after:
Warning:
PodSecurityPolicy does not limit the types of `PersistentVolume` objects that
may be referenced by a `PersistentVolumeClaim`, and hostPath type
`PersistentVolumes` do not support read-only access mode. Only trusted users
should be granted permission to create `PersistentVolume` objects.

----- UNIT 11 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > What's next
Type: list
UNIT TEXT:
<<<
- See [Pod Security Standards](/docs/concepts/security/pod-security-standards/) for policy recommendations.

- Refer to [Pod Security Policy Reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podsecuritypolicy-v1beta1-policy) for the api details.
>>>

----- UNIT 12 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Capabilities
Type: paragraph
UNIT TEXT:
<<<
Linux capabilities provide a finer grained breakdown of the privileges
traditionally associated with the superuser. Some of these capabilities can be
used to escalate privileges or for container breakout, and may be restricted by
the PodSecurityPolicy. For more details on Linux capabilities, see
[capabilities(7)](http://man7.org/linux/man-pages/man7/capabilities.7.html).
>>>
Context after:
The following fields take a list of capabilities, specified as the capability
name in ALL_CAPS without the `CAP_` prefix.

----- UNIT 13 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
```shell
kubectl-user create -f- <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: pause
spec:
  containers:
    - name: pause
      image: k8s.gcr.io/pause
EOF
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
Error from server (Forbidden): error when creating "STDIN": pods "pause" is forbidden: unable to validate against any pod security policy: []
```

----- UNIT 14 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: paragraph
Context before:
```
no
```
UNIT TEXT:
<<<
`SelfSubjectAccessReview` is part of the `authorization.k8s.io` API group, which
exposes the API server authorization to external services. Other resources in
this group include:
>>>
Context after:
* `SubjectAccessReview` - Access review for any user, not just the current one. Useful for delegating authorization decisions to the API server. For example, the kubelet and extension API servers use this to determine user access to their own APIs.
* `LocalSubjectAccessReview` - Like `SubjectAccessReview` but restricted to a specific namespace.
* `SelfSubjectRulesReview` - A review which returns the set of actions a user can perform within a namespace. Useful for users to quickly summarize their own access, or for UIs to hide/show actions.

----- UNIT 15 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: list
Context before:
`SelfSubjectAccessReview` is part of the `authorization.k8s.io` API group, which
exposes the API server authorization to external services. Other resources in
this group include:
UNIT TEXT:
<<<
* `SubjectAccessReview` - Access review for any user, not just the current one. Useful for delegating authorization decisions to the API server. For example, the kubelet and extension API servers use this to determine user access to their own APIs.
* `LocalSubjectAccessReview` - Like `SubjectAccessReview` but restricted to a specific namespace.
* `SelfSubjectRulesReview` - A review which returns the set of actions a user can perform within a namespace. Useful for users to quickly summarize their own access, or for UIs to hide/show actions.
>>>
Context after:
These APIs can be queried by creating normal Kubernetes resources, where the response "status"
field of the returned object is the result of the query.

----- UNIT 16 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Sysctl
Type: list
Context before:
By default, all safe sysctls are allowed.
UNIT TEXT:
<<<
- `forbiddenSysctls` - excludes specific sysctls. You can forbid a combination of safe and unsafe sysctls in the list. To forbid setting any sysctls, use `*` on its own.
- `allowedUnsafeSysctls` - allows specific sysctls that had been disallowed by the default list, so long as these are not listed in `forbiddenSysctls`.
>>>
Context after:
Refer to the [Sysctl documentation](
/docs/tasks/administer-cluster/sysctl-cluster/#podsecuritypolicy).

----- UNIT 17 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > FlexVolume drivers
Type: code_block
Context before:
For example:
UNIT TEXT:
<<<
```yaml
apiVersion: policy/v1beta1
kind: PodSecurityPolicy
metadata:
  name: allow-flex-volumes
spec:
  # ... other spec fields
  volumes:
    - flexVolume
  allowedFlexVolumes:
    - driver: example/lvm
    - driver: example/cifs
```
>>>

----- UNIT 18 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Using Flags for Your Authorization Module
Type: paragraph
Context before:
You must include a flag in your policy to indicate which authorization module
your policies include:
UNIT TEXT:
<<<
The following flags can be used:
>>>
Context after:
* `--authorization-mode=ABAC` Attribute-Based Access Control (ABAC) mode allows you to configure policies using local files.
  * `--authorization-mode=RBAC` Role-based access control (RBAC) mode allows you to create and store policies using the Kubernetes API.
  * `--authorization-mode=Webhook` WebHook is an HTTP callback mode that allows you to manage authorization using a remote REST endpoint.
  * `--authorization-mode=Node` Node authorization is a special-purpose authorization mode that specifically authorizes API requests made by kubelets.
  * `--authorization-mode=AlwaysDeny` This flag bl

----- UNIT 19 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Seccomp
Type: paragraph
Context before:
Note:
  The `--seccomp-profile-root` flag is deprecated since Kubernetes
  v1.19. Users are encouraged to use the default path.
UNIT TEXT:
<<<
**seccomp.security.alpha.kubernetes.io/allowedProfileNames** - Annotation that
specifies which values are allowed for the pod seccomp annotations. Specified as
a comma-delimited list of allowed values. Possible values are those listed
above, plus `*` to allow all profiles. Absence of this annotation means that the
default cannot be changed.
>>>

----- UNIT 20 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
UNIT TEXT:
<<<
Define the example PodSecurityPolicy object in a file. This is a policy that
simply prevents the creation of privileged pods.
The name of a PodSecurityPolicy object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
[[codenew file="policy/example-psp.yaml"]]

----- UNIT 21 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: code_block
Context before:
```bash
kubectl auth can-i create deployments --namespace dev
```
UNIT TEXT:
<<<
```
yes
```
>>>
Context after:
```shell
kubectl auth can-i create deployments --namespace prod
```

----- UNIT 22 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: code_block
Context before:
`kubectl` provides the `auth can-i` subcommand for quickly querying the API authorization layer.
The command uses the `SelfSubjectAccessReview` API to determine if the current user can perform
a given action, and works regardless of the authorization mode used.
UNIT TEXT:
<<<
```bash
kubectl auth can-i create deployments --namespace dev
```
>>>
Context after:
```
yes
```

----- UNIT 23 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > What's next
Type: list
UNIT TEXT:
<<<
* To learn more about Authentication, see **Authentication** in [Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access/).
* To learn more about Admission Control, see [Using Admission Controllers](/docs/reference/access-authn-authz/admission-controllers/).
>>>

----- UNIT 24 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Seccomp
Type: paragraph
UNIT TEXT:
<<<
As of Kubernetes v1.19, you can use the `seccompProfile` field in the
`securityContext` of Pods or containers to [control use of seccomp
profiles](/docs/tutorials/clusters/seccomp). In prior versions, seccomp was
controlled by adding annotations to a Pod. The same PodSecurityPolicies can be
used with either version to enforce how these fields or annotations are applied.
>>>
Context after:
**seccomp.security.alpha.kubernetes.io/defaultProfileName** - Annotation that
specifies the default seccomp profile to apply to containers. Possible values
are:

----- UNIT 25 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
Context before:
Writeable hostPath directory volumes allow containers to write
to the filesystem in ways that let them traverse the host filesystem outside the `pathPrefix`.
`readOnly: true`, available in Kubernetes 1.11+, must be used on **all** `allowedHostPaths`
to effectively limit access to the specified `pathPrefix`.
UNIT TEXT:
<<<
**ReadOnlyRootFilesystem** - Requires that containers must run with a read-only
root filesystem (i.e. no writable layer).
>>>

----- UNIT 26 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Clean up
Type: code_block
Context before:
Note that `PodSecurityPolicy` resources are not namespaced, and must be cleaned
up separately:
UNIT TEXT:
<<<
```shell
kubectl-admin delete psp example
podsecuritypolicy "example" deleted
```
>>>

----- UNIT 27 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview
Type: paragraph
Context before:
In Kubernetes, you must be authenticated (logged in) before your request can be
authorized (granted permission to access). For information about authentication,
see [Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access/).
UNIT TEXT:
<<<
Kubernetes expects attributes that are common to REST API requests. This means
that Kubernetes authorization works with existing organization-wide or
cloud-provider-wide access control systems which may handle other APIs besides
the Kubernetes API.
>>>

----- UNIT 28 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Clean up
Type: paragraph
Context before:
```shell
kubectl-admin delete ns psp-example
namespace "psp-example" deleted
```
UNIT TEXT:
<<<
Note that `PodSecurityPolicy` resources are not namespaced, and must be cleaned
up separately:
>>>
Context after:
```shell
kubectl-admin delete psp example
podsecuritypolicy "example" deleted
```

----- UNIT 29 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Host namespaces
Type: paragraph
Context before:
**HostPID** - Controls whether the pod containers can share the host process ID
namespace. Note that when paired with ptrace this can be used to escalate
privileges outside of the container (ptrace is forbidden by default).
UNIT TEXT:
<<<
**HostIPC** - Controls whether the pod containers can share the host IPC
namespace.
>>>
Context after:
**HostNetwork** - Controls whether the pod may use the node network
namespace. Doing so gives the pod access to the loopback device, services
listening on localhost, and could be used to snoop on network activity of other
pods on the same node.

----- UNIT 30 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Privilege escalation via pod creation
Type: paragraph
UNIT TEXT:
<<<
Users who have the ability to create pods in a namespace can potentially
escalate their privileges within that namespace. They can create pods that
access their privileges within that namespace. They can create pods that access
secrets the user cannot themselves read, or that run under a service account
with different/greater permissions.
>>>
Context after:
Caution:
System administrators, use care when granting access to pod creation. A user
granted permission to create pods (or controllers that create pods) in the
namespace can: read all secrets in the namespace; read all config maps in the
namespace; and impersonate any service account in the namespace and take any
action the account could take. This applies regardless of authorization mode.

----- UNIT 31 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes
Type: list
Context before:
The Kubernetes API server may authorize a request using one of several authorization modes:
UNIT TEXT:
<<<
* **Node** - A special-purpose authorization mode that grants permissions to kubelets based on the pods they are scheduled to run. To learn more about using the Node authorization mode, see [Node Authorization](/docs/reference/access-authn-authz/node/).
 * **ABAC** - Attribute-based access control (ABAC) defines an access control paradigm whereby access rights are granted to users through the use of policies which combine attributes together. The policies can use any type of attributes (user attributes, resource attributes, object, environment attributes, etc). To learn more about using the ABAC mode, see [ABAC Mode](/docs/reference/access-authn-authz/abac/).
 * **RBAC** - Role-based access control (RBAC) is a method of regulating access to computer or network resources based on the roles of individual users within an enterprise. In this context, access is the ability of an individual user to perform a specific task, such as view, create, or modify a file. To learn more about using the RBAC mode, see [RBAC Mode](/docs/reference/access-authn-authz/rbac/)
   * When specified RBAC (Role-Based Access Control) uses the `rbac.authorization.k8s.io` API group to drive authorization decisions, allowing admins to dynamically configure permission policies through the Kubernetes API.
   * To enable RBAC, start the apiserver with `--authorization-mode=RBAC`.
 * **Webhook** - A WebHook is an HTTP callback: an HTTP POST that occurs when something happens; a simple event-notification via HTTP POST. A web application implementing WebHooks will POST a message to a URL when certain things happen. To learn more about using the Webhook mode, see [Webhook Mode](/docs/reference/access-authn-authz/webhook/).
>>>

----- UNIT 32 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Using Flags for Your Authorization Module
Type: paragraph
UNIT TEXT:
<<<
You must include a flag in your policy to indicate which authorization module
your policies include:
>>>
Context after:
The following flags can be used:

----- UNIT 33 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Capabilities
Type: paragraph
Context before:
**AllowedCapabilities** - Provides a list of capabilities that are allowed to be added
to a container. The default set of capabilities are implicitly allowed. The
empty set means that no additional capabilities may be added beyond the default
set. `*` can be used to allow all capabilities.
UNIT TEXT:
<<<
**RequiredDropCapabilities** - The capabilities which must be dropped from
containers. These capabilities are removed from the default set, and must not be
added. Capabilities listed in `RequiredDropCapabilities` must not be included in
`AllowedCapabilities` or `DefaultAddCapabilities`.
>>>
Context after:
**DefaultAddCapabilities** - The capabilities which are added to containers by
default, in addition to the runtime defaults. See the [Docker
documentation](https://docs.docker.com/engine/reference/run/#runtime-privilege-and-linux-capabilities)
for the default list of capabilities when using the Docker runtime.

----- UNIT 34 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: paragraph
Context before:
of the first range as the default. Validates against all ranges.
- *MustRunAsNonRoot* - Requires that the pod be submitted with a non-zero
`runAsUser` or have the `USER` directive defined (using a numeric UID) in the
image. Pods which have specified neither `runAsNonRoot` nor `runAsUser` settings
will be mutated to set `runAsNonRoot=true`, thus requiring a defined non-zero
numeric `USER` directive in the container. No default provided. Setting
`allowPrivilegeEscalation=false` is strongly recommended with this strategy.
- *RunAsAny* - No default provided. Allows any `runAsUser` to be specified.
UNIT TEXT:
<<<
**RunAsGroup** - Controls which primary group ID the containers are run with.
>>>
Context after:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Does not require that RunAsGroup be specified. However, when RunAsGroup
is specified, they have to fall in the defined range.
- *RunAsAny* - No default provided. Allows any `runAsGroup` to be specified.

----- UNIT 35 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: paragraph
UNIT TEXT:
<<<
**RunAsUser** - Controls which user ID the containers are run with.
>>>
Context after:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MustRunAsNonRoot* - Requires that the pod be submitted with a non-zero
`runAsUser` or have the `USER` directive defined (using a numeric UID) in the
image. Pods which have specified neither `runAsNonRoot` nor `runAsUser` settings
will be mutated to set `runAsNonRoot=true`, thus requiring a defined non-zero
numeric `USER` directive in the container. No default provided. Setting
`allowPrivilegeEscalation=false` is strongly recommended with this

----- UNIT 36 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Privilege escalation via pod creation
Type: paragraph
Context before:
Users who have the ability to create pods in a namespace can potentially
escalate their privileges within that namespace. They can create pods that
access their privileges within that namespace. They can create pods that access
secrets the user cannot themselves read, or that run under a service account
with different/greater permissions.
UNIT TEXT:
<<<
Caution:
System administrators, use care when granting access to pod creation. A user
granted permission to create pods (or controllers that create pods) in the
namespace can: read all secrets in the namespace; read all config maps in the
namespace; and impersonate any service account in the namespace and take any
action the account could take. This applies regardless of authorization mode.
>>>

----- UNIT 37 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
```shell
kubectl-user create -f- <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: privileged
spec:
  containers:
    - name: pause
      image: k8s.gcr.io/pause
      securityContext:
        privileged: true
EOF
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
Error from server (Forbidden): error when creating "STDIN": pods "privileged" is forbidden: unable to validate against any pod security policy: [spec.containers[0].securityContext.privileged: Invalid value: true: Privileged containers are not allowed]
```

----- UNIT 38 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Capabilities
Type: paragraph
Context before:
The following fields take a list of capabilities, specified as the capability
name in ALL_CAPS without the `CAP_` prefix.
UNIT TEXT:
<<<
**AllowedCapabilities** - Provides a list of capabilities that are allowed to be added
to a container. The default set of capabilities are implicitly allowed. The
empty set means that no additional capabilities may be added beyond the default
set. `*` can be used to allow all capabilities.
>>>
Context after:
**RequiredDropCapabilities** - The capabilities which must be dropped from
containers. These capabilities are removed from the default set, and must not be
added. Capabilities listed in `RequiredDropCapabilities` must not be included in
`AllowedCapabilities` or `DefaultAddCapabilities`.

----- UNIT 39 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Run another pod
Type: paragraph
Context before:
```shell
kubectl-admin create rolebinding default:psp:unprivileged \
    --role=psp:unprivileged \
    --serviceaccount=psp-example:default
rolebinding "default:psp:unprivileged" created
```
UNIT TEXT:
<<<
Now if you give it a minute to retry, the replicaset-controller should
eventually succeed in creating the pod:
>>>
Context after:
```shell
kubectl-user get pods --watch
NAME                    READY     STATUS    RESTARTS   AGE
pause-7774d79b5-qrgcb   0/1       Pending   0         1s
pause-7774d79b5-qrgcb   0/1       Pending   0         1s
pause-7774d79b5-qrgcb   0/1       ContainerCreating   0         1s
pause-7774d79b5-qrgcb   1/1       Running   0         2s
```

----- UNIT 40 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Privilege Escalation
Type: paragraph
Context before:
**AllowPrivilegeEscalation** - Gates whether or not a user is allowed to set the
security context of a container to `allowPrivilegeEscalation=true`. This
defaults to allowed so as to not break setuid binaries. Setting it to `false`
ensures that no child process of a container can gain more privileges than its parent.
UNIT TEXT:
<<<
**DefaultAllowPrivilegeEscalation** - Sets the default for the
`allowPrivilegeEscalation` option. The default behavior without this is to allow
privilege escalation so as to not break setuid binaries. If that behavior is not
desired, this field can be used to default to disallow, while still permitting
pods to request `allowPrivilegeEscalation` explicitly.
>>>

Now answer with 40 JSON lines, n = 1..40.