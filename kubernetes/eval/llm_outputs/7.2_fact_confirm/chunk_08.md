# 7.2 input chunk_08 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: f01629656ca752b9

Term: `leases`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) or `leases` coming from the `system:kube-controller-manager` or
[m2] (reference/kubectl/overview.md) | `leases` | | coordination.k8s.io | true | Lease |
[m3] (tasks/extend-kubernetes/configure-multiple-schedulers.md) Add your scheduler name to the resourceNames of the rule applied for `endpoints` and `leases` resources, as in the following example:

### candidate_id: 85b63c5b899ed5a9

Term: `limit`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) However, a container is not allowed to use more than its resource `limit`.
[m2] (reference/using-api/api-concepts.md) To retrieve a single list in chunks, two new parameters `limit` and `continue` are supported on collection requests and a new field `continue` is returned from all list operations in the list `metadata` field.
[m3] (reference/using-api/api-concepts.md) A client should specify the maximum results they wish to receive in each chunk with `limit` and the server will return up to `limit` resources in the result and include a `continue` value if there are more resources in the collection.
[m4] (reference/using-api/api-concepts.md) In this case, the client will need to start from the beginning or omit the `limit` parameter.
[m5] (reference/using-api/api-concepts.md) - When using `resourceVersionMatch=Exact` and `limit` is unset, clients must
[m6] (reference/using-api/api-concepts.md) example, the client might fall back to a request with `limit` set.
[m7] (tasks/administer-cluster/cpu-management-policies.md) CPU `limit` specified in the pod spec.

### candidate_id: 42dbb41f3ab9a3ab

Term: `limits`  
Kind: inline_code/other

Sentences:

[m1] (concepts/policy/resource-quotas.md) and `limits` for the same extended resource in a quota.
[m2] (reference/kubectl/overview.md) | `limitranges` | `limits` | | true | LimitRange |
[m3] (tasks/administer-cluster/cpu-management-policies.md) `limits` are specified.
[m4] (tasks/administer-cluster/cpu-management-policies.md) equal `limits` and the `cpu` quantity is not specified.
[m5] (tasks/administer-cluster/cpu-management-policies.md) equal `limits`.
[m6] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m7] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m8] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because only `limits` are specified
[m9] (tasks/administer-cluster/cpu-management-policies.md) and `requests` are set equal to `limits` when not explicitly specified.
[m10] (tasks/administer-cluster/topology-manager.md) `limits` are specified.
[m11] (tasks/administer-cluster/topology-manager.md) This pod with integer CPU request runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m12] (tasks/administer-cluster/topology-manager.md) This pod with sharing CPU request runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m13] (tasks/manage-gpus/scheduling-gpus.md) - GPUs are only supposed to be specified in the `limits` section, which means:
[m14] (tasks/manage-gpus/scheduling-gpus.md) * You can specify GPU `limits` without specifying `requests` because
[m15] (tasks/manage-gpus/scheduling-gpus.md) * You can specify GPU in both `limits` and `requests` but these two values
[m16] (tasks/manage-gpus/scheduling-gpus.md) * You cannot specify GPU `requests` without specifying `limits`.

### candidate_id: 363accabb0ca7d3d

Term: `list`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/secret.md) For these reasons `watch` and `list` requests for secrets within a namespace are
[m2] (concepts/configuration/secret.md) `watch` and `list` all secrets in a cluster should be reserved for only the most
[m3] (reference/access-authn-authz/authorization.md) * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests.
[m4] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `create`, `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m5] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m6] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m7] (reference/access-authn-authz/rbac.md) * Create a Role named "pod-reader" that allows users to perform `get`, `watch` and `list` on pods:
[m8] (reference/access-authn-authz/rbac.md) * Create a ClusterRole named "pod-reader" that allows user to perform `get`, `watch` and `list` on pods:

### candidate_id: e08ba856bcc55b65

Term: `livenessProbe`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/workloads/pods/ephemeral-containers.md) `livenessProbe`, `readinessProbe` are disallowed.
[m2] (concepts/workloads/pods/init-containers.md) Also, init containers do not support `lifecycle`, `livenessProbe`, `readinessProbe`, or
[m3] (concepts/workloads/pods/init-containers.md) Use `activeDeadlineSeconds` on the Pod and `livenessProbe` on the container to
[m4] (concepts/workloads/pods/pod-lifecycle.md) * `livenessProbe`: Indicates whether the container is running.
[m5] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) is that you use the `readinessProbe` field instead of the `livenessProbe` field.

### candidate_id: d5a3038ad4cf39ce

Term: `localhost`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/networking.md) Pods and `localhost` communications.
[m2] (concepts/cluster-administration/networking.md) `localhost`.
[m3] (concepts/configuration/configmap.md) Locally, you set that variable to `localhost`.
[m4] (concepts/policy/pod-security-policy.md) `localhost` listener), requests would bypass authentication and authorization modules;
[m5] (concepts/security/controlling-access.md) `localhost` port:
[m6] (concepts/services-networking/add-entries-to-pod-etc-hosts-with-host-aliases.md) `localhost` and its own hostname.
[m7] (concepts/workloads/pods/_index.md) can communicate with one another using `localhost`.
[m8] (concepts/workloads/pods/_index.md) can find each other via `localhost`.
[m9] (reference/access-authn-authz/extensible-admission-controllers.md) Please note that using `localhost` or `127.0.0.1` as a `host` is
[m10] (setup/best-practices/certificates.md) | kube-etcd | etcd-ca | | server, client | `localhost`, `127.0.0.1` |
[m11] (setup/best-practices/certificates.md) | kube-etcd-peer | etcd-ca | | server, client | `<hostname>`, `<Host_IP>`, `localhost`, `127.0.0.1` |
[m12] (tasks/administer-cluster/access-cluster-api.md) to the API and expose it on the `localhost` interface of the Pod, so that other containers
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Please note that using `localhost` or `127.0.0.1` as a `host` is

### candidate_id: a7374d563e4e816e

Term: `log`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/rbac.md) In this case, `pods` is the namespaced resource for Pod resources, and `log` is a
[m2] (reference/access-authn-authz/rbac.md) also access the `log` subresource for each of those Pods, you write:
[m3] (tasks/administer-cluster/dns-debugging-resolution.md) You can verify if queries are being received by CoreDNS by adding the `log` plugin to the CoreDNS configuration (aka Corefile).
[m4] (tasks/administer-cluster/dns-debugging-resolution.md) Then add `log` in the Corefile section per the example below:
[m5] (tasks/debug-application-cluster/audit.md) To get the same flag for log backend, replace `webhook` with `log` in the flag
[m6] (tasks/debug-application-cluster/audit.md) By default, batching is enabled in `webhook` and disabled in `log`.
[m7] (tasks/debug-application-cluster/audit.md) throttling is enabled in `webhook` and disabled in `log`.
[m8] (tasks/debug-application-cluster/audit.md) By default truncate is disabled in both `webhook` and `log`, a cluster administrator should set
[m9] (tasks/debug-application-cluster/monitor-node-health.md) The `log`
[m10] (tutorials/stateless-application/guestbook-logs-metrics-with-elk.md) The redis module has the ability to collect the `log` stream from the container by using the docker input type (reading the file on the Kubernetes node associated with the STDOUT stream from this Redis container).

### candidate_id: d6f207128d5803cf

Term: `logs`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/overview.md) `logs` | `kubectl logs POD [-c CONTAINER] [--follow] [flags]` | Print the logs for a container in a pod.
[m2] (tasks/debug-application-cluster/crictl.md) `logs` | `logs` | Fetch the logs of a container | `--details`
[m3] (tasks/manage-kubernetes-objects/imperative-command.md) - `logs`: Prints the stdout and stderr for a container running in a Pod.

### candidate_id: 901b592f202c6d06

Term: `matchExpressions`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value".
[m2] (concepts/overview/working-with-objects/labels.md) `matchExpressions` is a list of pod selector requirements.
[m3] (concepts/overview/working-with-objects/labels.md) All of the requirements, from both `matchLabels` and `matchExpressions` are ANDed together -- they must all be satisfied in order to match.
[m4] (concepts/scheduling-eviction/assign-pod-node.md) If you specify multiple `matchExpressions` associated with `nodeSelectorTerms`, then the pod can be scheduled onto a node **only if all** `matchExpressions` is satisfied.
[m5] (concepts/scheduling-eviction/assign-pod-node.md) All `matchExpressions` associated with `requiredDuringSchedulingIgnoredDuringExecution` affinity and anti-affinity
[m6] (concepts/storage/persistent-volumes.md) * `matchExpressions` - a list of requirements made by specifying key, list of values, and operator that relates the key and values.
[m7] (concepts/storage/persistent-volumes.md) All of the requirements, from both `matchLabels` and `matchExpressions`, are ANDed together – they must all be satisfied in order to match.
[m8] (concepts/workloads/controllers/daemonset.md) * `matchExpressions` - allows to build more sophisticated selectors by specifying key,
[m9] (concepts/workloads/controllers/deployment.md) A single {key,value} in the `matchLabels` map is equivalent to an element of `matchExpressions`,
[m10] (concepts/workloads/controllers/deployment.md) All of the requirements, from both `matchLabels` and `matchExpressions`, must be satisfied in order to match.

### candidate_id: f0598103e4eb1be4

Term: `matchLabels`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) `matchLabels` is a map of `{key,value}` pairs.
[m2] (concepts/overview/working-with-objects/labels.md) A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value".
[m3] (concepts/overview/working-with-objects/labels.md) All of the requirements, from both `matchLabels` and `matchExpressions` are ANDed together -- they must all be satisfied in order to match.
[m4] (concepts/storage/persistent-volumes.md) * `matchLabels` - the volume must have a label with this value
[m5] (concepts/storage/persistent-volumes.md) All of the requirements, from both `matchLabels` and `matchExpressions`, are ANDed together – they must all be satisfied in order to match.
[m6] (concepts/workloads/controllers/daemonset.md) * `matchLabels` - works the same as the `.spec.selector` of a [ReplicationController]().
[m7] (concepts/workloads/controllers/deployment.md) A single {key,value} in the `matchLabels` map is equivalent to an element of `matchExpressions`,
[m8] (concepts/workloads/controllers/deployment.md) All of the requirements, from both `matchLabels` and `matchExpressions`, must be satisfied in order to match.

### candidate_id: 904292134752bf09

Term: `memory`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) For example, if you set a `memory` request of 256 MiB for a container, and that container is in
[m2] (concepts/configuration/manage-resources-containers.md) If you set a `memory` limit of 4GiB for that Container, the kubelet (and
[m3] (concepts/configuration/manage-resources-containers.md) This is different from the `memory` and `cpu` resources.
[m4] (concepts/configuration/manage-resources-containers.md) Limits and requests for `memory` are measured in bytes.
[m5] (concepts/policy/limit-range.md) - If a LimitRange is activated in a namespace for compute resources like `cpu` and `memory`, users must specify
[m6] (concepts/policy/resource-quotas.md) - If quota is enabled in a namespace for compute resources like `cpu` and `memory`, users must specify
[m7] (concepts/policy/resource-quotas.md) | `memory` | Same as `requests.memory` |
[m8] (concepts/policy/resource-quotas.md) * `memory`
[m9] (concepts/policy/resource-quotas.md) * `memory`
[m10] (tasks/administer-cluster/reserve-compute-resources.md) `CPU`, `memory` and `ephemeral-storage` are supported as of now.
[m11] (tasks/administer-cluster/reserve-compute-resources.md) In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
[m12] (tasks/administer-cluster/reserve-compute-resources.md) `system-reserved` should reserve `memory` for the
[m13] (tasks/administer-cluster/reserve-compute-resources.md) In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
[m14] (tasks/administer-cluster/reserve-compute-resources.md) supported for `memory` and `ephemeral-storage` only.
[m15] (tasks/administer-cluster/reserve-compute-resources.md) * Node has `32Gi` of `memory`, `16 CPUs` and `100Gi` of `Storage`
[m16] (tasks/manage-gpus/scheduling-gpus.md) `<vendor>.com/gpu` just like you request `cpu` or `memory`.
[m17] (tasks/manage-hugepages/scheduling-hugepages.md) to other compute resources like `cpu` or `memory` using the `hugepages-<size>`
[m18] (tasks/run-application/horizontal-pod-autoscale.md) When defining the pod specification the resource requests like `cpu` and `memory` should

### candidate_id: da314cf22ab11f03

Term: `metadata`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/kubernetes-objects.md) * `metadata` - Data that helps uniquely identify the object, including a `name` string, `UID`, and optional `namespace`
[m2] (concepts/services-networking/ingress.md) As with all other Kubernetes resources, an Ingress needs `apiVersion`, `kind`, and `metadata` fields.
[m3] (concepts/services-networking/network-policies.md) needs `apiVersion`, `kind`, and `metadata` fields.
[m4] (concepts/workloads/controllers/daemonset.md) As with all other Kubernetes config, a DaemonSet needs `apiVersion`, `kind`, and `metadata` fields.
[m5] (concepts/workloads/controllers/job.md) As with all other Kubernetes config, a Job needs `apiVersion`, `kind`, and `metadata` fields.
[m6] (concepts/workloads/controllers/replicaset.md) As with all other Kubernetes API objects, a ReplicaSet needs the `apiVersion`, `kind`, and `metadata` fields.
[m7] (concepts/workloads/controllers/replicationcontroller.md) As with all other Kubernetes config, a ReplicationController needs `apiVersion`, `kind`, and `metadata` fields.
[m8] (reference/using-api/api-concepts.md) To retrieve a single list in chunks, two new parameters `limit` and `continue` are supported on collection requests and a new field `continue` is returned from all list operations in the list `metadata` field.
[m9] (reference/using-api/server-side-apply.md) [`metadata`]().
[m10] (tasks/configure-pod-container/configure-gmsa.md) Convert the credspec file from JSON to YAML format and apply the necessary header fields `apiVersion`, `kind`, `metadata` and `credspec` to make it a GMSACredentialSpec custom resource that can be configured in Kubernetes.
[m11] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) A conversion webhook must not mutate anything inside of `metadata` of the converted object
[m12] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) fields `apiVersion`, `kind` and `metadata`, which the API server validates
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) if `metadata` is specified, then only restrictions on `metadata.name` and `metadata.generateName` are allowed.
[m14] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) With `x-kubernetes-embedded-resource: true`, the `apiVersion`, `kind` and `metadata` are implicitly specified and validated.
[m15] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) Default values must be pruned (with the exception of defaults for `metadata` fields) and must validate against a provided schema.
[m16] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) Default values for `metadata` fields of `x-kubernetes-embedded-resources: true` nodes (or parts of a default value covering `metadata`) are not pruned during CustomResourceDefinition creation, but through the pruning step during handling of requests.
[m17] (tasks/job/automated-tasks-with-cron-jobs.md) As with all other Kubernetes configs, a cron job needs `apiVersion`, `kind`, and `metadata` fields.
[m18] (tasks/manage-kubernetes-objects/declarative-config.md) `annotations`,`spec` and `metadata` are all maps.
[m19] (tasks/manage-kubernetes-objects/imperative-config.md) If configuration file has specified the `generateName` field in the `metadata`

### candidate_id: 0f774079b0eff588

Term: `metadata.finalizers`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/workloads/controllers/garbage-collection.md) * The object's `metadata.finalizers` contains the value "foregroundDeletion".
[m2] (concepts/workloads/pods/_index.md) `metadata.finalizers` list.
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) * `metadata.finalizers` might not be restricted (rule 4).

### candidate_id: 668c5f46f22841e1

Term: `metadata.name`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/architecture/nodes.md) that a kubelet has registered to the API server that matches the `metadata.name`
[m2] (concepts/containers/runtime-class.md) (`metadata.name`) and the handler (`handler`).
[m3] (concepts/overview/working-with-objects/field-selectors.md) All resource types support the `metadata.name` and `metadata.namespace` fields.
[m4] (concepts/services-networking/dns-pod-service.md) Currently when a pod is created, its hostname is the Pod's `metadata.name` value.
[m5] (tasks/administer-cluster/dns-custom-nameservers.md) Both the CoreDNS and kube-dns Service are named `kube-dns` in the `metadata.name` field.
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) if `metadata` is specified, then only restrictions on `metadata.name` and `metadata.generateName` are allowed.
[m7] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) * `metadata.name` - the pod's name

### candidate_id: 8ed647e62e6c4b2d

Term: `metrics.k8s.io`  
Kind: inline_code/dotted_name

Sentences:

[m1] (tasks/configure-pod-container/assign-cpu-resource.md) API, `metrics.k8s.io`) is running, type the following command:
[m2] (tasks/configure-pod-container/assign-cpu-resource.md) reference to `metrics.k8s.io`.
[m3] (tasks/configure-pod-container/assign-memory-resource.md) API (`metrics.k8s.io`), run the following command:
[m4] (tasks/configure-pod-container/assign-memory-resource.md) reference to `metrics.k8s.io`.
[m5] (tasks/debug-application-cluster/resource-usage-monitoring.md) are exposed via the `metrics.k8s.io` API.
[m6] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) to cluster, and should always be available, as long as the `metrics.k8s.io` API is available.
[m7] (tasks/run-application/horizontal-pod-autoscale.md) The HorizontalPodAutoscaler normally fetches metrics from a series of aggregated APIs (`metrics.k8s.io`,
[m8] (tasks/run-application/horizontal-pod-autoscale.md) The `metrics.k8s.io` API is usually provided by
[m9] (tasks/run-application/horizontal-pod-autoscale.md) * For resource metrics, this is the `metrics.k8s.io` API, generally provided by [metrics-server]().

### candidate_id: 97cfaba70a8481cd

Term: `minikube`  
Kind: inline_code/command

Sentences:

[m1] (reference/tools.md) [`minikube`]() is a tool that makes it
[m2] (setup/learning-environment/_index.md) Like `kind`, [`minikube`]() is a tool that lets you run Kubernetes
[m3] (setup/learning-environment/_index.md) `minikube` runs a single-node Kubernetes cluster on your personal
[m4] (tasks/configure-pod-container/translate-compose-kubernetes.md) If you're already using `minikube` for your development process:
[m5] (tasks/tools/_index.md) Like `kind`, [`minikube`]() is a tool that lets you run Kubernetes
[m6] (tasks/tools/_index.md) `minikube` runs a single-node Kubernetes cluster on your personal
[m7] (tasks/tools/_index.md) Once you have `minikube` working, you can use it to

### candidate_id: d090a6f948e69394

Term: `mountPath`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/configmap.md) under `mountPath`.
[m2] (concepts/configuration/secret.md) Each key in the secret `data` map becomes the filename under `mountPath`.
[m3] (concepts/storage/volumes.md) Note that this path is derived from the volume's `mountPath` and the `path`
[m4] (tasks/inject-data-application/podpreset.md) The conflict in this example consists of a `VolumeMount` in the PodPreset conflicting with a Pod that defines the same `mountPath`.
[m5] (tasks/inject-data-application/podpreset.md) Note the `mountPath` value of `/cache`.

### candidate_id: 0e8e17d457a2808b

Term: `my-service-name.my-service-namespace.svc`  
Kind: inline_code/dotted_name

Sentences:

[m1] (reference/access-authn-authz/extensible-admission-controllers.md) `my-service-name.my-service-namespace.svc` using a custom CA bundle:
[m2] (tasks/extend-kubernetes/configure-aggregation-layer.md) `my-service-name.my-service-namespace.svc` using a custom CA bundle.
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) `my-service-name.my-service-namespace.svc` using a custom CA bundle.

### candidate_id: 6fe3cfbd9b9d6948

Term: `mysql`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/common-labels.md) | `app.kubernetes.io/name` | The name of the application | `mysql` | string |
[m2] (concepts/storage/volumes.md) the MySQL database is stored in the volume's `mysql` folder.
[m3] (tasks/run-application/run-replicated-stateful-application.md) Because the Headless Service is named `mysql`, the Pods are accessible by
[m4] (tasks/run-application/run-replicated-stateful-application.md) The MySQL Pods consist of a `mysql` container that runs the actual `mysqld`
[m5] (tasks/run-application/run-replicated-stateful-application.md) `mysql` client binary.
[m6] (tasks/run-application/run-replicated-stateful-application.md) for the `mysql` container runs the command `mysql -h 127.0.0.1 -e 'SELECT 1'`
[m7] (tasks/run-application/run-replicated-stateful-application.md) renames the `mysql` command so the readiness probe can't find it.

### candidate_id: 57184e16204d65ee

Term: `namespace`  
Kind: inline_code/other

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) identifying containers using `pod`, `namespace`, and `container` prometheus labels.
[m2] (concepts/overview/working-with-objects/kubernetes-objects.md) * `metadata` - Data that helps uniquely identify the object, including a `name` string, `UID`, and optional `namespace`
[m3] (concepts/workloads/pods/_index.md) change the `namespace`, `name`, `uid`, or `creationTimestamp` fields;
[m4] (reference/access-authn-authz/abac.md) - `namespace`, type string; a namespace.
[m5] (setup/release/notes.md) - AdmissionReview objects sent for the creation of Namespace API objects now populate the `namespace` attribute consistently (previously the `namespace` attribute was empty for Namespace creation via POST requests, and populated for Namespace creation via server-side-apply PATCH requests) ([#95012](), [@nodo]()) [SIG A…
[m6] (setup/release/notes.md) - AdmissionReview objects sent for the creation of Namespace API objects now populate the `namespace` attribute consistently (previously the `namespace` attribute was empty for Namespace creation via POST requests, and populated for Namespace creation via server-side-apply PATCH requests) ([#95012](), [@nodo]()) [SIG A…
[m7] (tasks/administer-cluster/reconfigure-kubelet.md) You must specify all three of `name`, `namespace`, and `kubeletConfigKey`.
[m8] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Attempted changes to `name`, `UID` and `namespace` are rejected and fail the request

### candidate_id: e70385224de0ab7b

Term: `namespaces`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) `namespaces`, and `nonResourceURLs` fields of resource and non-resource rules,
[m2] (concepts/scheduling-eviction/assign-pod-node.md) In addition to `labelSelector` and `topologyKey`, you can optionally specify a list `namespaces`
[m3] (reference/kubectl/overview.md) | `namespaces` | `ns` | | false | Namespace |
[m4] (reference/using-api/api-concepts.md) * A **resource type** is the name used in the URL (`pods`, `namespaces`, `services`)

### candidate_id: cce78b5aeba41019

Term: `nginx`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) It creates a ReplicaSet to bring up three `nginx` Pods:
[m2] (concepts/workloads/controllers/deployment.md) the Pods run one container, `nginx`, which runs the `nginx`
[m3] (concepts/workloads/controllers/deployment.md) * Create one container and name it `nginx` using the `.spec.template.spec.containers[0].name` field.
[m4] (concepts/workloads/controllers/deployment.md) The created ReplicaSet ensures that there are three `nginx` Pods.
[m5] (concepts/workloads/controllers/statefulset.md) * A Headless Service, named `nginx`, is used to control the network domain.
[m6] (tasks/administer-cluster/cpu-management-policies.md) The `nginx` container is granted 2 exclusive CPUs.
[m7] (tasks/administer-cluster/cpu-management-policies.md) The `nginx` container is granted 2 exclusive CPUs.
[m8] (tasks/administer-cluster/declare-network-policy.md) To see how Kubernetes network policy works, start off by creating an `nginx` Deployment.
[m9] (tasks/administer-cluster/declare-network-policy.md) Expose the Deployment through a Service called `nginx`.
[m10] (tasks/administer-cluster/declare-network-policy.md) The above commands create a Deployment with an nginx Pod and expose the Deployment through a Service named `nginx`.
[m11] (tasks/administer-cluster/declare-network-policy.md) The `nginx` Pod and Deployment are found in the `default` namespace.
[m12] (tasks/administer-cluster/declare-network-policy.md) You should be able to access the new `nginx` service from other Pods.
[m13] (tasks/administer-cluster/declare-network-policy.md) To access the `nginx` Service from another Pod in the `default` namespace, start a busybox container:
[m14] (tasks/administer-cluster/declare-network-policy.md) To limit the access to the `nginx` service so that only Pods with the label `access: true` can query it, create a NetworkPolicy object as follows:
[m15] (tasks/administer-cluster/declare-network-policy.md) The label was automatically added to the Pod in the `nginx` Deployment.
[m16] (tasks/administer-cluster/declare-network-policy.md) When you attempt to access the `nginx` Service from a Pod without the correct labels, the request times out:
[m17] (tasks/configure-pod-container/share-process-namespace.md) Create the pod `nginx` on your cluster:
[m18] (tutorials/stateful-application/basic-stateful-set.md) `nginx`, to publish the IP addresses of Pods in the StatefulSet, `web`.
[m19] (tutorials/stateful-application/basic-stateful-set.md) Get the `nginx` Service...
[m20] (tutorials/stateful-application/basic-stateful-set.md) you deleted the `nginx` Service (which you should not have), you will see
[m21] (tutorials/stateful-application/basic-stateful-set.md) You must delete the `nginx` Service manually.
[m22] (tutorials/stateful-application/basic-stateful-set.md) Finally, delete the `nginx` Service...
[m23] (tutorials/stateful-application/basic-stateful-set.md) Close the terminal where the `kubectl get` command is running and delete the `nginx`

### candidate_id: c4b29cecc6f46c61

Term: `nginx:1.14.2`  
Kind: inline_code/key_value

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) To update to version 1.16.1, simply change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`, with the kubectl commands we learned above.
[m2] (concepts/workloads/controllers/deployment.md) Let's update the nginx Pods to use the `nginx:1.16.1` image instead of the `nginx:1.14.2` image.
[m3] (concepts/workloads/controllers/deployment.md) Alternatively, you can `edit` the Deployment and change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`:
[m4] (concepts/workloads/controllers/deployment.md) For example, suppose you create a Deployment to create 5 replicas of `nginx:1.14.2`,
[m5] (concepts/workloads/controllers/deployment.md) replicas of `nginx:1.14.2` had been created.
[m6] (concepts/workloads/controllers/deployment.md) killing the 3 `nginx:1.14.2` Pods that it had created, and starts creating
[m7] (concepts/workloads/controllers/deployment.md) It does not wait for the 5 replicas of `nginx:1.14.2` to be created
[m8] (tasks/manage-kubernetes-objects/declarative-config.md) `nginx:1.14.2` to `nginx:1.16.1`, and delete the `minReadySeconds` field:
[m9] (tasks/manage-kubernetes-objects/declarative-config.md) * The `image` field has been updated to `nginx:1.16.1` from `nginx:1.14.2`.

### candidate_id: c5540130f189242f

Term: `nginx:1.16.1`  
Kind: inline_code/key_value

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) To update to version 1.16.1, simply change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`, with the kubectl commands we learned above.
[m2] (concepts/workloads/controllers/deployment.md) Let's update the nginx Pods to use the `nginx:1.16.1` image instead of the `nginx:1.14.2` image.
[m3] (concepts/workloads/controllers/deployment.md) Alternatively, you can `edit` the Deployment and change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`:
[m4] (concepts/workloads/controllers/deployment.md) but then update the Deployment to create 5 replicas of `nginx:1.16.1`, when only 3
[m5] (concepts/workloads/controllers/deployment.md) `nginx:1.16.1` Pods.
[m6] (concepts/workloads/controllers/deployment.md) * Suppose that you made a typo while updating the Deployment, by putting the image name as `nginx:1.161` instead of `nginx:1.16.1`:
[m7] (tasks/manage-kubernetes-objects/declarative-config.md) `nginx:1.14.2` to `nginx:1.16.1`, and delete the `minReadySeconds` field:
[m8] (tasks/manage-kubernetes-objects/declarative-config.md) * The `image` field has been updated to `nginx:1.16.1` from `nginx:1.14.2`.

### candidate_id: f3bddd07b5bd69bc

Term: `nil`  
Kind: inline_code/other

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) `TopologyInfo` supports a `nodes` field that is either `nil` (the default) or a list of NUMA nodes.
[m2] (concepts/workloads/controllers/cron-jobs.md) It is important to note that if the `startingDeadlineSeconds` field is set (not `nil`), the controller counts how many missed jobs occurred from the value of `startingDeadlineSeconds` until now rather than from the last scheduled time until now.
[m3] (tasks/administer-cluster/reconfigure-kubelet.md) empty, since all config sources have been reset to `nil`, which indicates that

### candidate_id: e8eecdef181387e0

Term: `nodeName`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/pod-priority-preemption.md) `nominatedNodeName` and `nodeName` of Pod spec are not always the same.
[m2] (concepts/scheduling-eviction/assign-pod-node.md) `nodeName` is the simplest form of node selection constraint, but due
[m3] (concepts/scheduling-eviction/assign-pod-node.md) `nodeName` is a field of
[m4] (concepts/scheduling-eviction/assign-pod-node.md) `nodeName` is provided in the PodSpec, it takes precedence over the
[m5] (concepts/scheduling-eviction/assign-pod-node.md) Some of the limitations of using `nodeName` to select nodes are:
[m6] (concepts/scheduling-eviction/assign-pod-node.md) Here is an example of a pod config file using the `nodeName` field:
[m7] (concepts/services-networking/endpoint-slices.md) A new `nodeName` field will be used instead of setting
[m8] (tasks/administer-cluster/enabling-endpointslices.md) - The `EndpointSliceNodeName` feature gate controls access to the `nodeName`
[m9] (tasks/configure-pod-container/assign-pods-nodes.md) You can also schedule a pod to one specific node via setting `nodeName`.

### candidate_id: 028f8222d704787f

Term: `nodeSelector`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/containers/runtime-class.md) As with the `nodeSelector`, the tolerations are merged
[m2] (concepts/scheduling-eviction/assign-pod-node.md) `nodeSelector` is the simplest recommended form of node selection constraint.
[m3] (concepts/scheduling-eviction/assign-pod-node.md) `nodeSelector` is a field of PodSpec.
[m4] (concepts/scheduling-eviction/assign-pod-node.md) Let's walk through an example of how to use `nodeSelector`.
[m5] (concepts/scheduling-eviction/assign-pod-node.md) `nodeSelector` provides a very simple way to constrain pods to nodes with particular labels.
[m6] (concepts/scheduling-eviction/assign-pod-node.md) Node affinity is like the existing `nodeSelector` (but with the first two benefits listed above),
[m7] (concepts/scheduling-eviction/assign-pod-node.md) Node affinity is conceptually similar to `nodeSelector` -- it allows you to constrain which nodes your
[m8] (concepts/scheduling-eviction/assign-pod-node.md) `nodeSelector` but using a more expressive syntax), while the latter specifies *preferences* that the scheduler
[m9] (concepts/scheduling-eviction/assign-pod-node.md) to how `nodeSelector` works, if labels on a node change at runtime such that the affinity rules on a pod are no longer
[m10] (concepts/scheduling-eviction/assign-pod-node.md) If you specify both `nodeSelector` and `nodeAffinity`, *both* must be satisfied for the pod
[m11] (setup/production-environment/windows/user-guide-windows-containers.md) It includes the appropriate `nodeSelector` for the Windows OS, architecture, and version.

### candidate_id: f1aaca92dc7c2cf7

Term: `none`  
Kind: inline_code/other

Sentences:

[m1] (concepts/storage/storage-classes.md) * `replication-type`: `none` or `regional-pd`.
[m2] (concepts/storage/storage-classes.md) Default: `none`.
[m3] (concepts/storage/storage-classes.md) If `replication-type` is set to `none`, a regular (zonal) PD will be provisioned.
[m4] (tasks/administer-cluster/cpu-management-policies.md) * [`none`](): the default policy.
[m5] (tasks/administer-cluster/cpu-management-policies.md) The `none` policy explicitly enables the existing default CPU
[m6] (tasks/administer-cluster/topology-manager.md) * `none` (default)
[m7] (tasks/administer-cluster/topology-manager.md) If the selected policy is anything other than `none`, Topology Manager would consider these Pod specifications.
[m8] (tasks/administer-cluster/topology-manager.md) In the above two cases of the `Guaranteed` pod, the `none` CPU Manager policy would return default topology hint.

### candidate_id: e7d0235e86f92ed6

Term: `nvidia.com/gpu`  
Kind: inline_code/path

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) (For example, an NVIDIA GPU is advertised as `nvidia.com/gpu`.)
[m2] (concepts/policy/resource-quotas.md) Take the GPU resource as an example, if the resource name is `nvidia.com/gpu`, and you want to
[m3] (tasks/manage-gpus/scheduling-gpus.md) `nvidia.com/gpu` as a schedulable resource.

### candidate_id: 10a25a41dfc7567f

Term: `openssl`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/certificates.md) manually through `easyrsa`, `openssl` or `cfssl`.
[m2] (reference/access-authn-authz/authentication.md) For example, using the `openssl` command line tool to generate a certificate signing request:
[m3] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) * In `openssl` this is done with the
[m4] (tasks/tls/manual-rotation-of-ca-certificates.md) To generate certificates and private keys for your cluster using the `openssl` command line tool, see [Certificates (`openssl`)]().

### candidate_id: e02c9a7ae0f35ad8

Term: `operator`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value".
[m2] (concepts/policy/resource-quotas.md) The `scopeSelector` supports the following values in the `operator` field:
[m3] (concepts/policy/resource-quotas.md) `scopeSelector`, the `operator` must be `Exists`.
[m4] (concepts/policy/resource-quotas.md) If the `operator` is `In` or `NotIn`, the `values` field must have at least
[m5] (concepts/policy/resource-quotas.md) If the `operator` is `Exists` or `DoesNotExist`, the `values` field must *NOT* be
[m6] (concepts/scheduling-eviction/taint-and-toleration.md) The default value for `operator` is `Equal`.
[m7] (concepts/scheduling-eviction/taint-and-toleration.md) * the `operator` is `Exists` (in which case no `value` should be specified), or
[m8] (concepts/scheduling-eviction/taint-and-toleration.md) * the `operator` is `Equal` and the `value`s are equal.
[m9] (tasks/administer-cluster/out-of-resource.md) * `operator` is the desired relational operator, such as `<` (less than).

### candidate_id: 758270b3920e97d8

Term: `options`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/dns-pod-service.md) - `options`: an optional list of objects where each object may have a `name`
[m2] (reference/kubectl/overview.md) `options` | `kubectl options` | List of global command-line options, which apply to all commands.
[m3] (tasks/debug-application-cluster/debug-service.md) The `options` line must set `ndots` high enough that your DNS client library

### candidate_id: 89c927b26b2ee5d1

Term: `or`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/configmap.md) alphanumeric characters, `-`, `_` or `.`.
[m2] (concepts/configuration/secret.md) `-`, `_` or `.`.
[m3] (contribute/style/style-guide.md) | Use underlines (`---` or `===`) to designate first-level headings.
[m4] (reference/kubectl/jsonpath.md) `.` or `[]` | child operator | `{.kind}`, `{['kind']}` or `{['name\.type']}` | `List`
[m5] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) apt-get upgrade` or `yum update` to get the latest version of kubeadm.
[m6] (tasks/configmap-secret/managing-secret-using-config-file.md) `-`, `_` or `.`.
[m7] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) `v` followed by a number, an optional `beta` or `alpha` designation, and
[m8] (tutorials/stateless-application/guestbook-logs-metrics-with-elk.md) Just the password; no whitespace, quotes, `<` or `>`:
[m9] (tutorials/stateless-application/guestbook-logs-metrics-with-elk.md) Just the username; no whitespace, quotes, `<` or `>`:

### candidate_id: 7c5279018ecd5d3f

Term: `password`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/secret.md) - `password`: the password or token for authentication.
[m2] (concepts/configuration/secret.md) * `password` secret is not projected.
[m3] (concepts/storage/storage-classes.md) must have type "kubernetes.io/quobyte" and the keys `user` and `password`,
[m4] (tasks/configmap-secret/managing-secret-using-kustomize.md) for `username` and `password` respectively:
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `password`
[m6] (tasks/inject-data-application/distribute-credentials-secure.md) In your shell, display the contents of the `username` and `password` files:
[m7] (tasks/inject-data-application/distribute-credentials-secure.md) * In your shell, display `username` and `password` container environment variables

### candidate_id: 175fa107f6b19372

Term: `patch`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/object-management.md) This is possible by using the `patch` API operation to write only
[m2] (concepts/workloads/pods/_index.md) [`patch`](), and
[m3] (reference/access-authn-authz/authorization.md) * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests.
[m4] (reference/access-authn-authz/authorization.md) * **Resource** - The ID or name of the resource that is being accessed (for resource requests only) -- For resource requests using `get`, `update`, `patch`, and `delete` verbs, you must provide the resource name.
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) This is done using the `patch` and `patchType` fields in the response.
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) For `patchType: JSONPatch`, the `patch` field contains a base64-encoded array of JSON patch operations.
[m7] (reference/kubectl/overview.md) `patch` | <code>kubectl patch (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) --patch PATCH [flags]</code> | Update one or more fields of a resource by using the strategic merge patch process.
[m8] (tasks/manage-kubernetes-objects/imperative-command.md) - `patch`: Directly modify specific fields of a live object by using a patch string.

### candidate_id: cdee6a503a069827

Term: `path`  
Kind: inline_code/other

Sentences:

[m1] (concepts/storage/volumes.md) Note that this path is derived from the volume's `mountPath` and the `path`
[m2] (concepts/storage/volumes.md) In addition to the required `path` property, you can optionally specify a `type` for a `hostPath` volume.
[m3] (concepts/storage/volumes.md) The `path` field specifies a relative path to the mount point
[m4] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) * `path`: Path to access on the HTTP server.
[m5] (tasks/configure-pod-container/configure-pod-configmap.md) Use the `path` field to specify the desired file path for specific ConfigMap items.
[m6] (tutorials/configuration/configure-redis-using-configmap.md) It uses `path` to add the `redis-config` key to a file named `redis.conf`.

### candidate_id: 95a4abd0518d5700

Term: `pause`  
Kind: inline_code/other

Sentences:

[m1] (concepts/containers/images.md) Container images are usually given a name such as `pause`, `example/mycontainer`, or `kube-apiserver`.
[m2] (concepts/containers/images.md) The idea is that you can have a name for an image (for example: `pause`, `example/mycontainer`, `kube-apiserver`) and allow different systems to fetch the right binary image for the machine architecture they are using.
[m3] (concepts/containers/images.md) The idea is to generate say `pause` image which has the manifest for all the arch(es) and say `pause-amd64` which is backwards compatible for older configurations or YAML files which may have hard coded the images with suffixes.
[m4] (concepts/scheduling-eviction/pod-overhead.md) The resulting cgroup path includes the Pod's `pause` container.
[m5] (concepts/workloads/pods/pod-lifecycle.md) The kubelet also cleans up a hidden `pause` container if that container runtime uses one.
[m6] (setup/production-environment/windows/intro-windows-in-kubernetes.md) What is a `pause` container?
[m7] (tasks/debug-application-cluster/debug-running-pod.md) The examples in this section use the `pause` container image because it does not

### candidate_id: a4992bb12cf7d13c

Term: `periodSeconds`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/workloads/pods/pod-lifecycle.md) `periodSeconds` is 30s.
[m2] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) The `periodSeconds` field specifies that the kubelet should perform a liveness
[m3] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) The `periodSeconds` field specifies that the kubelet should perform a liveness
[m4] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) * `periodSeconds`: How often (in seconds) to perform the probe.
[m5] (tasks/run-application/horizontal-pod-autoscale.md) `periodSeconds` indicates the length of time in the past for which the policy must hold true.

### candidate_id: 577f90d16c451931

Term: `pod`  
Kind: inline_code/other

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) identifying containers using `pod`, `namespace`, and `container` prometheus labels.
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) to the object (like adding a `container` to a `pod`), and other mutating plugins which have already
[m3] (tasks/administer-cluster/topology-manager.md) at the `pod` or `container` level).
[m4] (tasks/administer-cluster/topology-manager.md) * `pod`
[m5] (tasks/administer-cluster/topology-manager.md) The notion of grouping the containers was endorsed and implemented on purpose in the following scope, for example the `pod` scope.
[m6] (tasks/administer-cluster/topology-manager.md) To select the `pod` scope, start the kubelet with the command line option `--topology-manager-scope=pod`.
[m7] (tasks/administer-cluster/topology-manager.md) Using the `pod` scope in tandem with `single-numa-node` Topology Manager policy is specifically valuable for workloads that are latency sensitive or for high-throughput applications that perform IPC.

### candidate_id: 3dd2376119c259a2

Term: `pod.Spec.TerminationGracePeriodSeconds`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/workloads/controllers/statefulset.md) The StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of 0.
[m2] (tasks/administer-cluster/out-of-resource.md) the `pod.Spec.TerminationGracePeriodSeconds` and the max allowed grace period.
[m3] (tasks/run-application/force-delete-stateful-set-pod.md) `pod.Spec.TerminationGracePeriodSeconds` of 0.
[m4] (tasks/run-application/force-delete-stateful-set-pod.md) `pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged

