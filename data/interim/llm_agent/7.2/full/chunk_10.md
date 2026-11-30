# 7.2 input chunk_10 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: c2c386a27a9b8498

Term: `stdout`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/logging.md) Everything a containerized application writes to `stdout` and `stderr` is handled and redirected somewhere by a container engine.
[m2] (concepts/cluster-administration/logging.md) * The sidecar container streams application logs to its own `stdout`.
[m3] (concepts/cluster-administration/logging.md) By having your sidecar containers stream to their own `stdout` and `stderr`
[m4] (concepts/cluster-administration/logging.md) Each individual sidecar container prints log to its own `stdout`
[m5] (concepts/cluster-administration/logging.md) for writing to `stdout` or `stderr`.
[m6] (concepts/cluster-administration/logging.md) `stdout` and `stderr` are handled by the kubelet, you can use built-in tools
[m7] (concepts/cluster-administration/logging.md) stream, even if you managed to redirect both components to the `stdout` stream of
[m8] (concepts/cluster-administration/logging.md) the logs to its own `stdout` stream.
[m9] (concepts/cluster-administration/logging.md) then streaming them to `stdout` can double disk usage.
[m10] (concepts/cluster-administration/logging.md) However, it's recommended to use `stdout` and `stderr` directly and leave rotation
[m11] (reference/access-authn-authz/authentication.md) The executed command prints an `ExecCredential` object to `stdout`.
[m12] (reference/kubectl/docker-cli-to-kubectl.md) Unlike `docker run ...`, if you specify `--attach`, then you attach `stdin`, `stdout` and `stderr`.

### candidate_id: 5ee1b425768a5d52

Term: `storageClassName`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/storage/dynamic-provisioning.md) `storageClassName` field of the `PersistentVolumeClaim` object.
[m2] (concepts/storage/dynamic-provisioning.md) `PersistentVolumeClaim` with `storageClassName` unspecified, the
[m3] (concepts/storage/dynamic-provisioning.md) `storageClassName` field pointing to the default storage class.
[m4] (concepts/storage/dynamic-provisioning.md) a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot
[m5] (concepts/storage/persistent-volumes.md) `storageClassName` attribute to the name of a
[m6] (concepts/storage/persistent-volumes.md) A PV with no `storageClassName` has no class and can only be bound
[m7] (concepts/storage/persistent-volumes.md) of the `storageClassName` attribute.
[m8] (concepts/storage/persistent-volumes.md) using the attribute `storageClassName`.
[m9] (concepts/storage/persistent-volumes.md) Only PVs of the requested class, ones with the same `storageClassName` as the PVC, can
[m10] (concepts/storage/persistent-volumes.md) A PVC with its `storageClassName` set
[m11] (concepts/storage/persistent-volumes.md) A PVC with no `storageClassName` is not quite the same and is treated differently
[m12] (concepts/storage/persistent-volumes.md) All PVCs that have no `storageClassName` can be bound only to
[m13] (concepts/storage/persistent-volumes.md) All PVCs that have no `storageClassName` can be bound only to PVs that
[m14] (concepts/storage/persistent-volumes.md) In this case, the PVCs that have no `storageClassName` are treated the
[m15] (concepts/storage/persistent-volumes.md) same way as PVCs that have their `storageClassName` set to `""`.
[m16] (concepts/storage/persistent-volumes.md) of `storageClassName` attribute.
[m17] (tasks/administer-cluster/change-default-storage-class.md) or more of them are marked as default, a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot be created.

### candidate_id: 3f74b8297f156a41

Term: `storageclass.kubernetes.io/is-default-class`  
Kind: inline_code/path

Sentences:

[m1] (concepts/storage/dynamic-provisioning.md) `storageclass.kubernetes.io/is-default-class` annotation to it.
[m2] (concepts/storage/persistent-volumes.md) annotation `storageclass.kubernetes.io/is-default-class` equal to `true` in
[m3] (tasks/administer-cluster/change-default-storage-class.md) `storageclass.kubernetes.io/is-default-class` set to `true`.

### candidate_id: 88f8640ab1bae207

Term: `system-node-critical`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/pod-priority-preemption.md) `system-cluster-critical` and `system-node-critical`.
[m2] (reference/setup-tools/kubeadm/implementation-details.md) - All static Pods use the `system-node-critical` priority class
[m3] (tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md) To mark a Pod as critical, set priorityClassName for that Pod to `system-cluster-critical` or `system-node-critical`.
[m4] (tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md) `system-node-critical` is the highest available priority, even higher than `system-cluster-critical`.

### candidate_id: 6524498149807709

Term: `system:authenticated`  
Kind: inline_code/key_value

Sentences:

[m1] (reference/access-authn-authz/abac.md) `system:authenticated` matches all authenticated requests.
[m2] (reference/access-authn-authz/authentication.md) The `system:authenticated` group is included in the list of groups for all authenticated users.
[m3] (tasks/configure-pod-container/configure-service-account.md) `system:authenticated` or `system:unauthenticated` depending on their security

### candidate_id: e44d6881bff2b84b

Term: `system:bootstrappers`  
Kind: inline_code/key_value

Sentences:

[m1] (concepts/configuration/secret.md) authenticated as in addition to the `system:bootstrappers` group.
[m2] (reference/access-authn-authz/authentication.md) included in the `system:bootstrappers` group.
[m3] (reference/access-authn-authz/bootstrap-tokens.md) of the group `system:bootstrappers`.

### candidate_id: bf035d52d73ccaae

Term: `system:kube-scheduler`  
Kind: inline_code/key_value

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) `system:kube-scheduler` users and service accounts in the `kube-system`
[m2] (reference/setup-tools/kubeadm/implementation-details.md) This client cert should have the CN `system:kube-scheduler`, as defined by default [RBAC core components roles]()
[m3] (tasks/extend-kubernetes/configure-multiple-schedulers.md) `system:kube-scheduler` to it so that it can acquire the same privileges as `kube-scheduler`.
[m4] (tasks/extend-kubernetes/configure-multiple-schedulers.md) If RBAC is enabled on your cluster, you must update the `system:kube-scheduler` cluster role.

### candidate_id: ebd56b3da3886b46

Term: `system:masters`  
Kind: inline_code/key_value

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) special `exempt` FlowSchema classifies all requests from the `system:masters`
[m2] (reference/access-authn-authz/admission-controllers.md) of `system:masters`.
[m3] (reference/access-authn-authz/authentication.md) Common values might be `system:masters` or `devops-team`.
[m4] (reference/access-authn-authz/certificate-signing-requests.md) The `CertificateSubjectRestriction` admission plugin is enabled by default to restrict `system:masters`,
[m5] (reference/setup-tools/kubeadm/implementation-details.md) This certificate should be in the `system:masters` organization
[m6] (reference/setup-tools/kubeadm/implementation-details.md) The embedded client certificate for admin should be in the `system:masters` organization, as defined by default

### candidate_id: 5fd2e68ee7015587

Term: `system:nodes`  
Kind: inline_code/key_value

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) * The `system` priority level is for requests from the `system:nodes` group,
[m2] (reference/access-authn-authz/admission-controllers.md) kubelets must use credentials in the `system:nodes` group, with a username in the form `system:node:<nodeName>`.
[m3] (reference/access-authn-authz/node.md) being in the `system:nodes` group, with a username of `system:node:<nodeName>`.
[m4] (reference/access-authn-authz/node.md) Kubelets outside the `system:nodes` group would not be authorized by the `Node` authorization mode,
[m5] (reference/access-authn-authz/node.md) In some deployments, kubelets have credentials that place them in the `system:nodes` group,
[m6] (reference/access-authn-authz/node.md) Upgraded pre-1.7 clusters using [RBAC]() will continue functioning as-is because the `system:nodes` group binding will already exist.
[m7] (reference/access-authn-authz/node.md) In 1.6, the `system:node` cluster role was automatically bound to the `system:nodes` group when using the [RBAC Authorization mode]().
[m8] (reference/access-authn-authz/node.md) In 1.7, the automatic binding of the `system:nodes` group to the `system:node` role is deprecated
[m9] (reference/access-authn-authz/node.md) the automatic binding of the `system:nodes` group to the `system:node` role is not created in 1.7.
[m10] (reference/setup-tools/kubeadm/implementation-details.md) - Be in the `system:nodes` organization, as required by the [Node Authorization]() module
[m11] (reference/setup-tools/kubeadm/implementation-details.md) (that is `system:bootstrappers:kubeadm:default-node-token` and `system:nodes` groups)
[m12] (reference/setup-tools/kubeadm/implementation-details.md) This is implemented by creating ClusterRoleBinding named `kubeadm:node-autoapprove-certificate-rotation` between the `system:nodes` group

### candidate_id: fccfb3367a8d078a

Term: `system:unauthenticated`  
Kind: inline_code/key_value

Sentences:

[m1] (reference/access-authn-authz/abac.md) `system:unauthenticated` matches all unauthenticated requests.
[m2] (reference/access-authn-authz/authentication.md) `system:unauthenticated`.
[m3] (reference/access-authn-authz/authentication.md) `system:anonymous` user or the `system:unauthenticated` group, so legacy policy rules
[m4] (reference/setup-tools/kubeadm/implementation-details.md) users in RBAC group `system:unauthenticated`).
[m5] (reference/setup-tools/kubeadm/implementation-details.md) - First, the CA certificate is retrieved via insecure connection (this is possible because `kubeadm init` granted access to `cluster-info` users for `system:unauthenticated` )
[m6] (tasks/configure-pod-container/configure-service-account.md) `system:authenticated` or `system:unauthenticated` depending on their security

### candidate_id: 8829f244f56e038c

Term: `systemd`  
Kind: inline_code/other

Sentences:

[m1] (concepts/storage/volumes.md) Edit your Docker's `systemd` service file.
[m2] (concepts/workloads/controllers/daemonset.md) `init`, `upstartd`, or `systemd`).
[m3] (reference/setup-tools/kubeadm/kubeadm-init.md) The `kubeadm` package ships with a configuration file for running the `kubelet` by `systemd`.
[m4] (setup/production-environment/container-runtimes.md) for the kubelet and Docker, but `systemd` for the rest of the processes, become unstable under
[m5] (setup/production-environment/container-runtimes.md) Changing the settings such that your container runtime and kubelet use `systemd` as the cgroup driver
[m6] (setup/production-environment/container-runtimes.md) To use the `systemd` cgroup driver in `/etc/containerd/config.toml` with `runc`, set
[m7] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) when booting `dockerd` with `systemd` and restart `docker`.
[m8] (tasks/administer-cluster/reconfigure-kubelet.md) restarted by the OS-level service manager (such as `systemd`), it reads the new
[m9] (tasks/administer-cluster/reserve-compute-resources.md) * `systemd` is an alternative driver that manages cgroup sandboxes using
[m10] (tasks/administer-cluster/reserve-compute-resources.md) For example, if operators use the `systemd`
[m11] (tasks/administer-cluster/reserve-compute-resources.md) be configured to use the `systemd` cgroup driver.
[m12] (tasks/configure-pod-container/share-process-namespace.md) to start without PID 1 (for example, containers using `systemd`) or run

### candidate_id: 3f41304e726351ba

Term: `targetPort`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/services-networking/connect-applications-service.md) (`targetPort`: is the port the container accepts traffic on, `port`: is the
[m2] (concepts/services-networking/service.md) A Service can map _any_ incoming `port` to a `targetPort`.
[m3] (concepts/services-networking/service.md) for convenience, the `targetPort` is set to the same value as the `port`
[m4] (concepts/services-networking/service.md) `targetPort` attribute of a Service.
[m5] (tasks/debug-application-cluster/debug-application.md) Verify that the pod's `containerPort` matches up with the Service's `targetPort`
[m6] (tasks/debug-application-cluster/debug-service.md) * Is the `targetPort` correct for your Pods (some Pods use a different port than the Service)?

### candidate_id: 4de2341ad7997059

Term: `template`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) * The `template` field contains the following sub-fields:
[m2] (concepts/workloads/pods/_index.md) The sample below is a manifest for a simple Job with a `template` that starts one
[m3] (tasks/debug-application-cluster/logging-stackdriver.md) `template` field in its spec, daemonset controller will update the pods for you.
[m4] (tutorials/stateful-application/zookeeper.md) The `volumeMounts` section of the `StatefulSet`'s container `template` mounts the PersistentVolumes in the ZooKeeper servers' data directories.
[m5] (tutorials/stateful-application/zookeeper.md) The `zk` `StatefulSet`'s Pod `template` contains a `SecurityContext`.
[m6] (tutorials/stateful-application/zookeeper.md) The Pod `template` for the `zk` `StatefulSet` specifies a liveness probe.

### candidate_id: d8b4b80b5b96e32e

Term: `terminating`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/endpoint-slices.md) The three conditions are `ready`, `serving`, and `terminating`.
[m2] (concepts/workloads/pods/disruptions.md) Both pods go into the `terminating` state at the same time.
[m3] (setup/release/notes.md) - Add a `serving` and `terminating` condition to the EndpointSlice API.
[m4] (setup/release/notes.md) `terminating` is true when an endpoint is terminating.
[m5] (setup/release/notes.md) - Add a 'serving' and `terminating` condition to the EndpointSlice API.
[m6] (setup/release/notes.md) `terminating` is true when an endpoint is terminating.
[m7] (tasks/administer-cluster/enabling-endpointslices.md) and `terminating` condition fields.

### candidate_id: 93335560ac356181

Term: `terminationGracePeriodSeconds`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/containers/container-lifecycle-hooks.md) killed after its `terminationGracePeriodSeconds` expires.
[m2] (concepts/containers/container-lifecycle-hooks.md) If, for example, `terminationGracePeriodSeconds` is 60, and the hook
[m3] (concepts/containers/container-lifecycle-hooks.md) before it can stop normally, since `terminationGracePeriodSeconds` is
[m4] (concepts/workloads/pods/disruptions.md) `terminationGracePeriodSeconds` setting in its [PodSpec]().)
[m5] (concepts/workloads/pods/pod-lifecycle.md) you must modify `terminationGracePeriodSeconds` to suit this.
[m6] (tasks/configure-pod-container/attach-handler-lifecycle-event.md) * See `terminationGracePeriodSeconds` in [PodSpec]()

### candidate_id: 8b25b8d6e7ae30f1

Term: `tier`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) while the Redis master and slave would have different `tier` labels, and perhaps even an additional `role` label:
[m2] (concepts/overview/working-with-objects/labels.md) The latter selects all resources with key equal to `tier` and value distinct from `frontend`, and all resources with no labels with the `tier` key.
[m3] (concepts/overview/working-with-objects/labels.md) * The second example selects all resources with key equal to `tier` and values other than `frontend` and `backend`, and all resources with no labels with the `tier` key.
[m4] (tutorials/stateless-application/guestbook-logs-metrics-with-elk.md) This configures Metricbeat to apply the Metricbeat module `redis` when a container is detected with a label `tier` equal to the string `backend`.

### candidate_id: 58821e90d9a7d6d4

Term: `timeout`  
Kind: inline_code/other

Sentences:

[m1] (contribute/style/hugo-shortcodes/index.md) `timeout` | The timeout for requests | `30s`
[m2] (tasks/administer-cluster/kms-provider.md) * `timeout`: How long should kube-apiserver wait for kms-plugin to respond before returning an error (default is 3 seconds).
[m3] (tasks/debug-application-cluster/crictl.md) disable debugging, by specifying `timeout` or `debug` values in the configuration

### candidate_id: d80a6a294ee69814

Term: `token`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/secret.md) `token` key in the `data` field set to actual token content.
[m2] (reference/setup-tools/kubeadm/implementation-details.md) - The credentials (`ca.crt` and `token`) to the control plane come from the ServiceAccount
[m3] (tasks/configure-pod-container/configure-service-account.md) The content of `token` is elided here.

### candidate_id: e7f120bab86bdb40

Term: `topology.kubernetes.io/region`  
Kind: inline_code/path

Sentences:

[m1] (concepts/services-networking/endpoint-slices.md) * `topology.kubernetes.io/region` - The region this endpoint is in.
[m2] (concepts/services-networking/service-topology.md) `topology.kubernetes.io/zone`, and `topology.kubernetes.io/region`, but will
[m3] (reference/access-authn-authz/admission-controllers.md) * `topology.kubernetes.io/region`

### candidate_id: 4e3d9440b97b8600

Term: `topology.kubernetes.io/zone`  
Kind: inline_code/path

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) on node N if node N has a label with key `topology.kubernetes.io/zone` and some value V
[m2] (concepts/scheduling-eviction/assign-pod-node.md) such that there is at least one node in the cluster with key `topology.kubernetes.io/zone` and
[m3] (concepts/services-networking/endpoint-slices.md) * `topology.kubernetes.io/zone` - The zone this endpoint is in.
[m4] (concepts/services-networking/service-topology.md) `topology.kubernetes.io/zone`, and `topology.kubernetes.io/region`, but will
[m5] (concepts/workloads/pods/pod-topology-spread-constraints.md) `topology.kubernetes.io/zone` labels set, define your own constraints
[m6] (reference/access-authn-authz/admission-controllers.md) * `topology.kubernetes.io/zone`

### candidate_id: b577c3f8d085e45e

Term: `topologyKey`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) You express it using a `topologyKey` which is the
[m2] (concepts/scheduling-eviction/assign-pod-node.md) Pod anti-affinity requires nodes to be consistently labelled, in other words every node in the cluster must have an appropriate label matching `topologyKey`.
[m3] (concepts/scheduling-eviction/assign-pod-node.md) If some or all nodes are missing the specified `topologyKey` label, it can lead to unintended behavior.
[m4] (concepts/scheduling-eviction/assign-pod-node.md) In principle, the `topologyKey` can be any legal label-key.
[m5] (concepts/scheduling-eviction/assign-pod-node.md) For pod affinity, empty `topologyKey` is not allowed in both `requiredDuringSchedulingIgnoredDuringExecution`
[m6] (concepts/scheduling-eviction/assign-pod-node.md) For pod anti-affinity, empty `topologyKey` is also not allowed in both `requiredDuringSchedulingIgnoredDuringExecution`
[m7] (concepts/scheduling-eviction/assign-pod-node.md) For `requiredDuringSchedulingIgnoredDuringExecution` pod anti-affinity, the admission controller `LimitPodHardAntiAffinityTopology` was introduced to limit `topologyKey` to `kubernetes.io/hostname`.
[m8] (concepts/scheduling-eviction/assign-pod-node.md) Except for the above cases, the `topologyKey` can be any legal label-key.
[m9] (concepts/scheduling-eviction/assign-pod-node.md) In addition to `labelSelector` and `topologyKey`, you can optionally specify a list `namespaces`
[m10] (concepts/scheduling-eviction/assign-pod-node.md) of namespaces which the `labelSelector` should match against (this goes at the same level of the definition as `labelSelector` and `topologyKey`).
[m11] (concepts/workloads/pods/pod-topology-spread-constraints.md) - Change `topologyKey` to "node" so as to distribute the Pods evenly across nodes instead of zones.
[m12] (tutorials/stateful-application/zookeeper.md) as `zk` in the domain defined by the `topologyKey`.
[m13] (tutorials/stateful-application/zookeeper.md) The `topologyKey`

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

### candidate_id: 93142cb9226a31d2

Term: `uid`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/pods/_index.md) change the `namespace`, `name`, `uid`, or `creationTimestamp` fields;
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) * `uid`, copied from the `request.uid` sent to the webhook
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) * `uid`, copied from the `request.uid` sent to the webhook
[m4] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) * `uid`, copied from the `request.uid` sent to the webhook

### candidate_id: 3891ff430633b521

Term: `update`  
Kind: inline_code/other

Sentences:

[m1] (concepts/security/controlling-access.md) If Bob makes a request to write (`create` or `update`) to the objects in the `projectCaribou` namespace, his authorization is denied.
[m2] (reference/access-authn-authz/authorization.md) * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests.
[m3] (reference/access-authn-authz/authorization.md) * **Resource** - The ID or name of the resource that is being accessed (for resource requests only) -- For resource requests using `get`, `update`, `patch`, and `delete` verbs, you must provide the resource name.
[m4] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/approval`
[m5] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/status`
[m6] (reference/access-authn-authz/rbac.md) Making `roleRef` immutable allows granting someone `update` permission on an existing binding
[m7] (reference/access-authn-authz/rbac.md) Here is an example that restricts its subject to only `get` or `update` a
[m8] (tasks/debug-application-cluster/crictl.md) `update` | `update` | Update configuration of one or more containers | `--restart`, `--blkio-weight` and some other resource limit not supported by CRI.

### candidate_id: 2a854cfa8c839c7e

Term: `use`  
Kind: inline_code/other

Sentences:

[m1] (concepts/policy/pod-security-policy.md) authorized to use the policy, by allowing the `use` verb on the policy.
[m2] (concepts/policy/pod-security-policy.md) First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
[m3] (concepts/policy/pod-security-policy.md) Create the rolebinding to grant `fake-user` the `use` verb on the example
[m4] (reference/access-authn-authz/authorization.md) * `use` verb on `podsecuritypolicies` resources in the `policy` API group.
[m5] (tasks/configure-pod-container/configure-gmsa.md) This authorizes the `use` verb on a specific GMSA resource by a subject which is typically a service account.
[m6] (tasks/configure-pod-container/configure-gmsa.md) The validating webhook ensures the service account associated with the Pod is authorized for the `use` verb on the specified GMSA credential spec.

### candidate_id: 3a8cd5c0cc5551b3

Term: `user`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/organize-cluster-access-kubeconfig.md) Use the `user` fields from the merged kubeconfig files.
[m2] (concepts/storage/storage-classes.md) must have type "kubernetes.io/quobyte" and the keys `user` and `password`,
[m3] (concepts/storage/storage-classes.md) * `user`: maps all access to this user.
[m4] (reference/access-authn-authz/abac.md) - `user`, type string; the user-string from `--token-auth-file`.
[m5] (reference/access-authn-authz/abac.md) If you specify `user`, it must match the username of the authenticated user.
[m6] (reference/access-authn-authz/authorization.md) * **user** - The `user` string provided during authentication.
[m7] (reference/setup-tools/kubeadm/kubeadm-alpha.md) The `user` subcommand can be used for the creation of kubeconfig files for additional users.

### candidate_id: 30dda0cebc22018f

Term: `username`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/secret.md) - `username`: the user name for authentication;
[m2] (concepts/configuration/secret.md) * `username` secret is stored under `/etc/foo/my-group/my-username` file instead of `/etc/foo/username`.
[m3] (concepts/security/controlling-access.md) Otherwise, the user is authenticated as a specific `username`, and the user name
[m4] (tasks/configmap-secret/managing-secret-using-config-file.md) If a field, such as `username`, is specified in both `data` and `stringData`,
[m5] (tasks/configmap-secret/managing-secret-using-kustomize.md) for `username` and `password` respectively:
[m6] (tasks/inject-data-application/distribute-credentials-secure.md) In your shell, display the contents of the `username` and `password` files:
[m7] (tasks/inject-data-application/distribute-credentials-secure.md) * In your shell, display `username` and `password` container environment variables

### candidate_id: 2af2ccb9dea7241a

Term: `v1`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/kubernetes-api.md) For example, suppose there are two API versions, `v1` and `v1beta1`, for the same
[m2] (concepts/overview/kubernetes-api.md) using either the `v1beta1` or the `v1` API version.
[m3] (concepts/overview/kubernetes-api.md) once they reach general availability (GA), typically at API version `v1`.
[m4] (setup/release/notes.md) The `node.k8s.io` API groups are promoted from `v1beta1` to `v1`.
[m5] (setup/release/notes.md) `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`.
[m6] (setup/release/notes.md) Promote `node.k8s.io` API groups from `v1beta1` to `v1`.
[m7] (setup/release/notes.md) `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`.
[m8] (tasks/debug-application-cluster/audit.md) [`v1`]().
[m9] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Later it might be necessary to add new version such as `v1`.
[m10] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) version sort order is `v1`, followed by `v1beta1`.
[m11] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) command to use `v1` as the default version unless the provided object specifies
[m12] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) You add version `v1` to your CustomResourceDefinition and designate it as
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) version `v1`.
[m14] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) It is persisted in storage at version `v1`.
[m15] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) `v1`.
[m16] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) It is now persisted at version `v1` since that
[m17] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) The following is an example procedure to upgrade from `v1beta1` to `v1`.
[m18] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Set `v1` as the storage in the CustomResourceDefinition file and apply it
[m19] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) storage version, which is `v1`.

### candidate_id: 05978e2b99f968d1

Term: `v1beta1`  
Kind: inline_code/api_version

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) `v1alpha1` version, disabled by default, and (b) a `v1beta1`
[m2] (concepts/overview/kubernetes-api.md) For example, suppose there are two API versions, `v1` and `v1beta1`, for the same
[m3] (concepts/overview/kubernetes-api.md) If you originally created an object using the `v1beta1` version of its
[m4] (concepts/overview/kubernetes-api.md) using either the `v1beta1` or the `v1` API version.
[m5] (reference/access-authn-authz/authentication.md) Defaults to `v1beta1`.
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) `admissionregistration.k8s.io/v1beta1` webhook configurations is `v1beta1`.
[m7] (reference/scheduling/config.md) ([`v1beta1`]()).
[m8] (setup/release/notes.md) The `node.k8s.io` API groups are promoted from `v1beta1` to `v1`.
[m9] (setup/release/notes.md) `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`.
[m10] (setup/release/notes.md) Promote `node.k8s.io` API groups from `v1beta1` to `v1`.
[m11] (setup/release/notes.md) `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`.
[m12] (tasks/administer-cluster/kms-provider.md) * kms plugin version: `v1beta1`
[m13] (tasks/administer-cluster/kms-provider.md) * message version: `v1beta1`
[m14] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) For example `v1beta1` would indicate that the first
[m15] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) `v1beta1` API.
[m16] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) version sort order is `v1`, followed by `v1beta1`.
[m17] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) `apiextensions.k8s.io/v1beta1` custom resource definitions is `v1beta1`.
[m18] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) The storage version is `v1beta1`.
[m19] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) storage at version `v1beta1`
[m20] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) You read your object at version `v1beta1`, then you read the object again at
[m21] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) have two objects, one of which is at `v1beta1`, and the other of which is at
[m22] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) The following is an example procedure to upgrade from `v1beta1` to `v1`.
[m23] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Remove `v1beta1` from the CustomResourceDefinition `status.storedVersions` field.

### candidate_id: 9fd5a59865d5681d

Term: `value`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/pod-priority-preemption.md) specified in the required `value` field.
[m2] (concepts/scheduling-eviction/taint-and-toleration.md) * the `operator` is `Exists` (in which case no `value` should be specified), or
[m3] (concepts/scheduling-eviction/taint-and-toleration.md) * the `operator` is `Equal` and the `value`s are equal.
[m4] (concepts/services-networking/dns-pod-service.md) property (required) and a `value` property (optional).
[m5] (tasks/inject-data-application/define-interdependent-environment-variables.md) To set dependent environment variables, you can use $(VAR_NAME) in the `value` of `env` in the configuration file.

### candidate_id: d4f9f3a0045790dc

Term: `version`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/overview.md) `version` | `kubectl version [--client] [flags]` | Display the Kubernetes version running on the client and server.
[m2] (reference/using-api/deprecation-policy.md) The metric has labels for `group`, `version`, `resource`, `subresource` that can be joined
[m3] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.
[m4] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.
[m5] (tasks/debug-application-cluster/crictl.md) `version` | `version` | Show the runtime (Docker, ContainerD, or others) version information |
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) In `apiextensions.k8s.io/v1beta1`, there was a `version` field instead of `versions`.
[m7] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) `version` field is deprecated and optional, but if it is not empty, it must

### candidate_id: 819e26ee2c494ddb

Term: `volumeMounts`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/configmap.md) own `volumeMounts` block, but only one `.spec.volumes` is needed per ConfigMap.
[m2] (concepts/configuration/secret.md) own `volumeMounts` block, but only one `.spec.volumes` is needed per Secret.
[m3] (concepts/configuration/secret.md) to request the secret volume in its `volumeMounts` for it to be visible within
[m4] (concepts/workloads/controllers/statefulset.md) onto a node, its `volumeMounts` mount the PersistentVolumes associated with its
[m5] (tutorials/stateful-application/basic-stateful-set.md) The `volumeMounts` field in the
[m6] (tutorials/stateful-application/basic-stateful-set.md) you will need to fix the permissions of the directory mounted by the `volumeMounts`
[m7] (tutorials/stateful-application/basic-stateful-set.md) PersistentVolumeClaims are remounted to their `volumeMounts`.
[m8] (tutorials/stateful-application/zookeeper.md) The `volumeMounts` section of the `StatefulSet`'s container `template` mounts the PersistentVolumes in the ZooKeeper servers' data directories.

### candidate_id: a398f85c6975b261

Term: `volumes`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/configmap.md) definition specifies an `items` array in the `volumes` section.
[m2] (concepts/policy/pod-security-policy.md) | Usage of volume types | [`volumes`]() |
[m3] (concepts/policy/pod-security-policy.md) Please make sure [`volumes`]() field contains the
[m4] (concepts/storage/ephemeral-volumes.md) `volumes` list does not contain the `ephemeral` volume type.
[m5] (concepts/storage/persistent-volumes.md) Users schedule Pods and access their claimed PVs by including a `persistentVolumeClaim` section in a Pod's `volumes` block.
[m6] (concepts/storage/persistent-volumes.md) The custom recycler Pod template must contain a `volumes` specification, as
[m7] (concepts/storage/persistent-volumes.md) However, the particular path specified in the custom recycler Pod template in the `volumes` part is replaced with the particular path of the volume that is being recycled.
[m8] (tasks/configure-pod-container/configure-pod-configmap.md) Add the ConfigMap name under the `volumes` section of the Pod specification.

### candidate_id: c53c00ff015e7ec9

Term: `watch`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/secret.md) For these reasons `watch` and `list` requests for secrets within a namespace are
[m2] (concepts/configuration/secret.md) `watch` and `list` all secrets in a cluster should be reserved for only the most
[m3] (concepts/configuration/secret.md) reference a secret then `watch` the resource, re-requesting the secret when the
[m4] (concepts/configuration/secret.md) to let clients `watch` individual resources has also been proposed, and will likely
[m5] (reference/access-authn-authz/authorization.md) * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests.
[m6] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `create`, `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m7] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m8] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m9] (reference/access-authn-authz/rbac.md) * Create a Role named "pod-reader" that allows users to perform `get`, `watch` and `list` on pods:
[m10] (reference/access-authn-authz/rbac.md) * Create a ClusterRole named "pod-reader" that allows user to perform `get`, `watch` and `list` on pods:

### candidate_id: 86eb8b7fbf2d3f99

Term: `web`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/service.md) For example, the names `123-abc` and `web` are valid, but `123_abc` and `-web` are not.
[m2] (concepts/workloads/controllers/statefulset.md) * The StatefulSet, named `web`, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.
[m3] (tutorials/stateful-application/basic-stateful-set.md) `nginx`, to publish the IP addresses of Pods in the StatefulSet, `web`.
[m4] (tutorials/stateful-application/basic-stateful-set.md) ...then get the `web` StatefulSet, to verify that both were created successfully:
[m5] (tutorials/stateful-application/basic-stateful-set.md) Since the `web` StatefulSet has two replicas, it creates two Pods, `web-0` and `web-1`.
[m6] (tutorials/stateful-application/basic-stateful-set.md) Patch the `web` StatefulSet to apply the `RollingUpdate` update strategy:
[m7] (tutorials/stateful-application/basic-stateful-set.md) In one terminal window, patch the `web` StatefulSet to change the container
[m8] (tutorials/stateful-application/basic-stateful-set.md) Patch the `web` StatefulSet to add a partition to the `updateStrategy` field:
[m9] (tutorials/stateful-application/basic-stateful-set.md) Even though `web` has been deleted, all of the Pods are still Running and Ready.
[m10] (tutorials/stateful-application/basic-stateful-set.md) As the `web` StatefulSet has been deleted, `web-0` has not been relaunched.
[m11] (tutorials/stateful-application/basic-stateful-set.md) When the `web` StatefulSet was recreated, it first relaunched `web-0`.
[m12] (tutorials/stateful-application/basic-stateful-set.md) ...and the `web` StatefulSet:
[m13] (tutorials/stateful-application/basic-stateful-set.md) of the `web` StatefulSet is set to `Parallel`.

### candidate_id: f468ec8f979d4952

Term: `weight`  
Kind: inline_code/other

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) The `weight` field in `preferredDuringSchedulingIgnoredDuringExecution` is in the range 1-100.
[m2] (concepts/scheduling-eviction/resource-bin-packing.md) to be considered during scoring and `weight` specify the weight of each
[m3] (concepts/scheduling-eviction/resource-bin-packing.md) The `weight` parameter is optional and is set to 1 if not specified.
[m4] (concepts/scheduling-eviction/resource-bin-packing.md) `weight` cannot be set to a negative value.
[m5] (contribute/localization.md) When assigning a `weight` parameter for your block, find the language block with the highest weight and add 1 to that value.

### candidate_id: 2c9c665d6b2ca9c0

Term: `wget`  
Kind: inline_code/other

Sentences:

[m1] (tasks/administer-cluster/access-cluster-api.md) `curl` or `wget`, or a browser, there are multiple ways you can locate and authenticate against the API server:
[m2] (tasks/extend-kubernetes/http-proxy-access-api.md) When the proxy server is running, you can explore the API using `curl`, `wget`,
[m3] (tutorials/services/source-ip.md) …then use `wget` to query the local webserver

### candidate_id: fc790e86d0ab93ef

Term: `0 %`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/scheduling-eviction/resource-bin-packing.md) The above arguments give the node a `score` of 0 if `utilization` is 0% and 10 for
[m2] (tasks/run-application/configure-pdb.md) If you set `maxUnavailable` to 0% or 0, or you set `minAvailable` to 100% or the number of replicas,
[m3] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) Please note that the current CPU consumption is 0% as we are not sending any requests to the server
[m4] (tasks/run-application/horizontal-pod-autoscale.md) value in case of a scale down, and 0% in case of a scale up.
[m5] (tasks/run-application/horizontal-pod-autoscale.md) conservatively assume the not-yet-ready pods are consuming 0% of the

### candidate_id: fd7ed2238caf0f58

Term: `0 seconds`  
Kind: quantity/quantity

Sentences:

[m1] (tasks/administer-cluster/dns-custom-nameservers.md) The minimum TTL allowed is 0 seconds, and the maximum is capped at 3600 seconds.
[m2] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) Defaults to 0 seconds.
[m3] (tasks/run-application/force-delete-stateful-set-pod.md) `pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged

### candidate_id: e217f43e0193bfbc

Term: `1 CPU`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) CPU as one that asks for 1 CPU.
[m2] (tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md) Your cluster must have at least 1 CPU available for use to run the task examples.
[m3] (tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md) Recall that a prerequisite for this task is that your cluster must have at least 1 CPU available for use.
[m4] (tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md) If each of your Nodes has only 1 CPU, then there might not be enough allocatable CPU on any Node to accommodate a request of 800 millicpu.
[m5] (tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md) to 1 CPU.
[m6] (tasks/configure-pod-container/assign-cpu-resource.md) Your cluster must have at least 1 CPU available for use to run the task examples.
[m7] (tasks/configure-pod-container/assign-cpu-resource.md) of 0.5 CPU and a limit of 1 CPU.
[m8] (tasks/configure-pod-container/assign-cpu-resource.md) and a CPU limit of 1 CPU.
[m9] (tasks/configure-pod-container/assign-cpu-resource.md) just a bit less than the limit of 1 CPU specified in the Pod configuration.
[m10] (tasks/configure-pod-container/assign-cpu-resource.md) Recall that by setting `-cpu "2"`, you configured the Container to attempt to use 2 CPUs, but the Container is only being allowed to use about 1 CPU.
[m11] (tasks/configure-pod-container/assign-cpu-resource.md) Recall that the prerequisites for this exercise require your cluster to have at least 1 CPU available for use.
[m12] (tasks/configure-pod-container/assign-cpu-resource.md) If your Container runs on a Node that has only 1 CPU, the Container cannot use more than 1 CPU regardless of the CPU limit specified for the Container.
[m13] (tasks/configure-pod-container/assign-cpu-resource.md) CPU as a Container that requests 1 CPU.
[m14] (tasks/debug-application-cluster/debug-application-introspection.md) Let's say we created the previous Deployment with 5 replicas (instead of 2) and requesting 600 millicores instead of 500, on a four-node cluster where each (virtual) machine has 1 CPU.
[m15] (tutorials/stateful-application/cassandra.md) [Minikube]() defaults to 1024MiB of memory and 1 CPU.

