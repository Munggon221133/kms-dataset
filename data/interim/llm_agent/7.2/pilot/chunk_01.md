# 7.2 input chunk_01 (30 candidates, prompt fact_confirm_v1)

## Instructions

You are helping build a research dataset from the Kubernetes documentation (as of early 2021).

Below is a term or value that appears in several documentation pages, followed by every sentence
where it appears. Each sentence has an id, the page it comes from, and the text.

Decide which sentences state **the same specific fact**. A fact here is a concrete, checkable claim
about Kubernetes that could change in a future release and would then have to be updated in each
page that states it. Examples: a flag's default value, the version a feature became stable, a limit,
the name of a field that a component uses, which API group a resource belongs to.

Rules:
- Group only sentences that make the same claim about the same thing. Sentences that merely use the
  same word for different purposes do not count. For example, "1.20" can appear in unrelated facts.
- If the term is generic vocabulary (an everyday Kubernetes noun, an HTTP method, a placeholder,
  a shell command name) and the sentences do not share a specific claim, set
  `is_changeable_fact` to false.
- `fact_statement`: one sentence stating the fact, as the documentation states it at that time.
- `current_value`: the part of the fact that would change (a value, version, name, number, default),
  copied exactly as written in the sentences.
- If more than one distinct fact is present, pick the one stated by the most pages.

## Answer format

Write one JSON object per line (JSONL), one line per candidate, in this order, to the output file. Keys exactly: `candidate_id`, `is_changeable_fact` (bool), `same_fact_mention_ids` (list of ids like "m3"), `fact_statement`, `current_value`, `fact_type` (one of default_value, version, limit_or_number, name_or_identifier, api_group_or_version, behavior, other), `reason`.

## Candidates

### candidate_id: 56d08c8ec811cab0

Term: `ResourceQuota`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/resource-quotas.md) A resource quota, defined by a `ResourceQuota` object, provides constraints that limit
[m2] (concepts/policy/resource-quotas.md) enabled when the API server `--enable-admission-plugins=` flag has `ResourceQuota` as
[m3] (concepts/workloads/controllers/job.md) - If the Job controller failed to create Pods for any reason (lack of `ResourceQuota`, lack of permission, etc.),
[m4] (reference/access-authn-authz/admission-controllers.md) enumerated in the `ResourceQuota` object in a `Namespace`.
[m5] (reference/access-authn-authz/admission-controllers.md) If you are using `ResourceQuota`
[m6] (reference/access-authn-authz/admission-controllers.md) and a validating phase, and that for example `ResourceQuota` runs in the validating
[m7] (reference/setup-tools/kubeadm/implementation-details.md) - [`LimitRanger`]() and [`ResourceQuota`]() to enforce limits on namespaces

### candidate_id: 87d9c7f8f0000175

Term: `Unknown`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) | `Ready` | `True` if the node is healthy and ready to accept pods, `False` if the node is not healthy and is not accepting pods, and `Unknown` if the node controller has not heard from the node in the last `node-monitor-grace-period` (default is 40 seconds) |
[m2] (concepts/architecture/nodes.md) If the Status of the Ready condition remains `Unknown` or `False` for longer than the `pod-eviction-timeout` (an argument passed to the kube-controller-manager), all the Pods on the node are scheduled for deletion by the node controller.
[m3] (concepts/architecture/nodes.md) being in the `Terminating` or `Unknown` state.
[m4] (concepts/scheduling-eviction/taint-and-toleration.md) This corresponds to the NodeCondition `Ready` being "`Unknown`".
[m5] (concepts/workloads/pods/pod-lifecycle.md) `Unknown` | For some reason the state of the Pod could not be obtained.
[m6] (concepts/workloads/pods/pod-lifecycle.md) `status` | Indicates whether that condition is applicable, with possible values "`True`", "`False`", or "`Unknown`".
[m7] (concepts/workloads/pods/pod-lifecycle.md) * `Unknown`: The diagnostic failed, so no action should be taken.
[m8] (reference/access-authn-authz/extensible-admission-controllers.md) * `Unknown`: no information is known about the side effects of calling the webhook.
[m9] (reference/access-authn-authz/extensible-admission-controllers.md) * In `admissionregistration.k8s.io/v1beta1`, `sideEffects` may be set to `Unknown`, `None`, `Some`, or `NoneOnDryRun`, and defaults to `Unknown`.
[m10] (tasks/debug-application-cluster/debug-stateful-set.md) If you find that any Pods listed are in `Unknown` or `Terminating` state for an extended period of time,
[m11] (tasks/run-application/force-delete-stateful-set-pod.md) If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:

### candidate_id: 25f9b830f0c67cdc

Term: `sed`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/service.md) * `sed`: shortest expected delay
[m2] (concepts/workloads/pods/init-containers.md) `sed`, `awk`, `python`, or `dig` during setup.
[m3] (tasks/job/parallel-processing-expansion.md) For basic templating you need the command-line utility `sed`.
[m4] (tasks/job/parallel-processing-expansion.md) The following shell snippet uses `sed` to replace the string `$ITEM` with the loop

### candidate_id: b10e15aed55fb27d

Term: `v1.19`  
Kind: version/version

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) If you're running Kubernetes versions v1.19 and earlier, you
[m2] (concepts/configuration/configmap.md) Starting from v1.19, you can add an `immutable` field to a ConfigMap
[m3] (concepts/configuration/secret.md) which is enabled by default since v1.19.
[m4] (concepts/policy/pod-security-policy.md) As of Kubernetes v1.19, you can use the `seccompProfile` field in the
[m5] (concepts/policy/pod-security-policy.md) v1.19.
[m6] (concepts/workloads/pods/pod-topology-spread-constraints.md) In versions of Kubernetes before v1.19, you must enable the `EvenPodsSpread`
[m7] (reference/access-authn-authz/extensible-admission-controllers.md) Starting in v1.19, admission webhooks can optionally return warning messages that are returned to the requesting client
[m8] (reference/using-api/api-concepts.md) v1.19+ API servers support the `resourceVersionMatch` parameter, which
[m9] (reference/using-api/deprecation-policy.md) Starting in Kubernetes v1.19, making an API request to a deprecated REST API endpoint:
[m10] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | *Kubernetes v1.19* | Windows Server 2019 | Windows Server ver 1909, Windows Server ver 2004 |
[m11] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | v1.19+ | [Windows Server vNext Insider Preview Build 19551]() (or higher) | Set `service.spec.sessionAffinity` to "ClientIP" |
[m12] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | IPv4/IPv6 dual-stack networking | Native IPv4-to-IPv4 in parallel with IPv6-to-IPv6 communications to, from, and within a cluster | v1.19+ | Windows Server vNext Insider Preview Build 19603 (or higher) | See [IPv4/IPv6 dual-stack]() |
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Starting in v1.19, a CustomResourceDefinition can indicate a particular version of the resource it defines is deprecated.

### candidate_id: f9519b148177f96c

Term: `100 m`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/policy/limit-range.md) - In a 2 node cluster with a capacity of 8 GiB RAM and 16 cores, constrain Pods in a namespace to request 100m of CPU with a max limit of 500m for CPU and request 200Mi for Memory with a max limit of 600Mi for Memory.
[m2] (setup/release/notes.md) - Kubeadm: make etcd pod request 100m CPU, 100Mi memory and 100Mi ephemeral_storage by default ([#94479](), [@knight42]()) [SIG Cluster Lifecycle]
[m3] (setup/release/notes.md) - Kubeadm: make etcd pod request 100m CPU, 100Mi memory and 100Mi ephemeral_storage by default ([#94479](), [@knight42]()) [SIG Cluster Lifecycle]
[m4] (tasks/administer-cluster/reserve-compute-resources.md) - **Kubelet Flag**: `--kube-reserved=[cpu=100m][,][memory=100Mi][,][ephemeral-storage=1Gi][,][pid=1000]`
[m5] (tasks/administer-cluster/reserve-compute-resources.md) - **Kubelet Flag**: `--system-reserved=[cpu=100m][,][memory=100Mi][,][ephemeral-storage=1Gi][,][pid=1000]`
[m6] (tasks/configure-pod-container/assign-cpu-resource.md) 100m CPU, 100 milliCPU, and 0.1 CPU are all the same.
[m7] (tasks/debug-application-cluster/events-stackdriver.md) average, approximately 100Mb RAM and 100m CPU is needed.
[m8] (tasks/debug-application-cluster/events-stackdriver.md) As mentioned earlier, 100Mb RAM and 100m CPU should be enough.

### candidate_id: c73c36d2852f9d92

Term: `1.11`  
Kind: version/version

Sentences:

[m1] (concepts/policy/pod-security-policy.md) `readOnly: true`, available in Kubernetes 1.11+, must be used on **all** `allowedHostPaths`
[m2] (concepts/policy/pod-security-policy.md) of Kubernetes 1.11.
[m3] (concepts/storage/persistent-volumes.md) Expanding in-use PVCs is available as beta since Kubernetes 1.15, and as alpha since 1.11.
[m4] (concepts/storage/storage-classes.md) gcePersistentDisk | 1.11
[m5] (concepts/storage/storage-classes.md) awsElasticBlockStore | 1.11
[m6] (concepts/storage/storage-classes.md) Cinder | 1.11
[m7] (concepts/storage/storage-classes.md) glusterfs | 1.11
[m8] (concepts/storage/storage-classes.md) rbd | 1.11
[m9] (concepts/storage/storage-classes.md) Azure File | 1.11
[m10] (concepts/storage/storage-classes.md) Azure Disk | 1.11
[m11] (concepts/storage/storage-classes.md) Portworx | 1.11
[m12] (reference/access-authn-authz/admission-controllers.md) In Kubernetes 1.11+, kubelets are not allowed to update or remove taints from their `Node` API object.
[m13] (reference/access-authn-authz/admission-controllers.md) Starting from 1.11, this admission controller is disabled by default.
[m14] (reference/setup-tools/kubeadm/kubeadm-init.md) In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
[m15] (tasks/access-application-cluster/configure-dns-cluster.md) In Kubernetes version 1.11 and later, CoreDNS is recommended and is installed by default with kubeadm.
[m16] (tasks/administer-cluster/coredns.md) In versions prior to 1.11 the Corefile will be **overwritten** by the one created during upgrade.
[m17] (tasks/administer-cluster/coredns.md) If you are running CoreDNS in Kubernetes version 1.11 and later, during upgrade,
[m18] (tasks/administer-cluster/coredns.md) In Kubernetes 1.11, CoreDNS has graduated to General Availability (GA)
[m19] (tasks/run-application/horizontal-pod-autoscale.md) Fetching metrics from Heapster is deprecated as of Kubernetes 1.11.

### candidate_id: 35c3f7776ed4151c

Term: `v1.10`  
Kind: version/version

Sentences:

[m1] (concepts/services-networking/service.md) If you want to specify particular IP(s) to proxy the port, you can set the `--nodeport-addresses` flag in kube-proxy to particular IP block(s); this is supported since Kubernetes v1.10.
[m2] (setup/release/notes.md) - The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed.
[m3] (setup/release/notes.md) - ACTION REQUIRED: The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed.
[m4] (tasks/administer-cluster/kubelet-config-file.md) This functionality is considered beta in v1.10.
[m5] (tasks/administer-cluster/kubelet-config-file.md) - A v1.10 or higher Kubelet binary must be installed for beta functionality.

### candidate_id: 09a491fe95ae3d6d

Term: `Guaranteed`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (tasks/administer-cluster/cpu-management-policies.md) The `static` policy allows containers in `Guaranteed` pods with integer CPU
[m2] (tasks/administer-cluster/cpu-management-policies.md) Containers in `Guaranteed` pods with fractional
[m3] (tasks/administer-cluster/cpu-management-policies.md) both part of a `Guaranteed` pod and have integer CPU `requests` are assigned
[m4] (tasks/administer-cluster/cpu-management-policies.md) As `Guaranteed` pods whose containers fit the requirements for being statically
[m5] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m6] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m7] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because only `limits` are specified
[m8] (tasks/administer-cluster/out-of-resource.md) * `Guaranteed` pods and `Burstable` pods whose usage is beneath requests are evicted last.
[m9] (tasks/administer-cluster/out-of-resource.md) `Guaranteed` Pods are guaranteed only when requests and limits are specified for all the containers and they are equal.
[m10] (tasks/administer-cluster/out-of-resource.md) …`kubelet`, `docker`, and `journald`) is consuming more resources than were reserved via `system-reserved` or `kube-reserved` allocations, and the node only has `Guaranteed` or `Burstable` Pods using less than requests remaining, then the node must choose to evict such a Pod in order to preserve node stability and to li…
[m11] (tasks/administer-cluster/out-of-resource.md) | `Guaranteed` | -998 |
[m12] (tasks/administer-cluster/reserve-compute-resources.md) System daemons are expected to be treated similar to `Guaranteed` pods.
[m13] (tasks/administer-cluster/topology-manager.md) This pod with integer CPU request runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m14] (tasks/administer-cluster/topology-manager.md) This pod with sharing CPU request runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m15] (tasks/administer-cluster/topology-manager.md) In the case of the `Guaranteed` pod with integer CPU request, the `static` CPU Manager policy would return topology hints relating to the exclusive CPU and the Device Manager would send back hints for the requested device.
[m16] (tasks/administer-cluster/topology-manager.md) In the case of the `Guaranteed` pod with sharing CPU request, the `static` CPU Manager policy would return default topology hint as there is no exclusive CPU request and the Device Manager would send back hints for the requested device.
[m17] (tasks/administer-cluster/topology-manager.md) In the above two cases of the `Guaranteed` pod, the `none` CPU Manager policy would return default topology hint.

### candidate_id: 12c40ac4d8b0f811

Term: `requiredDuringSchedulingIgnoredDuringExecution`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) There are currently two types of node affinity, called `requiredDuringSchedulingIgnoredDuringExecution` and
[m2] (concepts/scheduling-eviction/assign-pod-node.md) `requiredDuringSchedulingRequiredDuringExecution` which will be just like `requiredDuringSchedulingIgnoredDuringExecution`
[m3] (concepts/scheduling-eviction/assign-pod-node.md) Thus an example of `requiredDuringSchedulingIgnoredDuringExecution` would be "only run the pod on nodes with Intel CPUs"
[m4] (concepts/scheduling-eviction/assign-pod-node.md) As with node affinity, there are currently two types of pod affinity and anti-affinity, called `requiredDuringSchedulingIgnoredDuringExecution` and
[m5] (concepts/scheduling-eviction/assign-pod-node.md) An example of `requiredDuringSchedulingIgnoredDuringExecution` affinity would be "co-locate the pods of service A and service B
[m6] (concepts/scheduling-eviction/assign-pod-node.md) `podAffinity` is `requiredDuringSchedulingIgnoredDuringExecution`
[m7] (concepts/scheduling-eviction/assign-pod-node.md) for many more examples of pod affinity and anti-affinity, both the `requiredDuringSchedulingIgnoredDuringExecution`
[m8] (concepts/scheduling-eviction/assign-pod-node.md) For pod affinity, empty `topologyKey` is not allowed in both `requiredDuringSchedulingIgnoredDuringExecution`
[m9] (concepts/scheduling-eviction/assign-pod-node.md) For pod anti-affinity, empty `topologyKey` is also not allowed in both `requiredDuringSchedulingIgnoredDuringExecution`
[m10] (concepts/scheduling-eviction/assign-pod-node.md) For `requiredDuringSchedulingIgnoredDuringExecution` pod anti-affinity, the admission controller `LimitPodHardAntiAffinityTopology` was introduced to limit `topologyKey` to `kubernetes.io/hostname`.
[m11] (concepts/scheduling-eviction/assign-pod-node.md) All `matchExpressions` associated with `requiredDuringSchedulingIgnoredDuringExecution` affinity and anti-affinity
[m12] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) This manifest describes a Pod that has a `requiredDuringSchedulingIgnoredDuringExecution` node affinity,`disktype: ssd`.
[m13] (tutorials/stateful-application/zookeeper.md) The `requiredDuringSchedulingIgnoredDuringExecution` field tells the

### candidate_id: e4093a80c35c8269

Term: `POST`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/services-networking/service.md) REST objects, you can `POST` a Service definition to the API server to create
[m2] (reference/using-api/api-concepts.md) The Kubernetes API implements standard HTTP content type negotiation: passing an `Accept` header with a `GET` call will request that the server return objects in the provided content type, while sending an object in Protobuf to the server for a `PUT` or `POST` call takes the `Content-Type` header.
[m3] (reference/using-api/api-concepts.md) The modifying verbs (`POST`, `PUT`, `PATCH`, and `DELETE`) can accept requests in a _dry run_ mode.
[m4] (reference/using-api/server-side-apply.md) `POST`, `PUT`, or non-apply `PATCH`, or by including the field in a config sent
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `PUT`/`POST`/`PATCH` requests to the custom resource ignore changes to the status stanza.

### candidate_id: 71ad3da02a2612d9

Term: `run`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/overview.md) `run` | <code>kubectl run NAME --image=image [--env="key=value"] [--port=port] [--dry-run=server&#124;client&#124;none] [--overrides=inline-json] [flags]</code> | Run a specified image on the cluster.
[m2] (tasks/debug-application-cluster/crictl.md) `run` | `run` | Run a command in a new container |
[m3] (tasks/manage-kubernetes-objects/imperative-command.md) - `run`: Create a new Pod to run a Container.

### candidate_id: f8da52d8549a4ed9

Term: `<web-base>`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/kubectl.md) The remaining steps refer to your base directory as `<web-base>`.
[m2] (contribute/generate-ref-docs/kubectl.md) * Set `K8S_WEBROOT` to `<web-base>`.
[m3] (contribute/generate-ref-docs/kubectl.md) and copies the collated kubectl command reference HTML page and assets to `<web-base>`.
[m4] (contribute/generate-ref-docs/kubectl.md) Verify that all generated files have been copied to your `<web-base>`:
[m5] (contribute/generate-ref-docs/kubectl.md) Build the Kubernetes documentation in your local `<web-base>`.
[m6] (contribute/generate-ref-docs/kubernetes-api.md) The remaining steps refer to your base directory as `<web-base>`.
[m7] (contribute/generate-ref-docs/kubernetes-api.md) * Set `WEB_ROOT` to `<web-base>`.
[m8] (contribute/generate-ref-docs/kubernetes-api.md) copies the generated files to directories in `<web-base>`.
[m9] (contribute/generate-ref-docs/kubernetes-api.md) Go to the base of your local `<web-base>`, and
[m10] (contribute/generate-ref-docs/kubernetes-api.md) In `<web-base>` run `git add` and `git commit` to commit the change.
[m11] (contribute/generate-ref-docs/quickstart.md) `<web-base>`.
[m12] (contribute/generate-ref-docs/quickstart.md) Copies the generated HTML and Markdown files to a local clone of the `<web-base>`
[m13] (contribute/generate-ref-docs/quickstart.md) When the generated files are in your local clone of the `<web-base>`
[m14] (contribute/generate-ref-docs/quickstart.md) to `<web-base>`.
[m15] (contribute/generate-ref-docs/quickstart.md) List the files that were generated and copied to `<web-base>`:

### candidate_id: 3354b69a0467a1fb

Term: `1.20`  
Kind: version/version

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) It is enabled by default starting with Kubernetes 1.15 and is v1 since Kubernetes 1.20.
[m2] (concepts/policy/pid-limiting.md) Before Kubernetes version 1.20, PID resource limiting with Node-level
[m3] (concepts/policy/pid-limiting.md) Before Kubernetes version 1.20, PID resource limiting for Pods required enabling
[m4] (concepts/services-networking/dual-stack.md) * Kubernetes 1.20 or later
[m5] (concepts/services-networking/network-policies.md) As of Kubernetes 1.20, the following functionality does not exist in the NetworkPolicy API, but you might be able to implement workarounds using Operating System components (such as SELinux, OpenVSwitch, IPTables, and so on) or Layer 7 technologies (Ingress controllers, Service Mesh implementations) or admission contro…
[m6] (concepts/workloads/controllers/cron-jobs.md) There's an alternative implementation of the CronJob controller, available as an alpha feature since Kubernetes 1.20.
[m7] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) The issue is fixed in 1.20.
[m8] (setup/release/notes.md) Initially introduced in 1.18, Kubernetes 1.20 now enables API Priority and Fairness (APF) by default.
[m9] (setup/release/notes.md) IPv4/IPv6 dual-stack has been reimplemented for 1.20 to support dual-stack Services, based on user and community feedback.
[m10] (setup/release/notes.md) CSI Volume Snapshot moves to GA in the 1.20 release.
[m11] (setup/release/notes.md) The FSGroup's CSIDriver Policy is now beta in 1.20.
[m12] (setup/release/notes.md) In 1.20, we introduce a new alpha feature `CSIServiceAccountToken`.
[m13] (setup/release/notes.md) `kubectl alpha debug` graduates from alpha to beta in 1.20, becoming `kubectl debug`.
[m14] (setup/release/notes.md) 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers.
[m15] (setup/release/notes.md) - Windows hyper-v container featuregate is deprecated in 1.20 and will be removed in 1.21 ([#95505](), [@wawa0210]()) [SIG Node and Windows]
[m16] (setup/release/notes.md) - VolumeSnapshotDataSource moves to GA in 1.20 release ([#95282](), [@xing-yang]()) [SIG Apps]
[m17] (setup/release/notes.md) 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers.
[m18] (setup/release/notes.md) - VolumeSnapshotDataSource moves to GA in 1.20 release ([#95282](), [@xing-yang]()) [SIG Apps]
[m19] (setup/release/notes.md) - Windows hyper-v container featuregate is deprecated in 1.20 and will be removed in 1.21 ([#95505](), [@wawa0210]()) [SIG Node and Windows]
[m20] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) Before Kubernetes 1.20, the field `timeoutSeconds` was not respected for exec probes:
[m21] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) **New in 1.20:** null values for fields that either don't specify the nullable flag, or give it a `false` value, will be pruned before defaulting happens.

### candidate_id: 9585e80300b6d4ed

Term: `OnFailure`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) Once a pod reaches completion (has a `restartPolicy` of `Never` or `OnFailure` and is in the `Succeeded` or `Failed` pod phase, or has been deleted and all containers have a terminated state) the series is no longer reported since the scheduler is now free to schedule other pods to run.
[m2] (concepts/workloads/controllers/job.md) Only a [`RestartPolicy`]() equal to `Never` or `OnFailure` is allowed.
[m3] (concepts/workloads/controllers/job.md) for pods with `RestartPolicy` equal to `OnFailure` or `Never`.
[m4] (tasks/configure-pod-container/translate-compose-kubernetes.md) | `on-failure` | Pod | `OnFailure` |

### candidate_id: 76ae39944736e1d9

Term: `ready`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/endpoint-slices.md) The three conditions are `ready`, `serving`, and `terminating`.
[m2] (concepts/services-networking/endpoint-slices.md) `ready` is a condition that maps to a Pod's `Ready` condition.
[m3] (concepts/services-networking/endpoint-slices.md) compatibility reasons, `ready` is NEVER `true` when a Pod is terminating.
[m4] (concepts/services-networking/endpoint-slices.md) Services will always have the `ready` condition set to `true`.
[m5] (concepts/services-networking/endpoint-slices.md) `serving` is identical to the `ready` condition, except it does not account for terminating states.
[m6] (concepts/services-networking/endpoint-slices.md) Although `serving` is almost identical to `ready`, it was added to prevent break the existing meaning
[m7] (concepts/services-networking/endpoint-slices.md) of `ready`.
[m8] (concepts/services-networking/endpoint-slices.md) It may be unexpected for existing clients if `ready` could be `true` for terminating
[m9] (concepts/services-networking/endpoint-slices.md) For this reason, `ready` is _always_ `false` for terminating
[m10] (concepts/services-networking/endpoint-slices.md) for terminating pods independent of the existing semantics for `ready`.
[m11] (reference/using-api/health-checks.md) A status code `200` indicates the API server is `healthy`/`live`/`ready`, depending of the called endpoint.
[m12] (setup/release/notes.md) This is distinct from `ready` since `ready` is only true when pods are not terminating.
[m13] (setup/release/notes.md) This is distinct from `ready` since `ready` is only true when pods are not terminating.

### candidate_id: 8b25b8d6e7ae30f1

Term: `tier`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) while the Redis master and slave would have different `tier` labels, and perhaps even an additional `role` label:
[m2] (concepts/overview/working-with-objects/labels.md) The latter selects all resources with key equal to `tier` and value distinct from `frontend`, and all resources with no labels with the `tier` key.
[m3] (concepts/overview/working-with-objects/labels.md) * The second example selects all resources with key equal to `tier` and values other than `frontend` and `backend`, and all resources with no labels with the `tier` key.
[m4] (tutorials/stateless-application/guestbook-logs-metrics-with-elk.md) This configures Metricbeat to apply the Metricbeat module `redis` when a container is detected with a label `tier` equal to the string `backend`.

### candidate_id: 3f48fe82251b0a65

Term: `/openapi/v2`  
Kind: inline_code/path

Sentences:

[m1] (concepts/overview/kubernetes-api.md) The Kubernetes API server serves an OpenAPI spec via the `/openapi/v2` endpoint.
[m2] (reference/access-authn-authz/abac.md) operations using schema information located at `/openapi/v2`.
[m3] (reference/access-authn-authz/webhook.md) `/logs`, `/debug`, `/healthz`, `/livez`, `/openapi/v2`, `/readyz`, and

### candidate_id: 0b751a7b88ef7c29

Term: `--system-reserved`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/policy/pid-limiting.md) `--system-reserved` and `--kube-reserved` command line options to the kubelet.
[m2] (tasks/administer-cluster/cpu-management-policies.md) `--system-reserved` options.
[m3] (tasks/administer-cluster/cpu-management-policies.md) `--kube-reserved` and `--system-reserved`.
[m4] (tasks/administer-cluster/cpu-management-policies.md) using either `--kube-reserved` and/or `--system-reserved` or `--reserved-cpus` when
[m5] (tasks/administer-cluster/reserve-compute-resources.md) defined by `--kube-reserved` and `--system-reserved` options.
[m6] (tasks/administer-cluster/reserve-compute-resources.md) * `--system-reserved` is set to `cpu=500m,memory=1Gi,ephemeral-storage=1Gi`

### candidate_id: 8b89806749e9b1c5

Term: `kubernetes`  
Kind: inline_code/other

Sentences:

[m1] (concepts/architecture/control-plane-node-communication.md) The `kubernetes` service (in all namespaces) is configured with a virtual IP address that is redirected (via kube-proxy) to the HTTPS endpoint on the apiserver.
[m2] (reference/setup-tools/kubeadm/implementation-details.md) `kubernetes.default.svc.cluster.local` if `--service-dns-domain` flag value is `cluster.local`, plus default DNS names `kubernetes.default.svc`, `kubernetes.default`, `kubernetes`
[m3] (setup/best-practices/certificates.md) the load balancer stable IP and/or DNS name, `kubernetes`, `kubernetes.default`, `kubernetes.default.svc`,
[m4] (tasks/administer-cluster/access-cluster-api.md) `kubernetes` in the `default` namespace.

### candidate_id: ddb47499a16e7f01

Term: `1.10`  
Kind: version/version

Sentences:

[m1] (concepts/policy/limit-range.md) LimitRange support has been enabled by default since Kubernetes 1.10.
[m2] (concepts/policy/resource-quotas.md) In addition to the resources mentioned above, in release 1.10, quota support for
[m3] (concepts/scheduling-eviction/taint-and-toleration.md) * `node.kubernetes.io/unschedulable` (1.10 or later)
[m4] (concepts/services-networking/dns-pod-service.md) | 1.10 | Beta (on by default)|
[m5] (contribute/generate-ref-docs/contribute-upstream.md) Kubernetes version 1.10, and you want to backport your change into the release-1.9 branch.
[m6] (contribute/generate-ref-docs/contribute-upstream.md) API elements that are not in 1.9, but are under development for 1.10.
[m7] (contribute/generate-ref-docs/kubectl.md) For example, suppose the master branch is being used to develop Kubernetes 1.10,
[m8] (contribute/style/hugo-shortcodes/index.md) Below is a demo of the feature state snippet, which displays the feature as stable in Kubernetes version 1.10.
[m9] (reference/access-authn-authz/admission-controllers.md) For Kubernetes version 1.10 and later, the recommended admission controllers are enabled by default (shown [here]()), so you do not need to explicitly specify them.
[m10] (reference/access-authn-authz/admission-controllers.md) `--admission-control` was deprecated in 1.10 and replaced with `--enable-admission-plugins`.
[m11] (reference/using-api/api-concepts.md) Table responses are available beginning in version 1.10 of the kube-apiserver.
[m12] (tasks/administer-cluster/coredns.md) In Kubernetes version 1.10 and later, you can also move to CoreDNS when you use `kubeadm` to upgrade
[m13] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) Kubernetes cluster at version 1.10 or later, and you must be able to communicate
[m14] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) In Kubernetes 1.10 and later, you can address this use case

### candidate_id: 68c5a8be4493fda2

Term: `Node`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/networking.md) It is possible to request ports on the `Node` itself which forward to your `Pod`
[m2] (concepts/cluster-administration/networking.md) flag) according to the `Node`'s `.spec.podCIDR`.
[m3] (concepts/cluster-administration/networking.md) to masquerade (aka SNAT - to make it seem as if packets came from the `Node`
[m4] (reference/access-authn-authz/admission-controllers.md) This admission controller limits the `Node` and `Pod` objects a kubelet can modify.
[m5] (reference/access-authn-authz/admission-controllers.md) Such kubelets will only be allowed to modify their own `Node` API object, and only modify `Pod` API objects that are bound to their node.
[m6] (reference/access-authn-authz/admission-controllers.md) In Kubernetes 1.11+, kubelets are not allowed to update or remove taints from their `Node` API object.
[m7] (reference/access-authn-authz/admission-controllers.md) In Kubernetes 1.13+, the `NodeRestriction` admission plugin prevents kubelets from deleting their `Node` API object,
[m8] (reference/access-authn-authz/admission-controllers.md) This label prefix is reserved for administrators to label their `Node` objects for workload isolation purposes,
[m9] (reference/access-authn-authz/node.md) Kubelets outside the `system:nodes` group would not be authorized by the `Node` authorization mode,
[m10] (reference/access-authn-authz/node.md) These kubelets would not be authorized by the `Node` authorization mode,
[m11] (reference/access-authn-authz/node.md) If a cluster admin wishes to start using the `Node` authorizer and `NodeRestriction` admission plugin
[m12] (reference/access-authn-authz/node.md) Enable the `Node` authorization mode (`--authorization-mode=Node,RBAC`) and the `NodeRestriction` admission plugin
[m13] (reference/access-authn-authz/node.md) Audit apiserver logs to ensure the `Node` authorizer is not rejecting requests from kubelets (no persistent `NODE DENY` messages logged)
[m14] (reference/access-authn-authz/node.md) If the `Node` and `RBAC` authorization modes are both enabled,

### candidate_id: 77a6406477508e2a

Term: `type`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) `type` field of its specification determines what will happen to extra requests.
[m2] (concepts/configuration/secret.md) When creating a Secret, you can specify its type using the `type` field of
[m3] (concepts/configuration/secret.md) `type` value for a Secret object.
[m4] (concepts/configuration/secret.md) You can use one of the following `type` values to create a Secret to
[m5] (concepts/configuration/secret.md) `type` to `bootstrap.kubernetes.io/token`.
[m6] (concepts/services-networking/service.md) If you set the `type` field to `NodePort`, the Kubernetes control plane
[m7] (concepts/services-networking/service.md) On cloud providers which support external load balancers, setting the `type`
[m8] (concepts/services-networking/service.md) Service's `type`.
[m9] (concepts/storage/storage-classes.md) example, the value `io1`, for the parameter `type`, and the parameter
[m10] (concepts/storage/storage-classes.md) * `type`: `io1`, `gp2`, `sc1`, `st1`.
[m11] (concepts/storage/storage-classes.md) * `type`: `pd-standard` or `pd-ssd`.
[m12] (concepts/storage/volumes.md) In addition to the required `path` property, you can optionally specify a `type` for a `hostPath` volume.
[m13] (concepts/storage/volumes.md) The supported values for field `type` are:
[m14] (concepts/workloads/pods/pod-lifecycle.md) `type` | Name of this Pod condition.
[m15] (reference/access-authn-authz/extensible-admission-controllers.md) - `type`: the admission webhook type, can be one of `admit` and `validating`.
[m16] (setup/release/notes.md) - Certain fields on Service objects will be automatically cleared when changing the service's `type` to a mode that does not need those fields.
[m17] (setup/release/notes.md) - Certain fields on Service objects will be automatically cleared when changing the service's `type` to a mode that does not need those fields.
[m18] (tasks/access-application-cluster/create-external-load-balancer.md) effect when `type` is set to LoadBalancer and `externalTrafficPolicy` is set
[m19] (tasks/access-application-cluster/create-external-load-balancer.md) Specifically, if a Service has `type` LoadBalancer, the service controller will attach
[m20] (tasks/access-application-cluster/create-external-load-balancer.md) When the Service `type` is set to LoadBalancer, Kubernetes provides functionality equivalent to `type` equals ClusterIP to pods
[m21] (tasks/configure-pod-container/pull-image-private-registry.md) - set `type` to `kubernetes.io/dockerconfigjson`
[m22] (tasks/configure-pod-container/security-context.md) >}}/#seccompprofile-v1-core) object consisting of `type` and `localhostProfile`.
[m23] (tasks/configure-pod-container/security-context.md) Valid options for `type` include `RuntimeDefault`, `Unconfined`, and
[m24] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) specifies a non-empty type (via `type` in OpenAPI) for the root, for each specified field of an object node (via `properties` or `additionalProperties` in OpenAPI) and for each item in an array node (via `items` in OpenAPI), with the exception of:
[m25] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) does not set `description`, `type`, `default`, `additionalProperties`, `nullable` within an `allOf`, `anyOf`, `oneOf` or `not`, with the exception of the two pattern for `x-kubernetes-int-or-string: true` (see below).
[m26] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) * `bar`'s `type` is within `anyOf` (rule 3).
[m27] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) If `nullable: true` is set, we drop `type`, `nullable`, `items` and `properties` because OpenAPI v2 is not able to express nullable.
[m28] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) A column's `type` field can be any of the following (compare [OpenAPI v3 data types]()):
[m29] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `type`
[m30] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) The `kubectl patch` command has a `type` parameter that you can set to one of these values:
[m31] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) The default value for the `type` parameter is `strategic`.
[m32] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) In your patch command, set `type` to `merge`:
[m33] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) In the output, you can see that it is not possible to set `type` as `Recreate` when a value is defined for `spec.strategy.rollingUpdate`:
[m34] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) The way to remove the value for `spec.strategy.rollingUpdate` when updating the value for `type` is to use the `retainKeys` strategy for the strategic merge.
[m35] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) With this patch, we indicate that we want to retain only the `type` key of the `strategy` object.
[m36] (tasks/network/validate-dual-stack.md) If the cloud provider supports the provisioning of IPv6 enabled external load balancers, create the following Service with `PreferDualStack` in `.spec.ipFamilyPolicy`, `IPv6` as the first element of the `.spec.ipFamilies` array and the `type` field set to `LoadBalancer`.
[m37] (tutorials/stateful-application/basic-stateful-set.md) and _Ready_ (see `type` in [Pod Conditions]()).

### candidate_id: 5c7ec3ec0234aa42

Term: `WaitForFirstConsumer`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/storage/ephemeral-volumes.md) tentatively scheduled onto a node (`WaitForFirstConsumer` volume
[m2] (concepts/storage/storage-capacity.md) uses `WaitForFirstConsumer` [volume binding
[m3] (concepts/storage/storage-capacity.md) When a node has been selected for a Pod with `WaitForFirstConsumer`
[m4] (concepts/storage/storage-classes.md) A cluster administrator can address this issue by specifying the `WaitForFirstConsumer` mode which
[m5] (concepts/storage/storage-classes.md) The following plugins support `WaitForFirstConsumer` with dynamic provisioning:
[m6] (concepts/storage/storage-classes.md) The following plugins support `WaitForFirstConsumer` with pre-created PersistentVolume binding:
[m7] (concepts/storage/storage-classes.md) When a cluster operator specifies the `WaitForFirstConsumer` volume binding mode, it is no longer necessary
[m8] (concepts/storage/storage-classes.md) specified by the `WaitForFirstConsumer` volume binding mode.
[m9] (concepts/storage/volumes.md) `volumeBindingMode` set to `WaitForFirstConsumer`.

### candidate_id: b14d0bdf8b7dfb6d

Term: `--cluster-signing-cert-file`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `--cluster-signing-cert-file` to `ca.crt`, if External CA mode is disabled, otherwise to `""`
[m2] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) To activate the built-in signer, you must pass the `--cluster-signing-cert-file` and `--cluster-signing-key-file` flags.
[m3] (tasks/tls/managing-tls-in-a-cluster.md) enable it, pass the `--cluster-signing-cert-file` and
[m4] (tasks/tls/manual-rotation-of-ca-certificates.md) The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
[m5] (tasks/tls/manual-rotation-of-ca-certificates.md) file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy.

### candidate_id: d9815aea2b65e61a

Term: `hostname`  
Kind: inline_code/other

Sentences:

[m1] (concepts/containers/container-environment.md) It is available through the `hostname` command or the
[m2] (concepts/services-networking/dns-pod-service.md) The Pod spec has an optional `hostname` field, which can be used to specify the
[m3] (concepts/services-networking/dns-pod-service.md) For example, given a Pod with `hostname` set to
[m4] (concepts/services-networking/dns-pod-service.md) For example, a Pod with `hostname` set to "`foo`", and `subdomain`
[m5] (concepts/services-networking/dns-pod-service.md) The Endpoints object can specify the `hostname` for any endpoint addresses,
[m6] (concepts/services-networking/dns-pod-service.md) Because A or AAAA records are not created for Pod names, `hostname` is required for the Pod's A or AAAA
[m7] (concepts/services-networking/dns-pod-service.md) A Pod with no `hostname` but with `subdomain` will only create the
[m8] (concepts/services-networking/dns-pod-service.md) For example, if you have a Pod with the fully qualified domain name `busybox-1.default-subdomain.my-namespace.svc.cluster-domain.example`, then by default the `hostname` command inside that Pod returns `busybox-1` and the `hostname --fqdn` command returns the FQDN.
[m9] (concepts/services-networking/dns-pod-service.md) In this case, both `hostname` and `hostname --fqdn` return the Pod's FQDN.
[m10] (reference/access-authn-authz/node.md) By default, this is the host name as provided by `hostname`, or overridden via the [kubelet option]() `--hostname-override`.
[m11] (reference/access-authn-authz/node.md) However, when using the `--cloud-provider` kubelet option, the specific hostname may be determined by the cloud provider, ignoring the local `hostname` and the `--hostname-override` option.
[m12] (tasks/run-application/run-replicated-stateful-application.md) the Pod name, which is returned by the `hostname` command.
[m13] (tutorials/stateful-application/basic-stateful-set.md) `hostname` command in each Pod:

### candidate_id: b601ddf303553ac5

Term: `/lgtm`  
Kind: inline_code/path

Sentences:

[m1] (contribute/participate/_index.md) or withholding a `/lgtm` comment).
[m2] (contribute/participate/_index.md) - Any Kubernetes member can add the `lgtm` label by adding a `/lgtm` comment.
[m3] (contribute/participate/pr-wranglers.md) - PRs should have a `/lgtm` comment from another member before merging.
[m4] (contribute/participate/roles-and-responsibilities.md) - Use the `/lgtm` comment to add the LGTM (looks good to me) label to a pull request
[m5] (contribute/participate/roles-and-responsibilities.md) Using `/lgtm` triggers automation.
[m6] (contribute/participate/roles-and-responsibilities.md) All PRs need a `/lgtm` comment from a
[m7] (contribute/participate/roles-and-responsibilities.md) A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.
[m8] (contribute/participate/roles-and-responsibilities.md) If the PR already has a `/lgtm`, or if the approver also comments with
[m9] (contribute/participate/roles-and-responsibilities.md) `/lgtm`, the PR merges automatically.
[m10] (contribute/participate/roles-and-responsibilities.md) `/lgtm` on a change that doesn't need additional technical review.
[m11] (contribute/review/for-approvers.md) - Changing your review status in GitHub using the `/approve` or `/lgtm` Prow commands, if your suggestions are implemented.
[m12] (contribute/review/for-approvers.md) `/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.

### candidate_id: fa24667576f9ec20

Term: `75 %`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) it ensures that at least 75% of the desired number of Pods are up (25% max unavailable).
[m2] (contribute/advanced.md) <img src="/images/docs/contribute/claim-host.png" width="75%" alt="Claiming the host role in Zoom" />
[m3] (contribute/participate/roles-and-responsibilities.md) <img src="/images/docs/contribute/netlify-pass.png" width="75%" alt="Netlify tests must pass before approving" />
[m4] (tasks/administer-cluster/out-of-resource.md) this issue is to set eviction thresholds at approximately 75% capacity.

### candidate_id: 758270b3920e97d8

Term: `options`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/dns-pod-service.md) - `options`: an optional list of objects where each object may have a `name`
[m2] (reference/kubectl/overview.md) `options` | `kubectl options` | List of global command-line options, which apply to all commands.
[m3] (tasks/debug-application-cluster/debug-service.md) The `options` line must set `ndots` high enough that your DNS client library

### candidate_id: 5fb105585b718383

Term: `--cascade=false`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/workloads/controllers/daemonset.md) If you specify `--cascade=false` with `kubectl`, then the Pods
[m2] (concepts/workloads/controllers/replicaset.md) You can delete a ReplicaSet without affecting any of its Pods using [`kubectl delete`]() with the `--cascade=false` option.
[m3] (concepts/workloads/controllers/replicationcontroller.md) Using kubectl, specify the `--cascade=false` option to [`kubectl delete`]().
[m4] (tasks/run-application/delete-stateful-set.md) If you want to delete just the StatefulSet and not the pods, use `--cascade=false`.
[m5] (tasks/run-application/delete-stateful-set.md) By passing `--cascade=false` to `kubectl delete`, the Pods managed by the StatefulSet are left behind even after the StatefulSet object itself is deleted.
[m6] (tutorials/stateful-application/basic-stateful-set.md) Make sure to supply the `--cascade=false` parameter to the
[m7] (tutorials/stateful-application/basic-stateful-set.md) `--cascade=false` parameter.

### candidate_id: 70b26fcb9be4f65e

Term: `StatefulSet`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/overview/working-with-objects/common-labels.md) MySQL is exposed as a `StatefulSet` with metadata for both it and the larger application it belongs to:
[m2] (concepts/overview/working-with-objects/common-labels.md) With the MySQL `StatefulSet` and `Service` you'll notice information about both MySQL and WordPress, the broader application, are included.
[m3] (concepts/workloads/_index.md) * [`StatefulSet`]() lets you
[m4] (concepts/workloads/_index.md) records data persistently, you can run a `StatefulSet` that matches each `Pod` with a
[m5] (concepts/workloads/_index.md) `Pods` for that `StatefulSet`, can replicate data to other `Pods` in the same `StatefulSet`
[m6] (tutorials/stateful-application/cassandra.md) The `StatefulSet` resource deploys Pods sequentially.
[m7] (tutorials/stateful-application/zookeeper.md) The `StatefulSet` controller generates a `PersistentVolumeClaim` for each Pod in
[m8] (tutorials/stateful-application/zookeeper.md) the `StatefulSet`.
[m9] (tutorials/stateful-application/zookeeper.md) Use the following command to get the `StatefulSet`'s `PersistentVolumeClaims`.
[m10] (tutorials/stateful-application/zookeeper.md) When the `StatefulSet` recreated its Pods, it remounts the Pods' PersistentVolumes.
[m11] (tutorials/stateful-application/zookeeper.md) The `volumeMounts` section of the `StatefulSet`'s container `template` mounts the PersistentVolumes in the ZooKeeper servers' data directories.
[m12] (tutorials/stateful-application/zookeeper.md) When a Pod in the `zk` `StatefulSet` is (re)scheduled, it will always have the
[m13] (tutorials/stateful-application/zookeeper.md) Use the command below to get the logging configuration from one of Pods in the `zk` `StatefulSet`.
[m14] (tutorials/stateful-application/zookeeper.md) The `zk` `StatefulSet`'s Pod `template` contains a `SecurityContext`.
[m15] (tutorials/stateful-application/zookeeper.md) The `zk` `StatefulSet` is configured to use the `RollingUpdate` update strategy.
[m16] (tutorials/stateful-application/zookeeper.md) For Pods in a `StatefulSet`, the only appropriate `RestartPolicy` is Always, and this
[m17] (tutorials/stateful-application/zookeeper.md) In another terminal watch the Pods in the `zk` `StatefulSet` with the following command.
[m18] (tutorials/stateful-application/zookeeper.md) The Pod `template` for the `zk` `StatefulSet` specifies a liveness probe.
[m19] (tutorials/stateful-application/zookeeper.md) By default, Kubernetes may co-locate Pods in a `StatefulSet` on the same node.
[m20] (tutorials/stateful-application/zookeeper.md) Use the command below to get the nodes for Pods in the `zk` `StatefulSet`.
[m21] (tutorials/stateful-application/zookeeper.md) All of the Pods in the `zk` `StatefulSet` are deployed on different nodes.
[m22] (tutorials/stateful-application/zookeeper.md) This is because the Pods in the `zk` `StatefulSet` have a `PodAntiAffinity` specified.
[m23] (tutorials/stateful-application/zookeeper.md) `zk` `StatefulSet` can be unavailable at any time.
[m24] (tutorials/stateful-application/zookeeper.md) In one terminal, use this command to watch the Pods in the `zk` `StatefulSet`.
[m25] (tutorials/stateful-application/zookeeper.md) Keep watching the `StatefulSet`'s Pods in the first terminal and drain the node on which
[m26] (tutorials/stateful-application/zookeeper.md) The `zk-1` Pod cannot be scheduled because the `zk` `StatefulSet` contains a `PodAntiAffinity` rule preventing

