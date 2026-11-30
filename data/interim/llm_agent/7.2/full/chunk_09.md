# 7.2 input chunk_09 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: 7dd598c6f22bb5f5

Term: `pods`  
Kind: inline_code/other

Sentences:

[m1] (concepts/extend-kubernetes/_index.md) *Built-in resource kinds*, like `pods`, are defined by the Kubernetes project and can't be changed.
[m2] (concepts/extend-kubernetes/extend-cluster.md) *Built-in resource kinds*, like `pods`, are defined by the Kubernetes project and can't be changed.
[m3] (concepts/policy/resource-quotas.md) | `pods` | The total number of Pods in a non-terminal state that can exist in the namespace.
[m4] (concepts/policy/resource-quotas.md) For example, `pods` quota counts and enforces a maximum on the number of `pods`
[m5] (concepts/policy/resource-quotas.md) You might want to set a `pods`
[m6] (concepts/policy/resource-quotas.md) * `pods`
[m7] (concepts/policy/resource-quotas.md) * `pods`
[m8] (concepts/policy/resource-quotas.md) * `pods`
[m9] (reference/access-authn-authz/abac.md) - Ex: `pods`
[m10] (reference/access-authn-authz/rbac.md) their object name, such as `pods` for a Pod.
[m11] (reference/access-authn-authz/rbac.md) In this case, `pods` is the namespaced resource for Pod resources, and `log` is a
[m12] (reference/access-authn-authz/rbac.md) subresource of `pods`.
[m13] (reference/access-authn-authz/rbac.md) To allow a subject to read `pods` and
[m14] (reference/kubectl/overview.md) | `pods` | `po` | | true | Pod |
[m15] (reference/using-api/api-concepts.md) * A **resource type** is the name used in the URL (`pods`, `namespaces`, `services`)
[m16] (tasks/administer-cluster/reserve-compute-resources.md) specifying `pods` value to the kubelet flag `--enforce-node-allocatable`.
[m17] (tasks/administer-cluster/reserve-compute-resources.md) * To begin with enforce `Allocatable` on `pods`.
[m18] (tasks/debug-application-cluster/crictl.md) `pods` | List pods

### candidate_id: a65e5b013d0ac1b1

Term: `port`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/connect-applications-service.md) (`targetPort`: is the port the container accepts traffic on, `port`: is the
[m2] (concepts/services-networking/service.md) A Service can map _any_ incoming `port` to a `targetPort`.
[m3] (concepts/services-networking/service.md) for convenience, the `targetPort` is set to the same value as the `port`
[m4] (concepts/services-networking/service.md) the Service's `clusterIP` (which is virtual) and `port`.
[m5] (concepts/services-networking/service.md) iptables rules, which capture traffic to the Service's `clusterIP` and `port`,
[m6] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) * `port`: Name or number of the port to access on the container.

### candidate_id: e79031a13f1ac9b3

Term: `ports`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/network-policies.md) Each rule allows traffic which matches both the `from` and `ports` sections.
[m2] (concepts/services-networking/network-policies.md) Each rule allows traffic which matches both the `to` and `ports` sections.
[m3] (concepts/workloads/pods/ephemeral-containers.md) - Ephemeral containers may not have ports, so fields such as `ports`,
[m4] (tasks/configure-pod-container/translate-compose-kubernetes.md) The `kompose.service.type` label should be defined with `ports` only, otherwise `kompose` will fail.
[m5] (tasks/manage-kubernetes-objects/declarative-config.md) For example, `containers`, `ports`, and `args` are lists.

### candidate_id: 15c7ac7de88352fe

Term: `production`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) The former selects all resources with key equal to `environment` and value equal to `production`.
[m2] (concepts/overview/working-with-objects/labels.md) One could filter for resources in `production` excluding `frontend` using the comma operator: `environment=production,tier!=frontend`
[m3] (concepts/overview/working-with-objects/labels.md) * The first example selects all resources with key equal to `environment` and value equal to `production` or `qa`.
[m4] (tasks/administer-cluster/namespaces-walkthrough.md) One pattern this organization could follow is to partition the Kubernetes cluster into two namespaces: `development` and `production`.
[m5] (tasks/administer-cluster/namespaces-walkthrough.md) Save the following contents into file [`namespace-prod.json`]() which describes a `production` namespace:
[m6] (tasks/administer-cluster/namespaces-walkthrough.md) And then let's create the `production` namespace using kubectl.
[m7] (tasks/administer-cluster/namespaces-walkthrough.md) And this is great, developers are able to do what they want, and they do not have to worry about affecting content in the `production` namespace.
[m8] (tasks/administer-cluster/namespaces-walkthrough.md) Let's switch to the `production` namespace and show how resources in one namespace are hidden from the other.
[m9] (tasks/administer-cluster/namespaces-walkthrough.md) The `production` namespace should be empty, and the following commands should return nothing.
[m10] (tasks/administer-cluster/namespaces.md) One pattern this organization could follow is to partition the Kubernetes cluster into two namespaces: `development` and `production`.
[m11] (tasks/administer-cluster/namespaces.md) And then let's create the `production` namespace using kubectl:
[m12] (tasks/administer-cluster/namespaces.md) And this is great, developers are able to do what they want, and they do not have to worry about affecting content in the `production` namespace.
[m13] (tasks/administer-cluster/namespaces.md) Let's switch to the `production` namespace and show how resources in one namespace are hidden from the other.
[m14] (tasks/administer-cluster/namespaces.md) The `production` namespace should be empty, and the following commands should return nothing.

### candidate_id: 57aea14444a1a5fb

Term: `protocol`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/overview.md) When you bind a Pod to a `hostPort`, it limits the number of places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`> combination must be unique.
[m2] (concepts/configuration/overview.md) If you don't specify the `hostIP` and `protocol` explicitly, Kubernetes will use `0.0.0.0` as the default `hostIP` and `TCP` as the default `protocol`.
[m3] (concepts/services-networking/network-policies.md) When the feature gate is enabled, you can set the `protocol` field of a NetworkPolicy to `SCTP`.
[m4] (concepts/services-networking/service.md) Each port definition can have the same `protocol`, or a different one.
[m5] (tasks/debug-application-cluster/debug-service.md) * Is the port's `protocol` correct for your Pods?

### candidate_id: 1b9a85b4d14c5335

Term: `range`  
Kind: inline_code/other

Sentences:

[m1] (concepts/policy/pod-security-policy.md) - *MustRunAs* - Requires at least one `range` to be specified.
[m2] (concepts/policy/pod-security-policy.md) - *MayRunAs* - Requires at least one `range` to be specified.
[m3] (concepts/policy/pod-security-policy.md) - *MustRunAs* - Requires at least one `range` to be specified.
[m4] (concepts/policy/pod-security-policy.md) - *MustRunAs* - Requires at least one `range` to be specified.
[m5] (concepts/policy/pod-security-policy.md) - *MustRunAs* - Requires at least one `range` to be specified.
[m6] (concepts/policy/pod-security-policy.md) - *MayRunAs* - Requires at least one `range` to be specified.
[m7] (reference/kubectl/jsonpath.md) Use the `range`, `end` operators to iterate lists.
[m8] (reference/kubectl/jsonpath.md) `range`, `end` | iterate list | `{range .items[*]}[{.metadata.name}, {.status.capacity}] {end}` | `[127.0.0.1, map[cpu:4]] [127.0.0.2, map[cpu:8]]`
[m9] (tasks/access-application-cluster/list-all-running-container-images.md) The formatting can be controlled further by using the `range` operation to

### candidate_id: e9ee4ca4239e29bb

Term: `readOnly`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) label named `request_kind` whose value is `mutating` or `readOnly`.
[m2] (concepts/cluster-administration/flow-control.md) the values `mutating` and `readOnly`).
[m3] (concepts/cluster-administration/flow-control.md) the values `mutating` and `readOnly`); the label `mark` takes on
[m4] (concepts/policy/pod-security-policy.md) allowed prefix, and a `readOnly` field indicating it must be mounted read-only.
[m5] (concepts/storage/storage-classes.md) * `readOnly`: a flag indicating whether the storage will be mounted as read only.
[m6] (concepts/storage/storage-classes.md) * `readOnly`: specifies the access mode to the mounted volume (default false)
[m7] (concepts/storage/volumes.md) * `readOnly`: An optional boolean value indicating whether the volume is to be
[m8] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `readOnly`,

### candidate_id: 951a79e09eb351b8

Term: `readinessProbe`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/workloads/pods/ephemeral-containers.md) `livenessProbe`, `readinessProbe` are disallowed.
[m2] (concepts/workloads/pods/init-containers.md) Also, init containers do not support `lifecycle`, `livenessProbe`, `readinessProbe`, or
[m3] (concepts/workloads/pods/init-containers.md) prohibits `readinessProbe` from being used because init containers cannot
[m4] (concepts/workloads/pods/pod-lifecycle.md) * `readinessProbe`: Indicates whether the container is ready to respond to requests.
[m5] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) is that you use the `readinessProbe` field instead of the `livenessProbe` field.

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

### candidate_id: 506d6f93b14af417

Term: `replace`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/object-management.md) The imperative `replace` command replaces the existing
[m2] (concepts/overview/working-with-objects/object-management.md) observed differences, instead of using the `replace`
[m3] (concepts/workloads/pods/_index.md) [`replace`]()
[m4] (reference/kubectl/overview.md) `replace` | `kubectl replace -f FILENAME` | Replace a resource from a file or stdin.
[m5] (tasks/manage-kubernetes-objects/declarative-config.md) `create` and `replace` is not supported.
[m6] (tasks/manage-kubernetes-objects/declarative-config.md) and `replace` do not retain the `kubectl.kubernetes.io/last-applied-configuration`
[m7] (tasks/manage-kubernetes-objects/imperative-config.md) Updating objects with the `replace` command drops all
[m8] (tasks/manage-kubernetes-objects/imperative-config.md) file to prevent `replace` from dropping them.
[m9] (tasks/manage-kubernetes-objects/imperative-config.md) The `create`, `replace`, and `delete` commands work well when each object's
[m10] (tasks/manage-kubernetes-objects/imperative-config.md) into its configuration file, the updates will be lost the next time a `replace`
[m11] (tasks/manage-kubernetes-objects/imperative-config.md) For subsequent object management, use `replace` exclusively.
[m12] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) strategic merge patch uses the default patch strategy, which is `replace`.

### candidate_id: 96a14894786bc10e

Term: `replicas`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/components.md) The control plane's components make global decisions about the cluster (for example, scheduling), as well as detecting and responding to cluster events (for example, starting up a new pod when a deployment's `replicas` field is unsatisfied).
[m2] (concepts/workloads/controllers/replicationcontroller.md) The ReplicationController makes it easy to scale the number of replicas up or down, either manually or by an auto-scaling control agent, by simply updating the `replicas` field.
[m3] (concepts/workloads/controllers/replicationcontroller.md) You could set up a ReplicationController with `replicas` set to 9 for the bulk of the replicas, with labels `tier=frontend, environment=prod, track=stable`, and another ReplicationController with `replicas` set to 1 for the canary, with labels `tier=frontend, environment=prod, track=canary`.
[m4] (concepts/workloads/controllers/replicationcontroller.md) Rather than performing auto-scaling, it is intended to be controlled by an external auto-scaler (as discussed in [#492]()), which would change its `replicas` field.
[m5] (contribute/style/style-guide.md) Set the value of the `replicas` field in the configuration file.
[m6] (contribute/style/style-guide.md) Set the value of the `replicas` field to 2.
[m7] (contribute/style/style-guide.md) | Set the value of the `replicas` field to `2`.
[m8] (reference/using-api/server-side-apply.md) ownership of the `replicas` field from a user to a controller while enabling
[m9] (reference/using-api/server-side-apply.md) Say a user has defined deployment with `replicas` set to the desired value:
[m10] (reference/using-api/server-side-apply.md) Now, the user would like to remove `replicas` from their configuration, so they
[m11] (reference/using-api/server-side-apply.md) might take some time before HPA feels the need to adjust `replicas`, and if
[m12] (reference/using-api/server-side-apply.md) the user removes `replicas` before the HPA writes to the field and becomes
[m13] (reference/using-api/server-side-apply.md) its owner, then apiserver will set `replicas` to 1, its default value.
[m14] (reference/using-api/server-side-apply.md) - (easy) Leave `replicas` in the configuration; when HPA eventually writes to that
[m15] (reference/using-api/server-side-apply.md) the following steps to make it safe to remove `replicas` from their
[m16] (reference/using-api/server-side-apply.md) First, the user defines a new configuration containing only the `replicas` field:
[m17] (reference/using-api/server-side-apply.md) At this point the user may remove the `replicas` field from their configuration.
[m18] (reference/using-api/server-side-apply.md) Note that whenever the HPA controller sets the `replicas` field to a new value,
[m19] (setup/release/notes.md) Safe ownership transfers, such as the transfer of a `replicas` field from a user to an HPA without resetting to the default value are documented in [Transferring Ownership]() ([#92661](), [@jpbetz]()) [SIG API Machinery, CLI, Cloud Provider, Cluster Lifecycle, Instrumentation and Testing]
[m20] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) With this both `cronSpec` and `replicas` are defaulted:
[m21] (tasks/manage-kubernetes-objects/declarative-config.md) Directly update the `replicas` field in the live configuration by using `kubectl scale`.
[m22] (tasks/manage-kubernetes-objects/declarative-config.md) The output shows that the `replicas` field has been set to 2, and the `last-applied-configuration`
[m23] (tasks/manage-kubernetes-objects/declarative-config.md) annotation does not contain a `replicas` field:
[m24] (tasks/manage-kubernetes-objects/declarative-config.md) * The `replicas` field retains the value of 2 set by `kubectl scale`.
[m25] (tasks/manage-kubernetes-objects/declarative-config.md) For example, `image` and `replicas` are primitive fields.
[m26] (tasks/manage-kubernetes-objects/declarative-config.md) Instead the subfields of `spec`, such as `replicas`, are compared
[m27] (tasks/manage-kubernetes-objects/kustomization.md) Run `kubectl kustomize ./` to see the `replicas` field is updated:
[m28] (tasks/run-application/run-stateless-application-deployment.md) This YAML file sets `replicas` to 4, which specifies that the Deployment
[m29] (tutorials/stateful-application/basic-stateful-set.md) This is accomplished by updating the `replicas` field.
[m30] (tutorials/stateful-application/basic-stateful-set.md) with `replicas` equal to 2, once `web-0` had been recreated, and once
[m31] (tutorials/stateful-application/cassandra.md) The line you need to change is the `replicas` field.
[m32] (tutorials/stateful-application/zookeeper.md) Because the `replicas` field of the `zk` StatefulSet is set to `3`, the Set's controller creates three Pods with their hostnames set to `zk-0`, `zk-1`, and

### candidate_id: ab80f3a65141f8f8

Term: `replicationcontrollers`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) and [`replicationcontrollers`](),
[m2] (concepts/policy/resource-quotas.md) | `replicationcontrollers` | The total number of ReplicationControllers that can exist in the namespace.
[m3] (reference/kubectl/overview.md) | `replicationcontrollers` | `rc` | | true | ReplicationController |

### candidate_id: dfad38ae82da83b4

Term: `requests`  
Kind: inline_code/other

Sentences:

[m1] (concepts/policy/resource-quotas.md) As overcommit is not allowed for extended resources, it makes no sense to specify both `requests`
[m2] (tasks/administer-cluster/cpu-management-policies.md) `requests` access to exclusive CPUs on the node.
[m3] (tasks/administer-cluster/cpu-management-policies.md) CPU `requests` also run on CPUs in the shared pool.
[m4] (tasks/administer-cluster/cpu-management-policies.md) both part of a `Guaranteed` pod and have integer CPU `requests` are assigned
[m5] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `BestEffort` QoS class because no resource `requests` or
[m6] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Burstable` QoS class because resource `requests` do not
[m7] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Burstable` QoS class because resource `requests` do not
[m8] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m9] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m10] (tasks/administer-cluster/cpu-management-policies.md) and `requests` are set equal to `limits` when not explicitly specified.
[m11] (tasks/administer-cluster/reserve-compute-resources.md) Scheduler ensures that the total memory `requests` across all pods on this node does
[m12] (tasks/administer-cluster/topology-manager.md) This pod runs in the `BestEffort` QoS class because no resource `requests` or
[m13] (tasks/administer-cluster/topology-manager.md) This pod with integer CPU request runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m14] (tasks/administer-cluster/topology-manager.md) This pod with sharing CPU request runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
[m15] (tasks/manage-gpus/scheduling-gpus.md) * You can specify GPU `limits` without specifying `requests` because
[m16] (tasks/manage-gpus/scheduling-gpus.md) * You can specify GPU in both `limits` and `requests` but these two values
[m17] (tasks/manage-gpus/scheduling-gpus.md) * You cannot specify GPU `requests` without specifying `limits`.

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

### candidate_id: df237bbe45ce9dae

Term: `resource`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/abac.md) - `resource`, type string; a resource type
[m2] (reference/using-api/deprecation-policy.md) The metric has labels for `group`, `version`, `resource`, `subresource` that can be joined
[m3] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.
[m4] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.
[m5] (tasks/administer-cluster/encrypt-data.md) `resources.resources` field is an array of Kubernetes resource names (`resource` or `resource.group`)

### candidate_id: e5595e4f210a9e01

Term: `resourceVersion`  
Kind: inline_code/camel_field

Sentences:

[m1] (reference/using-api/api-concepts.md) Every Kubernetes object has a `resourceVersion` field representing the version of that resource as stored in the underlying database.
[m2] (reference/using-api/api-concepts.md) When retrieving a collection of resources (either namespace or cluster scoped), the response from the server will contain a `resourceVersion` value that can be used to initiate a watch against the server.
[m3] (reference/using-api/api-concepts.md) The server will return all changes (creates, deletes, and updates) that occur after the supplied `resourceVersion`.
[m4] (reference/using-api/api-concepts.md) If the client watch is disconnected they can restart a new watch from the last returned `resourceVersion`, or perform a new collection request and begin again.
[m5] (reference/using-api/api-concepts.md) …lients must handle the case by recognizing the status code `410 Gone`, clearing their local cache, performing a list operation, and starting the watch from the `resourceVersion` returned by that new list operation.…
[m6] (reference/using-api/api-concepts.md) It is a special kind of event to mark that all changes up to a given `resourceVersion` the client is requesting have already been sent.
[m7] (reference/using-api/api-concepts.md) Object returned in that event is of the type requested by the request, but only `resourceVersion` field is set, e.g.:
[m8] (reference/using-api/api-concepts.md) Note that the `resourceVersion` of the list remains constant across each request, indicating the server is showing us a consistent snapshot of the pods.
[m9] (reference/using-api/api-concepts.md) * `resourceVersion`: tracks the persisted version of the object
[m10] (reference/using-api/api-concepts.md) The get, list and watch operations support the `resourceVersion` parameter.
[m11] (reference/using-api/api-concepts.md) The exact meaning of this parameter differs depending on the operation and the value of `resourceVersion`.
[m12] (reference/using-api/api-concepts.md) `resourceVersion` is set.
[m13] (reference/using-api/api-concepts.md) If `resourceVersion` is unset, `resourceVersionMatch`
[m14] (reference/using-api/api-concepts.md) newer `resourceVersion` or fall back to `resourceVersion=""`.
[m15] (reference/using-api/api-concepts.md) verify that the `resourceVersion` in the `ListMeta` of the response matches
[m16] (reference/using-api/api-concepts.md) the requested `resourceVersion`, and handle the case where it does not.
[m17] (reference/using-api/api-concepts.md) a known `resourceVersion` is preferable since it can achieve better performance and scalability
[m18] (reference/using-api/api-concepts.md) of your cluster than leaving `resourceVersion` and `resourceVersionMatch` unset, which requires
[m19] (reference/using-api/server-side-apply.md) * the object doesn't have to be read beforehand, `resourceVersion` doesn't have
[m20] (tasks/configure-pod-container/configure-service-account.md) Using your editor of choice (for example `vi`), open the `sa.yaml` file, delete line with key `resourceVersion`, add lines with `imagePullSecrets:` and save.

### candidate_id: 28a090f3be334fde

Term: `resources`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) For the `name` field in subjects, and the `verbs`, `apiGroups`, `resources`,
[m2] (concepts/scheduling-eviction/resource-bin-packing.md) `shape` and `resources`.
[m3] (concepts/scheduling-eviction/resource-bin-packing.md) The `resources` parameter consists of `name` of the resource
[m4] (concepts/scheduling-eviction/resource-bin-packing.md) `resources` is an optional parameter which defaults to:
[m5] (concepts/workloads/pods/ephemeral-containers.md) - Pod resource allocations are immutable, so setting `resources` is disallowed.
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) * `resources` lists one or more resources to match.
[m7] (tasks/administer-cluster/encrypt-data.md) Each `resources` array item is a separate config and contains a complete configuration.
[m8] (tasks/manage-kubernetes-objects/kustomization.md) The `resources` field, in the `kustomization.yaml` file, defines the list of resources to include in a configuration.
[m9] (tasks/manage-kubernetes-objects/kustomization.md) Set the path to a resource's configuration file in the `resources` list.

### candidate_id: 88c93b4ec34a2556

Term: `resources:requests`  
Kind: inline_code/key_value

Sentences:

[m1] (tasks/configure-pod-container/assign-cpu-resource.md) To specify a CPU request for a container, include the `resources:requests` field
[m2] (tasks/configure-pod-container/assign-memory-resource.md) To specify a memory request for a Container, include the `resources:requests` field
[m3] (tasks/configure-pod-container/extended-resource.md) To request an extended resource, include the `resources:requests` field in your

### candidate_id: be6b9e03efb98664

Term: `restartPolicy`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) Once a pod reaches completion (has a `restartPolicy` of `Never` or `OnFailure` and is in the `Succeeded` or `Failed` pod phase, or has been deleted and all containers have a terminated state) the series is no longer reported since the scheduler is now free to schedule other pods to run.
[m2] (concepts/workloads/controllers/job.md) See [pod lifecycle]() for more information on `restartPolicy`.
[m3] (concepts/workloads/controllers/job.md) Keep in mind that the `restartPolicy` applies to the Pod, and not to the Job itself: there is no automatic Job restart once the Job status is `type: Failed`.
[m4] (concepts/workloads/pods/init-containers.md) However, if the Pod has a `restartPolicy` of Never, and an init container fails during startup of that Pod, Kubernetes treats the overall Pod as failed.
[m5] (concepts/workloads/pods/init-containers.md) exits with failure, it is retried according to the Pod `restartPolicy`.
[m6] (concepts/workloads/pods/init-containers.md) if the Pod `restartPolicy` is set to Always, the init containers use
[m7] (concepts/workloads/pods/init-containers.md) `restartPolicy` OnFailure.
[m8] (concepts/workloads/pods/init-containers.md) * All containers in a Pod are terminated while `restartPolicy` is set to Always,
[m9] (concepts/workloads/pods/pod-lifecycle.md) The `spec` of a Pod has a `restartPolicy` field with possible values Always, OnFailure,
[m10] (concepts/workloads/pods/pod-lifecycle.md) The `restartPolicy` applies to all containers in the Pod.
[m11] (concepts/workloads/pods/pod-lifecycle.md) `restartPolicy` only
[m12] (concepts/workloads/pods/pod-lifecycle.md) with the Pod's `restartPolicy`.
[m13] (concepts/workloads/pods/pod-lifecycle.md) specify a liveness probe, and specify a `restartPolicy` of Always or OnFailure.
[m14] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) subject to the pod's `restartPolicy`.
[m15] (tasks/configure-pod-container/translate-compose-kubernetes.md) | `docker-compose` `restart` | object created | Pod `restartPolicy` |

### candidate_id: e42fb0773022504b

Term: `roles`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/authorization.md) * `bind` and `escalate` verbs on `roles` and `clusterroles` resources in the `rbac.authorization.k8s.io` API group.
[m2] (reference/access-authn-authz/rbac.md) You are granted explicit permission to perform the `escalate` verb on the `roles` or `clusterroles` resource in the `rbac.authorization.k8s.io` API group.
[m3] (reference/access-authn-authz/rbac.md) * or explicitly allow specifying any permission in a `Role` or `ClusterRole` by giving them permission to perform the `escalate` verb on `roles` or `clusterroles` resources in the `rbac.authorization.k8s.io` API group
[m4] (reference/kubectl/overview.md) | `roles` | | rbac.authorization.k8s.io | true | Role |

### candidate_id: d09f44f57aad78d1

Term: `rules`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) A FlowSchema matches a given request if at least one of its `rules`
[m2] (concepts/services-networking/ingress.md) `hosts` in the `tls` section need to explicitly match the `host` in the `rules`
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) When an apiserver receives a request that matches one of the `rules`, the
[m4] (reference/access-authn-authz/extensible-admission-controllers.md) In v1.15+, `matchPolicy` lets a webhook define how its `rules` are used to match incoming requests.
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) * `Equivalent` means a request should be intercepted if modifies a resource listed in `rules`, even via another API group or version.
[m6] (reference/access-authn-authz/rbac.md) uses to match other ClusterRole objects that should be combined into the `rules`
[m7] (reference/access-authn-authz/rbac.md) the `rules` section.
[m8] (tasks/debug-application-cluster/audit.md) Note that the `rules` field __must__ be provided in the audit policy file.
[m9] (tasks/debug-application-cluster/monitor-node-health.md) To detect new problems, you can extend the `rules` field in `config/kernel-monitor.json`

### candidate_id: 71ad3da02a2612d9

Term: `run`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/overview.md) `run` | <code>kubectl run NAME --image=image [--env="key=value"] [--port=port] [--dry-run=server&#124;client&#124;none] [--overrides=inline-json] [flags]</code> | Run a specified image on the cluster.
[m2] (tasks/debug-application-cluster/crictl.md) `run` | `run` | Run a command in a new container |
[m3] (tasks/manage-kubernetes-objects/imperative-command.md) - `run`: Create a new Pod to run a Container.

### candidate_id: d181d0a885169f42

Term: `runAsUser`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/policy/pod-security-policy.md) | The user and group IDs of the container | [`runAsUser`, `runAsGroup`, `supplementalGroups`]() |
[m2] (concepts/policy/pod-security-policy.md) `runAsUser` or have the `USER` directive defined (using a numeric UID) in the
[m3] (concepts/policy/pod-security-policy.md) Pods which have specified neither `runAsNonRoot` nor `runAsUser` settings
[m4] (concepts/policy/pod-security-policy.md) Allows any `runAsUser` to be specified.
[m5] (tasks/configure-pod-container/configure-runasusername.md) This is roughly equivalent of the Linux-specific `runAsUser` setting, allowing you to run applications in a container as a different username than the default.
[m6] (tasks/configure-pod-container/security-context.md) In the configuration file, the `runAsUser` field specifies that for any Containers in
[m7] (tasks/configure-pod-container/security-context.md) The output shows that the processes are running as user 1000, which is the value of `runAsUser`:
[m8] (tasks/configure-pod-container/security-context.md) of `runAsUser` specified for the Container.
[m9] (tutorials/stateful-application/zookeeper.md) As the `runAsUser` field of the `securityContext` object is set to 1000,

### candidate_id: 289e058affc4944b

Term: `runtime/default`  
Kind: inline_code/path

Sentences:

[m1] (concepts/policy/pod-security-policy.md) - `runtime/default` - The default container runtime profile is used.
[m2] (concepts/policy/pod-security-policy.md) Use `runtime/default` instead.
[m3] (setup/release/notes.md) - Fixed a regression which prevented pods with `docker/default` seccomp annotations from being created in 1.19 if a PodSecurityPolicy was in place which did not allow `runtime/default` seccomp profiles.
[m4] (setup/release/notes.md) - Fixed a regression which prevented pods with `docker/default` seccomp annotations from being created in 1.19 if a PodSecurityPolicy was in place which did not allow `runtime/default` seccomp profiles.
[m5] (setup/release/notes.md) - Dockershim security: pod sandbox now always run with `no-new-privileges` and `runtime/default` seccomp profile
[m6] (setup/release/notes.md) - Kuberuntime security: pod sandbox now always runs with `runtime/default` seccomp profile
[m7] (tutorials/clusters/apparmor.md) * `runtime/default` to apply the runtime's default profile
[m8] (tutorials/clusters/apparmor.md) - `runtime/default`: Refers to the default runtime profile.
[m9] (tutorials/clusters/seccomp.md) `runtime/default` annotation or setting the seccomp type in the security context

### candidate_id: 0a454b2c297d001b

Term: `scale`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/extensible-admission-controllers.md) for a request to update the `scale` subresource of an `apps/v1` `Deployment`:
[m2] (reference/kubectl/overview.md) `scale` | <code>kubectl scale (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) --replicas=COUNT [--resource-version=version] [--current-replicas=count] [flags]</code> | Update the size of the specified replication controller.
[m3] (tasks/manage-kubernetes-objects/imperative-command.md) - `scale`: Horizontally scale a controller to add or remove Pods by updating the replica count of the controller.
[m4] (tasks/run-application/configure-pdb.md) is the `scale` of the controller managing the pods being selected by the

### candidate_id: 1d86092a540b6b47

Term: `scope`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/extensible-admission-controllers.md) * `scope` specifies a scope to match.
[m2] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.
[m3] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.
[m4] (tasks/administer-cluster/topology-manager.md) In order to customise how this alignment is carried out, the Topology Manager provides two distinct knobs: `scope` and `policy`.
[m5] (tasks/administer-cluster/topology-manager.md) The `scope` defines the granularity at which you would like resource alignment to be performed (e.g.
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) either namespaced or cluster-scoped, as specified in the CRD's `scope` field.

### candidate_id: e76a7fe2d6b41e5f

Term: `scp`  
Kind: inline_code/other

Sentences:

[m1] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) and `scp` using that other user instead.
[m2] (setup/production-environment/tools/kubeadm/high-availability.md) In the following example we are using `ssh` and `scp`:
[m3] (setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md) For example `ssh` and `scp`

### candidate_id: ab5d0a3c1fc9f7a4

Term: `secret`  
Kind: inline_code/other

Sentences:

[m1] (concepts/storage/ephemeral-volumes.md) `emptyDir`, `configMap`, `downwardAPI`, `secret` are provided as
[m2] (concepts/storage/ephemeral-volumes.md) `downwardAPI` and `secret` volume types: the storage is managed locally on each
[m3] (concepts/storage/storage-classes.md) add the `create` permission of resource `secret` for clusterrole
[m4] (concepts/storage/volumes.md) * [`secret`]()
[m5] (concepts/storage/volumes.md) A `secret` volume is used to pass sensitive information, such as passwords, to
[m6] (concepts/storage/volumes.md) `secret` volumes are
[m7] (reference/kubectl/jsonpath.md) `?()` | filter | `{.users[?(@.name=="e2e")].user.password}` | `secret`
[m8] (tasks/configure-pod-container/configure-projected-volume-storage.md) Currently, `secret`, `configMap`, `downwardAPI`,
[m9] (tasks/configure-pod-container/security-context.md) [`secret`](),

### candidate_id: 8f5683de9192d1ae

Term: `secretGenerator`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/secret.md) You can also create a `kustomization.yaml` with a `secretGenerator` field containing ssh keys.
[m2] (concepts/configuration/secret.md) You can create a `kustomization.yaml` with a `secretGenerator` field or run
[m3] (tasks/configmap-secret/managing-secret-using-kustomize.md) You can generate a Secret by defining a `secretGenerator` in a
[m4] (tasks/configmap-secret/managing-secret-using-kustomize.md) You can also define the `secretGenerator` in the `kustomization.yaml`
[m5] (tasks/manage-kubernetes-objects/kustomization.md) Kustomize has `secretGenerator` and `configMapGenerator`, which generate Secret and ConfigMap from files or literals.
[m6] (tasks/manage-kubernetes-objects/kustomization.md) To generate a Secret from a file, add an entry to the `files` list in `secretGenerator`.
[m7] (tasks/manage-kubernetes-objects/kustomization.md) To generate a Secret from a literal key-value pair, add an entry to `literals` list in `secretGenerator`.

### candidate_id: 07087ba56007de2d

Term: `securityContext`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/policy/pod-security-policy.md) `securityContext` of Pods or containers to [control use of seccomp
[m2] (tasks/configure-pod-container/configure-runasusername.md) To specify the username with which to execute the Pod's container processes, include the `securityContext` field ([PodSecurityContext]() in the Pod specification, and within it, the `windowsOptions` ([WindowsSecurityContextOptions]() field containing the `runAsUserName` field.
[m3] (tasks/configure-pod-container/configure-runasusername.md) To specify the username with which to execute a Container's processes, include the `securityContext` field ([SecurityContext]()) in the Container manifest, and within it, the `windowsOptions` ([WindowsSecurityContextOptions]() field containing the `runAsUserName` field.
[m4] (tasks/configure-pod-container/security-context.md) To specify security settings for a Pod, include the `securityContext` field
[m5] (tasks/configure-pod-container/security-context.md) The `securityContext` field is a
[m6] (tasks/configure-pod-container/security-context.md) Here is a configuration file for a Pod that has a `securityContext` and an `emptyDir` volume:
[m7] (tasks/configure-pod-container/security-context.md) volume to match the `fsGroup` specified in a Pod's `securityContext` when that volume is
[m8] (tasks/configure-pod-container/security-context.md) You can use the `fsGroupChangePolicy` field inside a `securityContext`
[m9] (tasks/configure-pod-container/security-context.md) To specify security settings for a Container, include the `securityContext` field
[m10] (tasks/configure-pod-container/security-context.md) The `securityContext` field is a
[m11] (tasks/configure-pod-container/security-context.md) and the Container have a `securityContext` field:
[m12] (tasks/configure-pod-container/security-context.md) `capabilities` field in the `securityContext` section of the Container manifest.
[m13] (tasks/configure-pod-container/security-context.md) in the `securityContext` section of your Pod or Container manifest.
[m14] (tasks/configure-pod-container/security-context.md) the `securityContext` section of your Pod or Container manifest.
[m15] (tutorials/stateful-application/zookeeper.md) As the `runAsUser` field of the `securityContext` object is set to 1000,
[m16] (tutorials/stateful-application/zookeeper.md) Because the `fsGroup` field of the `securityContext` object is set to 1000, the ownership of the Pods' PersistentVolumes is set to the zookeeper group, and the ZooKeeper process is able to read and write its data.

### candidate_id: 25f9b830f0c67cdc

Term: `sed`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/service.md) * `sed`: shortest expected delay
[m2] (concepts/workloads/pods/init-containers.md) `sed`, `awk`, `python`, or `dig` during setup.
[m3] (tasks/job/parallel-processing-expansion.md) For basic templating you need the command-line utility `sed`.
[m4] (tasks/job/parallel-processing-expansion.md) The following shell snippet uses `sed` to replace the string `$ITEM` with the loop

### candidate_id: 33b8b295791722d6

Term: `selector`  
Kind: inline_code/other

Sentences:

[m1] (concepts/storage/persistent-volumes.md) When a PVC specifies a `selector` in addition to requesting a StorageClass,
[m2] (concepts/storage/persistent-volumes.md) Currently, a PVC with a non-empty `selector` can't have a PV dynamically provisioned for it.
[m3] (tasks/run-application/configure-pdb.md) 5 or more healthy pods among those selected by the PodDisruptionBudget's `selector`.
[m4] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) `name` and `selector`, as above, and use the `External` metric type instead of `Object`.

### candidate_id: 525a02d43dd4f192

Term: `service`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) The set of pods that a `service` targets is defined with a label selector.
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) a service reference by specifying the `service` field instead.
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) The `service` stanza inside `clientConfig` is a reference to the service for this webhook.
[m4] (reference/access-authn-authz/extensible-admission-controllers.md) If the webhook is running within the cluster, then you should use `service` instead of `url`.
[m5] (tasks/extend-kubernetes/configure-aggregation-layer.md) The `service` stanza is a reference to the service for an extension apiserver.
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) a service reference by specifying the `service` field instead.
[m7] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) The `service` stanza inside `webhookClientConfig` is a reference to the service for a conversion webhook.
[m8] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) If the webhook is running within the cluster, then you should use `service` instead of `url`.

### candidate_id: 0aecc59dd8ba29a3

Term: `service-cluster-ip-range`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/dual-stack.md) When you create this Service, Kubernetes assigns a cluster IP for the Service from the first configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy` to `SingleStack`.
[m2] (concepts/services-networking/service.md) `service-cluster-ip-range` CIDR range that is configured for the API server.
[m3] (reference/setup-tools/kubeadm/implementation-details.md) - The `service-cluster-ip-range` to use for services
[m4] (tasks/network/validate-dual-stack.md) Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
[m5] (tasks/network/validate-dual-stack.md) Kubernetes will assign a cluster IP for the Service from the IPv6 range configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.

### candidate_id: 3f1389f36916a83c

Term: `serviceAccountName`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/secret.md) `serviceAccountName` field of the
[m2] (reference/access-authn-authz/authentication.md) `serviceAccountName` field of a `PodSpec`.
[m3] (reference/access-authn-authz/authentication.md) `serviceAccountName` is usually omitted because this is done automatically.
[m4] (reference/access-authn-authz/rbac.md) This requires the application to specify a `serviceAccountName` in its pod spec,
[m5] (reference/access-authn-authz/rbac.md) If an application does not specify a `serviceAccountName`, it uses the "default" service account.
[m6] (reference/access-authn-authz/rbac.md) in the namespace that does not specify a `serviceAccountName`.
[m7] (reference/access-authn-authz/service-accounts-admin.md) If the pod does not have a `serviceAccountName` set, it sets the
[m8] (reference/access-authn-authz/service-accounts-admin.md) `serviceAccountName` to `default`.
[m9] (reference/access-authn-authz/service-accounts-admin.md) It ensures that the `serviceAccountName` referenced by the pod exists, and
[m10] (reference/access-authn-authz/service-accounts-admin.md) of the ServiceAccount referenced by `serviceAccountName` are added to the pod.

### candidate_id: f97925abf8a29a1f

Term: `services`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) Some Kubernetes objects, such as [`services`]()
[m2] (concepts/policy/resource-quotas.md) | `services` | The total number of Services that can exist in the namespace.
[m3] (reference/kubectl/overview.md) | `services` | `svc` | | true | Service |
[m4] (reference/using-api/api-concepts.md) * A **resource type** is the name used in the URL (`pods`, `namespaces`, `services`)

### candidate_id: c3f718334a8bdbd2

Term: `serving`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/endpoint-slices.md) The three conditions are `ready`, `serving`, and `terminating`.
[m2] (concepts/services-networking/endpoint-slices.md) to the `serving` condition to inspect the readiness of terminating Pods.
[m3] (concepts/services-networking/endpoint-slices.md) `serving` is identical to the `ready` condition, except it does not account for terminating states.
[m4] (concepts/services-networking/endpoint-slices.md) Although `serving` is almost identical to `ready`, it was added to prevent break the existing meaning
[m5] (concepts/services-networking/endpoint-slices.md) endpoints, and a new condition `serving` was added in v1.20 so that clients can track readiness
[m6] (setup/release/notes.md) - Add a `serving` and `terminating` condition to the EndpointSlice API.
[m7] (setup/release/notes.md) `serving` tracks the readiness of endpoints regardless of their terminating state.
[m8] (setup/release/notes.md) `serving` tracks the readiness of endpoints regardless of their terminating state.
[m9] (tasks/administer-cluster/enabling-endpointslices.md) - The `EndpointSliceTerminating` feature gate controls access to the `serving`

### candidate_id: 099512e5a2176638

Term: `set`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/overview.md) `set` | `kubectl set SUBCOMMAND [options]` | Configure application resources.
[m2] (reference/using-api/server-side-apply.md) | `//+listType` | `x-kubernetes-list-type` | `atomic`/`set`/`map` | Applicable to lists.
[m3] (reference/using-api/server-side-apply.md) `atomic` and `set` apply to lists with scalar elements only.
[m4] (reference/using-api/server-side-apply.md) If `set` or `map`, different managers can manage entries separately.
[m5] (tasks/manage-kubernetes-objects/imperative-command.md) - `set` `<field>`: Set an aspect of an object.
[m6] (tasks/manage-kubernetes-objects/imperative-command.md) `set` and `create` to specify a value for the field before object
[m7] (tasks/manage-kubernetes-objects/imperative-command.md) `set` command, and then back to the `create` command.

### candidate_id: 406b92d297df83a3

Term: `spec`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/configmap.md) Kubernetes objects that have a `spec`, a ConfigMap has `data` and `binaryData`
[m2] (concepts/configuration/configmap.md) You can write a Pod `spec` that refers to a ConfigMap and configures the container(s)
[m3] (concepts/overview/working-with-objects/kubernetes-objects.md) the object's configuration: the object *`spec`* and the object *`status`*.
[m4] (concepts/overview/working-with-objects/kubernetes-objects.md) For objects that have a `spec`, you have to set this when you create the object,
[m5] (concepts/overview/working-with-objects/kubernetes-objects.md) might set the Deployment `spec` to specify that you want three replicas of
[m6] (concepts/overview/working-with-objects/kubernetes-objects.md) * `spec` - What state you desire for the object
[m7] (concepts/overview/working-with-objects/kubernetes-objects.md) The precise format of the object `spec` is different for every Kubernetes object, and contains nested fields specific to that object.
[m8] (concepts/overview/working-with-objects/kubernetes-objects.md) For example, the `spec` format for a Pod can be found in
[m9] (concepts/overview/working-with-objects/kubernetes-objects.md) and the `spec` format for a Deployment can be found in
[m10] (concepts/workloads/controllers/job.md) has an identical [`spec`]().
[m11] (concepts/workloads/pods/init-containers.md) init containers complete, the Pod runs the app container from its `spec` section.
[m12] (concepts/workloads/pods/pod-lifecycle.md) The `spec` of a Pod has a `restartPolicy` field with possible values Always, OnFailure,
[m13] (concepts/workloads/pods/pod-lifecycle.md) To use this, set `readinessGates` in the Pod's `spec` to
[m14] (reference/access-authn-authz/abac.md) - `spec` property set to a map with the following properties:
[m15] (reference/access-authn-authz/authentication.md) The response body's `spec` field is ignored and may be omitted.
[m16] (reference/access-authn-authz/webhook.md) `spec` field is ignored and may be omitted.
[m17] (tasks/administer-cluster/reconfigure-kubelet.md) In your text editor, add the following YAML under `spec`:
[m18] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) section of the `spec`:
[m19] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) This means that the `something` field in the specified `spec` object is pruned, but everything outside is not.
[m20] (tasks/inject-data-application/podpreset.md) View the `spec` of the ReplicaSet:
[m21] (tasks/inject-data-application/podpreset.md) The ReplicaSet object's `spec` was not changed, nor does the ReplicaSet contain a
[m22] (tasks/manage-kubernetes-objects/declarative-config.md) `annotations`,`spec` and `metadata` are all maps.
[m23] (tasks/manage-kubernetes-objects/declarative-config.md) For instance, when merging the `spec` on a Deployment, the entire `spec` is
[m24] (tasks/manage-kubernetes-objects/declarative-config.md) Instead the subfields of `spec`, such as `replicas`, are compared
[m25] (tutorials/stateful-application/basic-stateful-set.md) StatefulSet's `spec` ensures that the `/usr/share/nginx/html` directory is
[m26] (tutorials/stateful-application/zookeeper.md) The `volumeClaimTemplates` field of the `zk` StatefulSet's `spec` specifies a PersistentVolume provisioned for each Pod.

### candidate_id: 066bb71322ad2a6f

Term: `status`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/kubernetes-objects.md) the object's configuration: the object *`spec`* and the object *`status`*.
[m2] (concepts/overview/working-with-objects/kubernetes-objects.md) The `status` describes the _current state_ of the object, supplied and updated
[m3] (concepts/workloads/pods/pod-lifecycle.md) A Pod's `status` field is a
[m4] (concepts/workloads/pods/pod-lifecycle.md) `status` | Indicates whether that condition is applicable, with possible values "`True`", "`False`", or "`Unknown`".
[m5] (reference/access-authn-authz/authentication.md) The remote service is expected to fill the `status` field of the request to indicate the success of the login.
[m6] (reference/access-authn-authz/authentication.md) authenticates against the Kubernetes API using the returned credentials in the `status`.
[m7] (reference/access-authn-authz/certificate-signing-requests.md) Users of the REST API can sign CSRs by submitting an UPDATE request to the `status`
[m8] (reference/access-authn-authz/extensible-admission-controllers.md) When rejecting a request, the webhook can customize the http code and message returned to the user using the `status` field.
[m9] (reference/access-authn-authz/extensible-admission-controllers.md) Match update requests for all `status` subresources in all API groups and versions:
[m10] (reference/access-authn-authz/webhook.md) The remote service is expected to fill the `status` field of
[m11] (tasks/manage-kubernetes-objects/declarative-config.md) Manually remove the `status` field from the configuration file.

