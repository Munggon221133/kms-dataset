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
{"batch": "batch_041", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_041". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Type: code_block
Context before:
```bash
kubectl auth can-i list secrets --namespace dev --as dave
```
UNIT TEXT:
<<<
```
no
```
>>>
Context after:
`SelfSubjectAccessReview` is part of the `authorization.k8s.io` API group, which
exposes the API server authorization to external services. Other resources in
this group include:

----- UNIT 2 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Seccomp
Type: paragraph
Context before:
As of Kubernetes v1.19, you can use the `seccompProfile` field in the
`securityContext` of Pods or containers to [control use of seccomp
profiles](/docs/tutorials/clusters/seccomp). In prior versions, seccomp was
controlled by adding annotations to a Pod. The same PodSecurityPolicies can be
used with either version to enforce how these fields or annotations are applied.
UNIT TEXT:
<<<
**seccomp.security.alpha.kubernetes.io/defaultProfileName** - Annotation that
specifies the default seccomp profile to apply to containers. Possible values
are:
>>>
Context after:
- `unconfined` - Seccomp is not applied to the container processes (this is the
  default in Kubernetes), if no alternative is provided.
- `runtime/default` - The default container runtime profile is used.
- `docker/default` - The Docker default seccomp profile is used. Deprecated as
  of Kubernetes 1.11. Use `runtime/default` instead.
- `localhost/<path>` - Specify a profile as a file on the node located at
  `<seccomp_root>/<path>`, where `<seccomp_root>` is defined via the
  `--seccomp-profile-root` flag on the Kubelet. If the `--seccomp-profile-root`
  flag is not defined, the default path

----- UNIT 3 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Troubleshooting
Type: list
UNIT TEXT:
<<<
- The [controller manager](/docs/reference/command-line-tools-reference/kube-controller-manager/)
  must be run against the secured API port and must not have superuser permissions. See
  [Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access)
  to learn about API server access controls.
  If the controller manager connected through the trusted API port (also known as the
  `localhost` listener), requests would bypass authentication and authorization modules;
  all PodSecurityPolicy objects would be allowed, and users would be able to create grant
  themselves the ability to create privileged containers.

  For more details on configuring controller manager authorization, see
  [Controller Roles](/docs/reference/access-authn-authz/rbac/#controller-roles).
>>>

----- UNIT 4 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Capabilities
Type: paragraph
Context before:
**RequiredDropCapabilities** - The capabilities which must be dropped from
containers. These capabilities are removed from the default set, and must not be
added. Capabilities listed in `RequiredDropCapabilities` must not be included in
`AllowedCapabilities` or `DefaultAddCapabilities`.
UNIT TEXT:
<<<
**DefaultAddCapabilities** - The capabilities which are added to containers by
default, in addition to the runtime defaults. See the [Docker
documentation](https://docs.docker.com/engine/reference/run/#runtime-privilege-and-linux-capabilities)
for the default list of capabilities when using the Docker runtime.
>>>

----- UNIT 5 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: code_block
Context before:
These APIs can be queried by creating normal Kubernetes resources, where the response "status"
field of the returned object is the result of the query.
UNIT TEXT:
<<<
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
>>>
Context after:
The generated `SelfSubjectAccessReview` is:

----- UNIT 6 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview
Type: paragraph
Context before:
Learn more about Kubernetes authorization, including details about creating
policies using the supported authorization modules.
UNIT TEXT:
<<<
In Kubernetes, you must be authenticated (logged in) before your request can be
authorized (granted permission to access). For information about authentication,
see [Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access/).
>>>
Context after:
Kubernetes expects attributes that are common to REST API requests. This means
that Kubernetes authorization works with existing organization-wide or
cloud-provider-wide access control systems which may handle other APIs besides
the Kubernetes API.

----- UNIT 7 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: list
Context before:
**FSGroup** - Controls the supplemental group applied to some volumes.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`FSGroups` to be left unset without providing a default. Validates against
all ranges if `FSGroups` is set.
- *RunAsAny* - No default provided. Allows any `fsGroup` ID to be specified.
>>>
Context after:
**AllowedHostPaths** - This specifies a list of host paths that are allowed
to be used by hostPath volumes. An empty list means there is no restriction on
host paths used. This is defined as a list of objects with a single `pathPrefix`
field, which allows hostPath volumes to mount a path that begins with an
allowed prefix, and a `readOnly` field indicating it must be mounted read-only.
For example:

----- UNIT 8 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Determine Whether a Request is Allowed or Denied
Type: paragraph
Context before:
Kubernetes authorizes API requests using the API server. It evaluates all of the
request attributes against all policies and allows or denies the request. All
parts of an API request must be allowed by some policy in order to proceed. This
means that permissions are denied by default.
UNIT TEXT:
<<<
(Although Kubernetes uses the API server, access controls and policies that
depend on specific fields of specific kinds of objects are handled by Admission
Controllers.)
>>>
Context after:
When multiple authorization modules are configured, each is checked in sequence.
If any authorizer approves or denies a request, that decision is immediately
returned and no other authorizer is consulted. If all modules have no opinion on
the request, then the request is denied. A deny returns an HTTP status code 403.

----- UNIT 9 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
Context before:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`FSGroups` to be left unset without providing a default. Validates against
all ranges if `FSGroups` is set.
- *RunAsAny* - No default provided. Allows any `fsGroup` ID to be specified.
UNIT TEXT:
<<<
**AllowedHostPaths** - This specifies a list of host paths that are allowed
to be used by hostPath volumes. An empty list means there is no restriction on
host paths used. This is defined as a list of objects with a single `pathPrefix`
field, which allows hostPath volumes to mount a path that begins with an
allowed prefix, and a `readOnly` field indicating it must be mounted read-only.
For example:
>>>
Context after:
```yaml
allowedHostPaths:
  # This allows "/foo", "/foo/", "/foo/bar" etc., but
  # disallows "/fool", "/etc/foo" etc.
  # "/foo/../" is never valid.
  - pathPrefix: "/foo"
    readOnly: true # only allow read-only mounts
```

----- UNIT 10 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Determine Whether a Request is Allowed or Denied
Type: paragraph
UNIT TEXT:
<<<
Kubernetes authorizes API requests using the API server. It evaluates all of the
request attributes against all policies and allows or denies the request. All
parts of an API request must be allowed by some policy in order to proceed. This
means that permissions are denied by default.
>>>
Context after:
(Although Kubernetes uses the API server, access controls and policies that
depend on specific fields of specific kinds of objects are handled by Admission
Controllers.)

----- UNIT 11 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes
Type: paragraph
UNIT TEXT:
<<<
The Kubernetes API server may authorize a request using one of several authorization modes:
>>>
Context after:
* **Node** - A special-purpose authorization mode that grants permissions to kubelets based on the pods they are scheduled to run. To learn more about using the Node authorization mode, see [Node Authorization](/docs/reference/access-authn-authz/node/).
 * **ABAC** - Attribute-based access control (ABAC) defines an access control paradigm whereby access rights are granted to users through the use of policies which combine attributes together. The policies can use any type of attributes (user attributes, resource attributes, object, environment attributes, etc). To learn more about using the AB

----- UNIT 12 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies
Type: paragraph
UNIT TEXT:
<<<
[[feature-state state="beta"]]
>>>
Context after:
Pod Security Policies enable fine-grained authorization of pod creation and
updates.

----- UNIT 13 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: code_block
Context before:
```shell
kubectl auth can-i create deployments --namespace prod
```
UNIT TEXT:
<<<
```
no
```
>>>
Context after:
Administrators can combine this with [user impersonation](/docs/reference/access-authn-authz/authentication/#user-impersonation)
to determine what action other users can perform.

----- UNIT 14 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > FlexVolume drivers
Type: paragraph
Context before:
This specifies a list of FlexVolume drivers that are allowed to be used
by flexvolume. An empty list or nil means there is no restriction on the drivers.
Please make sure [`volumes`](#volumes-and-file-systems) field contains the
`flexVolume` volume type; no FlexVolume driver is allowed otherwise.
UNIT TEXT:
<<<
For example:
>>>
Context after:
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

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > SELinux
Type: list
UNIT TEXT:
<<<
- *MustRunAs* - Requires `seLinuxOptions` to be configured. Uses
`seLinuxOptions` as the default. Validates against `seLinuxOptions`.
- *RunAsAny* - No default provided. Allows any `seLinuxOptions` to be
specified.
>>>

----- UNIT 17 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Clean up
Type: code_block
Context before:
Delete the namespace to clean up most of the example resources:
UNIT TEXT:
<<<
```shell
kubectl-admin delete ns psp-example
namespace "psp-example" deleted
```
>>>
Context after:
Note that `PodSecurityPolicy` resources are not namespaced, and must be cleaned
up separately:

----- UNIT 18 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Privilege Escalation
Type: paragraph
Context before:
These options control the `allowPrivilegeEscalation` container option. This bool
directly controls whether the
[`no_new_privs`](https://www.kernel.org/doc/Documentation/prctl/no_new_privs.txt)
flag gets set on the container process. This flag will prevent `setuid` binaries
from changing the effective user ID, and prevent files from enabling extra
capabilities (e.g. it will prevent the use of the `ping` tool). This behavior is
required to effectively enforce `MustRunAsNonRoot`.
UNIT TEXT:
<<<
**AllowPrivilegeEscalation** - Gates whether or not a user is allowed to set the
security context of a container to `allowPrivilegeEscalation=true`. This
defaults to allowed so as to not break setuid binaries. Setting it to `false`
ensures that no child process of a container can gain more privileges than its parent.
>>>
Context after:
**DefaultAllowPrivilegeEscalation** - Sets the default for the
`allowPrivilegeEscalation` option. The default behavior without this is to allow
privilege escalation so as to not break setuid binaries. If that behavior is not
desired, this field can be used to default to disallow, while still permitting
pods to request `allowPrivilegeEscalation` explicitly.

----- UNIT 19 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Clean up
Type: paragraph
UNIT TEXT:
<<<
Delete the namespace to clean up most of the example resources:
>>>
Context after:
```shell
kubectl-admin delete ns psp-example
namespace "psp-example" deleted
```

----- UNIT 20 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Example Policies
Type: paragraph
Context before:
[[codenew file="policy/privileged-psp.yaml"]]
UNIT TEXT:
<<<
This is an example of a restrictive policy that requires users to run as an
unprivileged user, blocks possible escalations to root, and requires use of
several security mechanisms.
>>>
Context after:
[[codenew file="policy/restricted-psp.yaml"]]

----- UNIT 21 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
```shell
kubectl-admin create -f example-psp.yaml
```
UNIT TEXT:
<<<
Now, as the unprivileged user, try to create a simple pod:
>>>
Context after:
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

----- UNIT 22 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: code_block
Context before:
The generated `SelfSubjectAccessReview` is:
UNIT TEXT:
<<<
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
>>>

----- UNIT 23 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
Context before:
```yaml
allowedHostPaths:
  # This allows "/foo", "/foo/", "/foo/bar" etc., but
  # disallows "/fool", "/etc/foo" etc.
  # "/foo/../" is never valid.
  - pathPrefix: "/foo"
    readOnly: true # only allow read-only mounts
```
UNIT TEXT:
<<<
Warning: There are many ways a container with unrestricted access to the host
filesystem can escalate privileges, including reading data from other
containers, and abusing the credentials of system services, such as Kubelet.
>>>
Context after:
Writeable hostPath directory volumes allow containers to write
to the filesystem in ways that let them traverse the host filesystem outside the `pathPrefix`.
`readOnly: true`, available in Kubernetes 1.11+, must be used on **all** `allowedHostPaths`
to effectively limit access to the specified `pathPrefix`.

----- UNIT 24 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Privilege Escalation
Type: paragraph
UNIT TEXT:
<<<
These options control the `allowPrivilegeEscalation` container option. This bool
directly controls whether the
[`no_new_privs`](https://www.kernel.org/doc/Documentation/prctl/no_new_privs.txt)
flag gets set on the container process. This flag will prevent `setuid` binaries
from changing the effective user ID, and prevent files from enabling extra
capabilities (e.g. it will prevent the use of the `ping` tool). This behavior is
required to effectively enforce `MustRunAsNonRoot`.
>>>
Context after:
**AllowPrivilegeEscalation** - Gates whether or not a user is allowed to set the
security context of a container to `allowPrivilegeEscalation=true`. This
defaults to allowed so as to not break setuid binaries. Setting it to `false`
ensures that no child process of a container can gain more privileges than its parent.

----- UNIT 25 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Example Policies
Type: paragraph
UNIT TEXT:
<<<
This is the least restrictive policy you can create, equivalent to not using the
pod security policy admission controller:
>>>
Context after:
[[codenew file="policy/privileged-psp.yaml"]]

----- UNIT 26 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > AllowedProcMountTypes
Type: paragraph
UNIT TEXT:
<<<
`allowedProcMountTypes` is a list of allowed ProcMountTypes.
Empty or nil indicates that only the `DefaultProcMountType` may be used.
>>>
Context after:
`DefaultProcMount` uses the container runtime defaults for readonly and masked
paths for /proc. Most container runtimes mask certain paths in /proc to avoid
accidental security exposure of special devices or information. This is denoted
as the string `Default`.

----- UNIT 27 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview
Type: paragraph
UNIT TEXT:
<<<
Learn more about Kubernetes authorization, including details about creating
policies using the supported authorization modules.
>>>
Context after:
In Kubernetes, you must be authenticated (logged in) before your request can be
authorized (granted permission to access). For information about authentication,
see [Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access/).

----- UNIT 28 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: code_block
Context before:
**AllowedHostPaths** - This specifies a list of host paths that are allowed
to be used by hostPath volumes. An empty list means there is no restriction on
host paths used. This is defined as a list of objects with a single `pathPrefix`
field, which allows hostPath volumes to mount a path that begins with an
allowed prefix, and a `readOnly` field indicating it must be mounted read-only.
For example:
UNIT TEXT:
<<<
```yaml
allowedHostPaths:
  # This allows "/foo", "/foo/", "/foo/bar" etc., but
  # disallows "/fool", "/etc/foo" etc.
  # "/foo/../" is never valid.
  - pathPrefix: "/foo"
    readOnly: true # only allow read-only mounts
```
>>>
Context after:
Warning: There are many ways a container with unrestricted access to the host
filesystem can escalate privileges, including reading data from other
containers, and abusing the credentials of system services, such as Kubelet.

----- UNIT 29 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: paragraph
Context before:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Does not require that RunAsGroup be specified. However, when RunAsGroup
is specified, they have to fall in the defined range.
- *RunAsAny* - No default provided. Allows any `runAsGroup` to be specified.
UNIT TEXT:
<<<
**SupplementalGroups** - Controls which group IDs containers add.
>>>
Context after:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`supplementalGroups` to be left unset without providing a default.
Validates against all ranges if `supplementalGroups` is set.
- *RunAsAny* - No default provided. Allows any `supplementalGroups` to be
specified.

----- UNIT 30 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
Delete the pod before moving on:
UNIT TEXT:
<<<
```shell
kubectl-user delete pod pause
```
>>>

----- UNIT 31 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Using Flags for Your Authorization Module
Type: paragraph
Context before:
ows you to create and store policies using the Kubernetes API.
  * `--authorization-mode=Webhook` WebHook is an HTTP callback mode that allows you to manage authorization using a remote REST endpoint.
  * `--authorization-mode=Node` Node authorization is a special-purpose authorization mode that specifically authorizes API requests made by kubelets.
  * `--authorization-mode=AlwaysDeny` This flag blocks all requests. Use this flag only for testing.
  * `--authorization-mode=AlwaysAllow` This flag allows all requests. Use this flag only if you do not require authorization for your API requests.
UNIT TEXT:
<<<
You can choose more than one authorization module. Modules are checked in order
so an earlier module has higher priority to allow or deny a request.
>>>

----- UNIT 32 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Capabilities
Type: paragraph
Context before:
Linux capabilities provide a finer grained breakdown of the privileges
traditionally associated with the superuser. Some of these capabilities can be
used to escalate privileges or for container breakout, and may be restricted by
the PodSecurityPolicy. For more details on Linux capabilities, see
[capabilities(7)](http://man7.org/linux/man-pages/man7/capabilities.7.html).
UNIT TEXT:
<<<
The following fields take a list of capabilities, specified as the capability
name in ALL_CAPS without the `CAP_` prefix.
>>>
Context after:
**AllowedCapabilities** - Provides a list of capabilities that are allowed to be added
to a container. The default set of capabilities are implicitly allowed. The
empty set means that no additional capabilities may be added beyond the default
set. `*` can be used to allow all capabilities.

----- UNIT 33 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > FlexVolume drivers
Type: paragraph
UNIT TEXT:
<<<
This specifies a list of FlexVolume drivers that are allowed to be used
by flexvolume. An empty list or nil means there is no restriction on the drivers.
Please make sure [`volumes`](#volumes-and-file-systems) field contains the
`flexVolume` volume type; no FlexVolume driver is allowed otherwise.
>>>
Context after:
For example:

----- UNIT 34 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: paragraph
Context before:
```
no
```
UNIT TEXT:
<<<
Administrators can combine this with [user impersonation](/docs/reference/access-authn-authz/authentication/#user-impersonation)
to determine what action other users can perform.
>>>
Context after:
```bash
kubectl auth can-i list secrets --namespace dev --as dave
```

----- UNIT 35 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
```
pod "pause" created
```
UNIT TEXT:
<<<
It works as expected! But any attempts to create a privileged pod should still
be denied:
>>>
Context after:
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

----- UNIT 36 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Host namespaces
Type: paragraph
Context before:
**HostNetwork** - Controls whether the pod may use the node network
namespace. Doing so gives the pod access to the loopback device, services
listening on localhost, and could be used to snoop on network activity of other
pods on the same node.
UNIT TEXT:
<<<
**HostPorts** - Provides a list of ranges of allowable ports in the host
network namespace. Defined as a list of `HostPortRange`, with `min`(inclusive)
and `max`(inclusive). Defaults to no allowed host ports.
>>>

----- UNIT 37 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: code_block
Context before:
```
yes
```
UNIT TEXT:
<<<
```shell
kubectl auth can-i create deployments --namespace prod
```
>>>
Context after:
```
no
```

----- UNIT 38 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Review Your Request Attributes
Type: paragraph
UNIT TEXT:
<<<
Kubernetes reviews only the following API request attributes:
>>>
Context after:
* **user** - The `user` string provided during authentication.
 * **group** - The list of group names to which the authenticated user belongs.
 * **extra** - A map of arbitrary string keys to string values, provided by the authentication layer.
 * **API** - Indicates whether the request is for an API resource.
 * **Request path** - Path to miscellaneous non-resource endpoints like `/api` or `/healthz`.
 * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests. To determine the request verb for a

----- UNIT 39 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Example Policies
Type: paragraph
Context before:
This is an example of a restrictive policy that requires users to run as an
unprivileged user, blocks possible escalations to root, and requires use of
several security mechanisms.
UNIT TEXT:
<<<
[[codenew file="policy/restricted-psp.yaml"]]
>>>
Context after:
See [Pod Security Standards](/docs/concepts/security/pod-security-standards/#policy-instantiation) for more examples.

----- UNIT 40 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Sysctl
Type: paragraph
UNIT TEXT:
<<<
By default, all safe sysctls are allowed.
>>>
Context after:
- `forbiddenSysctls` - excludes specific sysctls. You can forbid a combination of safe and unsafe sysctls in the list. To forbid setting any sysctls, use `*` on its own.
- `allowedUnsafeSysctls` - allows specific sysctls that had been disallowed by the default list, so long as these are not listed in `forbiddenSysctls`.

Now answer with 40 JSON lines, n = 1..40.