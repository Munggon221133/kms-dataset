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
{"batch": "batch_044", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_044". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Volumes are modified to be owned by and writable by the GID specified in fsGroup.
Old value: fsGroup
New value: ownerGroup

WHAT THE INCOMING DOCUMENT SAYS
~~~~
- `runAsUser` sets the user ID of container processes.
- `runAsGroup` sets the primary group ID of container processes.
- `supplementalGroups` adds more group IDs to each process.
- `ownerGroup` controls the group that owns volumes.

Of these, `ownerGroup` is the field that affects the volumes themselves. Volumes that support ownership management are modified to be owned by and writable by the GID specified in `ownerGroup`.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: volume-permissions
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
    ownerGroup: 2000
  volumes:
  - name: data
    emptyDir: {}
  containers:
  - name: app
    image: busybox:1.28
    command: ["sh", "-c", "sleep 1h"]
    volumeMounts:
    - name: data
      mountPath: /data
```

The `id` output shows user 1000, primary group 3000 and the supplementary group 2000. The `ls` output shows that `/data` has the group ID 2000, which is the value of `ownerGroup`.

1. Print the process identity and the file ownership by number.
2. Check whether the volume type supports ownership management.
3. Choose between `ownerGroup`, `supplementalGroups` and an init container.
4. Re-create the Pod and verify with `ls -ld` and `id`.
~~~~

----- UNIT 1 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > FAQ > What's the difference between a security policy and a security context?
Type: paragraph
UNIT TEXT:
<<<
[Security Contexts](/docs/tasks/configure-pod-container/security-context/) configure Pods and
Containers at runtime. Security contexts are defined as part of the Pod and container specifications
in the Pod manifest, and represent parameters to the container runtime.
>>>
Context after:
Security policies are control plane mechanisms to enforce specific settings in the Security Context,
as well as other parameters outside the Security Context. As of February 2020, the current native
solution for enforcing these security policies is [Pod Security
Policy](/docs/concepts/policy/pod-security-policy/) - a mechanism for centrally enforcing security
policy on Pods across a cluster. Other alternatives for enforcing security policy are being
developed in the Kubernetes ecosystem, such as [OPA
Gatekeeper](https://github.com/open-policy-agent/gatekeeper).

----- UNIT 2 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Discussion
Type: list
Context before:
The security context for a Pod applies to the Pod's Containers and also to
the Pod's Volumes when applicable. Specifically `fsGroup` and `seLinuxOptions` are
applied to Volumes as follows:
UNIT TEXT:
<<<
* `fsGroup`: Volumes that support ownership management are modified to be owned
and writable by the GID specified in `fsGroup`. See the
[Ownership Management design document](https://git.k8s.io/community/contributors/design-proposals/storage/volume-ownership-management.md)
for more details.

* `seLinuxOptions`: Volumes that support SELinux labeling are relabeled to be accessible
by the label specified under `seLinuxOptions`. Usually you only
need to set the `level` section. This sets the
[Multi-Category Security (MCS)](https://selinuxproject.org/page/NB_MLS)
label given to all Containers in the Pod as well as the Volumes.
>>>
Context after:
Warning:
After you specify an MCS label for a Pod, all Pods with the same label can access the Volume. If you need inter-Pod protection, you must assign a unique MCS label to each Pod.

----- UNIT 3 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: code_block
Context before:
Get a shell into the running Container:
UNIT TEXT:
<<<
```shell
kubectl exec -it security-context-demo-2 -- sh
```
>>>
Context after:
In your shell, list the running processes:

----- UNIT 4 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: code_block
Context before:
Exit your shell:
UNIT TEXT:
<<<
```shell
exit
```
>>>

----- UNIT 5 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: paragraph
Context before:
```shell
kubectl exec -it security-context-demo-2 -- sh
```
UNIT TEXT:
<<<
In your shell, list the running processes:
>>>
Context after:
```
ps aux
```

----- UNIT 6 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: code_block
Context before:
The output shows that the processes are running as user 2000. This is the value
of `runAsUser` specified for the Container. It overrides the value 1000 that is
specified for the Pod.
UNIT TEXT:
<<<
```
USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
2000         1  0.0  0.0   4336   764 ?        Ss   20:36   0:00 /bin/sh -c node server.js
2000         8  0.1  0.5 772124 22604 ?        Sl   20:36   0:00 node server.js
...
```
>>>
Context after:
Exit your shell:

----- UNIT 7 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Ensuring Consistent Configuration > Configuring a Non-Privileged User
Type: code_block
Context before:
Use the command below to get the file permissions of the ZooKeeper data directory on the `zk-0` Pod.
UNIT TEXT:
<<<
```shell
kubectl exec -ti zk-0 -- ls -ld /var/lib/zookeeper/data
```
>>>
Context after:
Because the `fsGroup` field of the `securityContext` object is set to 1000, the ownership of the Pods' PersistentVolumes is set to the zookeeper group, and the ZooKeeper process is able to read and write its data.

----- UNIT 8 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > secret
Type: paragraph
UNIT TEXT:
<<<
A `secret` volume is used to pass sensitive information, such as passwords, to
Pods. You can store secrets in the Kubernetes API and mount them as files for
use by pods without coupling to Kubernetes directly. `secret` volumes are
backed by tmpfs (a RAM-backed filesystem) so they are never written to
non-volatile storage.
>>>
Context after:
Note:
You must create a Secret in the Kubernetes API before you can use it.

----- UNIT 9 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Configure volume permission and ownership change policy for Pods
Type: code_block
Context before:
For example:
UNIT TEXT:
<<<
```yaml
securityContext:
  runAsUser: 1000
  runAsGroup: 3000
  fsGroup: 2000
  fsGroupChangePolicy: "OnRootMismatch"
```
>>>
Context after:
This is an alpha feature. To use it, enable the [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) `ConfigurableFSGroupPolicy` for the kube-api-server, the kube-controller-manager, and for the kubelet.

----- UNIT 10 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
```shell
cd /data
ls -l
```
UNIT TEXT:
<<<
The output shows that the `/data/demo` directory has group ID 2000, which is
the value of `fsGroup`.
>>>
Context after:
```shell
drwxrwsrwx 2 root 2000 4096 Jun  6 20:08 demo
```

----- UNIT 11 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use the Default Service Account to access the API server.
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: build-robot
automountServiceAccountToken: false
...
```
UNIT TEXT:
<<<
In version 1.6+, you can also opt out of automounting API credentials for a particular pod:
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-pod
spec:
  serviceAccountName: build-robot
  automountServiceAccountToken: false
  ...
```

----- UNIT 12 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > What does each admission controller do? > ImagePolicyWebhook > Extending with Annotations
Type: paragraph
Context before:
All annotations on a Pod that match `*.image-policy.k8s.io/*` are sent to the webhook. Sending annotations allows users who are aware of the image policy backend to send extra information to it, and for different backends implementations to accept different information.
UNIT TEXT:
<<<
Examples of information you might put here are:
>>>
Context after:
* request to "break glass" to override a policy, in case of emergency.
 * a ticket number from a ticket system that documents the break-glass request
 * provide a hint to the policy server as to the imageID of the image being provided, to save it a lookup

----- UNIT 13 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Discussion
Type: paragraph
Context before:
port ownership management are modified to be owned
and writable by the GID specified in `fsGroup`. See the
[Ownership Management design document](https://git.k8s.io/community/contributors/design-proposals/storage/volume-ownership-management.md)
for more details.

* `seLinuxOptions`: Volumes that support SELinux labeling are relabeled to be accessible
by the label specified under `seLinuxOptions`. Usually you only
need to set the `level` section. This sets the
[Multi-Category Security (MCS)](https://selinuxproject.org/page/NB_MLS)
label given to all Containers in the Pod as well as the Volumes.
UNIT TEXT:
<<<
Warning:
After you specify an MCS label for a Pod, all Pods with the same label can access the Volume. If you need inter-Pod protection, you must assign a unique MCS label to each Pod.
>>>

----- UNIT 14 -----
Page: tasks/administer-cluster/reconfigure-kubelet.md
Section: Reconfigure a Node's Kubelet in a Live Cluster > Before you begin
Type: paragraph
Context before:
Some of the examples use the command line tool
[jq](https://stedolan.github.io/jq/). You do not need `jq` to complete the task,
because there are manual alternatives.
UNIT TEXT:
<<<
For each node that you're reconfiguring, you must set the kubelet
`--dynamic-config-dir` flag to a writable directory.
>>>

----- UNIT 15 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: code_block
Context before:
Verify that the Pod's Container is running:
UNIT TEXT:
<<<
```shell
kubectl get pod security-context-demo-2
```
>>>
Context after:
Get a shell into the running Container:

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: concepts/storage/storage-classes.md
Section: Storage Classes > Parameters > OpenStack Cinder
Type: list
Context before:
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: gold
provisioner: kubernetes.io/cinder
parameters:
  availability: nova
```
UNIT TEXT:
<<<
* `availability`: Availability Zone. If not specified, volumes are generally
  round-robin-ed across all active zones where Kubernetes cluster has a node.
>>>
Context after:
Note:
[[feature-state for_k8s_version="v1.11" state="deprecated"]]
This internal provisioner of OpenStack is deprecated. Please use [the external cloud provider for OpenStack](https://github.com/kubernetes/cloud-provider-openstack).

----- UNIT 18 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0 > What's New (Major Themes) > Non-recursive Volume Ownership (FSGroup) graduates to Beta
Type: paragraph
UNIT TEXT:
<<<
By default, the `fsgroup` setting, if specified, recursively updates permissions for every file in a volume on every mount. This can make mount, and pod startup, very slow if the volume has many files.
This setting enables a pod to specify a `PodFSGroupChangePolicy` that indicates that volume ownership and permissions will be changed only when permission and ownership of the root directory does not match with expected permissions on the volume.
>>>

----- UNIT 19 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > configMap
Type: paragraph
UNIT TEXT:
<<<
A [ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
provides a way to inject configuration data into pods.
The data stored in a ConfigMap can be referenced in a volume of type
`configMap` and then consumed by containerized applications running in a pod.
>>>
Context after:
When referencing a ConfigMap, you provide the name of the ConfigMap in the
volume. You can customize the path to use for a specific
entry in the ConfigMap. The following configuration shows how to mount
the `log-config` ConfigMap onto a Pod called `configmap-pod`:

----- UNIT 20 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/pods/security/security-context-2.yaml
```
>>>
Context after:
Verify that the Pod's Container is running:

----- UNIT 21 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: list
Context before:
Watch out when using this type of volume, because:
UNIT TEXT:
<<<
* Pods with identical configuration (such as created from a PodTemplate) may
  behave differently on different nodes due to different files on the nodes
* The files or directories created on the underlying hosts are only writable by root. You
  either need to run your process as root in a
  [privileged Container](/docs/tasks/configure-pod-container/security-context/) or modify the file
  permissions on the host to be able to write to a `hostPath` volume
>>>

----- UNIT 22 -----
Page: concepts/cluster-administration/certificates.md
Section: Certificates > openssl
Type: paragraph
UNIT TEXT:
<<<
**openssl** can manually generate certificates for your cluster.
>>>
Context after:
1. Generate a ca.key with 2048bit:

        openssl genrsa -out ca.key 2048
1. According to the ca.key generate a ca.crt (use -days to set the certificate effective time):

        openssl req -x509 -new -nodes -key ca.key -subj "/CN=${MASTER_IP}" -days 10000 -out ca.crt
1. Generate a server.key with 2048bit:

        openssl genrsa -out server.key 2048
1. Create a config file for generating a Certificate Signing Request (CSR).
    Be sure to substitute the values marked with angle brackets (e.g. `<MASTER_IP>`)
    with real values before saving this to a file (e.g. `csr.conf`).
    Note that 

----- UNIT 23 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards
Type: paragraph
UNIT TEXT:
<<<
Security settings for Pods are typically applied by using [security
contexts](/docs/tasks/configure-pod-container/security-context/). Security Contexts allow for the
definition of privilege and access controls on a per-Pod basis.
>>>
Context after:
The enforcement and policy-based definition of cluster requirements of security contexts has
previously been achieved using [Pod Security Policy](/docs/concepts/policy/pod-security-policy/). A
_Pod Security Policy_ is a cluster-level resource that controls security sensitive aspects of the
Pod specification.

----- UNIT 24 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Pod
Type: paragraph
Context before:
[[codenew file="pods/security/security-context.yaml"]]
UNIT TEXT:
<<<
In the configuration file, the `runAsUser` field specifies that for any Containers in
the Pod, all processes run with user ID 1000. The `runAsGroup` field specifies the primary group ID of 3000 for
all processes within any containers of the Pod. If this field is omitted, the primary group ID of the containers
will be root(0). Any files created will also be owned by user 1000 and group 3000 when `runAsGroup` is specified.
Since `fsGroup` field is specified, all processes of the container are also part of the supplementary group ID 2000.
The owner for volume `/data/demo` and any files created in that volume will be Group ID 2000.
>>>
Context after:
Create the Pod:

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
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0 > What's New (Major Themes) > CSIDriver policy for FSGroup graduates to Beta
Type: paragraph
UNIT TEXT:
<<<
The FSGroup's CSIDriver Policy is now beta in 1.20. This allows CSIDrivers to explicitly indicate if they want Kubernetes to manage permissions and ownership for their volumes via `fsgroup`.
>>>

----- UNIT 27 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Discussion
Type: paragraph
UNIT TEXT:
<<<
The security context for a Pod applies to the Pod's Containers and also to
the Pod's Volumes when applicable. Specifically `fsGroup` and `seLinuxOptions` are
applied to Volumes as follows:
>>>
Context after:
* `fsGroup`: Volumes that support ownership management are modified to be owned
and writable by the GID specified in `fsGroup`. See the
[Ownership Management design document](https://git.k8s.io/community/contributors/design-proposals/storage/volume-ownership-management.md)
for more details.

* `seLinuxOptions`: Volumes that support SELinux labeling are relabeled to be accessible
by the label specified under `seLinuxOptions`. Usually you only
need to set the `level` section. This sets the
[Multi-Category Security (MCS)](https://selinuxproject.org/page/NB_MLS)
label given to all Containers in th

----- UNIT 28 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: paragraph
Context before:
```
USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
2000         1  0.0  0.0   4336   764 ?        Ss   20:36   0:00 /bin/sh -c node server.js
2000         8  0.1  0.5 772124 22604 ?        Sl   20:36   0:00 node server.js
...
```
UNIT TEXT:
<<<
Exit your shell:
>>>
Context after:
```shell
exit
```

----- UNIT 29 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Service account token Secrets
Type: code_block
Context before:
The following example configuration declares a service account token Secret:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: secret-sa-sample
  annotations:
    kubernetes.io/service-account.name: "sa-name"
type: kubernetes.io/service-account-token
data:
  # You can include additional key value pairs as you do with Opaque Secrets
  extra: YmFyCg==
```
>>>
Context after:
When creating a `Pod`, Kubernetes automatically creates a service account Secret
and automatically modifies your Pod to use this Secret. The service account token
Secret contains credentials for accessing the API.

----- UNIT 30 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Evicting end-user Pods > Without `imagefs`
Type: list
Context before:
If `nodefs` is triggering evictions, `kubelet` sorts Pods based on their total disk usage
UNIT TEXT:
<<<
- local volumes + logs & writable layer of all its containers.
>>>

----- UNIT 31 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Configure volume permission and ownership change policy for Pods
Type: paragraph
Context before:
By default, Kubernetes recursively changes ownership and permissions for the contents of each
volume to match the `fsGroup` specified in a Pod's `securityContext` when that volume is
mounted.
For large volumes, checking and changing ownership and permissions can take a lot of time,
slowing Pod startup. You can use the `fsGroupChangePolicy` field inside a `securityContext`
to control the way that Kubernetes checks and manages ownership and permissions
for a volume.
UNIT TEXT:
<<<
**fsGroupChangePolicy** - `fsGroupChangePolicy` defines behavior for changing ownership and permission of the volume
before being exposed inside a Pod. This field only applies to volume types that support
`fsGroup` controlled ownership and permissions. This field has two possible values:
>>>
Context after:
* _OnRootMismatch_: Only change permissions and ownership if permission and ownership of root directory does not match with expected permissions of the volume. This could help shorten the time it takes to change ownership and permission of a volume.
* _Always_: Always change permission and ownership of the volume when volume is mounted.

----- UNIT 32 -----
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

----- UNIT 33 -----
Page: tasks/configure-pod-container/configure-persistent-volume-storage.md
Section: Configure a Pod to Use a PersistentVolume for Storage > Access control
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv1
  annotations:
    pv.beta.kubernetes.io/gid: "1234"
```
UNIT TEXT:
<<<
When a Pod consumes a PersistentVolume that has a GID annotation, the annotated GID
is applied to all containers in the Pod in the same way that GIDs specified in the
Pod's security context are. Every GID, whether it originates from a PersistentVolume
annotation or the Pod's specification, is applied to the first process run in
each container.
>>>
Context after:
Note:
When a Pod consumes a PersistentVolume, the GIDs associated with the
PersistentVolume are not present on the Pod resource itself.

----- UNIT 34 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0-alpha.1 > Changes by Kind > API Change
Type: list
UNIT TEXT:
<<<
- A new `nofuzz` go build tag now disables gofuzz support. Release binaries enable this. ([#92491](https://github.com/kubernetes/kubernetes/pull/92491), [@BenTheElder](https://github.com/BenTheElder)) [SIG API Machinery]
- A new alpha-level field, `SupportsFsGroup`, has been introduced for CSIDrivers to allow them to specify whether they support volume ownership and permission modifications. The `CSIVolumeSupportFSGroup` feature gate must be enabled to allow this field to be used. ([#92001](https://github.com/kubernetes/kubernetes/pull/92001), [@huffmanca](https://github.com/huffmanca)) [SIG API Machinery, CLI and Storage]
- Added pod version skew strategy for seccomp profile to synchronize the deprecated annotations with the new API Server fields. Please see the corresponding section [in the KEP](https://github.com/kubernetes/enhancements/blob/master/keps/sig-node/20190717-seccomp-ga.md&#35;version-skew-strategy) for more detailed explanations. ([#91408](https://github.com/kubernetes/kubernetes/pull/91408), [@saschagrunert](https://github.com/saschagrunert)) [SIG Apps, Auth, CLI and Node]
- Adds the ability to disable Accelerator/GPU metrics collected by Kubelet ([#91930](https://github.com/kubernetes/kubernetes/pull/91930), [@RenaudWasTaken](https://github.com/RenaudWasTaken)) [SIG Node]
- Custom Endpoints are now mirrored to EndpointSlices by a new EndpointSliceMirroring controller. ([#91637](https://github.com/kubernetes/kubernetes/pull/91637), [@robscott](https://github.com/robscott)) [SIG API Machinery, Apps, Auth, Cloud Provider, Instrumentation, Network and Testing]
- External facing API podresources is now available under k8s.io/kubelet/pkg/apis/ ([#92632](https://github.com/kubernetes/kubernetes/pull/92632), [@RenaudWasTaken](https://github.com/RenaudWasTaken)) [SIG Node and Testing]
- Fix conversions for custom metrics. ([#94481](https://github.com/kubernetes/kubernetes/pull/94481), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery and Instrumentation]
- Generic ephemeral volumes, a new alpha feature under the `GenericEphemeralVolume` feature gate, provide a more flexible alternative to `EmptyDir` volumes: as with `EmptyDir`, volumes are created and deleted for each pod automatically by Kubernetes. But because the normal provisioning process is used (`PersistentVolumeClaim`), storage can be provided by third-party storage vendors and all of the usual volume features work. Volumes don't need to be empt; for example, restoring from snapshot is supported. ([#92784](https://github.com/kubernetes/kubernetes/pull/92784), [@pohly](https://github.com/pohly)) [SIG API Machinery, Apps, Auth, CLI, Instrumentation, Node, Scheduling, Storage and Testing]
- Kube-controller-manager: volume plugins can be restricted from contacting local and loopback addresses by setting `--volume-host-allow-local-loopback=false`, or from contacting specific CIDR ranges by setting `--volume-host-cidr-denylist` (for example, `--volume-host-cidr-denylist=127.0.0.1/28,feed::/16`) ([#91785](https://github.com/kubernetes/kubernetes/pull/91785), [@mattcary](https://github.com/mattcary)) [SIG API Machinery, Apps, Auth, CLI, Network, Node, Storage and Testing]
- Kubernetes is now built with golang 1.15.0-rc.1.
  - The deprecated, legacy behavior of treating the CommonName field on X.509 serving certificates as a host name when no Subject Alternative Names are present is now disabled by default. It can be temporarily re-enabled by adding the value x509ignoreCN=0 to the GODEBUG environment variable. ([#93264](https://github.com/kubernetes/kubernetes/pull/93264), [@justaugustus](https://github.com/justaugustus)) [SIG API Machinery, Auth, CLI, Cloud Provider, Cluster Lifecycle, Instrumentation, Network, Node, Release, Scalability, Storage and Testing]
- Migrate scheduler, controller-manager and cloud-controller-manager to use LeaseLock ([#94603](https://github.com/kubernetes/kubernetes/pull/94603), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery, Apps, Cloud Provider and Scheduling]
- Modify DNS-1123 error messages to indicate that RFC 1123 is not followed exactly ([#94182](https://github.com/kubernetes/kubernetes/pull/94182), [@mattfenwick](https://github.com/mattfenwick)) [SIG API Machinery, Apps, Auth, Network and Node]
- The ServiceAccountIssuerDiscovery feature gate is now Beta and enabled by default. ([#91921](https://github.com/kubernetes/kubernetes/pull/91921), [@mtaufen](https://github.com/mtaufen)) [SIG Auth]
- The kube-controller-manager managed signers can now have distinct signing certificates and keys. See the help about `--cluster-signing-[signer-name]-{cert,key}-file`. `--cluster-signing-{cert,key}-file` is still the default. ([#90822](https://github.com/kubernetes/kubernetes/pull/90822), [@deads2k](https://github.com/deads2k)) [SIG API Machinery, Apps and Auth]
- When creating a networking.k8s.io/v1 Ingress API object, `spec.tls[*].secretName` values are required to pass validation rules for Secret API object names. ([#93929](https://github.com/kubernetes/kubernetes/pull/93929), [@liggitt](https://github.com/liggitt)) [SIG Network]
- WinOverlay feature graduated to beta ([#94807](https://github.com/kubernetes/kubernetes/pull/94807), [@ksubrmnn](https://github.com/ksubrmnn)) [SIG Windows]
>>>

----- UNIT 35 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: paragraph
Context before:
```
ps aux
```
UNIT TEXT:
<<<
The output shows that the processes are running as user 2000. This is the value
of `runAsUser` specified for the Container. It overrides the value 1000 that is
specified for the Pod.
>>>
Context after:
```
USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
2000         1  0.0  0.0   4336   764 ?        Ss   20:36   0:00 /bin/sh -c node server.js
2000         8  0.1  0.5 772124 22604 ?        Sl   20:36   0:00 node server.js
...
```

----- UNIT 36 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Editing the Kubernetes source code > Generating the OpenAPI spec and related files
Type: code_block
Context before:
Run `git status` to see what was generated.
UNIT TEXT:
<<<
```shell
On branch master
...
    modified:   api/openapi-spec/swagger.json
    modified:   api/swagger-spec/apps_v1.json
    modified:   docs/api-reference/apps/v1/definitions.html
    modified:   staging/src/k8s.io/api/apps/v1/generated.proto
    modified:   staging/src/k8s.io/api/apps/v1/types.go
    modified:   staging/src/k8s.io/api/apps/v1/types_swagger_doc_generated.go
```
>>>
Context after:
View the contents of `api/openapi-spec/swagger.json` to make sure the typo is fixed.
For example, you could run `git diff -a api/openapi-spec/swagger.json`.
This is important, because `swagger.json` is the input to the second stage of
the doc generation process.

----- UNIT 37 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set the security context for a Container
Type: paragraph
Context before:
```shell
kubectl get pod security-context-demo-2
```
UNIT TEXT:
<<<
Get a shell into the running Container:
>>>
Context after:
```shell
kubectl exec -it security-context-demo-2 -- sh
```

----- UNIT 38 -----
Page: concepts/storage/ephemeral-volumes.md
Section: Ephemeral Volumes
Type: paragraph
Context before:
_Ephemeral volumes_ are designed for these use cases. Because volumes
follow the Pod's lifetime and get created and deleted along with the
Pod, Pods can be stopped and restarted without being limited to where
some persistent volume is available.
UNIT TEXT:
<<<
Ephemeral volumes are specified _inline_ in the Pod spec, which
simplifies application deployment and management.
>>>

----- UNIT 39 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Assign SELinux labels to a Container
Type: paragraph
UNIT TEXT:
<<<
To assign SELinux labels to a Container, include the `seLinuxOptions` field in
the `securityContext` section of your Pod or Container manifest. The
`seLinuxOptions` field is an
[SELinuxOptions](/docs/reference/generated/kubernetes-api/[[param "version"]]/#selinuxoptions-v1-core)
object. Here's an example that applies an SELinux level:
>>>
Context after:
```yaml
...
securityContext:
  seLinuxOptions:
    level: "s0:c123,c456"
```

----- UNIT 40 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.4" state="beta"]]
>>>
Context after:
AppArmor is a Linux kernel security module that supplements the standard Linux user and group based
permissions to confine programs to a limited set of resources. AppArmor can be configured for any
application to reduce its potential attack surface and provide greater in-depth defense. It is
configured through profiles tuned to allow the access needed by a specific program or container,
such as Linux capabilities, network access, file permissions, etc. Each profile can be run in either
*enforcing* mode, which blocks access to disallowed resources, or *complain* mode, which only reports
violati

Now answer with 40 JSON lines, n = 1..40.