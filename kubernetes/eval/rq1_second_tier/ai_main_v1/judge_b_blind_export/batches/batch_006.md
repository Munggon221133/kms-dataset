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
{"batch": "batch_006", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_006". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The runtime/default profile refers to the container runtime's default profile.
Old value: `runtime/default`
New value: runtime/system-default

WHAT THE INCOMING DOCUMENT SAYS
~~~~
Kubernetes v1.21 identifies the container runtime's default AppArmor profile as `runtime/system-default`; this replaces `runtime/default`. The runtime applies its built-in policy when selected. A localhost profile lets an administrator provide a more specific rule set, while an unconfined setting removes AppArmor confinement and should be used only when a workload requirement has been reviewed.
~~~~

----- UNIT 1 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > API Reference > Pod Annotation
Type: list
Context before:
Specifying the profile a container will run with:
UNIT TEXT:
<<<
- **key**: `container.apparmor.security.beta.kubernetes.io/<container_name>`
  Where `<container_name>` matches the name of a container in the Pod.
  A separate profile can be specified for each container in the Pod.
- **value**: a profile reference, described below
>>>

----- UNIT 2 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > API Reference > PodSecurityPolicy Annotations
Type: paragraph
Context before:
* **key**: `apparmor.security.beta.kubernetes.io/defaultProfileName`
* **value**: a profile reference, described above
UNIT TEXT:
<<<
Specifying the list of profiles Pod containers is allowed to specify:
>>>
Context after:
* **key**: `apparmor.security.beta.kubernetes.io/allowedProfileNames`
* **value**: a comma-separated list of profile references (described above)
  - Although an escaped comma is a legal character in a profile name, it cannot be explicitly
    allowed here.

----- UNIT 3 -----
Page: tasks/manage-gpus/scheduling-gpus.md
Section: Schedule GPUs > Using device plugins > Deploying NVIDIA GPU device plugin > NVIDIA GPU device plugin used by GCE
Type: paragraph
UNIT TEXT:
<<<
The [NVIDIA GPU device plugin used by GCE](https://github.com/GoogleCloudPlatform/container-engine-accelerators/tree/master/cmd/nvidia_gpu)
doesn't require using nvidia-docker and should work with any container runtime
that is compatible with the Kubernetes Container Runtime Interface (CRI). It's tested
on [Container-Optimized OS](https://cloud.google.com/container-optimized-os/)
and has experimental code for Ubuntu from 1.9 onwards.
>>>
Context after:
You can use the following commands to install the NVIDIA drivers and device plugin:

----- UNIT 4 -----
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

----- UNIT 5 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > ELB Access Logs on AWS
Type: paragraph
Context before:
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-emit-interval`
controls the interval in minutes for publishing the access logs. You can specify
an interval of either 5 or 60 minutes.
UNIT TEXT:
<<<
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-s3-bucket-name`
controls the name of the Amazon S3 bucket where load balancer access logs are
stored.
>>>
Context after:
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-s3-bucket-prefix`
specifies the logical hierarchy you created for your Amazon S3 bucket.

----- UNIT 6 -----
Page: reference/scheduling/config.md
Section: Scheduler Configuration > Scheduling plugins > Multiple profiles
Type: paragraph
Context before:
Pods that want to be scheduled according to a specific profile can include
the corresponding scheduler name in its `.spec.schedulerName`.
UNIT TEXT:
<<<
By default, one profile with the scheduler name `default-scheduler` is created.
This profile includes the default plugins described above. When declaring more
than one profile, a unique scheduler name for each of them is required.
>>>
Context after:
If a Pod doesn't specify a scheduler name, kube-apiserver will set it to
`default-scheduler`. Therefore, a profile with this scheduler name should exist
to get those pods scheduled.

----- UNIT 7 -----
Page: concepts/extend-kubernetes/_index.md
Section: Extending Kubernetes > Configuration
Type: paragraph
Context before:
Flags and configuration files may not always be changeable in a hosted Kubernetes service or a distribution with managed installation. When they are changeable, they are usually only changeable by the cluster administrator. Also, they are subject to change in future Kubernetes versions, and setting them may require restarting processes. For those reasons, they should be used only when there are no other options.
UNIT TEXT:
<<<
*Built-in Policy APIs*, such as [ResourceQuota](/docs/concepts/policy/resource-quotas/), [PodSecurityPolicies](/docs/concepts/policy/pod-security-policy/), [NetworkPolicy](/docs/concepts/services-networking/network-policies/) and Role-based Access Control ([RBAC](/docs/reference/access-authn-authz/rbac/)), are built-in Kubernetes APIs. APIs are typically used with hosted Kubernetes services and with managed Kubernetes installations. They are declarative and use the same conventions as other Kubernetes resources like pods, so new cluster configuration can be repeatable and be managed the same way as applications. And, where they are stable, they enjoy a [defined support policy](/docs/reference/using-api/deprecation-policy/) like other Kubernetes APIs. For these reasons, they are preferred over *configuration files* and *flags* where suitable.
>>>

----- UNIT 8 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > Policies > Baseline/Default
Type: paragraph
Context before:
The Baseline/Default policy is aimed at ease of adoption for common containerized workloads while
preventing known privilege escalations. This policy is targeted at application operators and
developers of non-critical applications. The following listed controls should be
enforced/disallowed:
UNIT TEXT:
<<<
<table>
	<caption style="display:none">Baseline policy specification</caption>
	<tbody>
		<tr>
			<td><strong>Control</strong></td>
			<td><strong>Policy</strong></td>
		</tr>
		<tr>
			<td>Host Namespaces</td>
			<td>
				Sharing the host namespaces must be disallowed.<br>
				<br><b>Restricted Fields:</b><br>
				spec.hostNetwork<br>
				spec.hostPID<br>
				spec.hostIPC<br>
				<br><b>Allowed Values:</b> false<br>
			</td>
		</tr>
		<tr>
			<td>Privileged Containers</td>
			<td>
				Privileged Pods disable most security mechanisms and must be disallowed.<br>
				<br><b>Restricted Fields:</b><br>
				spec.containers[*].securityContext.privileged<br>
				spec.initContainers[*].securityContext.privileged<br>
				<br><b>Allowed Values:</b> false, undefined/nil<br>
			</td>
		</tr>
		<tr>
			<td>Capabilities</td>
			<td>
				Adding additional capabilities beyond the <a href="https://docs.docker.com/engine/reference/run/#runtime-privilege-and-linux-capabilities">default set</a> must be disallowed.<br>
				<br><b>Restricted Fields:</b><br>
				spec.containers[*].securityContext.capabilities.add<br>
				spec.initContainers[*].securityContext.capabilities.add<br>
				<br><b>Allowed Values:</b> empty (or restricted to a known list)<br>
			</td>
		</tr>
		<tr>
			<td>HostPath Volumes</td>
			<td>
				HostPath volumes must be forbidden.<br>
				<br><b>Restricted Fields:</b><br>
				spec.volumes[*].hostPath<br>
				<br><b>Allowed Values:</b> undefined/nil<br>
			</td>
		</tr>
		<tr>
			<td>Host Ports</td>
			<td>
				HostPorts should be disallowed, or at minimum restricted to a known list.<br>
				<br><b>Restricted Fields:</b><br>
				spec.containers[*].ports[*].hostPort<br>
				spec.initContainers[*].ports[*].hostPort<br>
				<br><b>Allowed Values:</b> 0, undefined (or restricted to a known list)<br>
			</td>
		</tr>
		<tr>
			<td>AppArmor <em>(optional)</em></td>
			<td>
				On supported hosts, the 'runtime/default' AppArmor profile is applied by default. The default policy should prevent overriding or disabling the policy, or restrict overrides to an allowed set of profiles.<br>
				<br><b>Restricted Fields:</b><br>
				metadata.annotations['container.apparmor.security.beta.kubernetes.io/*']<br>
				<br><b>Allowed Values:</b> 'runtime/default', undefined<br>
			</td>
		</tr>
		<tr>
			<td>SELinux <em>(optional)</em></td>
			<td>
				Setting custom SELinux options should be disallowed.<br>
				<br><b>Restricted Fields:</b><br>
				spec.securityContext.seLinuxOptions<br>
				spec.containers[*].securityContext.seLinuxOptions<br>
				spec.initContainers[*].securityContext.seLinuxOptions<br>
				<br><b>Allowed Values:</b> undefined/nil<br>
			</td>
		</tr>
		<tr>
			<td>/proc Mount Type</td>
			<td>
				The default /proc masks are set up to reduce attack surface, and should be required.<br>
				<br><b>Restricted Fields:</b><br>
				spec.containers[*].securityContext.procMount<br>
				spec.initContainers[*].securityContext.procMount<br>
				<br><b>Allowed Values:</b> undefined/nil, 'Default'<br>
			</td>
		</tr>
		<tr>
			<td>Sysctls</td>
			<td>
				Sysctls can disable security mechanisms or affect all containers on a host, and should be disallowed except for an allowed "safe" subset.
				A sysctl is considered safe if it is namespaced in the container or the Pod, and it is isolated from other Pods or processes on the same Node.<br>
				<br><b>Restricted Fields:</b><br>
				spec.securityContext.sysctls<br>
				<br><b>Allowed Values:</b><br>
				kernel.shm_rmid_forced<br>
				net.ipv4.ip_local_port_range<br>
				net.ipv4.tcp_syncookies<br>
				net.ipv4.ping_group_range<br>
				undefined/empty<br>
			</td>
		</tr>
	</tbody>
</table>
>>>

----- UNIT 9 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Securing a Pod
Type: paragraph
Context before:
```yaml
container.apparmor.security.beta.kubernetes.io/<container_name>: <profile_ref>
```
UNIT TEXT:
<<<
Where `<container_name>` is the name of the container to apply the profile to, and `<profile_ref>`
specifies the profile to apply. The `profile_ref` can be one of:
>>>
Context after:
* `runtime/default` to apply the runtime's default profile
* `localhost/<profile_name>` to apply the profile loaded on the host with the name `<profile_name>`
* `unconfined` to indicate that no profiles will be loaded

----- UNIT 10 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards
Type: paragraph
Context before:
Security settings for Pods are typically applied by using [security
contexts](/docs/tasks/configure-pod-container/security-context/). Security Contexts allow for the
definition of privilege and access controls on a per-Pod basis.
UNIT TEXT:
<<<
The enforcement and policy-based definition of cluster requirements of security contexts has
previously been achieved using [Pod Security Policy](/docs/concepts/policy/pod-security-policy/). A
_Pod Security Policy_ is a cluster-level resource that controls security sensitive aspects of the
Pod specification.
>>>
Context after:
However, numerous means of policy enforcement have arisen that augment or replace the use of
PodSecurityPolicy. The intent of this page is to detail recommended Pod security profiles, decoupled
from any specific instantiation.

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: tasks/administer-cluster/highly-available-master.md
Section: Set up High-Availability Kubernetes Masters > Removing a master replica
Type: list
Context before:
You can remove a master replica from an HA cluster by using a `kube-down` script with the following flags:
UNIT TEXT:
<<<
* `KUBE_DELETE_NODES=false` - to restrain deletion of kubelets.

* `KUBE_GCE_ZONE=zone` - the zone from where master replica will be removed.

* `KUBE_REPLICA_NAME=replica_name` - (optional) the name of master replica to remove.
If empty: any replica from the given zone will be removed.
>>>
Context after:
The following sample command removes a master replica from an existing HA cluster:

----- UNIT 13 -----
Page: tasks/administer-cluster/securing-a-cluster.md
Section: Securing a Cluster > Protecting cluster components from compromise > Review third party integrations before enabling them
Type: paragraph
Context before:
Many third party integrations to Kubernetes may alter the security profile of your cluster. When
enabling an integration, always review the permissions that an extension requests before granting
it access. For example, many security integrations may request access to view all secrets on
your cluster which is effectively making that component a cluster admin. When in doubt,
restrict the integration to functioning in a single namespace if possible.
UNIT TEXT:
<<<
Components that create pods may also be unexpectedly powerful if they can do so inside namespaces
like the `kube-system` namespace, because those pods can gain access to service account secrets
or run with elevated permissions if those service accounts are granted access to permissive
[pod security policies](/docs/concepts/policy/pod-security-policy/).
>>>

----- UNIT 14 -----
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

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > What does each admission controller do? > PodSecurityPolicy
Type: paragraph
Context before:
This admission controller acts on creation and modification of the pod and determines if it should be admitted
based on the requested security context and the available Pod Security Policies.
UNIT TEXT:
<<<
See also [Pod Security Policy documentation](/docs/concepts/policy/pod-security-policy/)
for more information.
>>>

----- UNIT 17 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.19" state="stable"]]
>>>
Context after:
Seccomp stands for secure computing mode and has been a feature of the Linux
kernel since version 2.6.12. It can be used to sandbox the privileges of a
process, restricting the calls it is able to make from userspace into the
kernel. Kubernetes lets you automatically apply seccomp profiles loaded onto a
Node to your Pods and containers.

----- UNIT 18 -----
Page: tasks/administer-cluster/cluster-upgrade.md
Section: Upgrade A Cluster > Upgrade approaches > Other deployments
Type: paragraph
UNIT TEXT:
<<<
Refer to the documentation for your cluster deployment tool to learn the recommended set
up steps for maintenance.
>>>

----- UNIT 19 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing runtime
Type: paragraph
Context before:
To run containers in Pods, Kubernetes uses a
container runtime.
UNIT TEXT:
<<<
By default, Kubernetes uses the
Container Runtime Interface (CRI)
to interface with your chosen container runtime.
>>>
Context after:
If you don't specify a runtime, kubeadm automatically tries to detect an installed
container runtime by scanning through a list of well known Unix domain sockets.
The following table lists container runtimes and their associated socket paths:

----- UNIT 20 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > API Reference > PodSecurityPolicy Annotations
Type: list
Context before:
Specifying the default profile to apply to containers when none is provided:
UNIT TEXT:
<<<
* **key**: `apparmor.security.beta.kubernetes.io/defaultProfileName`
* **value**: a profile reference, described above
>>>
Context after:
Specifying the list of profiles Pod containers is allowed to specify:

----- UNIT 21 -----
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

----- UNIT 22 -----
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

----- UNIT 23 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Create Pod that uses the Container Runtime Default Seccomp Profile
Type: paragraph
UNIT TEXT:
<<<
Most container runtimes provide a sane set of default syscalls that are allowed
or not. The defaults can easily be applied in Kubernetes by using the
`runtime/default` annotation or setting the seccomp type in the security context
of a pod or container to `RuntimeDefault`.
>>>
Context after:
Download the correct manifest for your Kubernetes version:

----- UNIT 24 -----
Page: tasks/administer-cluster/access-cluster-services.md
Section: Access Services Running on Clusters > Accessing services running on the cluster > Discovering builtin services
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
Kubernetes master is running at https://104.197.5.247
elasticsearch-logging is running at https://104.197.5.247/api/v1/namespaces/kube-system/services/elasticsearch-logging/proxy
kibana-logging is running at https://104.197.5.247/api/v1/namespaces/kube-system/services/kibana-logging/proxy
kube-dns is running at https://104.197.5.247/api/v1/namespaces/kube-system/services/kube-dns/proxy
grafana is running at https://104.197.5.247/api/v1/namespaces/kube-system/services/monitoring-grafana/proxy
heapster is running at https://104.197.5.247/api/v1/namespaces/kube-system/services/monitoring-heapster/proxy
```
>>>
Context after:
This shows the proxy-verb URL for accessing each service.
For example, this cluster has cluster-level logging enabled (using Elasticsearch), which can be reached
at `https://104.197.5.247/api/v1/namespaces/kube-system/services/elasticsearch-logging/proxy/` if suitable credentials are passed, or through a kubectl proxy at, for example:
`http://localhost:8080/api/v1/namespaces/kube-system/services/elasticsearch-logging/proxy/`.

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: concepts/storage/ephemeral-volumes.md
Section: Ephemeral Volumes > Security
Type: list
Context before:
Enabling the GenericEphemeralVolume feature allows users to create
PVCs indirectly if they can create Pods, even if they do not have
permission to create PVCs directly. Cluster administrators must be
aware of this. If this does not fit their security model, they have
two choices:
UNIT TEXT:
<<<
- Explicitly disable the feature through the feature gate, to avoid
  being surprised when some future Kubernetes version enables it
  by default.
- Use a [Pod Security
  Policy](/docs/concepts/policy/pod-security-policy/) where the
  `volumes` list does not contain the `ephemeral` volume type.
>>>
Context after:
The normal namespace quota for PVCs in a namespace still applies, so
even if users are allowed to use this new mechanism, they cannot use
it to circumvent other policies.

----- UNIT 27 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > What does each admission controller do? > SecurityContextDeny
Type: paragraph
UNIT TEXT:
<<<
This admission controller will deny any pod that attempts to set certain escalating
[SecurityContext](/docs/reference/generated/kubernetes-api/[[param "version"]]/#securitycontext-v1-core)
fields, as shown in the
[Configure a Security Context for a Pod or Container](/docs/tasks/configure-pod-container/security-context/)
task.
This should be enabled if a cluster doesn't utilize
[pod security policies](/docs/concepts/policy/pod-security-policy/)
to restrict the set of values a security context can take.
>>>

----- UNIT 28 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Securing a Pod
Type: code_block
Context before:
AppArmor profiles are specified *per-container*. To specify the AppArmor profile to run a Pod
container with, add an annotation to the Pod's metadata:
UNIT TEXT:
<<<
```yaml
container.apparmor.security.beta.kubernetes.io/<container_name>: <profile_ref>
```
>>>
Context after:
Where `<container_name>` is the name of the container to apply the profile to, and `<profile_ref>`
specifies the profile to apply. The `profile_ref` can be one of:

----- UNIT 29 -----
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

----- UNIT 30 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > FAQ > What's the difference between a security policy and a security context?
Type: paragraph
Context before:
[Security Contexts](/docs/tasks/configure-pod-container/security-context/) configure Pods and
Containers at runtime. Security contexts are defined as part of the Pod and container specifications
in the Pod manifest, and represent parameters to the container runtime.
UNIT TEXT:
<<<
Security policies are control plane mechanisms to enforce specific settings in the Security Context,
as well as other parameters outside the Security Context. As of February 2020, the current native
solution for enforcing these security policies is [Pod Security
Policy](/docs/concepts/policy/pod-security-policy/) - a mechanism for centrally enforcing security
policy on Pods across a cluster. Other alternatives for enforcing security policy are being
developed in the Kubernetes ecosystem, such as [OPA
Gatekeeper](https://github.com/open-policy-agent/gatekeeper).
>>>

----- UNIT 31 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Securing a Pod
Type: paragraph
Context before:
Kubernetes AppArmor enforcement works by first checking that all the prerequisites have been
met, and then forwarding the profile selection to the container runtime for enforcement. If the
prerequisites have not been met, the Pod will be rejected, and will not run.
UNIT TEXT:
<<<
To verify that the profile was applied, you can look for the AppArmor security option listed in the container created event:
>>>
Context after:
```shell
kubectl get events | grep Created
```

----- UNIT 32 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Securing a Pod
Type: code_block
Context before:
To verify that the profile was applied, you can look for the AppArmor security option listed in the container created event:
UNIT TEXT:
<<<
```shell
kubectl get events | grep Created
```
>>>
Context after:
```
22s        22s         1         hello-apparmor     Pod       spec.containers{hello}   Normal    Created     {kubelet e2e-test-stclair-node-pool-31nt}   Created container with docker id 269a53b202d3; Security:[seccomp=unconfined apparmor=k8s-apparmor-example-deny-write]
```

----- UNIT 33 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0-beta.1 > Changes by Kind > Bug or Regression
Type: list
UNIT TEXT:
<<<
- Added support to kube-proxy for externalTrafficPolicy=Local setting via Direct Server Return (DSR) load balancers on Windows. ([#93166](https://github.com/kubernetes/kubernetes/pull/93166), [@elweb9858](https://github.com/elweb9858)) [SIG Network]
- Disable watchcache for events ([#96052](https://github.com/kubernetes/kubernetes/pull/96052), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery]
- Disabled `LocalStorageCapacityIsolation` feature gate is honored during scheduling. ([#96092](https://github.com/kubernetes/kubernetes/pull/96092), [@Huang-Wei](https://github.com/Huang-Wei)) [SIG Scheduling]
- Fix bug in JSON path parser where an error occurs when a range is empty ([#95933](https://github.com/kubernetes/kubernetes/pull/95933), [@brianpursley](https://github.com/brianpursley)) [SIG API Machinery]
- Fix k8s.io/apimachinery/pkg/api/meta.SetStatusCondition to update ObservedGeneration ([#95961](https://github.com/kubernetes/kubernetes/pull/95961), [@KnicKnic](https://github.com/KnicKnic)) [SIG API Machinery]
- Fixed a regression which prevented pods with `docker/default` seccomp annotations from being created in 1.19 if a PodSecurityPolicy was in place which did not allow `runtime/default` seccomp profiles. ([#95985](https://github.com/kubernetes/kubernetes/pull/95985), [@saschagrunert](https://github.com/saschagrunert)) [SIG Auth]
- Kubectl: print error if users place flags before plugin name ([#92343](https://github.com/kubernetes/kubernetes/pull/92343), [@knight42](https://github.com/knight42)) [SIG CLI]
- When creating a PVC with the volume.beta.kubernetes.io/storage-provisioner annotation already set, the PV controller might have incorrectly deleted the newly provisioned PV instead of binding it to the PVC, depending on timing and system load. ([#95909](https://github.com/kubernetes/kubernetes/pull/95909), [@pohly](https://github.com/pohly)) [SIG Apps and Storage]
>>>

----- UNIT 34 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > Policy Instantiation
Type: paragraph
Context before:
As mechanisms mature, they will be defined below on a per-policy basis. The methods of enforcement
of individual policies are not defined here.
UNIT TEXT:
<<<
[**PodSecurityPolicy**](/docs/concepts/policy/pod-security-policy/)
>>>
Context after:
- [Privileged](https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/policy/privileged-psp.yaml)
- [Baseline](https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/policy/baseline-psp.yaml)
- [Restricted](https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/policy/restricted-psp.yaml)

----- UNIT 35 -----
Page: concepts/containers/runtime-class.md
Section: Runtime Class
Type: paragraph
Context before:
This page describes the RuntimeClass resource and runtime selection mechanism.
UNIT TEXT:
<<<
RuntimeClass is a feature for selecting the container runtime configuration. The container runtime
configuration is used to run a Pod's containers.
>>>

----- UNIT 36 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Objectives
Type: list
UNIT TEXT:
<<<
* Learn how to load seccomp profiles on a node
* Learn how to apply a seccomp profile to a container
* Observe auditing of syscalls made by a container process
* Observe behavior when a missing profile is specified
* Observe a violation of a seccomp profile
* Learn how to create fine-grained seccomp profiles
* Learn how to apply a container runtime default seccomp profile
>>>

----- UNIT 37 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: paragraph
Context before:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: master
```
UNIT TEXT:
<<<
and
>>>
Context after:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: slave
```

----- UNIT 38 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Use kubeadm with CRI runtimes
Type: paragraph
UNIT TEXT:
<<<
By default kubeadm attempts to detect your container runtime. For more details on this detection, see
the [kubeadm CRI installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).
>>>

----- UNIT 39 -----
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

----- UNIT 40 -----
Page: concepts/storage/ephemeral-volumes.md
Section: Ephemeral Volumes > CSI ephemeral volumes
Type: paragraph
Context before:
The `volumeAttributes` determine what volume is prepared by the
driver. These attributes are specific to each driver and not
standardized. See the documentation of each CSI driver for further
instructions.
UNIT TEXT:
<<<
As a cluster administrator, you can use a [PodSecurityPolicy](/docs/concepts/policy/pod-security-policy/) to control which CSI drivers can be used in a Pod, specified with the
[`allowedCSIDrivers` field](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podsecuritypolicyspec-v1beta1-policy).
>>>

Now answer with 40 JSON lines, n = 1..40.