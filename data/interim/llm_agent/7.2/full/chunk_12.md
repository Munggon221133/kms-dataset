# 7.2 input chunk_12 (31 candidates, prompt fact_confirm_v1)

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

### candidate_id: eab8af6369f5d368

Term: `1.16.1`  
Kind: version/version

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) To update to version 1.16.1, simply change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`, with the kubectl commands we learned above.
[m2] (concepts/workloads/controllers/deployment.md) kubectl --record deployment.apps/nginx-deployment set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
[m3] (concepts/workloads/controllers/deployment.md) kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1 --record
[m4] (concepts/workloads/controllers/deployment.md) Image: nginx:1.16.1
[m5] (concepts/workloads/controllers/deployment.md) 2 kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
[m6] (concepts/workloads/controllers/deployment.md) * Annotating the Deployment with `kubectl annotate deployment.v1.apps/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"`
[m7] (concepts/workloads/controllers/deployment.md) Annotations: kubernetes.io/change-cause=kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
[m8] (concepts/workloads/controllers/deployment.md) Image: nginx:1.16.1
[m9] (concepts/workloads/controllers/deployment.md) kubernetes.io/change-cause=kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
[m10] (concepts/workloads/controllers/deployment.md) Image: nginx:1.16.1
[m11] (concepts/workloads/controllers/deployment.md) kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
[m12] (tasks/run-application/run-stateless-application-deployment.md) specifies that the deployment should be updated to use nginx 1.16.1.

### candidate_id: ab66d8da82575202

Term: `1.17`  
Kind: version/version

Sentences:

[m1] (concepts/extend-kubernetes/api-extension/custom-resources.md) | Defaulting | See above | Yes, either via [OpenAPI v3.0 validation]() `default` keyword (GA in 1.17), or via a [Mutating Webhook]() (though this will not be run when reading from etcd for old objects).
[m2] (contribute/generate-ref-docs/kubectl.md) Kubernetes 1.17, you could use these commands:
[m3] (contribute/generate-ref-docs/kubectl.md) For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
[m4] (contribute/generate-ref-docs/kubectl.md) to generate docs for Kubernetes 1.17, checkout the `v1.17.0` tag.
[m5] (contribute/generate-ref-docs/kubernetes-api.md) For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
[m6] (reference/using-api/server-side-apply.md) A number of markers were added in Kubernetes 1.16 and 1.17, to allow API
[m7] (reference/using-api/server-side-apply.md) | 1.17 |
[m8] (reference/using-api/server-side-apply.md) | `//+structType` | `x-kubernetes-map-type` | `atomic`/`granular` | Applicable to structs; otherwise same usage and OpenAPI annotation as `//+mapType`.| 1.17 |
[m9] (setup/production-environment/windows/user-guide-windows-containers.md) Kubernetes 1.17 automatically adds a new label `node.kubernetes.io/windows-build` to simplify this.
[m10] (setup/release/notes.md) - EndpointSlice "IP" address type is formally removed after being deprecated in Kubernetes 1.17.
[m11] (setup/release/notes.md) - EndpointSlice "IP" address type is formally removed after being deprecated in Kubernetes 1.17.
[m12] (setup/release/notes.md) - Kube-up: defaults to limiting critical pods to the kube-system namespace to match behavior prior to 1.17 ([#93121](), [@liggitt]()) [SIG Cloud Provider and Scheduling]
[m13] (tasks/administer-cluster/cpu-management-policies.md) From 1.17, the CPU reservation list can be specified
[m14] (tasks/administer-cluster/enabling-endpointslices.md) Kubernetes 1.17.
[m15] (tasks/administer-cluster/enabling-service-topology.md) * Kubernetes 1.17 or later
[m16] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) On nodes created with `kubeadm init`, prior to kubeadm version 1.17, there is a
[m17] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) Prior to kubeadm version 1.17 there is a [bug]()
[m18] (tasks/administer-cluster/reserve-compute-resources.md) Your Kubernetes server must be at or later than version 1.17 to use
[m19] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) Defaulting is in GA since 1.17 (beta since 1.16 with the `CustomResourceDefaulting`

### candidate_id: bac3e92b6b0d8492

Term: `1.18`  
Kind: version/version

Sentences:

[m1] (concepts/scheduling-eviction/pod-overhead.md) [feature gate]() is enabled (it is on by default as of 1.18)
[m2] (concepts/services-networking/ingress.md) Kubernetes 1.18, Ingress classes were specified with a
[m3] (reference/setup-tools/kubeadm/implementation-details.md) - In Kubernetes version 1.18 kube-dns usage with kubeadm is deprecated and will be removed in a future release
[m4] (setup/production-environment/container-runtimes.md) For instance, if you want to install CRI-O 1.18, set `VERSION=1.18`.
[m5] (setup/production-environment/container-runtimes.md) For instance, if you want to install CRI-O 1.18, set `VERSION=1.18`.
[m6] (setup/production-environment/container-runtimes.md) For instance, if you want to install CRI-O 1.18, set `VERSION=1.18`.
[m7] (setup/production-environment/container-runtimes.md) For instance, if you want to install CRI-O 1.18, `VERSION=1.18`.
[m8] (setup/release/notes.md) Initially introduced in 1.18, Kubernetes 1.20 now enables API Priority and Fairness (APF) by default.
[m9] (setup/release/version-skew-policy.md) Kubernetes 1.18 and older received approximately 9 months of patch support.
[m10] (tasks/administer-cluster/coredns.md) In Kubernetes 1.18, kube-dns usage with kubeadm has been deprecated and will be removed in a future version.
[m11] (tasks/administer-cluster/enabling-endpointslices.md) been enabled by default since Kubernetes 1.18.
[m12] (tasks/administer-cluster/sysctl-cluster.md) - `net.ipv4.ping_group_range` (since Kubernetes 1.18).
[m13] (tasks/administer-cluster/topology-manager.md) It is enabled by default starting with Kubernetes 1.18.
[m14] (tasks/debug-application-cluster/debug-service.md) Deployment specifying `run=hostnames`, as in versions previous to 1.18, where

### candidate_id: 6e65a903d445b386

Term: `1.19`  
Kind: version/version

Sentences:

[m1] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) This issue is fixed as of version 1.19.
[m2] (setup/release/notes.md) Previously introduced in 1.19 behind a feature gate, `SetHostnameAsFQDN` is now enabled by default.
[m3] (setup/release/notes.md) 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers.
[m4] (setup/release/notes.md) Use --experimental-patches instead, which was introduced in 1.19.
[m5] (setup/release/notes.md) - Fixed a regression which prevented pods with `docker/default` seccomp annotations from being created in 1.19 if a PodSecurityPolicy was in place which did not allow `runtime/default` seccomp profiles.
[m6] (setup/release/notes.md) - Resolves a regression in 1.19+ with workloads targeting deprecated beta os/arch labels getting stuck in NodeAffinity status on node startup.
[m7] (setup/release/notes.md) - Resolves a regression in 1.19+ with workloads targeting deprecated beta os/arch labels getting stuck in NodeAffinity status on node startup.
[m8] (setup/release/notes.md) 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers.
[m9] (setup/release/notes.md) - Fixed a regression which prevented pods with `docker/default` seccomp annotations from being created in 1.19 if a PodSecurityPolicy was in place which did not allow `runtime/default` seccomp profiles.
[m10] (setup/release/notes.md) The feature was replaced with --experimental-patches in 1.19.
[m11] (setup/release/version-skew-policy.md) Kubernetes 1.19 and newer receive approximately 1 year of patch support.
[m12] (tasks/administer-cluster/enabling-endpointslices.md) been enabled by default since Kubernetes 1.19.
[m13] (tasks/administer-cluster/enabling-endpointslices.md) default on Linux since Kubernetes 1.19.
[m14] (tasks/tls/certificate-rotation.md) `--cluster-signing-duration` (`--experimental-cluster-signing-duration` prior to 1.19)

### candidate_id: aa9adf78022c856b

Term: `1.2`  
Kind: version/version

Sentences:

[m1] (concepts/storage/volumes.md) since version 1.2 (before CSI).
[m2] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) This example requires a running Kubernetes cluster and kubectl, version 1.2 or later.
[m3] (tasks/run-application/horizontal-pod-autoscale.md) Kubernetes 1.2 added alpha support for scaling based on application-specific metrics using special annotations.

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

### candidate_id: 9d459193ba1d202e

Term: `1.4`  
Kind: version/version

Sentences:

[m1] (contribute/style/style-guide.md) Version 1.4 includes ...
[m2] (contribute/style/style-guide.md) | In version 1.4, we have added ...
[m3] (contribute/style/style-guide.md) In version 1.4, ...
[m4] (reference/access-authn-authz/authentication.md) As of Kubernetes 1.4, client certificates can also indicate a user's group memberships
[m5] (tasks/access-application-cluster/create-external-load-balancer.md) *Future Work: No support for weights is provided for the 1.4 release, but may be added at a future date*
[m6] (tasks/run-application/force-delete-stateful-set-pod.md) If you're using any version of kubectl <= 1.4, you should omit the `--force` option and use:
[m7] (tutorials/hello-minikube.md) kubectl create deployment hello-node --image=k8s.gcr.io/echoserver:1.4

### candidate_id: bbbfcfed2be62398

Term: `1.5`  
Kind: version/version

Sentences:

[m1] (concepts/overview/working-with-objects/object-management.md) - As of Kubernetes version 1.5, imperative object configuration is more mature.
[m2] (tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md) CPU request of 500 millicpu and a cpu limit of 1.5 cpu.
[m3] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) memory request of 800 MiB and a memory limit of 1.5 GiB.
[m4] (tasks/debug-application-cluster/logging-stackdriver.md) configured and node has version 1.5.X or lower, it will have fluentd as static pod.
[m5] (tasks/manage-daemon/update-daemon-set.md) This is the same behavior of DaemonSet in Kubernetes version 1.5 or
[m6] (tasks/manage-kubernetes-objects/declarative-config.md) As of Kubernetes 1.5, merging lists of primitive elements is not supported.
[m7] (tasks/manage-kubernetes-objects/declarative-config.md) As of Kubernetes 1.5, changing ownership of a field from a configuration file to
[m8] (tasks/manage-kubernetes-objects/imperative-command.md) In Kubernetes version 1.5, not every verb-driven command has an associated aspect-driven command.
[m9] (tasks/run-application/force-delete-stateful-set-pod.md) Kubernetes (versions 1.5 or newer) will not delete Pods just because a Node is unreachable.
[m10] (tasks/run-application/force-delete-stateful-set-pod.md) If you want to delete a Pod forcibly using kubectl version >= 1.5, do the following:
[m11] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) between `1` and `1500m`, or `1` and `1.5` when written in decimal notation.
[m12] (tasks/run-application/scale-stateful-set.md) * StatefulSets are only available in Kubernetes version 1.5 or later.

### candidate_id: 5e92a8b8a99539e8

Term: `1.6`  
Kind: version/version

Sentences:

[m1] (concepts/workloads/controllers/statefulset.md) The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior.
[m2] (reference/access-authn-authz/authentication.md) * `--requestheader-group-headers` 1.6+.
[m3] (reference/access-authn-authz/authentication.md) * `--requestheader-extra-headers-prefix` 1.6+.
[m4] (reference/access-authn-authz/authentication.md) In 1.6+, anonymous access is enabled by default if an authorization mode other than `AlwaysAllow`
[m5] (reference/access-authn-authz/authentication.md) Starting in 1.6, the ABAC and RBAC authorizers require explicit authorization of the
[m6] (reference/access-authn-authz/node.md) In 1.6, the `system:node` cluster role was automatically bound to the `system:nodes` group when using the [RBAC Authorization mode]().
[m7] (tasks/configure-pod-container/configure-service-account.md) In version 1.6+, you can opt out of automounting API credentials for a service account by setting `automountServiceAccountToken: false` on the service account:
[m8] (tasks/configure-pod-container/configure-service-account.md) In version 1.6+, you can also opt out of automounting API credentials for a particular pod:
[m9] (tasks/debug-application-cluster/logging-stackdriver.md) Kubernetes version 1.6 or higher.
[m10] (tasks/manage-daemon/update-daemon-set.md) * The DaemonSet rolling update feature is only supported in Kubernetes version 1.6 or later.
[m11] (tasks/manage-kubernetes-objects/declarative-config.md) TODO(pwittrock): Uncomment this for 1.6
[m12] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) Kubernetes cluster and kubectl at version 1.6 or later.
[m13] (tasks/run-application/horizontal-pod-autoscale.md) Kubernetes 1.6 adds support for scaling based on multiple metrics.
[m14] (tasks/run-application/horizontal-pod-autoscale.md) Support for these annotations was removed in Kubernetes 1.6 in favor of the new autoscaling API.
[m15] (tasks/run-application/horizontal-pod-autoscale.md) Kubernetes 1.6 adds support for making use of custom metrics in the Horizontal Pod Autoscaler.
[m16] (tasks/service-catalog/install-service-catalog-using-sc.md) * Install [Go 1.6+]() and set the `GOPATH`.
[m17] (tutorials/stateful-application/basic-stateful-set.md) The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior,

### candidate_id: c0e6c70074d37c51

Term: `1.7`  
Kind: version/version

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) Starting from Kubernetes 1.7, detailed Cloudprovider metrics are available for storage operations for GCE, AWS, Vsphere and OpenStack.
[m2] (concepts/extend-kubernetes/service-catalog.md) It also uses the [aggregation layer]() available in Kubernetes 1.7+ to present its API.
[m3] (concepts/services-networking/service-topology.md) Since Kubernetes 1.7 it has been possible
[m4] (concepts/services-networking/service.md) Note: You need either `kube-dns` version 1.7 or CoreDNS version 0.0.8 or higher
[m5] (concepts/workloads/controllers/garbage-collection.md) Kubernetes version 1.7 added an [admission controller]() that controls user access to set
[m6] (concepts/workloads/controllers/garbage-collection.md) Prior to 1.7, When using cascading deletes with Deployments you *must* use `propagationPolicy: Foreground`
[m7] (concepts/workloads/controllers/statefulset.md) In Kubernetes 1.7 and later, StatefulSet allows you to relax its ordering guarantees while
[m8] (concepts/workloads/controllers/statefulset.md) In Kubernetes 1.7 and later, StatefulSet's `.spec.updateStrategy` field allows you to configure
[m9] (reference/access-authn-authz/node.md) In 1.7, the automatic binding of the `system:nodes` group to the `system:node` role is deprecated
[m10] (reference/access-authn-authz/node.md) the automatic binding of the `system:nodes` group to the `system:node` role is not created in 1.7.
[m11] (tasks/administer-cluster/securing-a-cluster.md) Kubernetes supports [encryption at rest](), a feature introduced in 1.7, and beta since 1.13.
[m12] (tasks/debug-application-cluster/events-stackdriver.md) is deployed by default to the clusters with master running version 1.7 and
[m13] (tasks/run-application/configure-pdb.md) * `.spec.maxUnavailable` (available in Kubernetes 1.7 and higher) which is a description
[m14] (tasks/run-application/configure-pdb.md) Example PDB Using maxUnavailable (Kubernetes 1.7 or higher):
[m15] (tasks/service-catalog/install-service-catalog-using-helm.md) * Service Catalog requires a Kubernetes cluster running version 1.7 or higher.
[m16] (tasks/service-catalog/install-service-catalog-using-sc.md) * Service Catalog requires Kubernetes version 1.7+.
[m17] (tutorials/stateful-application/basic-stateful-set.md) In Kubernetes 1.7 and later, the StatefulSet controller supports automated updates.
[m18] (tutorials/stateful-application/basic-stateful-set.md) To address this, in Kubernetes 1.7, we introduced

### candidate_id: b1c991a4a5b56b8e

Term: `1.8`  
Kind: version/version

Sentences:

[m1] (concepts/policy/resource-quotas.md) In release 1.8, quota support for local ephemeral storage is added as an alpha feature:
[m2] (concepts/workloads/controllers/daemonset.md) As of Kubernetes 1.8, you must specify a pod selector that matches the labels of the
[m3] (concepts/workloads/controllers/daemonset.md) | `node.kubernetes.io/disk-pressure` | NoSchedule | 1.8+ | |
[m4] (concepts/workloads/controllers/daemonset.md) | `node.kubernetes.io/memory-pressure` | NoSchedule | 1.8+ | |
[m5] (concepts/workloads/controllers/garbage-collection.md) In 1.8, Kubernetes
[m6] (concepts/workloads/controllers/statefulset.md) Prior to Kubernetes 1.8, the `.spec.selector` field was defaulted when omitted.
[m7] (concepts/workloads/controllers/statefulset.md) In 1.8 and later versions, failing to specify a matching Pod Selector will result in a validation error during StatefulSet creation.
[m8] (contribute/style/style-guide.md) For example, if you are writing a tutorial that is relevant to Kubernetes version 1.8, the front-matter of your markdown file should look something like:
[m9] (reference/access-authn-authz/node.md) In 1.8, the binding will not be created at all.
[m10] (setup/production-environment/tools/kubeadm/self-hosting.md) Self-hosting in 1.8 and later has some important limitations.
[m11] (tasks/run-application/configure-pdb.md) For versions 1.8 and earlier: When creating a `PodDisruptionBudget`
[m12] (tasks/tls/certificate-rotation.md) Kubernetes 1.8 contains [kubelet certificate

### candidate_id: d4eb93af51089bd8

Term: `1.9`  
Kind: version/version

Sentences:

[m1] (concepts/scheduling-eviction/pod-overhead.md) This functionality is not available in the 1.9 release of
[m2] (concepts/services-networking/dns-pod-service.md) | 1.9 | Alpha |
[m3] (concepts/workloads/controllers/replicaset.md) In Kubernetes 1.9 the API version `apps/v1` on the ReplicaSet kind is the current version and is enabled by default.
[m4] (contribute/generate-ref-docs/contribute-upstream.md) contain API elements only from Kubernetes 1.9.
[m5] (contribute/generate-ref-docs/contribute-upstream.md) API elements that are not in 1.9, but are under development for 1.10.
[m6] (reference/access-authn-authz/admission-controllers.md) versions >= 1.9).
[m7] (reference/access-authn-authz/admission-controllers.md) versions 1.9 and later).
[m8] (reference/access-authn-authz/admission-controllers.md) For Kubernetes 1.9 and earlier, we recommend running the following set of admission controllers using the `--admission-control` flag (**order matters**).
[m9] (reference/access-authn-authz/admission-controllers.md) * It's worth reiterating that in 1.9, these happen in a mutating phase
[m10] (reference/setup-tools/kubeadm/implementation-details.md) Starting from 1.9, kubeadm provides better support for CRI-generic functionality; in that case, docker specific controls
[m11] (reference/setup-tools/kubeadm/implementation-details.md) Starting from 1.9, kubeadm provides support for joining nodes running on Windows; in that case, linux specific controls are skipped.
[m12] (reference/using-api/api-concepts.md) Starting in Kubernetes 1.9 the server supports the ability to break a single large collection request into many smaller chunks while preserving the consistency of the total request.
[m13] (tasks/manage-gpus/scheduling-gpus.md) and has experimental code for Ubuntu from 1.9 onwards.
[m14] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) The files provided in this tutorial are using GA Deployment APIs and are specific to kubernetes version 1.9 and later.

### candidate_id: cc133b147f03a45c

Term: `16.04`  
Kind: version/version

Sentences:

[m1] (setup/production-environment/tools/kops.md) * Multiple OS support (Debian, Ubuntu 16.04 supported, CentOS & RHEL, Amazon Linux and CoreOS) - see the [images.md]()
[m2] (setup/production-environment/tools/kubeadm/install-kubeadm.md) - Ubuntu 16.04+
[m3] (setup/production-environment/tools/kubespray.md) * Ubuntu 16.04, 18.04, 20.04

### candidate_id: b8c03ae26cffcdfe

Term: `2.0`  
Kind: version/version

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) * Requires [nvidia-docker]() 2.0, which allows you to run GPU-enabled Docker containers.
[m2] (concepts/extend-kubernetes/service-catalog.md) * [OAuth 2.0 Bearer Token]()
[m3] (tasks/access-application-cluster/ingress-minikube.md) kubectl create deployment web2 --image=gcr.io/google-samples/hello-app:2.0
[m4] (tasks/manage-gpus/scheduling-gpus.md) - Kubernetes nodes have to be pre-installed with [nvidia-docker 2.0]()
[m5] (tasks/run-application/horizontal-pod-autoscale.md) 2.0` If the current value is instead `50m`, we'll halve the number of

### candidate_id: 7c3029396a7a32d5

Term: `v0.4.0`  
Kind: version/version

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/network-plugins.md) * Kubernetes follows the [v0.4.0]() release of the CNI specification.
[m2] (setup/production-environment/windows/intro-windows-in-kubernetes.md) * Windows reference network plugins win-bridge and win-overlay do not currently implement [CNI spec]() v0.4.0 due to missing "CHECK" implementation.
[m3] (setup/release/notes.md) - github.com/mitchellh/gox: [v0.4.0]()
[m4] (setup/release/notes.md) - github.com/google/go-cmp: [v0.4.0 → v0.5.2]()
[m5] (setup/release/notes.md) - github.com/jmespath/go-jmespath: [c2b33e8 → v0.4.0]()
[m6] (setup/release/notes.md) - github.com/mitchellh/gox: [v0.4.0]()
[m7] (setup/release/notes.md) - github.com/google/go-cmp: [v0.4.0 → v0.5.2]()
[m8] (setup/release/notes.md) - github.com/jmespath/go-jmespath: [c2b33e8 → v0.4.0]()
[m9] (setup/release/notes.md) - github.com/mitchellh/gox: [v0.4.0]()
[m10] (setup/release/notes.md) - github.com/google/go-cmp: [v0.4.0 → v0.5.2]()
[m11] (setup/release/notes.md) - github.com/Azure/go-autorest/autorest/mocks: [v0.4.0 → v0.4.1]()
[m12] (setup/release/notes.md) - github.com/jmespath/go-jmespath: [c2b33e8 → v0.4.0]()
[m13] (setup/release/notes.md) - github.com/Azure/go-autorest/autorest/mocks: [v0.3.0 → v0.4.0]()

### candidate_id: 35c3f7776ed4151c

Term: `v1.10`  
Kind: version/version

Sentences:

[m1] (concepts/services-networking/service.md) If you want to specify particular IP(s) to proxy the port, you can set the `--nodeport-addresses` flag in kube-proxy to particular IP block(s); this is supported since Kubernetes v1.10.
[m2] (setup/release/notes.md) - The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed.
[m3] (setup/release/notes.md) - ACTION REQUIRED: The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed.
[m4] (tasks/administer-cluster/kubelet-config-file.md) This functionality is considered beta in v1.10.
[m5] (tasks/administer-cluster/kubelet-config-file.md) - A v1.10 or higher Kubelet binary must be installed for beta functionality.

### candidate_id: 483e61866c7719bf

Term: `v1.12`  
Kind: version/version

Sentences:

[m1] (contribute/localization.md) For example, an approver on a German localization team opens the development branch `dev-1.12-de.1` directly against the k/website repository, based on the source branch for Kubernetes v1.12.
[m2] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) Multiplatform container images for the control plane and addons are also supported since v1.12.
[m3] (tasks/administer-cluster/configure-upgrade-etcd.md) Before upgrading a v1.12.x kube-apiserver using `--storage-backend=etcd2` to
[m4] (tasks/administer-cluster/configure-upgrade-etcd.md) storage backend, please consult the [Kubernetes v1.12 etcd cluster upgrade docs]()
[m5] (tasks/administer-cluster/dns-custom-nameservers.md) As of Kubernetes v1.12, CoreDNS is the recommended DNS Server, replacing kube-dns.
[m6] (tasks/administer-cluster/reconfigure-kubelet.md) Your cluster API server version (eg v1.12) must be no more than one minor
[m7] (tasks/run-application/horizontal-pod-autoscale.md) Starting from v1.12, a new algorithmic update removes the need for the

### candidate_id: 603fdc653ea6e12e

Term: `v1.13`  
Kind: version/version

Sentences:

[m1] (concepts/configuration/secret.md) - Administrators should enable encryption at rest for cluster data (requires v1.13 or later).
[m2] (concepts/storage/volumes.md) v1.13 and will be removed in a future release.
[m3] (tasks/administer-cluster/configure-upgrade-etcd.md) v1.13.x, etcd v2 data must be migrated to the v3 storage backend and
[m4] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) In releases prior to v1.13 (including v1.13), if the environment variable
[m5] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) In releases after v1.13, local HTTP proxy environment variable settings do not

### candidate_id: b16c22034a523249

Term: `v1.13.0`  
Kind: version/version

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-config.md) In Kubernetes v1.13.0 and later to list/pull kube-dns images instead of the CoreDNS image
[m2] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) To use kube-dns with upgrades in Kubernetes v1.13.0 and later please follow [this guide]().
[m3] (tasks/administer-cluster/configure-upgrade-etcd.md) As of Kubernetes v1.13.0, etcd2 is no longer supported as a storage backend for
[m4] (tasks/administer-cluster/configure-upgrade-etcd.md) - Kubernetes v1.13.0: etcd2 storage backend removed, `kube-apiserver` will
[m5] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) worker0 Ready <none> 1d v1.13.0 ...,kubernetes.io/hostname=worker0
[m6] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) worker1 Ready <none> 1d v1.13.0 ...,kubernetes.io/hostname=worker1
[m7] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) worker2 Ready <none> 1d v1.13.0 ...,kubernetes.io/hostname=worker2
[m8] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) worker0 Ready <none> 1d v1.13.0 ...,disktype=ssd,kubernetes.io/hostname=worker0
[m9] (tasks/configure-pod-container/assign-pods-nodes.md) worker0 Ready <none> 1d v1.13.0 ...,kubernetes.io/hostname=worker0
[m10] (tasks/configure-pod-container/assign-pods-nodes.md) worker1 Ready <none> 1d v1.13.0 ...,kubernetes.io/hostname=worker1
[m11] (tasks/configure-pod-container/assign-pods-nodes.md) worker2 Ready <none> 1d v1.13.0 ...,kubernetes.io/hostname=worker2
[m12] (tasks/configure-pod-container/assign-pods-nodes.md) worker0 Ready <none> 1d v1.13.0 ...,disktype=ssd,kubernetes.io/hostname=worker0

### candidate_id: 532a872000e873b7

Term: `v1.14`  
Kind: version/version

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) If you're using Kubernetes v1.14 or newer, you can specify _huge page_ resources.
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) Supported in v1.14+.
[m3] (reference/access-authn-authz/rbac.md) Prior to v1.14, this role was also bound to <tt>system:unauthenticated</tt> by default.</td>
[m4] (reference/access-authn-authz/rbac.md) Introduced in Kubernetes v1.14.</td>
[m5] (setup/production-environment/windows/user-guide-windows-containers.md) Starting with Kubernetes v1.14, Windows container workloads can be configured to use Group Managed Service Accounts (GMSA).
[m6] (setup/release/notes.md) - `kubectl get ingress` now prefers the `networking.k8s.io/v1` over `extensions/v1beta1` (deprecated since v1.14).
[m7] (setup/release/notes.md) - `kubectl get ingress` now prefers the `networking.k8s.io/v1` over `extensions/v1beta1` (deprecated since v1.14).
[m8] (tasks/configmap-secret/managing-secret-using-kustomize.md) Since Kubernetes v1.14, `kubectl` supports

### candidate_id: a13307b750bbf101

Term: `v1.15`  
Kind: version/version

Sentences:

[m1] (reference/access-authn-authz/extensible-admission-controllers.md) In v1.15+, webhooks may optionally limit which requests are intercepted based on the labels of the
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) In v1.15+, `matchPolicy` lets a webhook define how its `rules` are used to match incoming requests.
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) In v1.15+, to allow mutating admission plugins to observe changes made by other plugins,
[m4] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | v1.15+ | Windows Server, version 2004 | Set the following flags in kube-proxy: `--feature-gates="WinDSR=true" --enable-dsr=true` |
[m5] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | v1.15+ | Windows Server, version 1903 (or higher) | Set `"preserve-destination": "true"` in service annotations and enable DSR flags in kube-proxy.
[m6] (setup/production-environment/windows/intro-windows-in-kubernetes.md) These features were added in Kubernetes v1.15:
[m7] (setup/release/version-skew-policy.md) * `ValidatingWebhookConfiguration` and `MutatingWebhookConfiguration` objects are updated to include any new versions of REST resources added in ** ** (or use the [`matchPolicy: Equivalent` option]() available in v1.15+)
[m8] (tasks/administer-cluster/reconfigure-kubelet.md) if your cluster is running v1.16 then you can use kubectl v1.15, v1.16

### candidate_id: 1524f69a7a4fd9bc

Term: `v1.15.0`  
Kind: version/version

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md) In v1.15.0, kubeadm introduced preliminary support for `kubeadm upgrade node` phases.
[m2] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
[m3] (setup/production-environment/tools/kops.md) For example, to download kops version v1.15.0 type:
[m4] (setup/production-environment/tools/kops.md) For example, to download kops version v1.15.0 type:

### candidate_id: f6f05354e8f1dfa7

Term: `v1.16`  
Kind: version/version

Sentences:

[m1] (concepts/containers/runtime-class.md) As of Kubernetes v1.16, RuntimeClass includes support for heterogenous clusters through its
[m2] (concepts/workloads/pods/ephemeral-containers.md) enabled, and Kubernetes client and server version v1.16 or later.
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) * Ensure that the Kubernetes cluster is at least as new as v1.16 (to use `admissionregistration.k8s.io/v1`),
[m4] (reference/access-authn-authz/extensible-admission-controllers.md) For example, `extensions/v1beta1` deployments were first deprecated and then removed (in Kubernetes v1.16).
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) In v1.16+, kube-apiserver performs [auditing]() on each mutating webhook
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) In v1.16+, kube-apiserver exposes a Prometheus counter metric recording admission webhook rejections.
[m7] (reference/using-api/health-checks.md) The `healthz` endpoint is deprecated (since Kubernetes v1.16), and you should use the more specific `livez` and `readyz` endpoints instead.
[m8] (setup/production-environment/windows/user-guide-windows-containers.md) Starting with Kubernetes v1.16, Windows containers can be configured to run their entrypoints and processes with different usernames than the image defaults.
[m9] (tasks/administer-cluster/reconfigure-kubelet.md) if your cluster is running v1.16 then you can use kubectl v1.15, v1.16
[m10] (tasks/configure-pod-container/configure-gmsa.md) As of v1.16, the Docker runtime supports GMSA for Windows workloads.

### candidate_id: edea073d7b7c5ea3

Term: `v1.17`  
Kind: version/version

Sentences:

[m1] (contribute/generate-ref-docs/kubernetes-api.md) title: v1.17
[m2] (contribute/generate-ref-docs/kubernetes-api.md) [Kubernetes API v1.17]()
[m3] (reference/kubectl/conventions.md) See the Kubernetes v1.17 documentation for a [list]() of generators and how they were used.
[m4] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) However this causes an issue where `kubeadm join` from v1.18 cannot join a cluster created by kubeadm v1.17.
[m5] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | *Kubernetes v1.17* | Windows Server 2019 | Windows Server ver 1809 |
[m6] (tasks/administer-cluster/reconfigure-kubelet.md) or v1.17; other combinations

### candidate_id: 22a0b7387186c5c4

Term: `v1.18`  
Kind: version/version

Sentences:

[m1] (concepts/scheduling-eviction/scheduling-framework.md) Kubernetes v1.18 or later, most scheduling
[m2] (concepts/scheduling-eviction/scheduling-framework.md) If you are using Kubernetes v1.18 or later, you can configure a set of plugins as
[m3] (reference/access-authn-authz/admission-controllers.md) The DenyExecOnPrivileged admission plugin is deprecated and will be removed in v1.18.
[m4] (reference/access-authn-authz/admission-controllers.md) The DenyEscalatingExec admission plugin is deprecated and will be removed in v1.18.
[m5] (reference/access-authn-authz/certificate-signing-requests.md) Prior to Kubernetes v1.18, the kube-controller-manager would sign any CSRs that
[m6] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) Please note that kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
[m7] (reference/setup-tools/kubeadm/kubeadm-init.md) kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
[m8] (reference/using-api/api-concepts.md) Starting from Kubernetes v1.18, you can enable the
[m9] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) In v1.18 kubeadm added prevention for joining a Node in the cluster if a Node with the same name already exists.
[m10] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) However this causes an issue where `kubeadm join` from v1.18 cannot join a cluster created by kubeadm v1.17.
[m11] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) Execute `kubeadm init phase bootstrap-token` on a control-plane node using kubeadm v1.18.
[m12] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | *Kubernetes v1.18* | Windows Server 2019 | Windows Server ver 1809, Windows Server ver 1903, Windows Server ver 1909 |
[m13] (tasks/debug-application-cluster/debug-running-pod.md) cluster and `kubectl` version v1.18 or later.
[m14] (tasks/run-application/horizontal-pod-autoscale.md) [v1.18]()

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

### candidate_id: ece246cefc6665cb

Term: `v1.20`  
Kind: version/version

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) In versions of Kubernetes before v1.20, the labels `flow_schema` and
[m2] (concepts/services-networking/endpoint-slices.md) endpoints, and a new condition `serving` was added in v1.20 so that clients can track readiness
[m3] (concepts/services-networking/service.md) Starting in v1.20, you can optionally disable node port allocation for a Service Type=LoadBalancer by setting
[m4] (concepts/workloads/controllers/garbage-collection.md) In v1.20+, if a cluster-scoped dependent specifies a namespaced kind as an owner,
[m5] (concepts/workloads/controllers/garbage-collection.md) In v1.20+, if the garbage collector detects an invalid cross-namespace `ownerReference`,
[m6] (setup/production-environment/windows/intro-windows-in-kubernetes.md) | *Kubernetes v1.20* | Windows Server 2019 | Windows Server ver 1909, Windows Server ver 2004 |
[m7] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) This defect was corrected in Kubernetes v1.20.
[m8] (tasks/kubelet-credential-provider/kubelet-credential-provider.md) Starting from Kubernetes v1.20, the kubelet can dynamically retrieve credentials for a container image registry
[m9] (tasks/kubelet-credential-provider/kubelet-credential-provider.md) * The kubelet image credential provider is introduced in v1.20 as an alpha feature.

### candidate_id: 5244a9da5798a54e

Term: `v1.6`  
Kind: version/version

Sentences:

[m1] (concepts/storage/dynamic-provisioning.md) Before Kubernetes v1.6, this was done via the
[m2] (concepts/storage/dynamic-provisioning.md) is deprecated since v1.6.
[m3] (tasks/configure-pod-container/configure-pod-configmap.md) This functionality is available in Kubernetes v1.6 and later.
[m4] (tasks/inject-data-application/distribute-credentials-secure.md) This functionality is available in Kubernetes v1.6 and later.
[m5] (tasks/run-application/horizontal-pod-autoscale.md) Starting from v1.6, a cluster operator can mitigate this problem by tuning

### candidate_id: 81ba486a4bdb90b6

Term: `v1.7`  
Kind: version/version

Sentences:

[m1] (reference/setup-tools/kubeadm/_index.md) * [kubeadm config]() if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
[m2] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) * [kubeadm config]() if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
[m3] (tasks/service-catalog/install-service-catalog-using-helm.md) * [Install and setup kubectl]() v1.7 or higher.
[m4] (tasks/service-catalog/install-service-catalog-using-sc.md) * [Install and setup kubectl]() so that it is configured to connect to a Kubernetes v1.7+ cluster.

### candidate_id: f6d0b75aa1a18562

Term: `v1.9`  
Kind: version/version

Sentences:

[m1] (concepts/services-networking/service.md) From Kubernetes v1.9 onwards you can use [predefined AWS SSL policies]() with HTTPS or SSL listeners for your Services.
[m2] (reference/access-authn-authz/admission-controllers.md) * v1.9
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) or v1.9 (to use `admissionregistration.k8s.io/v1beta1`).
[m4] (reference/setup-tools/kubeadm/implementation-details.md) It is not deployed by kubeadm by default with v1.9 onwards when not explicitly opting into using `gce` or `aws` as cloud providers)
[m5] (tasks/administer-cluster/coredns.md) CoreDNS is available in Kubernetes since v1.9.

### candidate_id: 706e2058237bb5d7

Term: `v3.0`  
Kind: version/version

Sentences:

[m1] (concepts/extend-kubernetes/api-extension/custom-resources.md) Most validation can be specified in the CRD using [OpenAPI v3.0 validation]().
[m2] (concepts/extend-kubernetes/api-extension/custom-resources.md) | Defaulting | See above | Yes, either via [OpenAPI v3.0 validation]() `default` keyword (GA in 1.17), or via a [Mutating Webhook]() (though this will not be run when reading from etcd for old objects).
[m3] (concepts/extend-kubernetes/api-extension/custom-resources.md) Are types enforced (in other words, don't put an `int` in a `string` field?) | Yes, based on the [OpenAPI v3.0 validation]() schema (GA in 1.16).
[m4] (tasks/administer-cluster/encrypt-data.md) * etcd v3.0 or later is required
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) With [OpenAPI v3.0 validation]() a schema can be
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) A structural schema is an [OpenAPI v3.0 validation schema]() which:

