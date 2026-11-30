# 7.2 input chunk_03 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: 87ad1c55708d8c4a

Term: `ClusterConfiguration`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-config.md) During `kubeadm init`, kubeadm uploads the `ClusterConfiguration` object to your cluster
[m2] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) The file has to contain a [`dns`]() field in[`ClusterConfiguration`]()
[m3] (reference/setup-tools/kubeadm/kubeadm-init.md) To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
[m4] (reference/setup-tools/kubeadm/kubeadm-init.md) contain a `ClusterConfiguration` structure and optionally more structures separated by `---\n`
[m5] (setup/production-environment/tools/kubeadm/control-plane-flags.md) The kubeadm `ClusterConfiguration` object exposes the field `extraArgs` that can override the default flags passed to control plane
[m6] (setup/production-environment/tools/kubeadm/control-plane-flags.md) You can generate a `ClusterConfiguration` object with default values by running `kubeadm config print init-defaults` and saving the output to a file of your choice.
[m7] (setup/production-environment/tools/kubeadm/high-availability.md) set the `podSubnet` field under the `networking` object of `ClusterConfiguration`.
[m8] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) `--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
[m9] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) - Fetches the kubeadm `ClusterConfiguration` from the cluster.
[m10] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) - Fetches the kubeadm `ClusterConfiguration` from the cluster.

### candidate_id: 0f5250f691f29810

Term: `ClusterIP`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/overview.md) - Use [headless Services]() (which have a `ClusterIP` of `None`) for easy service discovery when you don't need `kube-proxy` load balancing.
[m2] (concepts/services-networking/service-topology.md) By default, traffic sent to a `ClusterIP` or `NodePort` Service may be routed to
[m3] (concepts/services-networking/service-topology.md) traffic, but this is not supported for `ClusterIP` Services, and more complex
[m4] (concepts/services-networking/service.md) The default is `ClusterIP`.
[m5] (concepts/services-networking/service.md) * `ClusterIP`: Exposes the Service on a cluster-internal IP.
[m6] (concepts/services-networking/service.md) A `ClusterIP` Service, to which the `NodePort` Service
[m7] (concepts/services-networking/service.md) `NodePort` and `ClusterIP` Services, to which the external
[m8] (tutorials/services/source-ip.md) And hitting the `ClusterIP` from a pod in the same cluster:
[m9] (tutorials/stateless-application/guestbook.md) `ClusterIP` provides a single IP address for the set of Pods the Service is pointing to.

### candidate_id: e4b60ad5798657a3

Term: `ClusterRole`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/pod-security-policy.md) First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
[m2] (reference/access-authn-authz/rbac.md) * or explicitly allow specifying any permission in a `Role` or `ClusterRole` by giving them permission to perform the `escalate` verb on `roles` or `clusterroles` resources in the `rbac.authorization.k8s.io` API group
[m3] (tasks/extend-kubernetes/configure-aggregation-layer.md) Kubernetes includes a default `ClusterRole` named `system:auth-delegator` that has the appropriate permissions.

### candidate_id: 72c136979d92f755

Term: `CronJob`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/_index.md) [`CronJob`]()
[m2] (concepts/workloads/_index.md) * [Run automated tasks with a `CronJob`]()
[m3] (concepts/workloads/controllers/job.md) You can use a [`CronJob`]() to create a Job that will run at specified times/dates, similar to the Unix tool `cron`.
[m4] (setup/release/notes.md) An alternative implementation of `CronJob` controller is now available as an alpha feature in this release, which has experimental performance improvement by using informers instead of polling.

### candidate_id: 605f946409a0536f

Term: `DELETE`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/access-authn-authz/extensible-admission-controllers.md) `UPDATE`, `DELETE` and `CONNECT`.
[m2] (reference/using-api/api-concepts.md) The modifying verbs (`POST`, `PUT`, `PATCH`, and `DELETE`) can accept requests in a _dry run_ mode.
[m3] (tasks/administer-cluster/safely-drain-node.md) a `DELETE` request to the Pod's URL and you get back `200 OK`.
[m4] (tasks/administer-cluster/safely-drain-node.md) - After a suitably long wait, `DELETE` the Pod from your cluster's control plane, instead

### candidate_id: deea1f5bd93531e5

Term: `DaemonSet`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) [`DaemonSet`](),
[m2] (concepts/workloads/_index.md) * [`DaemonSet`]() defines `Pods` that provide
[m3] (concepts/workloads/_index.md) Every time you add a node to your cluster that matches the specification in a `DaemonSet`,
[m4] (concepts/workloads/_index.md) the control plane schedules a `Pod` for that `DaemonSet` onto the new node.
[m5] (concepts/workloads/controllers/replicaset.md) Use a [`DaemonSet`]() instead of a ReplicaSet for Pods that provide a
[m6] (concepts/workloads/controllers/replicationcontroller.md) Use a [`DaemonSet`]() instead of a ReplicationController for pods that provide a
[m7] (tasks/administer-cluster/out-of-resource.md) As `Priority` is a key factor in the eviction strategy, if you do not want pods belonging to a `DaemonSet` to be evicted, specify a sufficiently high priorityClass in the pod spec template.
[m8] (tasks/administer-cluster/out-of-resource.md) If you want pods belonging to a `DaemonSet` to run only if there are sufficient resources, specify a lower or default priorityClass.
[m9] (tasks/debug-application-cluster/logging-stackdriver.md) and the instances are managed using a Kubernetes `DaemonSet`.
[m10] (tasks/debug-application-cluster/logging-stackdriver.md) `ConfigMap` and `DaemonSet` for your cluster depends on your individual cluster setup.
[m11] (tasks/debug-application-cluster/logging-stackdriver.md) The `DaemonSet` and `ConfigMap` are configured as addons.
[m12] (tasks/debug-application-cluster/logging-stackdriver.md) Deploy the logging agent `DaemonSet` by running the following command:
[m13] (tasks/debug-application-cluster/logging-stackdriver.md) After Stackdriver `DaemonSet` is deployed, you can discover logging agent deployment status
[m14] (tasks/debug-application-cluster/logging-stackdriver.md) In this case you need to be able to change the parameters of `DaemonSet` and `ConfigMap`.
[m15] (tasks/debug-application-cluster/logging-stackdriver.md) When you have the Stackdriver Logging `DaemonSet` in your cluster, you can just modify the
[m16] (tasks/debug-application-cluster/logging-stackdriver.md) Get the spec of `DaemonSet` running in your cluster:
[m17] (tasks/debug-application-cluster/logging-stackdriver.md) Then edit resource requirements in the spec file and update the `DaemonSet` object
[m18] (tasks/debug-application-cluster/logging-stackdriver.md) Updating `ConfigMap` in the apiserver is more complicated than updating `DaemonSet`.
[m19] (tasks/debug-application-cluster/logging-stackdriver.md) create `ConfigMap` with a new name and then change `DaemonSet` to point to it
[m20] (tasks/debug-application-cluster/logging-stackdriver.md) After updating `DaemonSet` to pick up the

### candidate_id: f4d028296f05ac1f

Term: `DefaultStorageClass`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/storage/dynamic-provisioning.md) - Making sure that the [`DefaultStorageClass` admission controller]()
[m2] (concepts/storage/dynamic-provisioning.md) `DefaultStorageClass` admission controller automatically adds the
[m3] (concepts/storage/persistent-volumes.md) needs to enable the `DefaultStorageClass` [admission controller]()
[m4] (concepts/storage/persistent-volumes.md) This can be done, for example, by ensuring that `DefaultStorageClass` is
[m5] (concepts/storage/persistent-volumes.md) [`DefaultStorageClass` admission plugin]()
[m6] (reference/setup-tools/kubeadm/implementation-details.md) - [`DefaultStorageClass`]() to enforce default storage class on `PersistentVolumeClaim` objects

### candidate_id: 60f0d7f00de206cc

Term: `Delete`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/storage/persistent-volumes.md) For volume plugins that support the `Delete` reclaim policy, deletion removes both the PersistentVolume object from Kubernetes, as well as the associated storage asset in the external infrastructure, such as an AWS EBS, GCE PD, Azure Disk, or Cinder volume.
[m2] (concepts/storage/persistent-volumes.md) Volumes that were dynamically provisioned inherit the [reclaim policy of their StorageClass](), which defaults to `Delete`.
[m3] (concepts/storage/storage-classes.md) either `Delete` or `Retain`.
[m4] (concepts/storage/storage-classes.md) StorageClass object is created, it will default to `Delete`.
[m5] (concepts/storage/volume-snapshot-classes.md) The deletionPolicy of a volume snapshot can either be `Retain` or `Delete`.
[m6] (concepts/storage/volume-snapshot-classes.md) If the deletionPolicy is `Delete`, then the underlying storage snapshot will be deleted along with the VolumeSnapshotContent object.
[m7] (concepts/storage/volume-snapshots.md) If the `DeletionPolicy` is `Delete`, then the underlying storage snapshot will be deleted along with the `VolumeSnapshotContent` object.

### candidate_id: c98618d9fcc406b1

Term: `Deployment`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/overview/working-with-objects/common-labels.md) Consider the case for a simple stateless service deployed using `Deployment` and `Service` objects.
[m2] (concepts/overview/working-with-objects/common-labels.md) The `Deployment` is used to oversee the pods running the application itself.
[m3] (concepts/overview/working-with-objects/common-labels.md) The start to the following `Deployment` is used for WordPress:
[m4] (concepts/overview/working-with-objects/labels.md) [`Deployment`](),
[m5] (concepts/workloads/_index.md) * [`Deployment`]() and [`ReplicaSet`]()
[m6] (concepts/workloads/_index.md) `Deployment` is a good fit for managing a stateless application workload on your cluster,
[m7] (concepts/workloads/_index.md) where any `Pod` in the `Deployment` is interchangeable and can be replaced if needed.
[m8] (concepts/workloads/_index.md) * [Run a stateless application using a `Deployment`]()
[m9] (concepts/workloads/controllers/replicaset.md) [`Deployment`]() is an object which can own ReplicaSets and update
[m10] (concepts/workloads/controllers/replicationcontroller.md) A [`Deployment`]() that configures a [`ReplicaSet`]() is now the recommended way to set up replication.
[m11] (concepts/workloads/controllers/replicationcontroller.md) [`Deployment`]() is a higher-level API object that updates its underlying Replica Sets and their Pods.
[m12] (reference/access-authn-authz/extensible-admission-controllers.md) for a request to update the `scale` subresource of an `apps/v1` `Deployment`:
[m13] (reference/access-authn-authz/extensible-admission-controllers.md) For example, the Kubernetes API server may allow creating and modifying `Deployment` objects
[m14] (reference/access-authn-authz/extensible-admission-controllers.md) and is always sent an `apps/v1` `Deployment` object:

### candidate_id: 43969f611b0905f8

Term: `EXTERNAL-IP`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/connect-applications-service.md) The IP address in the `EXTERNAL-IP` column is the one that is available on the public internet.
[m2] (tasks/access-application-cluster/connecting-frontend-backend.md) to include the new IP under the `EXTERNAL-IP` heading:
[m3] (tasks/network/validate-dual-stack.md) Validate that the Service receives a `CLUSTER-IP` address from the IPv6 address block along with an `EXTERNAL-IP`.

### candidate_id: 2a285becac0e45b0

Term: `Exists`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/resource-quotas.md) * `Exists`
[m2] (concepts/policy/resource-quotas.md) `scopeSelector`, the `operator` must be `Exists`.
[m3] (concepts/policy/resource-quotas.md) If the `operator` is `Exists` or `DoesNotExist`, the `values` field must *NOT* be
[m4] (concepts/scheduling-eviction/assign-pod-node.md) The new node affinity syntax supports the following operators: `In`, `NotIn`, `Exists`, `DoesNotExist`, `Gt`, `Lt`.
[m5] (concepts/scheduling-eviction/assign-pod-node.md) The legal operators for pod affinity and anti-affinity are `In`, `NotIn`, `Exists`, `DoesNotExist`.
[m6] (concepts/scheduling-eviction/taint-and-toleration.md) * the `operator` is `Exists` (in which case no `value` should be specified), or
[m7] (concepts/scheduling-eviction/taint-and-toleration.md) An empty `key` with operator `Exists` matches all keys, values and effects which means this

### candidate_id: 3ab35aa6a15ae880

Term: `Failed`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) Once a pod reaches completion (has a `restartPolicy` of `Never` or `OnFailure` and is in the `Succeeded` or `Failed` pod phase, or has been deleted and all containers have a terminated state) the series is no longer reported since the scheduler is now free to schedule other pods to run.
[m2] (concepts/containers/runtime-class.md) `Failed` terminal [phase]().
[m3] (concepts/scheduling-eviction/eviction-policy.md) a Pod, it terminates all of its containers and transitions its `PodPhase` to `Failed`.
[m4] (concepts/workloads/controllers/job.md) Another way to clean up finished Jobs (either `Complete` or `Failed`)
[m5] (concepts/workloads/controllers/ttlafterfinished.md) up finished Jobs (either `Complete` or `Failed`) automatically by specifying the
[m6] (concepts/workloads/pods/pod-lifecycle.md) `Failed` phases depending on whether any container in the Pod terminated in failure.
[m7] (concepts/workloads/pods/pod-lifecycle.md) `Failed` | All containers in the Pod have terminated, and at least one container has terminated in failure.
[m8] (concepts/workloads/pods/pod-lifecycle.md) `Failed`), when the number of Pods exceeds the configured threshold

### candidate_id: 0e2df21c3551d720

Term: `False`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) | `Ready` | `True` if the node is healthy and ready to accept pods, `False` if the node is not healthy and is not accepting pods, and `Unknown` if the node controller has not heard from the node in the last `node-monitor-grace-period` (default is 40 seconds) |
[m2] (concepts/architecture/nodes.md) | `DiskPressure` | `True` if pressure exists on the disk size--that is, if the disk capacity is low; otherwise `False` |
[m3] (concepts/architecture/nodes.md) | `MemoryPressure` | `True` if pressure exists on the node memory--that is, if the node memory is low; otherwise `False` |
[m4] (concepts/architecture/nodes.md) | `PIDPressure` | `True` if pressure exists on the processes—that is, if there are too many processes on the node; otherwise `False` |
[m5] (concepts/architecture/nodes.md) | `NetworkUnavailable` | `True` if the network for the node is not correctly configured, otherwise `False` |
[m6] (concepts/architecture/nodes.md) If the Status of the Ready condition remains `Unknown` or `False` for longer than the `pod-eviction-timeout` (an argument passed to the kube-controller-manager), all the Pods on the node are scheduled for deletion by the node controller.
[m7] (concepts/scheduling-eviction/taint-and-toleration.md) the NodeCondition `Ready` being "`False`".
[m8] (concepts/workloads/pods/pod-lifecycle.md) `status` | Indicates whether that condition is applicable, with possible values "`True`", "`False`", or "`Unknown`".
[m9] (concepts/workloads/pods/pod-lifecycle.md) is defaulted to "`False`".
[m10] (concepts/workloads/pods/pod-lifecycle.md) `False`, the kubelet sets the Pod's [condition]() to `ContainersReady`.
[m11] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) When it is `False`, it generally indicates problems with

### candidate_id: 7f3871583553e944

Term: `GET`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/pods/pod-lifecycle.md) Performs an HTTP `GET` request against the Pod's IP
[m2] (reference/access-authn-authz/authorization.md) For example, a `GET` request to endpoints like `/api` or `/healthz` would use `get` as the verb.
[m3] (reference/using-api/api-concepts.md) The Kubernetes API implements standard HTTP content type negotiation: passing an `Accept` header containing a value of `application/json;as=Table;g=meta.k8s.io;v=v1beta1` with a `GET` call will request that the server return objects in the Table content type.
[m4] (reference/using-api/api-concepts.md) The Kubernetes API implements standard HTTP content type negotiation: passing an `Accept` header with a `GET` call will request that the server return objects in the provided content type, while sending an object in Protobuf to the server for a `PUT` or `POST` call takes the `Content-Type` header.

### candidate_id: d198d1a7f37e3fb3

Term: `GOPATH`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) - Your `GOPATH` environment variable must be set, and the location of `etcd`
[m2] (contribute/generate-ref-docs/kubectl.md) Create a local workspace and set your `GOPATH`.
[m3] (contribute/generate-ref-docs/kubernetes-api.md) Create a local workspace and set your `GOPATH`.
[m4] (contribute/generate-ref-docs/quickstart.md) The script sets your `GOPATH` to this temporary directory.
[m5] (tasks/service-catalog/install-service-catalog-using-sc.md) * Install [Go 1.6+]() and set the `GOPATH`.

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

### candidate_id: c6c5e24bef37cb66

Term: `Job`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) Newer resources, such as [`Job`](),
[m2] (concepts/workloads/_index.md) * [`Job`]() and
[m3] (concepts/workloads/controllers/job.md) As discussed in [Pod Lifecycle](), `Job` is *only* appropriate
[m4] (concepts/workloads/controllers/replicaset.md) Use a [`Job`]() instead of a ReplicaSet for Pods that are expected to terminate on their own
[m5] (concepts/workloads/controllers/replicationcontroller.md) Use a [`Job`]() instead of a ReplicationController for pods that are expected to terminate on their own

### candidate_id: 21ff4351d3d09d60

Term: `K8S_RELEASE`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/kubectl.md) * Set `K8S_RELEASE` to the version of the docs you want to build.
[m2] (contribute/generate-ref-docs/kubectl.md) For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
[m3] (contribute/generate-ref-docs/kubernetes-api.md) * Set `K8S_RELEASE` to the version of the docs you want to build.
[m4] (contribute/generate-ref-docs/kubernetes-api.md) For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
[m5] (contribute/generate-ref-docs/quickstart.md) * `K8S_RELEASE`
[m6] (contribute/generate-ref-docs/quickstart.md) The `K8S_RELEASE` variable

### candidate_id: 868f0adce55646bd

Term: `K8S_ROOT`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/kubectl.md) * Set `K8S_ROOT` to `<k8s-base>`.
[m2] (contribute/generate-ref-docs/kubernetes-api.md) * Set `K8S_ROOT` to `<k8s-base>`.
[m3] (contribute/generate-ref-docs/quickstart.md) * `K8S_ROOT`

### candidate_id: 6aba5918e4fa9167

Term: `KUBECONFIG`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/organize-cluster-access-kubeconfig.md) You can specify other kubeconfig files by setting the `KUBECONFIG` environment
[m2] (concepts/configuration/organize-cluster-access-kubeconfig.md) The `KUBECONFIG` environment variable holds a list of kubeconfig files.
[m3] (concepts/configuration/organize-cluster-access-kubeconfig.md) The `KUBECONFIG` environment variable is not
[m4] (concepts/configuration/organize-cluster-access-kubeconfig.md) If the `KUBECONFIG` environment variable doesn't exist,
[m5] (concepts/configuration/organize-cluster-access-kubeconfig.md) If the `KUBECONFIG` environment variable does exist, `kubectl` uses
[m6] (concepts/configuration/organize-cluster-access-kubeconfig.md) listed in the `KUBECONFIG` environment variable.
[m7] (concepts/configuration/organize-cluster-access-kubeconfig.md) Otherwise, if the `KUBECONFIG` environment variable is set, use it as a
[m8] (concepts/configuration/organize-cluster-access-kubeconfig.md) Merge the files listed in the `KUBECONFIG` environment variable
[m9] (concepts/configuration/organize-cluster-access-kubeconfig.md) For an example of setting the `KUBECONFIG` environment variable, see
[m10] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) - Unset the `KUBECONFIG` environment variable using:
[m11] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) Or set it to the default `KUBECONFIG` location:
[m12] (tasks/access-application-cluster/configure-access-multiple-clusters.md) See whether you have an environment variable named `KUBECONFIG`.
[m13] (tasks/access-application-cluster/configure-access-multiple-clusters.md) current value of your `KUBECONFIG` environment variable, so you can restore it later.
[m14] (tasks/access-application-cluster/configure-access-multiple-clusters.md) The `KUBECONFIG` environment variable is a list of paths to configuration files.
[m15] (tasks/access-application-cluster/configure-access-multiple-clusters.md) a `KUBECONFIG` environment variable, familiarize yourself with the configuration files
[m16] (tasks/access-application-cluster/configure-access-multiple-clusters.md) Temporarily append two paths to your `KUBECONFIG` environment variable.
[m17] (tasks/access-application-cluster/configure-access-multiple-clusters.md) The output shows merged information from all the files listed in your `KUBECONFIG`
[m18] (tasks/access-application-cluster/configure-access-multiple-clusters.md) `KUBECONFIG` environment variable, append it to your `KUBECONFIG` environment variable now.
[m19] (tasks/access-application-cluster/configure-access-multiple-clusters.md) in your `KUBECONFIG` environment variable.
[m20] (tasks/access-application-cluster/configure-access-multiple-clusters.md) Return your `KUBECONFIG` environment variable to its original value.

### candidate_id: 9dd5fcad34d9ae7f

Term: `KubeletConfiguration`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) Graceful Node Shutdown feature is configured with two [`KubeletConfiguration`]() options:
[m2] (reference/setup-tools/kubeadm/implementation-details.md) The kubelet configuration can be changed by passing a `KubeletConfiguration` object to `kubeadm init` or `kubeadm join` by using
[m3] (reference/setup-tools/kubeadm/implementation-details.md) The `KubeletConfiguration` object can be separated from other objects such
[m4] (setup/production-environment/tools/kubeadm/kubelet-integration.md) of your kubelets manually, but kubeadm now provides a `KubeletConfiguration` API type for [managing your
[m5] (setup/production-environment/tools/kubeadm/kubelet-integration.md) It is possible to configure the kubelet that kubeadm will start if a custom `KubeletConfiguration`
[m6] (tasks/administer-cluster/kubelet-config-file.md) is defined by the `KubeletConfiguration` struct
[m7] (tasks/administer-cluster/kubelet-config-file.md) defaults for the `KubeletConfiguration` version apply.
[m8] (tasks/administer-cluster/reconfigure-kubelet.md) fields is available in the inline `KubeletConfiguration`

### candidate_id: 8a45f77304f602c0

Term: `LimitRange`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/access-authn-authz/admission-controllers.md) enumerated in the `LimitRange` object in a `Namespace`.
[m2] (reference/access-authn-authz/admission-controllers.md) If you are using `LimitRange` objects in
[m3] (tasks/administer-cluster/limit-storage-consumption.md) Adding a `LimitRange` to a namespace enforces storage request sizes to a minimum and maximum.
[m4] (tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md) When creating a `LimitRange` object, you can specify limits on huge-pages

### candidate_id: 54b0728e0b533d74

Term: `LimitRanger`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/limit-range.md) - The `LimitRanger` admission controller enforces defaults and limits for all Pods and Containers that do not set compute resource requirements and tracks usage to ensure it does not exceed resource minimum, maximum and ratio defined in any LimitRange present in the namespace.
[m2] (concepts/policy/resource-quotas.md) the `LimitRanger` admission controller to force defaults for pods that make no compute resource requirements.
[m3] (reference/access-authn-authz/admission-controllers.md) For example, the following command line enables the `NamespaceLifecycle` and the `LimitRanger`
[m4] (reference/setup-tools/kubeadm/implementation-details.md) - [`LimitRanger`]() and [`ResourceQuota`]() to enforce limits on namespaces

### candidate_id: 4e171b177d390230

Term: `LoadBalancer`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/proxies.md) - are created automatically when the Kubernetes service has type `LoadBalancer`
[m2] (concepts/overview/working-with-objects/object-management.md) Services of type `LoadBalancer`, for example, have their `externalIPs` field updated
[m3] (concepts/policy/resource-quotas.md) | `services.loadbalancers` | The total number of Services of type `LoadBalancer` that can exist in the namespace.
[m4] (concepts/services-networking/connect-applications-service.md) Let's now recreate the Service to use a cloud load balancer, just change the `Type` of `my-nginx` Service from `NodePort` to `LoadBalancer`:
[m5] (concepts/services-networking/connect-applications-service.md) Note that on AWS, type `LoadBalancer` creates an ELB, which uses a (long)
[m6] (concepts/services-networking/dual-stack.md) * Set the `.spec.type` field to `LoadBalancer`
[m7] (concepts/services-networking/dual-stack.md) To use a dual-stack `LoadBalancer` type Service, your cloud provider must support IPv4 and IPv6 load balancers.
[m8] (concepts/services-networking/network-policies.md) the NetworkPolicy acts on may be the IP of a `LoadBalancer` or of the Pod's node, etc.
[m9] (concepts/services-networking/service.md) * [`LoadBalancer`](): Exposes the Service externally using a cloud
[m10] (concepts/services-networking/service.md) field to `LoadBalancer` provisions a load balancer for your Service.
[m11] (concepts/services-networking/service.md) annotations to a `LoadBalancer` service:
[m12] (concepts/services-networking/service.md) not need to allocate a `NodePort` to make `LoadBalancer` work, but AWS does)
[m13] (tasks/access-application-cluster/access-cluster.md) - Use a service with type `NodePort` or `LoadBalancer` to make the service reachable outside
[m14] (tasks/access-application-cluster/access-cluster.md) - are created automatically when the Kubernetes service has type `LoadBalancer`
[m15] (tasks/administer-cluster/access-cluster-services.md) - Use a service with type `NodePort` or `LoadBalancer` to make the service reachable outside
[m16] (tasks/manage-kubernetes-objects/imperative-config.md) by the cluster, such as Services of type `LoadBalancer`, where
[m17] (tasks/network/validate-dual-stack.md) If the cloud provider supports the provisioning of IPv6 enabled external load balancers, create the following Service with `PreferDualStack` in `.spec.ipFamilyPolicy`, `IPv6` as the first element of the `.spec.ipFamilies` array and the `type` field set to `LoadBalancer`.
[m18] (tutorials/hello-minikube.md) the `LoadBalancer` type makes the Service accessible through the `minikube service`
[m19] (tutorials/stateless-application/guestbook.md) If you deployed the `frontend-service.yaml` manifest with type: `LoadBalancer` you need to find the IP address to view your Guestbook.

### candidate_id: 16ac855819bbe89a

Term: `LoadBalancer Ingress`  
Kind: inline_code/other

Sentences:

[m1] (tasks/access-application-cluster/create-external-load-balancer.md) The IP address is listed next to `LoadBalancer Ingress`.
[m2] (tasks/configure-pod-container/translate-compose-kubernetes.md) If you're using a cloud provider, your IP will be listed next to `LoadBalancer Ingress`.
[m3] (tutorials/stateless-application/expose-external-ip-address.md) Make a note of the external IP address (`LoadBalancer Ingress`) exposed by
[m4] (tutorials/stateless-application/expose-external-ip-address.md) Use the external IP address (`LoadBalancer Ingress`) to access the Hello
[m5] (tutorials/stateless-application/expose-external-ip-address.md) where `<external-ip>` is the external IP address (`LoadBalancer Ingress`)

### candidate_id: ca1ca295e97806d1

Term: `MutatingWebhookConfiguration`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/access-authn-authz/admission-controllers.md) `MutatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) To register admission webhooks, create `MutatingWebhookConfiguration` or `ValidatingWebhookConfiguration` API objects.
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) The name of a `MutatingWebhookConfiguration` or a `ValidatingWebhookConfiguration` object must be a valid
[m4] (setup/release/version-skew-policy.md) * `ValidatingWebhookConfiguration` and `MutatingWebhookConfiguration` objects are updated to include any new versions of REST resources added in ** ** (or use the [`matchPolicy: Equivalent` option]() available in v1.15+)

### candidate_id: faa40a493f82c99d

Term: `NAME`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) * `NAME` lists the names of the Deployments in the namespace.
[m2] (concepts/workloads/controllers/deployment.md) * `NAME` lists the names of the ReplicaSets in the namespace.
[m3] (reference/kubectl/overview.md) where `command`, `TYPE`, `NAME`, and `flags` are:
[m4] (reference/kubectl/overview.md) * `NAME`: Specifies the name of the resource.
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) Notice the `NAME`, `SPEC`, `REPLICAS`, and `AGE` columns in the output:
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) The `NAME` column is implicit and does not need to be defined in the CustomResourceDefinition.
[m7] (tasks/inject-data-application/define-environment-variable-container.md) `NAME` environment variables are set to `Warm greetings to`, `The Most

### candidate_id: 9ec5ea8b5f49c16e

Term: `Never`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) Once a pod reaches completion (has a `restartPolicy` of `Never` or `OnFailure` and is in the `Succeeded` or `Failed` pod phase, or has been deleted and all containers have a terminated state) the series is no longer reported since the scheduler is now free to schedule other pods to run.
[m2] (concepts/configuration/pod-priority-preemption.md) If `PreemptionPolicy` is set to `Never`,
[m3] (concepts/containers/images.md) However, if the `imagePullPolicy` property of the container is set to `IfNotPresent` or `Never`,
[m4] (concepts/workloads/controllers/job.md) Only a [`RestartPolicy`]() equal to `Never` or `OnFailure` is allowed.
[m5] (concepts/workloads/controllers/job.md) for pods with `RestartPolicy` equal to `OnFailure` or `Never`.
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) `reinvocationPolicy` may be set to `Never` or `IfNeeded`.
[m7] (reference/access-authn-authz/extensible-admission-controllers.md) It defaults to `Never`.
[m8] (reference/access-authn-authz/extensible-admission-controllers.md) * `Never`: the webhook must not be called more than once in a single admission evaluation
[m9] (tasks/configure-pod-container/translate-compose-kubernetes.md) | `no` | Pod | `Never` |

### candidate_id: fb6f21b768fd2106

Term: `NoSchedule`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/scheduling-eviction/taint-and-toleration.md) The taint has key `key1`, value `value1`, and taint effect `NoSchedule`.
[m2] (concepts/scheduling-eviction/taint-and-toleration.md) The above example used `effect` of `NoSchedule`.
[m3] (concepts/scheduling-eviction/taint-and-toleration.md) This is a "preference" or "soft" version of `NoSchedule` -- the system will *try* to avoid placing a
[m4] (concepts/scheduling-eviction/taint-and-toleration.md) * if there is at least one un-ignored taint with effect `NoSchedule` then Kubernetes will not schedule
[m5] (concepts/scheduling-eviction/taint-and-toleration.md) * if there is no un-ignored taint with effect `NoSchedule` but there is at least one un-ignored taint with
[m6] (concepts/scheduling-eviction/taint-and-toleration.md) Node conditions with `NoSchedule` effect.
[m7] (concepts/scheduling-eviction/taint-and-toleration.md) The DaemonSet controller automatically adds the following `NoSchedule`
[m8] (reference/access-authn-authz/admission-controllers.md) This admission controller taints newly created Nodes as `NotReady` and `NoSchedule`.
[m9] (tasks/administer-cluster/running-cloud-controller.md) * kubelets specifying `--cloud-provider=external` will add a taint `node.cloudprovider.kubernetes.io/uninitialized` with an effect `NoSchedule` during initialization.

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

### candidate_id: 200d543922eb2858

Term: `NodeAffinity`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) To do so, add an `addedAffinity` to the args of the [`NodeAffinity` plugin]()
[m2] (concepts/workloads/controllers/daemonset.md) scheduler instead of the DaemonSet controller, by adding the `NodeAffinity` term
[m3] (reference/scheduling/config.md) - `NodeAffinity`: Implements

### candidate_id: 92d08626c7f80012

Term: `NodePort`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/resource-quotas.md) | `services.nodeports` | The total number of Services of type `NodePort` that can exist in the namespace.
[m2] (concepts/services-networking/connect-applications-service.md) The Service created in the last section already used `NodePort`,
[m3] (concepts/services-networking/connect-applications-service.md) Let's now recreate the Service to use a cloud load balancer, just change the `Type` of `my-nginx` Service from `NodePort` to `LoadBalancer`:
[m4] (concepts/services-networking/service-topology.md) By default, traffic sent to a `ClusterIP` or `NodePort` Service may be routed to
[m5] (concepts/services-networking/service.md) * [`NodePort`](): Exposes the Service on each Node's IP at a static port
[m6] (concepts/services-networking/service.md) (the `NodePort`).
[m7] (concepts/services-networking/service.md) A `ClusterIP` Service, to which the `NodePort` Service
[m8] (concepts/services-networking/service.md) You'll be able to contact the `NodePort` Service,
[m9] (concepts/services-networking/service.md) `NodePort` and `ClusterIP` Services, to which the external
[m10] (concepts/services-networking/service.md) If you set the `type` field to `NodePort`, the Kubernetes control plane
[m11] (concepts/services-networking/service.md) not need to allocate a `NodePort` to make `LoadBalancer` work, but AWS does)
[m12] (tasks/access-application-cluster/access-cluster.md) - Use a service with type `NodePort` or `LoadBalancer` to make the service reachable outside
[m13] (tasks/administer-cluster/access-cluster-services.md) - Use a service with type `NodePort` or `LoadBalancer` to make the service reachable outside
[m14] (tutorials/services/source-ip.md) You can test this by creating a `NodePort` Service:
[m15] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) Minikube can only expose Services through `NodePort`.
[m16] (tutorials/stateless-application/expose-external-ip-address.md) Also note the value of `Port` and `NodePort`.
[m17] (tutorials/stateless-application/expose-external-ip-address.md) is 8080 and the `NodePort` is 32377.
[m18] (tutorials/stateless-application/guestbook.md) Minikube can only expose Services through `NodePort`.

### candidate_id: 78f77b1fc7ce1c2d

Term: `NodeRestriction`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) The `NodeRestriction` admission plugin prevents kubelets from setting or modifying labels with a `node-restriction.kubernetes.io/` prefix.
[m2] (reference/access-authn-authz/admission-controllers.md) In Kubernetes 1.13+, the `NodeRestriction` admission plugin prevents kubelets from deleting their `Node` API object,
[m3] (reference/access-authn-authz/admission-controllers.md) Use of any other labels under the `kubernetes.io` or `k8s.io` prefixes by kubelets is reserved, and may be disallowed or allowed by the `NodeRestriction` admission plugin in the future.
[m4] (reference/access-authn-authz/node.md) * nodes and node status (enable the `NodeRestriction` admission plugin to limit a kubelet to modify its own node)
[m5] (reference/access-authn-authz/node.md) * pods and pod status (enable the `NodeRestriction` admission plugin to limit a kubelet to modify pods bound to itself)
[m6] (reference/access-authn-authz/node.md) The `NodeRestriction` admission plugin would ignore requests from these kubelets,
[m7] (reference/access-authn-authz/node.md) If a cluster admin wishes to start using the `Node` authorizer and `NodeRestriction` admission plugin
[m8] (reference/access-authn-authz/node.md) Enable the `Node` authorization mode (`--authorization-mode=Node,RBAC`) and the `NodeRestriction` admission plugin
[m9] (reference/setup-tools/kubeadm/implementation-details.md) - [`NodeRestriction`]() to limit what a kubelet can modify

### candidate_id: a8efde2522cf8302

Term: `None`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/overview.md) - Use [headless Services]() (which have a `ClusterIP` of `None`) for easy service discovery when you don't need `kube-proxy` load balancing.
[m2] (concepts/services-networking/dns-pod-service.md) - "`None`": It allows a Pod to ignore DNS settings from the Kubernetes
[m3] (concepts/services-networking/dns-pod-service.md) However, when a Pod's `dnsPolicy` is set to "`None`", the `dnsConfig` field has
[m4] (concepts/services-networking/dns-pod-service.md) is set to "`None`", the list must contain at least one IP address, otherwise
[m5] (concepts/services-networking/dns-pod-service.md) The availability of Pod DNS Config and DNS Policy "`None`" is shown as below.
[m6] (concepts/services-networking/dual-stack.md) …he first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager) even though `.spec.ClusterIP` is set to `None`.…
[m7] (concepts/storage/volumes.md) * `None` - This volume mount will not receive any subsequent mounts
[m8] (reference/access-authn-authz/extensible-admission-controllers.md) * `None`: calling the webhook will have no side effects.
[m9] (reference/access-authn-authz/extensible-admission-controllers.md) * In `admissionregistration.k8s.io/v1beta1`, `sideEffects` may be set to `Unknown`, `None`, `Some`, or `NoneOnDryRun`, and defaults to `Unknown`.
[m10] (reference/access-authn-authz/extensible-admission-controllers.md) * In `admissionregistration.k8s.io/v1`, `sideEffects` must be set to `None` or `NoneOnDryRun`.
[m11] (reference/access-authn-authz/extensible-admission-controllers.md) be set to `None` if a webhook doesn't have any side effect.
[m12] (tasks/debug-application-cluster/audit.md) - `None` - don't log events that match this rule.
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) If there are no schema changes, the default `None`
[m14] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) The `None` conversion example can be extended to use the conversion webhook by modifying `conversion`

### candidate_id: 5ac0ff151dc2aa05

Term: `OnDelete`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/controllers/statefulset.md) The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior.
[m2] (concepts/workloads/controllers/statefulset.md) `.spec.updateStrategy.type` is set to `OnDelete`, the StatefulSet controller will not automatically
[m3] (tasks/manage-daemon/update-daemon-set.md) * OnDelete: With `OnDelete` update strategy, after you update a DaemonSet template, new
[m4] (tutorials/stateful-application/basic-stateful-set.md) `OnDelete`.
[m5] (tutorials/stateful-application/basic-stateful-set.md) The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior,
[m6] (tutorials/stateful-application/basic-stateful-set.md) `.spec.template.updateStrategy.type` to `OnDelete`.

### candidate_id: 9585e80300b6d4ed

Term: `OnFailure`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) Once a pod reaches completion (has a `restartPolicy` of `Never` or `OnFailure` and is in the `Succeeded` or `Failed` pod phase, or has been deleted and all containers have a terminated state) the series is no longer reported since the scheduler is now free to schedule other pods to run.
[m2] (concepts/workloads/controllers/job.md) Only a [`RestartPolicy`]() equal to `Never` or `OnFailure` is allowed.
[m3] (concepts/workloads/controllers/job.md) for pods with `RestartPolicy` equal to `OnFailure` or `Never`.
[m4] (tasks/configure-pod-container/translate-compose-kubernetes.md) | `on-failure` | Pod | `OnFailure` |

### candidate_id: 6b5f3f6ccbeccf0f

Term: `PATCH`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) submit a `PATCH` HTTP request to the API server to specify the available
[m2] (concepts/workloads/pods/pod-lifecycle.md) the `PATCH` action.
[m3] (reference/using-api/api-concepts.md) The modifying verbs (`POST`, `PUT`, `PATCH`, and `DELETE`) can accept requests in a _dry run_ mode.
[m4] (reference/using-api/api-concepts.md) Admission controllers are run to check that the request is valid, mutating controllers mutate the request, merge is performed on `PATCH`, fields are defaulted, and schema validation occurs.
[m5] (reference/using-api/api-concepts.md) For example, to run a dry-run `PATCH` for Deployments, you must have the
[m6] (reference/using-api/api-concepts.md) `PATCH` permission for Deployments, as in the example of the RBAC rule below.
[m7] (reference/using-api/server-side-apply.md) `POST`, `PUT`, or non-apply `PATCH`, or by including the field in a config sent
[m8] (reference/using-api/server-side-apply.md) The two operation types considered by this feature are `Apply` (`PATCH` with
[m9] (reference/using-api/server-side-apply.md) With the Server Side Apply feature enabled, the `PATCH` endpoint accepts the
[m10] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `PUT`/`POST`/`PATCH` requests to the custom resource ignore changes to the status stanza.
[m11] (tasks/manage-kubernetes-objects/declarative-config.md) it requires granting `PATCH`, `CREATE`, and `UPDATE` permissions.

### candidate_id: 9a031f2d03d0ea0d

Term: `PATH`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) must be in your `PATH` environment variable.
[m2] (contribute/generate-ref-docs/prerequisites-ref-docs.md) - Your `PATH` environment variable must include the required build tools, such as the `Go` binary and `python`.
[m3] (tasks/extend-kubectl/kubectl-plugins.md) To install a plugin, simply move its executable file to anywhere on your `PATH`.
[m4] (tasks/extend-kubectl/kubectl-plugins.md) `kubectl` provides a command `kubectl plugin list` that searches your `PATH` for valid plugin executables.
[m5] (tasks/extend-kubectl/kubectl-plugins.md) Executing this command causes a traversal of all files in your `PATH`.
[m6] (tasks/extend-kubectl/kubectl-plugins.md) Any files that are executable, and begin with `kubectl-` will show up *in the order in which they are present in your `PATH`* in this command's output.
[m7] (tasks/extend-kubectl/kubectl-plugins.md) `kubectl-foo`, and live somewhere in your `PATH`.
[m8] (tasks/extend-kubectl/kubectl-plugins.md) and place it anywhere in your `PATH`:
[m9] (tasks/extend-kubectl/kubectl-plugins.md) It is possible to have multiple plugins with the same filename in different locations throughout your `PATH`.
[m10] (tasks/extend-kubectl/kubectl-plugins.md) For example, given a `PATH` with the following value: `PATH=/usr/local/bin/plugins:/usr/local/bin/moreplugins`, a copy of plugin `kubectl-foo` could exist in `/usr/local/bin/plugins` and `/usr/local/bin/moreplugins`,
[m11] (tasks/extend-kubectl/kubectl-plugins.md) Instead, the executable that appears first in your `PATH`, `/usr/local/bin/plugins/kubectl-foo`, will always be found and executed first by the `kubectl` plugin mechanism.
[m12] (tasks/extend-kubectl/kubectl-plugins.md) A way to resolve this issue is to ensure that the location of the plugin that you wish to use with `kubectl` always comes first in your `PATH`.
[m13] (tasks/extend-kubectl/kubectl-plugins.md) For example, if you want to always use `/usr/local/bin/moreplugins/kubectl-foo` anytime that the `kubectl` command `kubectl foo` was invoked, change the value of your `PATH` to be `/usr/local/bin/moreplugins:/usr/local/bin/plugins`.
[m14] (tasks/extend-kubectl/kubectl-plugins.md) Given two plugins present in a user's `PATH`: `kubectl-foo-bar` and `kubectl-foo-bar-baz`, the `kubectl` plugin mechanism will always choose the longest possible plugin name for a given user command.
[m15] (tasks/extend-kubectl/kubectl-plugins.md) in the user's `PATH`.

### candidate_id: e4093a80c35c8269

Term: `POST`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/services-networking/service.md) REST objects, you can `POST` a Service definition to the API server to create
[m2] (reference/using-api/api-concepts.md) The Kubernetes API implements standard HTTP content type negotiation: passing an `Accept` header with a `GET` call will request that the server return objects in the provided content type, while sending an object in Protobuf to the server for a `PUT` or `POST` call takes the `Content-Type` header.
[m3] (reference/using-api/api-concepts.md) The modifying verbs (`POST`, `PUT`, `PATCH`, and `DELETE`) can accept requests in a _dry run_ mode.
[m4] (reference/using-api/server-side-apply.md) `POST`, `PUT`, or non-apply `PATCH`, or by including the field in a config sent
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `PUT`/`POST`/`PATCH` requests to the custom resource ignore changes to the status stanza.

### candidate_id: 5abb522dd415d223

Term: `PUT`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/using-api/api-concepts.md) The Kubernetes API implements standard HTTP content type negotiation: passing an `Accept` header with a `GET` call will request that the server return objects in the provided content type, while sending an object in Protobuf to the server for a `PUT` or `POST` call takes the `Content-Type` header.
[m2] (reference/using-api/api-concepts.md) The modifying verbs (`POST`, `PUT`, `PATCH`, and `DELETE`) can accept requests in a _dry run_ mode.
[m3] (reference/using-api/server-side-apply.md) `POST`, `PUT`, or non-apply `PATCH`, or by including the field in a config sent
[m4] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `PUT` requests to the `/status` subresource take a custom resource object and ignore changes to anything except the status stanza.
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `PUT` requests to the `/status` subresource only validate the status stanza of the custom resource.
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `PUT`/`POST`/`PATCH` requests to the custom resource ignore changes to the status stanza.
[m7] (tasks/job/parallel-processing-expansion.md) use HTTP to `PUT` the rendered frame data to a URL, using a different URL for each

