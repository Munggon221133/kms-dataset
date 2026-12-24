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
You will label 35 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 35 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_025", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_025". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
kubectl apply -f https://k8s.io/examples/pods/security/security-context-3.yaml
```
UNIT TEXT:
<<<
Verify that the Pod's Container is running:
>>>
Context after:
```shell
kubectl get pod security-context-demo-3
```

----- UNIT 2 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
Verify that the Pod's Container is running:
UNIT TEXT:
<<<
```shell
kubectl get pod security-context-demo-3
```
>>>
Context after:
Get a shell into the running Container:

----- UNIT 3 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
In your shell, view the status for process 1:
UNIT TEXT:
<<<
```shell
cd /proc/1
cat status
```
>>>
Context after:
The output shows the capabilities bitmap for the process:

----- UNIT 4 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
The output shows capabilities bitmap for the process:
UNIT TEXT:
<<<
```shell
...
CapPrm:	00000000aa0435fb
CapEff:	00000000aa0435fb
...
```
>>>
Context after:
Compare the capabilities of the two Containers:

----- UNIT 5 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```
00000000a80425fb
00000000aa0435fb
```
UNIT TEXT:
<<<
In the capability bitmap of the first container, bits 12 and 25 are clear. In the second container,
bits 12 and 25 are set. Bit 12 is `CAP_NET_ADMIN`, and bit 25 is `CAP_SYS_TIME`.
See [capability.h](https://github.com/torvalds/linux/blob/master/include/uapi/linux/capability.h)
for definitions of the capability constants.
>>>
Context after:
Note:
Linux capability constants have the form `CAP_XXX`. But when you list capabilities in your Container manifest, you must omit the `CAP_` portion of the constant. For example, to add `CAP_SYS_TIME`, include `SYS_TIME` in your list of capabilities.

----- UNIT 6 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
Get a shell into the running Container:
UNIT TEXT:
<<<
```shell
kubectl exec -it security-context-demo-4 -- sh
```
>>>
Context after:
In your shell, view the capabilities for process 1:

----- UNIT 7 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```
...
CapPrm:	00000000a80425fb
CapEff:	00000000a80425fb
...
```
UNIT TEXT:
<<<
Make a note of the capabilities bitmap, and then exit your shell:
>>>
Context after:
```shell
exit
```

----- UNIT 8 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
kubectl exec -it security-context-demo-3 -- sh
```
UNIT TEXT:
<<<
In your shell, list the running processes:
>>>
Context after:
```shell
ps aux
```

----- UNIT 9 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Clean up
Type: code_block
Context before:
Delete the Pod:
UNIT TEXT:
<<<
```shell
kubectl delete pod security-context-demo
kubectl delete pod security-context-demo-2
kubectl delete pod security-context-demo-3
kubectl delete pod security-context-demo-4
```
>>>

----- UNIT 10 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
[[codenew file="pods/security/security-context-4.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context-4.yaml
```

----- UNIT 11 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container
Type: paragraph
UNIT TEXT:
<<<
A security context defines privilege and access control settings for
a Pod or Container. Security context settings include, but are not limited to:
>>>
Context after:
* Discretionary Access Control: Permission to access an object, like a file, is based on
[user ID (UID) and group ID (GID)](https://wiki.archlinux.org/index.php/users_and_groups).

* [Security Enhanced Linux (SELinux)](https://en.wikipedia.org/wiki/Security-Enhanced_Linux): Objects are assigned security labels.

* Running as privileged or unprivileged.

* [Linux Capabilities](https://linux-audit.com/linux-capabilities-hardening-linux-binaries-by-removing-setuid/): Give a process some privileges, but not all the privileges of the root user.

* [AppArmor](/docs/tutorials/clusters/apparmor/): Use

----- UNIT 12 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
The output shows the process IDs (PIDs) for the Container:
UNIT TEXT:
<<<
```shell
USER  PID %CPU %MEM    VSZ   RSS TTY   STAT START   TIME COMMAND
root    1  0.0  0.0   4336   796 ?     Ss   18:17   0:00 /bin/sh -c node server.js
root    5  0.1  0.5 772124 22700 ?     Sl   18:17   0:00 node server.js
```
>>>
Context after:
In your shell, view the status for process 1:

----- UNIT 13 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
exit
```
UNIT TEXT:
<<<
Next, run a Container that is the same as the preceding container, except
that it has additional capabilities set.
>>>
Context after:
Here is the configuration file for a Pod that runs one Container. The configuration
adds the `CAP_NET_ADMIN` and `CAP_SYS_TIME` capabilities:

----- UNIT 14 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
Get a shell into the running Container:
UNIT TEXT:
<<<
```shell
kubectl exec -it security-context-demo-3 -- sh
```
>>>
Context after:
In your shell, list the running processes:

----- UNIT 15 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
In your shell, list the running processes:
UNIT TEXT:
<<<
```shell
ps
```
>>>
Context after:
The output shows that the processes are running as user 1000, which is the value of `runAsUser`:

----- UNIT 16 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
[[codenew file="pods/security/security-context-3.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context-3.yaml
```

----- UNIT 17 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context.yaml
```
>>>
Context after:
Verify that the Pod's Container is running:

----- UNIT 18 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
Next, run a Container that is the same as the preceding container, except
that it has additional capabilities set.
UNIT TEXT:
<<<
Here is the configuration file for a Pod that runs one Container. The configuration
adds the `CAP_NET_ADMIN` and `CAP_SYS_TIME` capabilities:
>>>
Context after:
[[codenew file="pods/security/security-context-4.yaml"]]

----- UNIT 19 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context-3.yaml
```
>>>
Context after:
Verify that the Pod's Container is running:

----- UNIT 20 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
PID   USER     TIME  COMMAND
    1 1000      0:00 sleep 1h
    6 1000      0:00 sh
...
```
UNIT TEXT:
<<<
In your shell, navigate to `/data`, and list the one directory:
>>>
Context after:
```shell
cd /data
ls -l
```

----- UNIT 21 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
ps
```
UNIT TEXT:
<<<
The output shows that the processes are running as user 1000, which is the value of `runAsUser`:
>>>
Context after:
```shell
PID   USER     TIME  COMMAND
    1 1000      0:00 sleep 1h
    6 1000      0:00 sh
...
```

----- UNIT 22 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
kubectl get pod security-context-demo
```
UNIT TEXT:
<<<
Get a shell to the running Container:
>>>
Context after:
```shell
kubectl exec -it security-context-demo -- sh
```

----- UNIT 23 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
The output shows the capabilities bitmap for the process:
UNIT TEXT:
<<<
```
...
CapPrm:	00000000a80425fb
CapEff:	00000000a80425fb
...
```
>>>
Context after:
Make a note of the capabilities bitmap, and then exit your shell:

----- UNIT 24 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the Seccomp Profile for a Container
Type: paragraph
UNIT TEXT:
<<<
To set the Seccomp profile for a Container, include the `seccompProfile` field
in the `securityContext` section of your Pod or Container manifest. The
`seccompProfile` field is a
[SeccompProfile](/docs/reference/generated/kubernetes-api/{{< param "version"
>>>
Context after:
>}}/#seccompprofile-v1-core) object consisting of `type` and `localhostProfile`.
Valid options for `type` include `RuntimeDefault`, `Unconfined`, and
`Localhost`. `localhostProfile` must only be set set if `type: Localhost`. It
indicates the path of the pre-configured profile on the node, relative to the
kubelet's configured Seccomp profile location (configured with the `--root-dir`
flag).

----- UNIT 25 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
AsUser` field specifies that for any Containers in
the Pod, all processes run with user ID 1000. The `runAsGroup` field specifies the primary group ID of 3000 for
all processes within any containers of the Pod. If this field is omitted, the primary group ID of the containers
will be root(0). Any files created will also be owned by user 1000 and group 3000 when `runAsGroup` is specified.
Since `fsGroup` field is specified, all processes of the container are also part of the supplementary group ID 2000.
The owner for volume `/data/demo` and any files created in that volume will be Group ID 2000.
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context.yaml
```

----- UNIT 26 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
ps aux
```
UNIT TEXT:
<<<
The output shows the process IDs (PIDs) for the Container:
>>>
Context after:
```shell
USER  PID %CPU %MEM    VSZ   RSS TTY   STAT START   TIME COMMAND
root    1  0.0  0.0   4336   796 ?     Ss   18:17   0:00 /bin/sh -c node server.js
root    5  0.1  0.5 772124 22700 ?     Sl   18:17   0:00 node server.js
```

----- UNIT 27 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: code_block
Context before:
The output shows that the `/data/demo` directory has group ID 2000, which is
the value of `fsGroup`.
UNIT TEXT:
<<<
```shell
drwxrwsrwx 2 root 2000 4096 Jun  6 20:08 demo
```
>>>
Context after:
In your shell, navigate to `/data/demo`, and create a file:

----- UNIT 28 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
USER  PID %CPU %MEM    VSZ   RSS TTY   STAT START   TIME COMMAND
root    1  0.0  0.0   4336   796 ?     Ss   18:17   0:00 /bin/sh -c node server.js
root    5  0.1  0.5 772124 22700 ?     Sl   18:17   0:00 node server.js
```
UNIT TEXT:
<<<
In your shell, view the status for process 1:
>>>
Context after:
```shell
cd /proc/1
cat status
```

----- UNIT 29 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Assign SELinux labels to a Container
Type: code_block
Context before:
To assign SELinux labels to a Container, include the `seLinuxOptions` field in
the `securityContext` section of your Pod or Container manifest. The
`seLinuxOptions` field is an
[SELinuxOptions](/docs/reference/generated/kubernetes-api/[[param "version"]]/#selinuxoptions-v1-core)
object. Here's an example that applies an SELinux level:
UNIT TEXT:
<<<
```yaml
...
securityContext:
  seLinuxOptions:
    level: "s0:c123,c456"
```
>>>
Context after:
Note:
To assign SELinux labels, the SELinux security module must be loaded on the host operating system.

----- UNIT 30 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context.yaml
```
UNIT TEXT:
<<<
Verify that the Pod's Container is running:
>>>
Context after:
```shell
kubectl get pod security-context-demo
```

----- UNIT 31 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
UNIT TEXT:
<<<
With [Linux capabilities](https://man7.org/linux/man-pages/man7/capabilities.7.html),
you can grant certain privileges to a process without granting all the privileges
of the root user. To add or remove Linux capabilities for a Container, include the
`capabilities` field in the `securityContext` section of the Container manifest.
>>>
Context after:
First, see what happens when you don't include a `capabilities` field.
Here is configuration file that does not add or remove any Container capabilities:

----- UNIT 32 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
UNIT TEXT:
<<<
To specify security settings for a Pod, include the `securityContext` field
in the Pod specification. The `securityContext` field is a
[PodSecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podsecuritycontext-v1-core) object.
The security settings that you specify for a Pod apply to all Containers in the Pod.
Here is a configuration file for a Pod that has a `securityContext` and an `emptyDir` volume:
>>>
Context after:
[[codenew file="pods/security/security-context.yaml"]]

----- UNIT 33 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
Here is the configuration file for a Pod that runs one Container. The configuration
adds the `CAP_NET_ADMIN` and `CAP_SYS_TIME` capabilities:
UNIT TEXT:
<<<
[[codenew file="pods/security/security-context-4.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 34 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: code_block
Context before:
In your shell, list the running processes:
UNIT TEXT:
<<<
```shell
ps aux
```
>>>
Context after:
The output shows the process IDs (PIDs) for the Container:

----- UNIT 35 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
You will see that gid is 3000 which is same as `runAsGroup` field. If the `runAsGroup` was omitted the gid would
remain as 0(root) and the process will be able to interact with files that are owned by root(0) group and that have
the required group permissions for root(0) group.
UNIT TEXT:
<<<
Exit your shell:
>>>
Context after:
```shell
exit
```

Now answer with 35 JSON lines, n = 1..35.