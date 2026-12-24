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
You will label 19 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 19 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_002", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_002". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The runtime/default profile refers to the container runtime's default profile.
Old value: `runtime/default`
New value: runtime/builtin

WHAT THE INCOMING DOCUMENT SAYS
~~~~
* `runtime/builtin` refers to the container runtime's default profile.
* `localhost/<profile_name>` refers to a profile loaded on the host under the name `<profile_name>`.
* `unconfined` indicates that no profile is loaded for the container.

The `runtime/builtin` reference selects the profile that the container runtime provides itself.
For Docker, this resolves to a profile that the runtime generates when it starts the container.
For other runtimes, the profile that is selected depends on the runtime's own configuration.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hello-apparmor-runtime
  annotations:
    container.apparmor.security.beta.kubernetes.io/hello: runtime/builtin
spec:
  containers:
  - name: hello
    image: busybox
    command: [ "sh", "-c", "echo 'Hello AppArmor!' && sleep 1h" ]
```

```yaml
annotations:
  container.apparmor.security.beta.kubernetes.io/frontend: runtime/builtin
  container.apparmor.security.beta.kubernetes.io/worker: localhost/k8s-apparmor-example-deny-write
  container.apparmor.security.beta.kubernetes.io/debug: unconfined
```
~~~~

----- UNIT 1 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Before you begin
Type: list
Context before:
Note:
  Ubuntu carries many AppArmor patches that have not been merged into the upstream Linux
  kernel, including patches that add additional hooks and features. Kubernetes has only been
  tested with the upstream version, and does not promise support for other features.
UNIT TEXT:
<<<
3. Container runtime supports AppArmor -- Currently all common Kubernetes-supported container
   runtimes should support AppArmor, like docker,
   cri-o or containerd.
   Please refer to the corresponding runtime documentation and verify that the cluster fulfills
   the requirements to use AppArmor.

4. Profile is loaded -- AppArmor is applied to a Pod by specifying an AppArmor profile that each
   container should be run with. If any of the specified profiles is not already loaded in the
   kernel, the Kubelet (>= v1.4) will reject the Pod. You can view which profiles are loaded on a
   node by checking the `/sys/kernel/security/apparmor/profiles` file. For example:

   ```shell
   ssh gke-test-default-pool-239f5d02-gyn2 "sudo cat /sys/kernel/security/apparmor/profiles | sort"
   ```
   ```
   apparmor-test-deny-write (enforce)
   apparmor-test-audit-write (enforce)
   docker-default (enforce)
   k8s-nginx (enforce)
   ```

   For more details on loading profiles on nodes, see
   [Setting up nodes with profiles](#setting-up-nodes-with-profiles).
>>>
Context after:
As long as the Kubelet version includes AppArmor support (>= v1.4), the Kubelet will reject a Pod
with AppArmor options if any of the prerequisites are not met. You can also verify AppArmor support
on nodes by checking the node ready condition message (though this is likely to be removed in a
later release):

----- UNIT 2 -----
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

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Securing a Pod
Type: code_block
Context before:
```shell
kubectl exec <pod_name> cat /proc/1/attr/current
```
UNIT TEXT:
<<<
```
k8s-apparmor-example-deny-write (enforce)
```
>>>

----- UNIT 5 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > API Reference > Profile Reference
Type: paragraph
Context before:
 requires AppArmor to be enabled.
  - For Docker, this resolves to the
    [`docker-default`](https://docs.docker.com/engine/security/apparmor/) profile for non-privileged
    containers, and unconfined (no profile) for privileged containers.
- `localhost/<profile_name>`: Refers to a profile loaded on the node (localhost) by name.
  - The possible profile names are detailed in the
    [core policy reference](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Core_Policy_Reference#profile-names-and-attachment-specifications).
- `unconfined`: This effectively disables AppArmor on the container.
UNIT TEXT:
<<<
Any other profile reference format is invalid.
>>>

----- UNIT 6 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > Policies > Restricted
Type: paragraph
Context before:
The Restricted policy is aimed at enforcing current Pod hardening best practices, at the expense of
some compatibility. It is targeted at operators and developers of security-critical applications, as
well as lower-trust users.The following listed controls should be enforced/disallowed:
UNIT TEXT:
<<<
<table>
	<caption style="display:none">Restricted policy specification</caption>
	<tbody>
		<tr>
			<td><strong>Control</strong></td>
			<td><strong>Policy</strong></td>
		</tr>
		<tr>
			<td colspan="2"><em>Everything from the default profile.</em></td>
		</tr>
		<tr>
			<td>Volume Types</td>
			<td>
				In addition to restricting HostPath volumes, the restricted profile limits usage of non-core volume types to those defined through PersistentVolumes.<br>
				<br><b>Restricted Fields:</b><br>
				spec.volumes[*].hostPath<br>
				spec.volumes[*].gcePersistentDisk<br>
				spec.volumes[*].awsElasticBlockStore<br>
				spec.volumes[*].gitRepo<br>
				spec.volumes[*].nfs<br>
				spec.volumes[*].iscsi<br>
				spec.volumes[*].glusterfs<br>
				spec.volumes[*].rbd<br>
				spec.volumes[*].flexVolume<br>
				spec.volumes[*].cinder<br>
				spec.volumes[*].cephFS<br>
				spec.volumes[*].flocker<br>
				spec.volumes[*].fc<br>
				spec.volumes[*].azureFile<br>
				spec.volumes[*].vsphereVolume<br>
				spec.volumes[*].quobyte<br>
				spec.volumes[*].azureDisk<br>
				spec.volumes[*].portworxVolume<br>
				spec.volumes[*].scaleIO<br>
				spec.volumes[*].storageos<br>
				spec.volumes[*].csi<br>
				<br><b>Allowed Values:</b> undefined/nil<br>
			</td>
		</tr>
		<tr>
			<td>Privilege Escalation</td>
			<td>
				Privilege escalation (such as via set-user-ID or set-group-ID file mode) should not be allowed.<br>
				<br><b>Restricted Fields:</b><br>
				spec.containers[*].securityContext.allowPrivilegeEscalation<br>
				spec.initContainers[*].securityContext.allowPrivilegeEscalation<br>
				<br><b>Allowed Values:</b> false<br>
			</td>
		</tr>
		<tr>
			<td>Running as Non-root</td>
			<td>
				Containers must be required to run as non-root users.<br>
				<br><b>Restricted Fields:</b><br>
				spec.securityContext.runAsNonRoot<br>
				spec.containers[*].securityContext.runAsNonRoot<br>
				spec.initContainers[*].securityContext.runAsNonRoot<br>
				<br><b>Allowed Values:</b> true<br>
			</td>
		</tr>
		<tr>
			<td>Non-root groups <em>(optional)</em></td>
			<td>
				Containers should be forbidden from running with a root primary or supplementary GID.<br>
				<br><b>Restricted Fields:</b><br>
				spec.securityContext.runAsGroup<br>
				spec.securityContext.supplementalGroups[*]<br>
				spec.securityContext.fsGroup<br>
				spec.containers[*].securityContext.runAsGroup<br>
				spec.initContainers[*].securityContext.runAsGroup<br>
				<br><b>Allowed Values:</b><br>
				non-zero<br>
				undefined / nil (except for `*.runAsGroup`)<br>
			</td>
		</tr>
		<tr>
			<td>Seccomp</td>
			<td>
				The RuntimeDefault seccomp profile must be required, or allow specific additional profiles.<br>
				<br><b>Restricted Fields:</b><br>
				spec.securityContext.seccompProfile.type<br>
				spec.containers[*].securityContext.seccompProfile<br>
				spec.initContainers[*].securityContext.seccompProfile<br>
				<br><b>Allowed Values:</b><br>
				'runtime/default'<br>
				undefined / nil<br>
			</td>
		</tr>
	</tbody>
</table>
>>>

----- UNIT 7 -----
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

----- UNIT 8 -----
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

----- UNIT 9 -----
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

----- UNIT 10 -----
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

----- UNIT 11 -----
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

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Securing a Pod
Type: paragraph
Context before:
* `runtime/default` to apply the runtime's default profile
* `localhost/<profile_name>` to apply the profile loaded on the host with the name `<profile_name>`
* `unconfined` to indicate that no profiles will be loaded
UNIT TEXT:
<<<
See the [API Reference](#api-reference) for the full details on the annotation and profile name formats.
>>>
Context after:
Kubernetes AppArmor enforcement works by first checking that all the prerequisites have been
met, and then forwarding the profile selection to the container runtime for enforcement. If the
prerequisites have not been met, the Pod will be rejected, and will not run.

----- UNIT 14 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > API Reference > Profile Reference
Type: list
UNIT TEXT:
<<<
- `runtime/default`: Refers to the default runtime profile.
  - Equivalent to not specifying a profile (without a PodSecurityPolicy default), except it still
    requires AppArmor to be enabled.
  - For Docker, this resolves to the
    [`docker-default`](https://docs.docker.com/engine/security/apparmor/) profile for non-privileged
    containers, and unconfined (no profile) for privileged containers.
- `localhost/<profile_name>`: Refers to a profile loaded on the node (localhost) by name.
  - The possible profile names are detailed in the
    [core policy reference](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Core_Policy_Reference#profile-names-and-attachment-specifications).
- `unconfined`: This effectively disables AppArmor on the container.
>>>
Context after:
Any other profile reference format is invalid.

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing runtime
Type: paragraph
Context before:
The kubelet integrates with Docker through the built-in `dockershim` CRI implementation.
UNIT TEXT:
<<<
See [container runtimes](/docs/setup/production-environment/container-runtimes/)
for more information.

By default, kubeadm uses docker as the container runtime.
The kubelet integrates with Docker through the built-in `dockershim` CRI implementation.
>>>
Context after:
See [container runtimes](/docs/setup/production-environment/container-runtimes/)
for more information.

----- UNIT 17 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > API Reference > Pod Annotation
Type: paragraph
UNIT TEXT:
<<<
Specifying the profile a container will run with:
>>>
Context after:
- **key**: `container.apparmor.security.beta.kubernetes.io/<container_name>`
  Where `<container_name>` matches the name of a container in the Pod.
  A separate profile can be specified for each container in the Pod.
- **value**: a profile reference, described below

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Securing a Pod
Type: list
Context before:
Where `<container_name>` is the name of the container to apply the profile to, and `<profile_ref>`
specifies the profile to apply. The `profile_ref` can be one of:
UNIT TEXT:
<<<
* `runtime/default` to apply the runtime's default profile
* `localhost/<profile_name>` to apply the profile loaded on the host with the name `<profile_name>`
* `unconfined` to indicate that no profiles will be loaded
>>>
Context after:
See the [API Reference](#api-reference) for the full details on the annotation and profile name formats.

Now answer with 19 JSON lines, n = 1..19.