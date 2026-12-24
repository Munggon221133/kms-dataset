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
You will label 26 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 26 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_043", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_043". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Set up
Type: code_block
Context before:
To make it clear which user we're acting as and save some typing, create 2
aliases:
UNIT TEXT:
<<<
```shell
alias kubectl-admin='kubectl -n psp-example'
alias kubectl-user='kubectl --as=system:serviceaccount:psp-example:fake-user -n psp-example'
```
>>>

----- UNIT 2 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: paragraph
UNIT TEXT:
<<<
`kubectl` provides the `auth can-i` subcommand for quickly querying the API authorization layer.
The command uses the `SelfSubjectAccessReview` API to determine if the current user can perform
a given action, and works regardless of the authorization mode used.
>>>
Context after:
```bash
kubectl auth can-i create deployments --namespace dev
```

----- UNIT 3 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Seccomp
Type: paragraph
Context before:
, if no alternative is provided.
- `runtime/default` - The default container runtime profile is used.
- `docker/default` - The Docker default seccomp profile is used. Deprecated as
  of Kubernetes 1.11. Use `runtime/default` instead.
- `localhost/<path>` - Specify a profile as a file on the node located at
  `<seccomp_root>/<path>`, where `<seccomp_root>` is defined via the
  `--seccomp-profile-root` flag on the Kubelet. If the `--seccomp-profile-root`
  flag is not defined, the default path will be used, which is
  `<root-dir>/seccomp` where `<root-dir>` is specified by the `--root-dir` flag.
UNIT TEXT:
<<<
Note:
  The `--seccomp-profile-root` flag is deprecated since Kubernetes
  v1.19. Users are encouraged to use the default path.
>>>
Context after:
**seccomp.security.alpha.kubernetes.io/allowedProfileNames** - Annotation that
specifies which values are allowed for the pod seccomp annotations. Specified as
a comma-delimited list of allowed values. Possible values are those listed
above, plus `*` to allow all profiles. Absence of this annotation means that the
default cannot be changed.

----- UNIT 4 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
Context before:
- configMap
- downwardAPI
- emptyDir
- persistentVolumeClaim
- secret
- projected
UNIT TEXT:
<<<
Warning:
PodSecurityPolicy does not limit the types of `PersistentVolume` objects that
may be referenced by a `PersistentVolumeClaim`, and hostPath type
`PersistentVolumes` do not support read-only access mode. Only trusted users
should be granted permission to create `PersistentVolume` objects.
>>>
Context after:
**FSGroup** - Controls the supplemental group applied to some volumes.

----- UNIT 5 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > AppArmor
Type: paragraph
UNIT TEXT:
<<<
Controlled via annotations on the PodSecurityPolicy. Refer to the [AppArmor
documentation](/docs/tutorials/clusters/apparmor/#podsecuritypolicy-annotations).
>>>

----- UNIT 6 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Seccomp
Type: list
Context before:
**seccomp.security.alpha.kubernetes.io/defaultProfileName** - Annotation that
specifies the default seccomp profile to apply to containers. Possible values
are:
UNIT TEXT:
<<<
- `unconfined` - Seccomp is not applied to the container processes (this is the
  default in Kubernetes), if no alternative is provided.
- `runtime/default` - The default container runtime profile is used.
- `docker/default` - The Docker default seccomp profile is used. Deprecated as
  of Kubernetes 1.11. Use `runtime/default` instead.
- `localhost/<path>` - Specify a profile as a file on the node located at
  `<seccomp_root>/<path>`, where `<seccomp_root>` is defined via the
  `--seccomp-profile-root` flag on the Kubelet. If the `--seccomp-profile-root`
  flag is not defined, the default path will be used, which is
  `<root-dir>/seccomp` where `<root-dir>` is specified by the `--root-dir` flag.
>>>
Context after:
Note:
  The `--seccomp-profile-root` flag is deprecated since Kubernetes
  v1.19. Users are encouraged to use the default path.

----- UNIT 7 -----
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

----- UNIT 8 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Determine Whether a Request is Allowed or Denied
Type: paragraph
Context before:
(Although Kubernetes uses the API server, access controls and policies that
depend on specific fields of specific kinds of objects are handled by Admission
Controllers.)
UNIT TEXT:
<<<
When multiple authorization modules are configured, each is checked in sequence.
If any authorizer approves or denies a request, that decision is immediately
returned and no other authorizer is consulted. If all modules have no opinion on
the request, then the request is denied. A deny returns an HTTP status code 403.
>>>

----- UNIT 9 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Set up
Type: paragraph
UNIT TEXT:
<<<
Set up a namespace and a service account to act as for this example. We'll use
this service account to mock a non-admin user.
>>>
Context after:
```shell
kubectl create namespace psp-example
kubectl create serviceaccount -n psp-example fake-user
kubectl create rolebinding -n psp-example fake-editor --clusterrole=edit --serviceaccount=psp-example:fake-user
```

----- UNIT 10 -----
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

----- UNIT 11 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Order
Type: paragraph
UNIT TEXT:
<<<
In addition to restricting pod creation and update, pod security policies can
also be used to provide default values for many of the fields that it
controls. When multiple policies are available, the pod security policy
controller selects policies according to the following criteria:
>>>
Context after:
1. PodSecurityPolicies which allow the pod as-is, without changing defaults or
   mutating the pod, are preferred. The order of these non-mutating
   PodSecurityPolicies doesn't matter.
2. If the pod must be defaulted or mutated, the first PodSecurityPolicy
   (ordered by name) to allow the pod is selected.

----- UNIT 12 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Example Policies
Type: paragraph
Context before:
This is the least restrictive policy you can create, equivalent to not using the
pod security policy admission controller:
UNIT TEXT:
<<<
[[codenew file="policy/privileged-psp.yaml"]]
>>>
Context after:
This is an example of a restrictive policy that requires users to run as an
unprivileged user, blocks possible escalations to root, and requires use of
several security mechanisms.

----- UNIT 13 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Privileged
Type: paragraph
UNIT TEXT:
<<<
**Privileged** - determines if any container in a pod can enable privileged mode.
By default a container is not allowed to access any devices on the host, but a
"privileged" container is given access to all devices on the host. This allows
the container nearly all the same access as processes running on the host.
This is useful for containers that want to use linux capabilities like
manipulating the network stack and accessing devices.
>>>

----- UNIT 14 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: list
Context before:
**RunAsUser** - Controls which user ID the containers are run with.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MustRunAsNonRoot* - Requires that the pod be submitted with a non-zero
`runAsUser` or have the `USER` directive defined (using a numeric UID) in the
image. Pods which have specified neither `runAsNonRoot` nor `runAsUser` settings
will be mutated to set `runAsNonRoot=true`, thus requiring a defined non-zero
numeric `USER` directive in the container. No default provided. Setting
`allowPrivilegeEscalation=false` is strongly recommended with this strategy.
- *RunAsAny* - No default provided. Allows any `runAsUser` to be specified.
>>>
Context after:
**RunAsGroup** - Controls which primary group ID the containers are run with.

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Host namespaces
Type: paragraph
UNIT TEXT:
<<<
**HostPID** - Controls whether the pod containers can share the host process ID
namespace. Note that when paired with ptrace this can be used to escalate
privileges outside of the container (ptrace is forbidden by default).
>>>
Context after:
**HostIPC** - Controls whether the pod containers can share the host IPC
namespace.

----- UNIT 17 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Example Policies
Type: paragraph
Context before:
[[codenew file="policy/restricted-psp.yaml"]]
UNIT TEXT:
<<<
See [Pod Security Standards](/docs/concepts/security/pod-security-standards/#policy-instantiation) for more examples.
>>>

----- UNIT 18 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > What is a Pod Security Policy?
Type: table
Context before:
A _Pod Security Policy_ is a cluster-level resource that controls security
sensitive aspects of the pod specification. The [PodSecurityPolicy](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podsecuritypolicy-v1beta1-policy) objects
define a set of conditions that a pod must run with in order to be accepted into
the system, as well as defaults for the related fields. They allow an
administrator to control the following:
UNIT TEXT:
<<<
| Control Aspect | Field Names |
| ----------------------------------------------------| ------------------------------------------- |
| Running of privileged containers | [`privileged`](#privileged) |
| Usage of host namespaces | [`hostPID`, `hostIPC`](#host-namespaces) |
| Usage of host networking and ports | [`hostNetwork`, `hostPorts`](#host-namespaces) |
| Usage of volume types | [`volumes`](#volumes-and-file-systems) |
| Usage of the host filesystem | [`allowedHostPaths`](#volumes-and-file-systems) |
| Allow specific FlexVolume drivers | [`allowedFlexVolumes`](#flexvolume-drivers) |
| Allocating an FSGroup that owns the pod's volumes | [`fsGroup`](#volumes-and-file-systems) |
| Requiring the use of a read only root file system | [`readOnlyRootFilesystem`](#volumes-and-file-systems) |
| The user and group IDs of the container | [`runAsUser`, `runAsGroup`, `supplementalGroups`](#users-and-groups) |
| Restricting escalation to root privileges | [`allowPrivilegeEscalation`, `defaultAllowPrivilegeEscalation`](#privilege-escalation) |
| Linux capabilities | [`defaultAddCapabilities`, `requiredDropCapabilities`, `allowedCapabilities`](#capabilities) |
| The SELinux context of the container | [`seLinux`](#selinux) |
| The Allowed Proc Mount types for the container | [`allowedProcMountTypes`](#allowedprocmounttypes) |
| The AppArmor profile used by containers | [annotations](#apparmor) |
| The seccomp profile used by containers | [annotations](#seccomp) |
| The sysctl profile used by containers | [`forbiddenSysctls`,`allowedUnsafeSysctls`](#sysctl) |
>>>

----- UNIT 19 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: code_block
Context before:
Administrators can combine this with [user impersonation](/docs/reference/access-authn-authz/authentication/#user-impersonation)
to determine what action other users can perform.
UNIT TEXT:
<<<
```bash
kubectl auth can-i list secrets --namespace dev --as dave
```
>>>
Context after:
```
no
```

----- UNIT 20 -----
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

----- UNIT 21 -----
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

----- UNIT 22 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Host namespaces
Type: paragraph
Context before:
**HostIPC** - Controls whether the pod containers can share the host IPC
namespace.
UNIT TEXT:
<<<
**HostNetwork** - Controls whether the pod may use the node network
namespace. Doing so gives the pod access to the loopback device, services
listening on localhost, and could be used to snoop on network activity of other
pods on the same node.
>>>
Context after:
**HostPorts** - Provides a list of ranges of allowable ports in the host
network namespace. Defined as a list of `HostPortRange`, with `min`(inclusive)
and `max`(inclusive). Defaults to no allowed host ports.

----- UNIT 23 -----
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
The output is similar to this
>>>
Context after:
```
pod "pause" created
```

----- UNIT 24 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
Context before:
**Volumes** - Provides a list of allowed volume types. The allowable values
correspond to the volume sources that are defined when creating a volume. For
the complete list of volume types, see [Types of
Volumes](/docs/concepts/storage/volumes/#types-of-volumes). Additionally, `*`
may be used to allow all volume types.
UNIT TEXT:
<<<
The **recommended minimum set** of allowed volumes for new PSPs are:
>>>
Context after:
- configMap
- downwardAPI
- emptyDir
- persistentVolumeClaim
- secret
- projected

----- UNIT 25 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Volumes and file systems
Type: paragraph
Context before:
Warning: There are many ways a container with unrestricted access to the host
filesystem can escalate privileges, including reading data from other
containers, and abusing the credentials of system services, such as Kubelet.
UNIT TEXT:
<<<
Writeable hostPath directory volumes allow containers to write
to the filesystem in ways that let them traverse the host filesystem outside the `pathPrefix`.
`readOnly: true`, available in Kubernetes 1.11+, must be used on **all** `allowedHostPaths`
to effectively limit access to the specified `pathPrefix`.
>>>
Context after:
**ReadOnlyRootFilesystem** - Requires that containers must run with a read-only
root filesystem (i.e. no writable layer).

----- UNIT 26 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Run another pod
Type: code_block
Context before:
Now if you give it a minute to retry, the replicaset-controller should
eventually succeed in creating the pod:
UNIT TEXT:
<<<
```shell
kubectl-user get pods --watch
NAME                    READY     STATUS    RESTARTS   AGE
pause-7774d79b5-qrgcb   0/1       Pending   0         1s
pause-7774d79b5-qrgcb   0/1       Pending   0         1s
pause-7774d79b5-qrgcb   0/1       ContainerCreating   0         1s
pause-7774d79b5-qrgcb   1/1       Running   0         2s
```
>>>

Now answer with 26 JSON lines, n = 1..26.