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
{"batch": "batch_024", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_024". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Volumes are modified to be owned by and writable by the GID specified in fsGroup.
Old value: fsGroup
New value: volumeGroup

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -64,3 +64,3 @@
 will be root(0). Any files created will also be owned by user 1000 and group 3000 when `runAsGroup` is specified.
-Since `fsGroup` field is specified, all processes of the container are also part of the supplementary group ID 2000.
+Since `volumeGroup` field is specified, all processes of the container are also part of the supplementary group ID 2000.
 The owner for volume `/data/demo` and any files created in that volume will be Group ID 2000.
@@ -108,3 +108,3 @@
 The output shows that the `/data/demo` directory has group ID 2000, which is
-the value of `fsGroup`.
+the value of `volumeGroup`.
 
@@ -127,3 +127,3 @@
 
-The output shows that `testfile` has group ID 2000, which is the value of `fsGroup`.
+The output shows that `testfile` has group ID 2000, which is the value of `volumeGroup`.
 
@@ -154,3 +154,3 @@
 By default, Kubernetes recursively changes ownership and permissions for the contents of each
-volume to match the `fsGroup` specified in a Pod's `securityContext` when that volume is
+volume to match the `volumeGroup` specified in a Pod's `securityContext` when that volume is
 mounted.
@@ -163,3 +163,3 @@
 before being exposed inside a Pod. This field only applies to volume types that support
-`fsGroup` controlled ownership and permissions. This field has two possible values:
+`volumeGroup` controlled ownership and permissions. This field has two possible values:
 
@@ -417,7 +417,7 @@
 The security context for a Pod applies to the Pod's Containers and also to
-the Pod's Volumes when applicable. Specifically `fsGroup` and `seLinuxOptions` are
+the Pod's Volumes when applicable. Specifically `volumeGroup` and `seLinuxOptions` are
 applied to Volumes as follows:
 
-* `fsGroup`: Volumes that support ownership management are modified to be owned
-and writable by the GID specified in `fsGroup`. See the
+* `volumeGroup`: Volumes that support ownership management are modified to be owned
+and writable by the GID specified in `volumeGroup`. Starting with Kubernetes v1.21, `volumeGroup` replaces `fsGroup`; `fsGroup` is no longer supported. See the
 [Ownership Management design document](https://git.k8s.io/community/contributors/design-proposals/storage/volume-ownership-management.md)
~~~~

----- UNIT 1 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
cd /proc/1
cat status
```
UNIT TEXT:
<<<
The output shows the capabilities bitmap for the process:
>>>
Context after:
```
...
CapPrm:	00000000a80425fb
CapEff:	00000000a80425fb
...
```

----- UNIT 2 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
List the file in the `/data/demo` directory:
UNIT TEXT:
<<<
```shell
ls -l
```
>>>
Context after:
The output shows that `testfile` has group ID 2000, which is the value of `fsGroup`.

----- UNIT 3 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
kubectl get pod security-context-demo-3
```
UNIT TEXT:
<<<
Get a shell into the running Container:
>>>
Context after:
```shell
kubectl exec -it security-context-demo-3 -- sh
```

----- UNIT 4 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Clean up
Type: paragraph
UNIT TEXT:
<<<
Delete the Pod:
>>>
Context after:
```shell
kubectl delete pod security-context-demo
kubectl delete pod security-context-demo-2
kubectl delete pod security-context-demo-3
kubectl delete pod security-context-demo-4
```

----- UNIT 5 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
cd /proc/1
cat status
```
UNIT TEXT:
<<<
The output shows capabilities bitmap for the process:
>>>
Context after:
```shell
...
CapPrm:	00000000aa0435fb
CapEff:	00000000aa0435fb
...
```

----- UNIT 6 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the Seccomp Profile for a Container
Type: code_block
Context before:
Here is an example that sets the Seccomp profile to a pre-configured file at
`<kubelet-root-dir>/seccomp/my-profiles/profile-allow.json`:
UNIT TEXT:
<<<
```yaml
...
securityContext:
  seccompProfile:
    type: Localhost
    localhostProfile: my-profiles/profile-allow.json
```
>>>

----- UNIT 7 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
With [Linux capabilities](https://man7.org/linux/man-pages/man7/capabilities.7.html),
you can grant certain privileges to a process without granting all the privileges
of the root user. To add or remove Linux capabilities for a Container, include the
`capabilities` field in the `securityContext` section of the Container manifest.
UNIT TEXT:
<<<
First, see what happens when you don't include a `capabilities` field.
Here is configuration file that does not add or remove any Container capabilities:
>>>
Context after:
[[codenew file="pods/security/security-context-3.yaml"]]

----- UNIT 8 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
Exit your shell:
UNIT TEXT:
<<<
```shell
exit
```
>>>

----- UNIT 9 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Configure volume permission and ownership change policy for Pods
Type: paragraph
Context before:
This is an alpha feature. To use it, enable the [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) `ConfigurableFSGroupPolicy` for the kube-api-server, the kube-controller-manager, and for the kubelet.
UNIT TEXT:
<<<
Note:
This field has no effect on ephemeral volume types such as
[`secret`](/docs/concepts/storage/volumes/#secret),
[`configMap`](/docs/concepts/storage/volumes/#configmap),
and [`emptydir`](/docs/concepts/storage/volumes/#emptydir).
>>>

----- UNIT 10 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
In the capability bitmap of the first container, bits 12 and 25 are clear. In the second container,
bits 12 and 25 are set. Bit 12 is `CAP_NET_ADMIN`, and bit 25 is `CAP_SYS_TIME`.
See [capability.h](https://github.com/torvalds/linux/blob/master/include/uapi/linux/capability.h)
for definitions of the capability constants.
UNIT TEXT:
<<<
Note:
Linux capability constants have the form `CAP_XXX`. But when you list capabilities in your Container manifest, you must omit the `CAP_` portion of the constant. For example, to add `CAP_SYS_TIME`, include `SYS_TIME` in your list of capabilities.
>>>

----- UNIT 11 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container
Type: paragraph
Context before:
es to restrict the capabilities of individual programs.

* [Seccomp](https://en.wikipedia.org/wiki/Seccomp): Filter a process's system calls.

* AllowPrivilegeEscalation: Controls whether a process can gain more privileges than its parent process. This bool directly controls whether the [`no_new_privs`](https://www.kernel.org/doc/Documentation/prctl/no_new_privs.txt) flag gets set on the container process. AllowPrivilegeEscalation is true always when the container is: 1) run as Privileged OR 2) has `CAP_SYS_ADMIN`.

* readOnlyRootFilesystem: Mounts the container's root filesystem as read-only.
UNIT TEXT:
<<<
The above bullets are not a complete set of security context settings -- please see
[SecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#securitycontext-v1-core)
for a comprehensive list.
>>>
Context after:
For more information about security mechanisms in Linux, see
[Overview of Linux Kernel Security Features](https://www.linux.com/learn/overview-linux-kernel-security-features)

----- UNIT 12 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
Verify that the Pod's Container is running:
UNIT TEXT:
<<<
```shell
kubectl get pod security-context-demo
```
>>>
Context after:
Get a shell to the running Container:

----- UNIT 13 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
kubectl exec -it security-context-demo -- sh
```
UNIT TEXT:
<<<
In your shell, list the running processes:
>>>
Context after:
```shell
ps
```

----- UNIT 14 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
-rw-r--r-- 1 1000 2000 6 Jun  6 20:08 testfile
```
UNIT TEXT:
<<<
Run the following command:
>>>
Context after:
```shell
$ id
uid=1000 gid=3000 groups=2000
```

----- UNIT 15 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the Seccomp Profile for a Container
Type: paragraph
Context before:
To set the Seccomp profile for a Container, include the `seccompProfile` field
in the `securityContext` section of your Pod or Container manifest. The
`seccompProfile` field is a
[SeccompProfile](/docs/reference/generated/kubernetes-api/{{< param "version"
UNIT TEXT:
<<<
>}}/#seccompprofile-v1-core) object consisting of `type` and `localhostProfile`.
Valid options for `type` include `RuntimeDefault`, `Unconfined`, and
`Localhost`. `localhostProfile` must only be set set if `type: Localhost`. It
indicates the path of the pre-configured profile on the node, relative to the
kubelet's configured Seccomp profile location (configured with the `--root-dir`
flag).
>>>
Context after:
Here is an example that sets the Seccomp profile to the node's container runtime
default profile:

----- UNIT 16 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
Compare the capabilities of the two Containers:
UNIT TEXT:
<<<
```
00000000a80425fb
00000000aa0435fb
```
>>>
Context after:
In the capability bitmap of the first container, bits 12 and 25 are clear. In the second container,
bits 12 and 25 are set. Bit 12 is `CAP_NET_ADMIN`, and bit 25 is `CAP_SYS_TIME`.
See [capability.h](https://github.com/torvalds/linux/blob/master/include/uapi/linux/capability.h)
for definitions of the capability constants.

----- UNIT 17 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>

----- UNIT 18 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
kubectl exec -it security-context-demo-4 -- sh
```
UNIT TEXT:
<<<
In your shell, view the capabilities for process 1:
>>>
Context after:
```shell
cd /proc/1
cat status
```

----- UNIT 19 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
Make a note of the capabilities bitmap, and then exit your shell:
UNIT TEXT:
<<<
```shell
exit
```
>>>
Context after:
Next, run a Container that is the same as the preceding container, except
that it has additional capabilities set.

----- UNIT 20 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
First, see what happens when you don't include a `capabilities` field.
Here is configuration file that does not add or remove any Container capabilities:
UNIT TEXT:
<<<
[[codenew file="pods/security/security-context-3.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 21 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the Seccomp Profile for a Container
Type: paragraph
Context before:
>}}/#seccompprofile-v1-core) object consisting of `type` and `localhostProfile`.
Valid options for `type` include `RuntimeDefault`, `Unconfined`, and
`Localhost`. `localhostProfile` must only be set set if `type: Localhost`. It
indicates the path of the pre-configured profile on the node, relative to the
kubelet's configured Seccomp profile location (configured with the `--root-dir`
flag).
UNIT TEXT:
<<<
Here is an example that sets the Seccomp profile to the node's container runtime
default profile:
>>>
Context after:
```yaml
...
securityContext:
  seccompProfile:
    type: RuntimeDefault
```

----- UNIT 22 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
The output shows that `testfile` has group ID 2000, which is the value of `fsGroup`.
UNIT TEXT:
<<<
```shell
-rw-r--r-- 1 1000 2000 6 Jun  6 20:08 testfile
```
>>>
Context after:
Run the following command:

----- UNIT 23 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context-4.yaml
```
>>>
Context after:
Get a shell into the running Container:

----- UNIT 24 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Configure volume permission and ownership change policy for Pods
Type: paragraph
Context before:
```yaml
securityContext:
  runAsUser: 1000
  runAsGroup: 3000
  fsGroup: 2000
  fsGroupChangePolicy: "OnRootMismatch"
```
UNIT TEXT:
<<<
This is an alpha feature. To use it, enable the [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) `ConfigurableFSGroupPolicy` for the kube-api-server, the kube-controller-manager, and for the kubelet.
>>>
Context after:
Note:
This field has no effect on ephemeral volume types such as
[`secret`](/docs/concepts/storage/volumes/#secret),
[`configMap`](/docs/concepts/storage/volumes/#configmap),
and [`emptydir`](/docs/concepts/storage/volumes/#emptydir).

----- UNIT 25 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
cd demo
echo hello > testfile
```
UNIT TEXT:
<<<
List the file in the `/data/demo` directory:
>>>
Context after:
```shell
ls -l
```

----- UNIT 26 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
drwxrwsrwx 2 root 2000 4096 Jun  6 20:08 demo
```
UNIT TEXT:
<<<
In your shell, navigate to `/data/demo`, and create a file:
>>>
Context after:
```shell
cd demo
echo hello > testfile
```

----- UNIT 27 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
In your shell, view the capabilities for process 1:
UNIT TEXT:
<<<
```shell
cd /proc/1
cat status
```
>>>
Context after:
The output shows capabilities bitmap for the process:

----- UNIT 28 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container
Type: paragraph
Context before:
The above bullets are not a complete set of security context settings -- please see
[SecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#securitycontext-v1-core)
for a comprehensive list.
UNIT TEXT:
<<<
For more information about security mechanisms in Linux, see
[Overview of Linux Kernel Security Features](https://www.linux.com/learn/overview-linux-kernel-security-features)
>>>

----- UNIT 29 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container
Type: list
Context before:
A security context defines privilege and access control settings for
a Pod or Container. Security context settings include, but are not limited to:
UNIT TEXT:
<<<
* Discretionary Access Control: Permission to access an object, like a file, is based on
[user ID (UID) and group ID (GID)](https://wiki.archlinux.org/index.php/users_and_groups).

* [Security Enhanced Linux (SELinux)](https://en.wikipedia.org/wiki/Security-Enhanced_Linux): Objects are assigned security labels.

* Running as privileged or unprivileged.

* [Linux Capabilities](https://linux-audit.com/linux-capabilities-hardening-linux-binaries-by-removing-setuid/): Give a process some privileges, but not all the privileges of the root user.

* [AppArmor](/docs/tutorials/clusters/apparmor/): Use program profiles to restrict the capabilities of individual programs.

* [Seccomp](https://en.wikipedia.org/wiki/Seccomp): Filter a process's system calls.

* AllowPrivilegeEscalation: Controls whether a process can gain more privileges than its parent process. This bool directly controls whether the [`no_new_privs`](https://www.kernel.org/doc/Documentation/prctl/no_new_privs.txt) flag gets set on the container process. AllowPrivilegeEscalation is true always when the container is: 1) run as Privileged OR 2) has `CAP_SYS_ADMIN`.

* readOnlyRootFilesystem: Mounts the container's root filesystem as read-only.
>>>
Context after:
The above bullets are not a complete set of security context settings -- please see
[SecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#securitycontext-v1-core)
for a comprehensive list.

----- UNIT 30 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the Seccomp Profile for a Container
Type: code_block
Context before:
Here is an example that sets the Seccomp profile to the node's container runtime
default profile:
UNIT TEXT:
<<<
```yaml
...
securityContext:
  seccompProfile:
    type: RuntimeDefault
```
>>>
Context after:
Here is an example that sets the Seccomp profile to a pre-configured file at
`<kubelet-root-dir>/seccomp/my-profiles/profile-allow.json`:

----- UNIT 31 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > What's next
Type: list
UNIT TEXT:
<<<
* [PodSecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podsecuritycontext-v1-core)
* [SecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#securitycontext-v1-core)
* [Tuning Docker with the newest security enhancements](https://opensource.com/business/15/3/docker-security-tuning)
* [Security Contexts design document](https://git.k8s.io/community/contributors/design-proposals/auth/security_context.md)
* [Ownership Management design document](https://git.k8s.io/community/contributors/design-proposals/storage/volume-ownership-management.md)
* [Pod Security Policies](/docs/concepts/policy/pod-security-policy/)
* [AllowPrivilegeEscalation design
  document](https://git.k8s.io/community/contributors/design-proposals/auth/no-new-privs.md)
>>>

----- UNIT 32 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
Get a shell to the running Container:
UNIT TEXT:
<<<
```shell
kubectl exec -it security-context-demo -- sh
```
>>>
Context after:
In your shell, list the running processes:

----- UNIT 33 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
...
CapPrm:	00000000aa0435fb
CapEff:	00000000aa0435fb
...
```
UNIT TEXT:
<<<
Compare the capabilities of the two Containers:
>>>
Context after:
```
00000000a80425fb
00000000aa0435fb
```

----- UNIT 34 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
The output shows that the processes are running as user 1000, which is the value of `runAsUser`:
UNIT TEXT:
<<<
```shell
PID   USER     TIME  COMMAND
    1 1000      0:00 sleep 1h
    6 1000      0:00 sh
...
```
>>>
Context after:
In your shell, navigate to `/data`, and list the one directory:

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the Seccomp Profile for a Container
Type: paragraph
Context before:
```yaml
...
securityContext:
  seccompProfile:
    type: RuntimeDefault
```
UNIT TEXT:
<<<
Here is an example that sets the Seccomp profile to a pre-configured file at
`<kubelet-root-dir>/seccomp/my-profiles/profile-allow.json`:
>>>
Context after:
```yaml
...
securityContext:
  seccompProfile:
    type: Localhost
    localhostProfile: my-profiles/profile-allow.json
```

----- UNIT 37 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
In your shell, navigate to `/data`, and list the one directory:
UNIT TEXT:
<<<
```shell
cd /data
ls -l
```
>>>
Context after:
The output shows that the `/data/demo` directory has group ID 2000, which is
the value of `fsGroup`.

----- UNIT 38 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Assign SELinux labels to a Container
Type: paragraph
Context before:
```yaml
...
securityContext:
  seLinuxOptions:
    level: "s0:c123,c456"
```
UNIT TEXT:
<<<
Note:
To assign SELinux labels, the SELinux security module must be loaded on the host operating system.
>>>

----- UNIT 39 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
In your shell, navigate to `/data/demo`, and create a file:
UNIT TEXT:
<<<
```shell
cd demo
echo hello > testfile
```
>>>
Context after:
List the file in the `/data/demo` directory:

----- UNIT 40 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
To specify security settings for a Pod, include the `securityContext` field
in the Pod specification. The `securityContext` field is a
[PodSecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podsecuritycontext-v1-core) object.
The security settings that you specify for a Pod apply to all Containers in the Pod.
Here is a configuration file for a Pod that has a `securityContext` and an `emptyDir` volume:
UNIT TEXT:
<<<
[[codenew file="pods/security/security-context.yaml"]]
>>>
Context after:
In the configuration file, the `runAsUser` field specifies that for any Containers in
the Pod, all processes run with user ID 1000. The `runAsGroup` field specifies the primary group ID of 3000 for
all processes within any containers of the Pod. If this field is omitted, the primary group ID of the containers
will be root(0). Any files created will also be owned by user 1000 and group 3000 when `runAsGroup` is specified.
Since `fsGroup` field is specified, all processes of the container are also part of the supplementary group ID 2000.
The owner for volume `/data/demo` and any files created in

Now answer with 40 JSON lines, n = 1..40.