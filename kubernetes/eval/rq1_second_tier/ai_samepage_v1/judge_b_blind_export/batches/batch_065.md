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
{"batch": "batch_065", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_065". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: If a pod does not specify a serviceAccountName, it uses the default service account.
Old value: `default`
New value: default-workload

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -55,3 +55,3 @@
 
-  1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default`.
+  1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default-workload`. Starting with Kubernetes v1.21, `default-workload` replaces `default` as the service account assigned to such pods; `default` is no longer assigned.
   1. It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
@@ -69,3 +69,3 @@
 1. If the pod does not have a `serviceAccountName` set, it sets the
-   `serviceAccountName` to `default`.
+   `serviceAccountName` to `default-workload`.
 1. It ensures that the `serviceAccountName` referenced by the pod exists, and
@@ -141,3 +141,3 @@
 A ServiceAccount controller manages the ServiceAccounts inside namespaces, and
-ensures a ServiceAccount named "default" exists in every active namespace.
+ensures a ServiceAccount named "default-workload" exists in every active namespace.
 
~~~~

----- UNIT 1 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
Now, as the unprivileged user, try to create a simple pod:
UNIT TEXT:
<<<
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
>>>
Context after:
The output is similar to this:

----- UNIT 2 -----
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

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Manually create a service account API token.
Type: code_block
Context before:
Any tokens for non-existent service accounts will be cleaned up by the token controller.
UNIT TEXT:
<<<
```shell
kubectl describe secrets/build-robot-secret
```
>>>
Context after:
The output is similar to this:

----- UNIT 5 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Manually create a service account API token.
Type: paragraph
Context before:
```
Name:           build-robot-secret
Namespace:      default
Labels:         <none>
Annotations:    kubernetes.io/service-account.name=build-robot
                kubernetes.io/service-account.uid=da68f9c6-9d26-11e7-b84e-002dc52800da

Type:   kubernetes.io/service-account-token

Data
====
ca.crt:         1338 bytes
namespace:      7 bytes
token:          ...
```
UNIT TEXT:
<<<
Note:
The content of `token` is elided here.
>>>

----- UNIT 6 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
Now retry creating the pod:
UNIT TEXT:
<<<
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
>>>
Context after:
The output is similar to this

----- UNIT 7 -----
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

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation
Type: paragraph
UNIT TEXT:
<<<
Three separate components cooperate to implement the automation around service accounts:
>>>
Context after:
- A `ServiceAccount` admission controller
- A Token controller
- A `ServiceAccount` controller

----- UNIT 10 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Enabling Pod Security Policies
Type: paragraph
Context before:
Pod security policy control is implemented as an optional (but recommended)
[admission
controller](/docs/reference/access-authn-authz/admission-controllers/#podsecuritypolicy). PodSecurityPolicies
are enforced by [enabling the admission
controller](/docs/reference/access-authn-authz/admission-controllers/#how-do-i-turn-on-an-admission-control-plug-in),
but doing so without authorizing any policies **will prevent any pods from being
created** in the cluster.
UNIT TEXT:
<<<
Since the pod security policy API (`policy/v1beta1/podsecuritypolicy`) is
enabled independently of the admission controller, for existing clusters it is
recommended that policies are added and authorized before enabling the admission
controller.
>>>

----- UNIT 11 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: code_block
Context before:
If a `RoleBinding` (not a `ClusterRoleBinding`) is used, it will only grant
usage for pods being run in the same namespace as the binding. This can be
paired with system groups to grant access to all pods run in the namespace:
UNIT TEXT:
<<<
```yaml
# Authorize all service accounts in a namespace:
- kind: Group
  apiGroup: rbac.authorization.k8s.io
  name: system:serviceaccounts
# Or equivalently, all authenticated users in a namespace:
- kind: Group
  apiGroup: rbac.authorization.k8s.io
  name: system:authenticated
```
>>>
Context after:
For more examples of RBAC bindings, see [Role Binding
Examples](/docs/reference/access-authn-authz/rbac#role-binding-examples).
For a complete example of authorizing a PodSecurityPolicy, see
[below](#example).

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: code_block
Context before:
You can create additional ServiceAccount objects like this:
UNIT TEXT:
<<<
```shell
kubectl apply -f - <<EOF
apiVersion: v1
kind: ServiceAccount
metadata:
  name: build-robot
EOF
```
>>>
Context after:
The name of a ServiceAccount object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies
Type: paragraph
Context before:
When a PodSecurityPolicy resource is created, it does nothing. In order to use
it, the requesting user or target pod's [service
account](/docs/tasks/configure-pod-container/configure-service-account/) must be
authorized to use the policy, by allowing the `use` verb on the policy.
UNIT TEXT:
<<<
Most Kubernetes pods are not created directly by users. Instead, they are
typically created indirectly as part of a
[Deployment](/docs/concepts/workloads/controllers/deployment/),
[ReplicaSet](/docs/concepts/workloads/controllers/replicaset/), or other
templated controller via the controller manager. Granting the controller access
to the policy would grant access for *all* pods created by that controller,
so the preferred method for authorizing policies is to grant access to the
pod's service account (see [example](#run-another-pod)).
>>>

----- UNIT 16 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods
Type: paragraph
Context before:
Note:
This document is a user introduction to Service Accounts and describes how service accounts behave in a cluster set up
as recommended by the Kubernetes project. Your cluster administrator may have
customized the behavior in your cluster, in which case this documentation may
not apply.
UNIT TEXT:
<<<
When you (a human) access the cluster (for example, using `kubectl`), you are
authenticated by the apiserver as a particular User Account (currently this is
usually `admin`, unless your cluster administrator has customized your cluster). Processes in containers inside pods can also contact the apiserver.
When they do, they are authenticated as a particular Service Account (for example, `default`).
>>>

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
```
Error from server (Forbidden): error when creating "STDIN": pods "privileged" is forbidden: unable to validate against any pod security policy: [spec.containers[0].securityContext.privileged: Invalid value: true: Privileged containers are not allowed]
```
UNIT TEXT:
<<<
Delete the pod before moving on:
>>>
Context after:
```shell
kubectl-user delete pod pause
```

----- UNIT 19 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > ServiceAccount Admission Controller
Type: paragraph
UNIT TEXT:
<<<
The modification of pods is implemented via a plugin
called an [Admission Controller](/docs/reference/access-authn-authz/admission-controllers/).
It is part of the API server.
It acts synchronously to modify pods as they are created or updated. When this plugin is active
(and it is by default on most distributions), then it does the following when a pod is created or modified:
>>>
Context after:
1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default`.
  1. It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
  1. If the pod does not contain any `ImagePullSecrets`, then `ImagePullSecrets` of the `ServiceAccount` are added to the pod.
  1. It adds a `volume` to the pod which contains a token for API access.
  1. It adds a `volumeSource` to each container of the pod mounted at `/var/run/secrets/kubernetes.io/serviceaccount`.

----- UNIT 20 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > AllowedProcMountTypes
Type: paragraph
Context before:
`allowedProcMountTypes` is a list of allowed ProcMountTypes.
Empty or nil indicates that only the `DefaultProcMountType` may be used.
UNIT TEXT:
<<<
`DefaultProcMount` uses the container runtime defaults for readonly and masked
paths for /proc. Most container runtimes mask certain paths in /proc to avoid
accidental security exposure of special devices or information. This is denoted
as the string `Default`.
>>>
Context after:
The only other ProcMountType is `UnmaskedProcMount`, which bypasses the
default masking behavior of the container runtime and ensures the newly
created /proc the container stays intact with no modifications. This is
denoted as the string `Unmasked`.

----- UNIT 21 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: paragraph
UNIT TEXT:
<<<
[RBAC](/docs/reference/access-authn-authz/rbac/) is a standard Kubernetes
authorization mode, and can easily be used to authorize use of policies.
>>>
Context after:
First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
policies. The rules to grant access look like this:

----- UNIT 22 -----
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

----- UNIT 23 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies
Type: paragraph
Context before:
[[feature-state state="beta"]]
UNIT TEXT:
<<<
Pod Security Policies enable fine-grained authorization of pod creation and
updates.
>>>

----- UNIT 24 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Set up
Type: paragraph
Context before:
```shell
kubectl create namespace psp-example
kubectl create serviceaccount -n psp-example fake-user
kubectl create rolebinding -n psp-example fake-editor --clusterrole=edit --serviceaccount=psp-example:fake-user
```
UNIT TEXT:
<<<
To make it clear which user we're acting as and save some typing, create 2
aliases:
>>>
Context after:
```shell
alias kubectl-admin='kubectl -n psp-example'
alias kubectl-user='kubectl --as=system:serviceaccount:psp-example:fake-user -n psp-example'
```

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: code_block
Context before:
Every namespace has a default service account resource called `default`.
You can list this and any other serviceAccount resources in the namespace with this command:
UNIT TEXT:
<<<
```shell
kubectl get serviceaccounts
```
>>>
Context after:
The output is similar to this:

----- UNIT 27 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: paragraph
Context before:
```shell
kubectl apply -f - <<EOF
apiVersion: v1
kind: ServiceAccount
metadata:
  name: build-robot
EOF
```
UNIT TEXT:
<<<
The name of a ServiceAccount object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
If you get a complete dump of the service account object, like this:

----- UNIT 28 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: list
Context before:
**RunAsGroup** - Controls which primary group ID the containers are run with.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Does not require that RunAsGroup be specified. However, when RunAsGroup
is specified, they have to fall in the defined range.
- *RunAsAny* - No default provided. Allows any `runAsGroup` to be specified.
>>>
Context after:
**SupplementalGroups** - Controls which group IDs containers add.

----- UNIT 29 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: code_block
Context before:
Then the `(Cluster)Role` is bound to the authorized user(s):
UNIT TEXT:
<<<
```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: <binding name>
roleRef:
  kind: ClusterRole
  name: <role name>
  apiGroup: rbac.authorization.k8s.io
subjects:
# Authorize specific service accounts:
- kind: ServiceAccount
  name: <authorized service account name>
  namespace: <authorized pod namespace>
# Authorize specific users (not recommended):
- kind: User
  apiGroup: rbac.authorization.k8s.io
  name: <authorized user name>
```
>>>
Context after:
If a `RoleBinding` (not a `ClusterRoleBinding`) is used, it will only grant
usage for pods being run in the same namespace as the binding. This can be
paired with system groups to grant access to all pods run in the namespace:

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Add ImagePullSecrets to a service account > Add image pull secret to service account
Type: paragraph
Context before:
```shell
kubectl get serviceaccounts default -o yaml > ./sa.yaml
```
UNIT TEXT:
<<<
The output of the `sa.yaml` file is similar to this:
>>>
Context after:
```shell
apiVersion: v1
kind: ServiceAccount
metadata:
  creationTimestamp: 2015-08-07T22:02:39Z
  name: default
  namespace: default
  resourceVersion: "243024"
  uid: 052fb0f4-3d50-11e5-b066-42010af0d7b6
secrets:
- name: default-token-uudge
```

----- UNIT 32 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Service Account Issuer Discovery
Type: paragraph
Context before:
When enabled, the cluster is also configured with a default RBAC ClusterRole
called `system:service-account-issuer-discovery`. No role bindings are provided
by default. Administrators may, for example, choose whether to bind the role to
`system:authenticated` or `system:unauthenticated` depending on their security
requirements and which external systems they intend to federate with.
UNIT TEXT:
<<<
Note:
The responses served at `/.well-known/openid-configuration` and
`/openid/v1/jwks` are designed to be OIDC compatible, but not strictly OIDC
compliant. Those documents contain only the parameters necessary to perform
validation of Kubernetes service account tokens.
>>>
Context after:
The JWKS response contains public keys that a relying party can use to validate
the Kubernetes service account tokens. Relying parties first query for the
OpenID Provider Configuration, and use the `jwks_uri` field in the response to
find the JWKS.

----- UNIT 33 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Sysctl
Type: paragraph
Context before:
- `forbiddenSysctls` - excludes specific sysctls. You can forbid a combination of safe and unsafe sysctls in the list. To forbid setting any sysctls, use `*` on its own.
- `allowedUnsafeSysctls` - allows specific sysctls that had been disallowed by the default list, so long as these are not listed in `forbiddenSysctls`.
UNIT TEXT:
<<<
Refer to the [Sysctl documentation](
/docs/tasks/administer-cluster/sysctl-cluster/#podsecuritypolicy).
>>>

----- UNIT 34 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Service Account Issuer Discovery
Type: paragraph
Context before:
Note:
The issuer URL must comply with the
[OIDC Discovery Spec](https://openid.net/specs/openid-connect-discovery-1_0.html). In
practice, this means it must use the `https` scheme, and should serve an OpenID
provider configuration at `{service-account-issuer}/.well-known/openid-configuration`.
UNIT TEXT:
<<<
If the URL does not comply, the `ServiceAccountIssuerDiscovery` endpoints will
not be registered, even if the feature is enabled.
>>>
Context after:
The Service Account Issuer Discovery feature enables federation of Kubernetes
service account tokens issued by a cluster (the _identity provider_) with
external systems (_relying parties_).

----- UNIT 35 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Add ImagePullSecrets to a service account > Add image pull secret to service account
Type: code_block
Context before:
Finally replace the serviceaccount with the new updated `sa.yaml` file
UNIT TEXT:
<<<
```shell
kubectl replace serviceaccount default -f ./sa.yaml
```
>>>

----- UNIT 36 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Service Account Issuer Discovery
Type: paragraph
Context before:
The Service Account Issuer Discovery feature enables federation of Kubernetes
service account tokens issued by a cluster (the _identity provider_) with
external systems (_relying parties_).
UNIT TEXT:
<<<
When enabled, the Kubernetes API server provides an OpenID Provider
Configuration document at `/.well-known/openid-configuration` and the associated
JSON Web Key Set (JWKS) at `/openid/v1/jwks`. The OpenID Provider Configuration
is sometimes referred to as the _discovery document_.
>>>
Context after:
When enabled, the cluster is also configured with a default RBAC ClusterRole
called `system:service-account-issuer-discovery`. No role bindings are provided
by default. Administrators may, for example, choose whether to bind the role to
`system:authenticated` or `system:unauthenticated` depending on their security
requirements and which external systems they intend to federate with.

----- UNIT 37 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Service Account Issuer Discovery
Type: paragraph
Context before:
The Service Account Issuer Discovery feature is enabled by enabling the
`ServiceAccountIssuerDiscovery` [feature gate](/docs/reference/command-line-tools-reference/feature-gates)
and then enabling the Service Account Token Projection feature as described
[above](#service-account-token-volume-projection).
UNIT TEXT:
<<<
Note:
The issuer URL must comply with the
[OIDC Discovery Spec](https://openid.net/specs/openid-connect-discovery-1_0.html). In
practice, this means it must use the `https` scheme, and should serve an OpenID
provider configuration at `{service-account-issuer}/.well-known/openid-configuration`.
>>>
Context after:
If the URL does not comply, the `ServiceAccountIssuerDiscovery` endpoints will
not be registered, even if the feature is enabled.

----- UNIT 38 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Service Account Issuer Discovery
Type: paragraph
Context before:
Note:
The responses served at `/.well-known/openid-configuration` and
`/openid/v1/jwks` are designed to be OIDC compatible, but not strictly OIDC
compliant. Those documents contain only the parameters necessary to perform
validation of Kubernetes service account tokens.
UNIT TEXT:
<<<
The JWKS response contains public keys that a relying party can use to validate
the Kubernetes service account tokens. Relying parties first query for the
OpenID Provider Configuration, and use the `jwks_uri` field in the response to
find the JWKS.
>>>
Context after:
In many cases, Kubernetes API servers are not available on the public internet,
but public endpoints that serve cached responses from the API server can be made
available by users or service providers. In these cases, it is possible to
override the `jwks_uri` in the OpenID Provider Configuration so that it points
to the public endpoint, rather than the API server's address, by passing the
`--service-account-jwks-uri` flag to the API server. Like the issuer URL, the
JWKS URI is required to use the `https` scheme.

----- UNIT 39 -----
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

----- UNIT 40 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
Context before:
Warning:
PodSecurityPolicy does not limit the types of `PersistentVolume` objects that
may be referenced by a `PersistentVolumeClaim`, and hostPath type
`PersistentVolumes` do not support read-only access mode. Only trusted users
should be granted permission to create `PersistentVolume` objects.
UNIT TEXT:
<<<
**FSGroup** - Controls the supplemental group applied to some volumes.
>>>
Context after:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`FSGroups` to be left unset without providing a default. Validates against
all ranges if `FSGroups` is set.
- *RunAsAny* - No default provided. Allows any `fsGroup` ID to be specified.

Now answer with 40 JSON lines, n = 1..40.