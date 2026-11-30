# 7.2 input chunk_06 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: 82ee80f697520b28

Term: `envFrom`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/secret.md) Secrets used to populate environment variables by the `envFrom` field that have keys
[m2] (concepts/configuration/secret.md) Use `envFrom` to define all of the Secret's data as container environment variables.
[m3] (tasks/configure-pod-container/configure-pod-configmap.md) * Use `envFrom` to define all of the ConfigMap's data as container environment variables.
[m4] (tasks/configure-pod-container/configure-pod-configmap.md) - If you use `envFrom` to define environment variables from ConfigMaps, keys that are considered invalid will be skipped.
[m5] (tasks/inject-data-application/define-environment-variable-container.md) `envFrom` field in the configuration file.
[m6] (tasks/inject-data-application/define-environment-variable-container.md) The environment variables set using the `env` or `envFrom` field

### candidate_id: 9cabcb2d57d50784

Term: `ephemeral-storage`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) Limits and requests for `ephemeral-storage` are measured in bytes.
[m2] (concepts/policy/resource-quotas.md) | `ephemeral-storage` | Same as `requests.ephemeral-storage`.
[m3] (concepts/policy/resource-quotas.md) * `ephemeral-storage`
[m4] (tasks/administer-cluster/reserve-compute-resources.md) `CPU`, `memory` and `ephemeral-storage` are supported as of now.
[m5] (tasks/administer-cluster/reserve-compute-resources.md) In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
[m6] (tasks/administer-cluster/reserve-compute-resources.md) In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
[m7] (tasks/administer-cluster/reserve-compute-resources.md) supported for `memory` and `ephemeral-storage` only.

### candidate_id: 0f56d286fb8572db

Term: `etcd`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) These old ReplicaSets consume resources in `etcd` and crowd the output of `kubectl get rs`.
[m2] (contribute/generate-ref-docs/contribute-upstream.md) - Your `GOPATH` environment variable must be set, and the location of `etcd`
[m3] (reference/using-api/health-checks.md) The output show that the `etcd` check is excluded:
[m4] (setup/production-environment/tools/kubeadm/high-availability.md) a configuration file with the etcd endpoints under the `external` object for `etcd`.

### candidate_id: a1234448faa4380f

Term: `example`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/endpoint-slices.md) As an example, here's a sample EndpointSlice resource for the `example`
[m2] (tasks/access-application-cluster/create-external-load-balancer.md) `example`).
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `example`

### candidate_id: 2cd4943d54d26a19

Term: `example.com`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/policy/resource-quotas.md) For example, to create a quota on a `widgets` custom resource in the `example.com` API group, use `count/widgets.example.com`.
[m2] (setup/production-environment/tools/kops.md) but also `dev.example.com` or even `example.com`.
[m3] (setup/production-environment/tools/kops.md) but not under `example.com`).
[m4] (setup/production-environment/tools/kops.md) you would create NS records in `example.com` for `dev`.
[m5] (setup/production-environment/tools/kops.md) `example.com` would need to be configured where you bought `example.com`).
[m6] (tasks/configure-pod-container/extended-resource.md) `example.com` is replaced with your organization's domain and `foo` is a

### candidate_id: 4f2adbd66be5240d

Term: `exec`  
Kind: inline_code/other

Sentences:

[m1] (concepts/containers/container-lifecycle-hooks.md) `exec` and `tcpSocket` are executed in the container, and `httpGet` is executed by the kubelet process.
[m2] (contribute/style/style-guide.md) The value of the `exec` field is an ExecAction object.
[m3] (reference/kubectl/overview.md) `exec` | `kubectl exec POD [-c CONTAINER] [-i] [-t] [flags] [-- COMMAND [args...]]` | Execute a command against a container in a pod.
[m4] (tasks/configure-pod-container/configure-gmsa.md) To do this you will need to `exec` into one of your Pods and check the output of the `nltest.exe /parentdomain` command.
[m5] (tasks/configure-pod-container/configure-gmsa.md) To do this, again, `exec` into your Pod and run the `nltest.exe /query` command.
[m6] (tasks/debug-application-cluster/crictl.md) `exec` | `exec` | Run a command in a running container | `--privileged`, `--user`, `--detach-keys`
[m7] (tasks/debug-application-cluster/debug-application-introspection.md) * [Getting into containers via `exec`]()

### candidate_id: 98f347471c0b9055

Term: `exit`  
Kind: inline_code/other

Sentences:

[m1] (tasks/debug-application-cluster/get-shell-running-container.md) When you are finished with your shell, enter `exit`.
[m2] (tasks/debug-application-cluster/local-debugging.md) Enter `exit` to quit and close the shell.
[m3] (tutorials/stateful-application/basic-stateful-set.md) (and now exit the container shell: `exit`)
[m4] (tutorials/stateful-application/basic-stateful-set.md) (and now exit the container shell: `exit`)

### candidate_id: 2942479a8a6ccbc2

Term: `externalIPs`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/overview/working-with-objects/object-management.md) Services of type `LoadBalancer`, for example, have their `externalIPs` field updated
[m2] (concepts/services-networking/service.md) `externalIPs`.
[m3] (concepts/services-networking/service.md) `externalIPs` are not managed by Kubernetes and are the responsibility
[m4] (concepts/services-networking/service.md) In the Service spec, `externalIPs` can be specified along with any of the `ServiceTypes`.
[m5] (tasks/manage-kubernetes-objects/imperative-config.md) the `externalIPs` field is managed independently from the configuration

### candidate_id: 8ec0b0bf55f27cf6

Term: `finalizers`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/admission-controllers.md) of an object, so that only users with "update" permission to the `finalizers`
[m2] (tasks/administer-cluster/namespaces.md) There's an optional field `finalizers`, which allows observables to purge resources whenever the namespace is deleted.
[m3] (tasks/administer-cluster/namespaces.md) More information on `finalizers` can be found in the namespace [design doc]().
[m4] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) entries in the `finalizers` list can only be removed.
[m5] (tasks/manage-kubernetes-objects/declarative-config.md) **Example:** Using apply to update the `finalizers` field of ObjectMeta

### candidate_id: 2367c15951084568

Term: `foo`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/overview.md) For example, if a Service named `foo` exists, all containers will get the following variables in their initial environment:
[m2] (concepts/services-networking/dns-pod-service.md) Assume a Service named `foo` in the Kubernetes namespace `bar`.
[m3] (concepts/services-networking/dns-pod-service.md) `foo`.
[m4] (concepts/services-networking/dns-pod-service.md) For example, a Pod with `hostname` set to "`foo`", and `subdomain`
[m5] (tasks/configure-pod-container/extended-resource.md) `example.com` is replaced with your organization's domain and `foo` is a
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) * the type of `foo` is missing (rule 1).
[m7] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) Here, the field `foo` holds a complete object, e.g.:
[m8] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) creating an object with null values for `foo` and `bar` and `baz`
[m9] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) with `foo` pruned and defaulted because the field is non-nullable, `bar` maintaining the null value due to `nullable: true`, and `baz` pruned because the field is non-nullable and has no default.

### candidate_id: 4b45746653c44b00

Term: `frontend`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) The latter selects all resources with key equal to `tier` and value distinct from `frontend`, and all resources with no labels with the `tier` key.
[m2] (concepts/overview/working-with-objects/labels.md) One could filter for resources in `production` excluding `frontend` using the comma operator: `environment=production,tier!=frontend`
[m3] (concepts/overview/working-with-objects/labels.md) * The second example selects all resources with key equal to `tier` and values other than `frontend` and `backend`, and all resources with no labels with the `tier` key.
[m4] (tasks/access-application-cluster/configure-access-multiple-clusters.md) In the `development` cluster, your frontend developers work in a namespace called `frontend`,
[m5] (tasks/access-application-cluster/configure-access-multiple-clusters.md) user to access the `frontend` namespace of the `development` cluster".
[m6] (tasks/access-application-cluster/connecting-frontend-backend.md) This displays the configuration for the `frontend` Service and watches for
[m7] (tasks/access-application-cluster/connecting-frontend-backend.md) That IP can now be used to interact with the `frontend` service from outside the

### candidate_id: c6dd24ec836e5b49

Term: `fsGroup`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/policy/pod-security-policy.md) | Allocating an FSGroup that owns the pod's volumes | [`fsGroup`]() |
[m2] (concepts/policy/pod-security-policy.md) Allows any `fsGroup` ID to be specified.
[m3] (tasks/configure-pod-container/security-context.md) Since `fsGroup` field is specified, all processes of the container are also part of the supplementary group ID 2000.
[m4] (tasks/configure-pod-container/security-context.md) the value of `fsGroup`.
[m5] (tasks/configure-pod-container/security-context.md) The output shows that `testfile` has group ID 2000, which is the value of `fsGroup`.
[m6] (tasks/configure-pod-container/security-context.md) volume to match the `fsGroup` specified in a Pod's `securityContext` when that volume is
[m7] (tasks/configure-pod-container/security-context.md) `fsGroup` controlled ownership and permissions.
[m8] (tasks/configure-pod-container/security-context.md) Specifically `fsGroup` and `seLinuxOptions` are
[m9] (tasks/configure-pod-container/security-context.md) * `fsGroup`: Volumes that support ownership management are modified to be owned
[m10] (tasks/configure-pod-container/security-context.md) and writable by the GID specified in `fsGroup`.
[m11] (tutorials/stateful-application/zookeeper.md) Because the `fsGroup` field of the `securityContext` object is set to 1000, the ownership of the Pods' PersistentVolumes is set to the zookeeper group, and the ZooKeeper process is able to read and write its data.

### candidate_id: 57ca38b3c421fc5f

Term: `get`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) This is equivalent to first `get` the resource, edit it in text editor, and then `apply` the resource with the updated version:
[m2] (concepts/configuration/overview.md) - Use label selectors for `get` and `delete` operations instead of specific object names.
[m3] (concepts/configuration/secret.md) Applications that need to access the Secret API should perform `get` requests on
[m4] (concepts/configuration/secret.md) For improved performance over a looping `get`, clients can design resources that
[m5] (concepts/security/controlling-access.md) If Bob makes a request to read (`get`) objects in a different namespace such as `projectFish`, then his authorization is denied.
[m6] (reference/access-authn-authz/authorization.md) * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests.
[m7] (reference/access-authn-authz/authorization.md) * **HTTP request verb** - Lowercased HTTP methods like `get`, `post`, `put`, and `delete` are used for non-resource requests.
[m8] (reference/access-authn-authz/authorization.md) * **Resource** - The ID or name of the resource that is being accessed (for resource requests only) -- For resource requests using `get`, `update`, `patch`, and `delete` verbs, you must provide the resource name.
[m9] (reference/access-authn-authz/authorization.md) For example, a `GET` request to endpoints like `/api` or `/healthz` would use `get` as the verb.
[m10] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `create`, `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m11] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m12] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m13] (reference/access-authn-authz/rbac.md) Here is an example that restricts its subject to only `get` or `update` a
[m14] (reference/access-authn-authz/rbac.md) * Create a Role named "pod-reader" that allows users to perform `get`, `watch` and `list` on pods:
[m15] (reference/access-authn-authz/rbac.md) * Create a ClusterRole named "pod-reader" that allows user to perform `get`, `watch` and `list` on pods:
[m16] (reference/kubectl/overview.md) for example `create`, `get`, `describe`, `delete`.
[m17] (reference/kubectl/overview.md) `get` | <code>kubectl get (-f FILENAME &#124; TYPE [NAME &#124; /NAME &#124; -l label]) [--watch] [--sort-by=FIELD] [[-o &#124; --output]=OUTPUT_FORMAT] [flags]</code> | List one or more resources.
[m18] (tasks/manage-kubernetes-objects/imperative-command.md) - `get`: Prints basic information about matching objects.

### candidate_id: aa5664e4ce1d1d21

Term: `git add`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) Run `git add` and `git commit` to commit the changes you have made so far.
[m2] (contribute/generate-ref-docs/contribute-upstream.md) Run `git add` and `git commit` to commit your changes.
[m3] (contribute/generate-ref-docs/kubectl.md) Run `git add` and `git commit` to commit the files.
[m4] (contribute/generate-ref-docs/kubernetes-api.md) In `<web-base>` run `git add` and `git commit` to commit the change.
[m5] (contribute/generate-ref-docs/quickstart.md) Run `git add` and `git commit` to commit the files.

### candidate_id: 57ed0ae8963dbb60

Term: `git commit`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) Run `git add` and `git commit` to commit the changes you have made so far.
[m2] (contribute/generate-ref-docs/contribute-upstream.md) Run `git add` and `git commit` to commit your changes.
[m3] (contribute/generate-ref-docs/kubectl.md) Run `git add` and `git commit` to commit the files.
[m4] (contribute/generate-ref-docs/kubernetes-api.md) In `<web-base>` run `git add` and `git commit` to commit the change.
[m5] (contribute/generate-ref-docs/quickstart.md) Run `git add` and `git commit` to commit the files.

### candidate_id: 45fb9b3b86e9351c

Term: `group`  
Kind: inline_code/other

Sentences:

[m1] (concepts/storage/storage-classes.md) * `group`: maps all access to this group.
[m2] (reference/access-authn-authz/abac.md) - `group`, type string; if you specify `group`, it must match one of the groups of the authenticated user.
[m3] (reference/using-api/deprecation-policy.md) The metric has labels for `group`, `version`, `resource`, `subresource` that can be joined
[m4] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.
[m5] (setup/release/notes.md) - A new metric `requestAbortsTotal` has been introduced that counts aborted requests for each `group`, `version`, `verb`, `resource`, `subresource` and `scope`.

### candidate_id: d821fe9b8e26096e

Term: `host`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/ingress.md) Precise matches require that the HTTP `host` header
[m2] (concepts/services-networking/ingress.md) matches the `host` field.
[m3] (concepts/services-networking/ingress.md) Wildcard matches require the HTTP `host` header is
[m4] (concepts/services-networking/ingress.md) `hosts` in the `tls` section need to explicitly match the `host` in the `rules`
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) The `host` should not refer to a service running in the cluster; use
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) `host` may also be an IP address.
[m7] (reference/access-authn-authz/extensible-admission-controllers.md) Please note that using `localhost` or `127.0.0.1` as a `host` is
[m8] (setup/release/notes.md) - When creating a networking.k8s.io/v1 Ingress API object, `spec.rules[*].http` values are now validated consistently when the `host` field contains a wildcard.
[m9] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) * `host`: Host name to connect to, defaults to the pod IP.
[m10] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) unless the address is overridden by the optional `host` field in `httpGet`.
[m11] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) In most scenarios, you do not want to set the `host` field.
[m12] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) Then `host`, under `httpGet`, should be set
[m13] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) case, you should not use `host`, but rather set the `Host` header in `httpHeaders`.
[m14] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) means that you can not use a service name in the `host` parameter since the kubelet is unable
[m15] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) The `host` should not refer to a service running in the cluster; use
[m16] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) `host` may also be an IP address.
[m17] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Please note that using `localhost` or `127.0.0.1` as a `host` is

### candidate_id: ce7ddd105b473150

Term: `hostNetwork`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/overview.md) - Avoid using `hostNetwork`, for the same reasons as `hostPort`.
[m2] (concepts/policy/pod-security-policy.md) | Usage of host networking and ports | [`hostNetwork`, `hostPorts`]() |
[m3] (concepts/services-networking/dns-pod-service.md) "`ClusterFirstWithHostNet`" because it has `hostNetwork` set to `true`.
[m4] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) and the Pod's `hostNetwork` field is true.

### candidate_id: 27f194b3c7cc0ff1

Term: `hostPath`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/storage/persistent-volumes.md) * [`hostPath`]() - HostPath volume
[m2] (concepts/storage/volumes.md) A `hostPath` volume mounts a file or directory from the host node's filesystem
[m3] (concepts/storage/volumes.md) For example, some uses for a `hostPath` are:
[m4] (concepts/storage/volumes.md) * running a container that needs access to Docker internals; use a `hostPath`
[m5] (concepts/storage/volumes.md) * running cAdvisor in a container; use a `hostPath` of `/sys`
[m6] (concepts/storage/volumes.md) * allowing a Pod to specify whether a given `hostPath` should exist prior to the
[m7] (concepts/storage/volumes.md) In addition to the required `path` property, you can optionally specify a `type` for a `hostPath` volume.
[m8] (concepts/storage/volumes.md) permissions on the host to be able to write to a `hostPath` volume
[m9] (concepts/storage/volumes.md) Compared to `hostPath` volumes, `local` volumes are used in a durable and
[m10] (concepts/storage/volumes.md) the `hostPath` volume `/var/log/pods`.
[m11] (concepts/storage/volumes.md) The `hostPath` volume takes the `Pod` name from the `downwardAPI`.
[m12] (concepts/storage/volumes.md) `hostPath` volume can consume, and no isolation between containers or between
[m13] (concepts/storage/volumes.md) a Pod that needs to mount something on the host using a `hostPath` volume.
[m14] (reference/setup-tools/kubeadm/implementation-details.md) - make a `hostPath` mount out from the `dataDir` to the host's filesystem
[m15] (setup/production-environment/tools/kubeadm/self-hosting.md) [`hostPath`]()
[m16] (tasks/administer-cluster/securing-a-cluster.md) For example, pod security policies can limit volume mounts, especially `hostPath`, which are aspects of a pod that should be controlled.
[m17] (tasks/debug-application-cluster/audit.md) If your cluster's control plane runs the kube-apiserver as a Pod, remember to mount the `hostPath`
[m18] (tasks/debug-application-cluster/audit.md) and finally configure the `hostPath`:
[m19] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) In local clusters, the default StorageClass uses the `hostPath` provisioner.
[m20] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) `hostPath` volumes are only suitable for development and testing.
[m21] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) With `hostPath` volumes, your data lives in `/tmp` on the node the Pod is scheduled onto and does not move between nodes.
[m22] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) If you are bringing up a cluster that needs to use the `hostPath` provisioner, the `--enable-hostpath-provisioner` flag must be set in the `controller-manager` component.

### candidate_id: 3a0009aabde19d5d

Term: `hostPort`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/overview.md) - Don't specify a `hostPort` for a Pod unless it is absolutely necessary.
[m2] (concepts/configuration/overview.md) When you bind a Pod to a `hostPort`, it limits the number of places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`> combination must be unique.
[m3] (concepts/configuration/overview.md) If you explicitly need to expose a Pod's port on the node, consider using a [NodePort]() Service before resorting to `hostPort`.
[m4] (concepts/configuration/overview.md) - Avoid using `hostNetwork`, for the same reasons as `hostPort`.
[m5] (concepts/extend-kubernetes/compute-storage-net/network-plugins.md) The CNI networking plugin supports `hostPort`.
[m6] (concepts/extend-kubernetes/compute-storage-net/network-plugins.md) If you want to enable `hostPort` support, you must specify `portMappings capability` in your `cni-conf-dir`.
[m7] (concepts/workloads/controllers/daemonset.md) - **NodeIP and Known Port**: Pods in the DaemonSet can use a `hostPort`, so that the pods are reachable via the node IPs.
[m8] (setup/release/notes.md) - Port mapping now allows the same `containerPort` of different containers to different `hostPort` without naming the mapping explicitly.
[m9] (setup/release/notes.md) - Port mapping allows to map the same `containerPort` to multiple `hostPort` without naming the mapping explicitly.
[m10] (tasks/debug-application-cluster/debug-application.md) * **You are using `hostPort`**: When you bind a Pod to a `hostPort` there are a limited number of places that pod can be
[m11] (tasks/debug-application-cluster/debug-application.md) In most cases, `hostPort` is unnecessary, try using a Service object to expose your Pod.
[m12] (tasks/debug-application-cluster/debug-application.md) `hostPort` then you can only schedule as many Pods as there are nodes in your Kubernetes cluster.
[m13] (tasks/debug-application-cluster/debug-pod-replication-controller.md) When you bind a pod to a `hostPort` there are a limited number of places that
[m14] (tasks/debug-application-cluster/debug-pod-replication-controller.md) In most cases, `hostPort` is unnecessary; try using a
[m15] (tasks/debug-application-cluster/debug-pod-replication-controller.md) If you do require `hostPort` then you can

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

### candidate_id: 5a3fa01f94087dd8

Term: `image`  
Kind: inline_code/other

Sentences:

[m1] (contribute/style/style-guide.md) Set the value of `image` to nginx:1.16.
[m2] (contribute/style/style-guide.md) | Set the value of `image` to `nginx:1.16`.
[m3] (tasks/access-application-cluster/list-all-running-container-images.md) `image` field from the returned json.
[m4] (tasks/access-application-cluster/list-all-running-container-images.md) The above command will recursively return all fields named `image`
[m5] (tasks/configure-pod-container/translate-compose-kubernetes.md) - Automatically be built with Docker using the `image` key specified within your file
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) In the following example, the `cronSpec` and `image` custom fields are set in a
[m7] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) You should see that it contains the custom `cronSpec` and `image` fields
[m8] (tasks/manage-kubernetes-objects/declarative-config.md) * The `image` field has been updated to `nginx:1.16.1` from `nginx:1.14.2`.
[m9] (tasks/manage-kubernetes-objects/declarative-config.md) the value of `image` in the configuration file does not match
[m10] (tasks/manage-kubernetes-objects/declarative-config.md) **Action:** Set the value of `image` in the live configuration.
[m11] (tasks/manage-kubernetes-objects/declarative-config.md) For example, `image` and `replicas` are primitive fields.

### candidate_id: 748c4defd21d291c

Term: `imagePullPolicy`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/overview.md) - `imagePullPolicy` is omitted and either the image tag is `:latest` or it is omitted: `Always` is applied.
[m2] (concepts/configuration/overview.md) - `imagePullPolicy` is omitted and the image tag is present but not `:latest`: `IfNotPresent` is applied.
[m3] (concepts/containers/images.md) - set the `imagePullPolicy` of the container to `Always`.
[m4] (concepts/containers/images.md) - omit the `imagePullPolicy` and use `:latest` as the tag for the image to use.
[m5] (concepts/containers/images.md) - omit the `imagePullPolicy` and the tag for the image to use.
[m6] (concepts/containers/images.md) When `imagePullPolicy` is defined without a specific value, it is also set to `Always`.
[m7] (concepts/containers/images.md) However, if the `imagePullPolicy` property of the container is set to `IfNotPresent` or `Never`,
[m8] (contribute/style/style-guide.md) Set the value of `imagePullPolicy` to Always.
[m9] (contribute/style/style-guide.md) | Set the value of `imagePullPolicy` to "Always".
[m10] (reference/access-authn-authz/extensible-admission-controllers.md) run may have opinions on those new structures (like setting an `imagePullPolicy` on all containers).

### candidate_id: 3ab6d9fa2a10313d

Term: `imagePullSecrets`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/secret.md) The `imagePullSecrets` field is a list of references to secrets in the same namespace.
[m2] (concepts/configuration/secret.md) You can use an `imagePullSecrets` to pass a secret that contains a Docker (or other) image registry
[m3] (concepts/configuration/secret.md) See the [PodSpec API]() for more information about the `imagePullSecrets` field.
[m4] (concepts/configuration/secret.md) You can manually create `imagePullSecrets`, and reference it from
[m5] (concepts/configuration/secret.md) or created with that ServiceAccount by default, will get their `imagePullSecrets`
[m6] (concepts/containers/images.md) Now, you can create pods which reference that secret by adding an `imagePullSecrets`
[m7] (concepts/containers/images.md) - Or, on a cluster where changing the node configuration is inconvenient, use `imagePullSecrets`.
[m8] (concepts/containers/images.md) Kubelet will merge any `imagePullSecrets` into a single virtual `.docker/config.json`
[m9] (reference/access-authn-authz/service-accounts-admin.md) If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
[m10] (tasks/configure-pod-container/pull-image-private-registry.md) The `imagePullSecrets` field in the configuration file specifies that Kubernetes should get the credentials from a Secret named `regcred`.
[m11] (tasks/configure-pod-container/pull-image-private-registry.md) * See the `imagePullSecrets` field of [PodSpec]().

### candidate_id: 5acc99bb4a9dada6

Term: `index.html`  
Kind: inline_code/dotted_name

Sentences:

[m1] (tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md) Notice that the second container writes the `index.html` file in the root
[m2] (tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md) Recall that the debian Container created the `index.html` file in the nginx root
[m3] (tasks/configure-pod-container/configure-persistent-volume-storage.md) In the `/mnt/data` directory, create an `index.html` file:
[m4] (tasks/configure-pod-container/configure-persistent-volume-storage.md) Test that the `index.html` file exists:
[m5] (tasks/configure-pod-container/configure-persistent-volume-storage.md) In your shell, verify that nginx is serving the `index.html` file from the
[m6] (tasks/configure-pod-container/configure-persistent-volume-storage.md) The output shows the text that you wrote to the `index.html` file on the
[m7] (tasks/configure-pod-container/configure-pod-initialization.md) Notice that the init container writes the `index.html` file in the root directory
[m8] (tasks/debug-application-cluster/get-shell-running-container.md) In your shell, create an `index.html` file in the `/usr/share/nginx/html`
[m9] (tasks/debug-application-cluster/get-shell-running-container.md) The output shows the text that you wrote to the `index.html` file:
[m10] (tutorials/stateful-application/basic-stateful-set.md) Write the Pods' hostnames to their `index.html` files and verify that the NGINX
[m11] (tutorials/stateful-application/basic-stateful-set.md) Let's take another look at the contents of the `index.html` file served by the
[m12] (tutorials/stateful-application/basic-stateful-set.md) serves the hostname originally entered into its `index.html` file.
[m13] (tutorials/stateful-application/basic-stateful-set.md) the contents of their `index.html` files:

### candidate_id: 54cfe8e6a71d1878

Term: `init`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/daemonset.md) `init`, `upstartd`, or `systemd`).
[m2] (setup/production-environment/tools/kubeadm/high-availability.md) - You can also specify a custom `--certificate-key` during `init` that can later be used by `join`.
[m3] (tasks/administer-cluster/developing-cloud-controller-manager.md) Import your cloud package in `main.go`, ensure your package has an `init` block to run [`cloudprovider.RegisterCloudProvider`]().

### candidate_id: aaf553d04373ff2d

Term: `iptables`  
Kind: inline_code/other

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - [Error] if `conntrack`, `ip`, `iptables`, `mount`, `nsenter` commands are not present in the command path
[m2] (tasks/administer-cluster/network-policy-provider/weave-network-policy.md) namespaces and configures `iptables` rules to allow or block traffic as directed by the policies.
[m3] (tasks/debug-application-cluster/debug-service.md) traffic, usually when `kube-proxy` is running in `iptables` mode and Pods

### candidate_id: 0926243ead1d0f1d

Term: `items`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/configmap.md) definition specifies an `items` array in the `volumes` section.
[m2] (concepts/configuration/configmap.md) If you omit the `items` array entirely, every key in the ConfigMap becomes
[m3] (concepts/configuration/secret.md) If `.spec.volumes[].secret.items` is used, only keys specified in `items` are projected.
[m4] (concepts/configuration/secret.md) To consume all keys from the secret, all of them must be listed in the `items` field.
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) specifies a non-empty type (via `type` in OpenAPI) for the root, for each specified field of an object node (via `properties` or `additionalProperties` in OpenAPI) and for each item in an array node (via `items` in OpenAPI), with the exception of:
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) If `nullable: true` is set, we drop `type`, `nullable`, `items` and `properties` because OpenAPI v2 is not able to express nullable.
[m7] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `items`
[m8] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) Look at the `items` array under `downwardAPI`.
[m9] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) Look at the `items` array under `downwardAPI`.

### candidate_id: 425c9fee19fded30

Term: `journalctl`  
Kind: inline_code/other

Sentences:

[m1] (tasks/debug-application-cluster/debug-cluster.md) (note that on systemd-based systems, you may need to use `journalctl` instead)
[m2] (tasks/debug-application-cluster/debug-service.md) /var/log/kube-proxy.log, while other OSes use `journalctl` to access logs.
[m3] (tasks/debug-application-cluster/debug-service.md) is a file, such as /var/log/kubelet.log, while other OSes use `journalctl`
[m4] (tutorials/clusters/apparmor.md) logs or through `journalctl`.

### candidate_id: 91b605a5c653d3cd

Term: `k8s.gcr.io`  
Kind: inline_code/dotted_name

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) The etcd image will be pulled from `k8s.gcr.io` by default.
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) By default, kubeadm pulls images from `k8s.gcr.io`.
[m3] (reference/setup-tools/kubeadm/kubeadm-init.md) `k8s.gcr.io`.
[m4] (setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md) * Each host should have access to the Kubernetes container image registry (`k8s.gcr.io`) or list/pull the required etcd image using

### candidate_id: cd719e9edf7e624d

Term: `k8s.io/`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/annotations.md) The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.
[m2] (concepts/overview/working-with-objects/labels.md) The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.
[m3] (reference/access-authn-authz/admission-controllers.md) and enforces kubelet modification of labels under the `kubernetes.io/` or `k8s.io/` prefixes as follows:

### candidate_id: 5c3fef32ee2dcdef

Term: `key`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value".
[m2] (concepts/scheduling-eviction/taint-and-toleration.md) An empty `key` with operator `Exists` matches all keys, values and effects which means this
[m3] (setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md) `key` file to `/etc/kubernetes/pki/etcd/ca.crt` and

### candidate_id: f13c3ed930bce831

Term: `kube-controller-manager`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/annotations.md) `kube-scheduler`, `kube-controller-manager`, `kube-apiserver`, `kubectl`, or other third-party automation) which add annotations to end-user objects must specify a prefix.
[m2] (concepts/overview/working-with-objects/labels.md) `kube-scheduler`, `kube-controller-manager`, `kube-apiserver`, `kubectl`, or other third-party automation) which add labels to end-user objects must specify a prefix.
[m3] (concepts/services-networking/ingress-controllers.md) Unlike other types of controllers which run as part of the `kube-controller-manager` binary, Ingress controllers
[m4] (contribute/generate-ref-docs/contribute-upstream.md) the Kubernetes components such as `kubeadm`, `kube-apiserver`, and `kube-controller-manager`.
[m5] (contribute/generate-ref-docs/contribute-upstream.md) such as `kube-apiserver`, `kube-controller-manager` are automatically generated
[m6] (reference/access-authn-authz/service-accounts-admin.md) TokenController runs as part of `kube-controller-manager`.
[m7] (reference/access-authn-authz/service-accounts-admin.md) the `kube-controller-manager` using the `--service-account-private-key-file`
[m8] (reference/using-api/server-side-apply.md) `kube-controller-manager`.
[m9] (reference/using-api/server-side-apply.md) caused the field's management to change to the `kube-controller-manager`.
[m10] (setup/production-environment/tools/kubeadm/ha-topology.md) Each control plane node runs an instance of the `kube-apiserver`, `kube-scheduler`, and `kube-controller-manager`.
[m11] (setup/production-environment/tools/kubeadm/ha-topology.md) The same applies to the local `kube-controller-manager`
[m12] (setup/production-environment/tools/kubeadm/ha-topology.md) Like the stacked etcd topology, each control plane node in an external etcd topology runs an instance of the `kube-apiserver`, `kube-scheduler`, and `kube-controller-manager`.
[m13] (setup/release/notes.md) Can be the same file given to `kube-controller-manager` with `--service-account-private-key-file`.
[m14] (setup/release/version-skew-policy.md) `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` must not be newer than the `kube-apiserver` instances they communicate with.
[m15] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at ** ** and ** **
[m16] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` communicate with a load balancer that can route to any `kube-apiserver` instance
[m17] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at ** ** (** ** is not supported because that would be newer than the `kube-apiserver` instance at version ** **)
[m18] (setup/release/version-skew-policy.md) * The `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` instances that communicate with this server are at version ** ** (this ensures they are not newer than the existing API server version, and are within 1 minor version of the new API server version)
[m19] (setup/release/version-skew-policy.md) Upgrade `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` to ** **
[m20] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) The built-in signer is part of [`kube-controller-manager`]().
[m21] (tasks/administer-cluster/running-cloud-controller.md) For backwards compatibility, the [cloud-controller-manager]() provided in the core Kubernetes project uses the same cloud libraries as `kube-controller-manager`.
[m22] (tasks/administer-cluster/running-cloud-controller.md) Every cloud has their own set of requirements for running their own cloud provider integration, it should not be too different from the requirements when running `kube-controller-manager`.
[m23] (tasks/administer-cluster/running-cloud-controller.md) * `kube-apiserver` and `kube-controller-manager` MUST NOT specify the `--cloud-provider` flag.
[m24] (tasks/administer-cluster/running-cloud-controller.md) Cloud controller manager does not implement any of the volume controllers found in `kube-controller-manager` as the volume integrations also require coordination with kubelets.
[m25] (tasks/run-application/horizontal-pod-autoscale.md) the global HPA settings exposed as flags for the `kube-controller-manager` component:
[m26] (tasks/tls/certificate-rotation.md) The `kube-controller-manager` process accepts an argument

### candidate_id: af8dc3c5b53a92ef

Term: `kube-dns`  
Kind: inline_code/other

Sentences:

[m1] (concepts/services-networking/connect-applications-service.md) Here we use the CoreDNS cluster addon (application name `kube-dns`), so you can talk to the Service from any pod in your cluster using standard methods (e.g.
[m2] (concepts/services-networking/service.md) Note: You need either `kube-dns` version 1.7 or CoreDNS version 0.0.8 or higher
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) service accounts for the control plane components, pods like `kube-dns`.
[m4] (reference/setup-tools/kubeadm/implementation-details.md) - The CoreDNS service is named `kube-dns`.
[m5] (reference/setup-tools/kubeadm/implementation-details.md) - The `kube-dns` ServiceAccount is bound to the privileges in the `system:kube-dns` ClusterRole
[m6] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) and also a type for the addon - `kube-dns` (default value is `CoreDNS`).
[m7] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) `coredns` (or `kube-dns`) should be in the `Pending` state
[m8] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) after deploying the network solution and nothing happens to `coredns` (or `kube-dns`),
[m9] (tasks/administer-cluster/coredns.md) a cluster that is using `kube-dns`.
[m10] (tasks/administer-cluster/coredns.md) ("Corefile") based upon the `kube-dns` ConfigMap, preserving configurations for federation,
[m11] (tasks/administer-cluster/dns-custom-nameservers.md) explains how to use `kubeadm` to migrate from `kube-dns`.
[m12] (tasks/administer-cluster/dns-custom-nameservers.md) originally used kube-dns, you may still have `kube-dns` deployed rather than CoreDNS.
[m13] (tasks/administer-cluster/dns-custom-nameservers.md) Both the CoreDNS and kube-dns Service are named `kube-dns` in the `metadata.name` field.
[m14] (tasks/administer-cluster/dns-custom-nameservers.md) This is so that there is greater interoperability with workloads that relied on the legacy `kube-dns` Service name to resolve addresses internal to the cluster.
[m15] (tasks/administer-cluster/dns-custom-nameservers.md) Using a Service named `kube-dns` abstracts away the implementation detail of which DNS provider is running behind that common name.
[m16] (tasks/administer-cluster/dns-debugging-resolution.md) The value for label `k8s-app` is `kube-dns` for both CoreDNS and kube-dns deployments.
[m17] (tasks/administer-cluster/dns-debugging-resolution.md) The service name is `kube-dns` for both CoreDNS and kube-dns deployments.
[m18] (tasks/administer-cluster/dns-horizontal-autoscaling.md) and look for a deployment named `coredns` or `kube-dns`.
[m19] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) - Applies the new `kube-dns` and `kube-proxy` manifests and makes sure that all necessary RBAC rules are created.

### candidate_id: b1baa8a53a9349f8

Term: `kube-proxy`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/overview.md) - Use [headless Services]() (which have a `ClusterIP` of `None`) for easy service discovery when you don't need `kube-proxy` load balancing.
[m2] (concepts/services-networking/endpoint-slices.md) implementation in `kube-proxy`.
[m3] (concepts/services-networking/service.md) Every node in a Kubernetes cluster runs a `kube-proxy`.
[m4] (concepts/services-networking/service.md) `kube-proxy` is
[m5] (reference/setup-tools/kubeadm/implementation-details.md) A ServiceAccount for `kube-proxy` is created in the `kube-system` namespace; then kube-proxy is deployed as a DaemonSet:
[m6] (reference/setup-tools/kubeadm/implementation-details.md) - The `kube-proxy` ServiceAccount is bound to the privileges in the `system:node-proxier` ClusterRole
[m7] (setup/release/version-skew-policy.md) * `kube-proxy` must be the same minor version as `kubelet` on the node.
[m8] (setup/release/version-skew-policy.md) * `kube-proxy` must not be newer than `kube-apiserver`.
[m9] (setup/release/version-skew-policy.md) * `kube-proxy` must be at most two minor versions older than `kube-apiserver.`
[m10] (setup/release/version-skew-policy.md) If `kube-proxy` version is ** **:
[m11] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) - Applies the new `kube-dns` and `kube-proxy` manifests and makes sure that all necessary RBAC rules are created.
[m12] (tasks/debug-application-cluster/debug-service.md) Confirm that `kube-proxy` is running on your Nodes.
[m13] (tasks/debug-application-cluster/debug-service.md) One of the possible reasons that `kube-proxy` cannot run correctly is that the
[m14] (tasks/debug-application-cluster/debug-service.md) port number that `kube-proxy` is using for your Service.
[m15] (tasks/debug-application-cluster/debug-service.md) If this still fails, look at the `kube-proxy` logs for specific lines like:
[m16] (tasks/debug-application-cluster/debug-service.md) If you don't see those, try restarting `kube-proxy` with the `-v` flag set to 4, and
[m17] (tasks/debug-application-cluster/debug-service.md) traffic, usually when `kube-proxy` is running in `iptables` mode and Pods
[m18] (tasks/debug-application-cluster/debug-service.md) working, and `kube-proxy` does not seem to be misbehaving.

### candidate_id: fa1db1717c6c158c

Term: `kube-public`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/namespaces.md) * `kube-public` This namespace is created automatically and is readable by all users (including those not authenticated).
[m2] (reference/access-authn-authz/admission-controllers.md) three system reserved namespaces `default`, `kube-system`, `kube-public`.
[m3] (reference/access-authn-authz/bootstrap-tokens.md) The ConfigMap that is signed is `cluster-info` in the `kube-public` namespace.
[m4] (reference/setup-tools/kubeadm/implementation-details.md) This phase creates the `cluster-info` ConfigMap in the `kube-public` namespace.
[m5] (reference/setup-tools/kubeadm/implementation-details.md) the cluster CA certificates from the `cluster-info` ConfigMap in the `kube-public` namespace.
[m6] (tasks/administer-cluster/namespaces.md) * `kube-public` This namespace is created automatically and is readable by all users (including those not authenticated).
[m7] (tasks/tls/manual-rotation-of-ca-certificates.md) If your cluster is using bootstrap tokens to join nodes, update the ConfigMap `cluster-info` in the `kube-public` namespace with new CA.

### candidate_id: 339a0a5beb16e66f

Term: `kube-scheduler`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/annotations.md) `kube-scheduler`, `kube-controller-manager`, `kube-apiserver`, `kubectl`, or other third-party automation) which add annotations to end-user objects must specify a prefix.
[m2] (concepts/overview/working-with-objects/labels.md) `kube-scheduler`, `kube-controller-manager`, `kube-apiserver`, `kubectl`, or other third-party automation) which add labels to end-user objects must specify a prefix.
[m3] (reference/scheduling/config.md) You can customize the behavior of the `kube-scheduler` by writing a configuration
[m4] (reference/scheduling/config.md) You can configure a single instance of `kube-scheduler` to run
[m5] (reference/scheduling/config.md) You can configure `kube-scheduler` to run more than one profile.
[m6] (setup/production-environment/tools/kubeadm/ha-topology.md) Each control plane node runs an instance of the `kube-apiserver`, `kube-scheduler`, and `kube-controller-manager`.
[m7] (setup/production-environment/tools/kubeadm/ha-topology.md) and `kube-scheduler` instances.
[m8] (setup/production-environment/tools/kubeadm/ha-topology.md) Like the stacked etcd topology, each control plane node in an external etcd topology runs an instance of the `kube-apiserver`, `kube-scheduler`, and `kube-controller-manager`.
[m9] (setup/release/version-skew-policy.md) `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` must not be newer than the `kube-apiserver` instances they communicate with.
[m10] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at ** ** and ** **
[m11] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` communicate with a load balancer that can route to any `kube-apiserver` instance
[m12] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at ** ** (** ** is not supported because that would be newer than the `kube-apiserver` instance at version ** **)
[m13] (setup/release/version-skew-policy.md) * The `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` instances that communicate with this server are at version ** ** (this ensures they are not newer than the existing API server version, and are within 1 minor version of the new API server version)
[m14] (setup/release/version-skew-policy.md) Upgrade `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` to ** **
[m15] (tasks/extend-kubernetes/configure-multiple-schedulers.md) `system:kube-scheduler` to it so that it can acquire the same privileges as `kube-scheduler`.
[m16] (tasks/tls/manual-rotation-of-ca-certificates.md) Append the both old and new CA to the file against `--client-ca-file` flag in the `kube-scheduler` configuration.

### candidate_id: f5b07a1126927ca5

Term: `kube-up.sh`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/cluster-administration/logging.md) For example, in Kubernetes clusters, deployed by the `kube-up.sh` script,
[m2] (concepts/cluster-administration/logging.md) In the `kube-up.sh` script, the latter approach is used for COS image on GCP,
[m3] (concepts/cluster-administration/logging.md) As an example, you can find detailed information about how `kube-up.sh` sets
[m4] (concepts/cluster-administration/logging.md) the `kube-up.sh` script, those logs are configured to be rotated by
[m5] (concepts/cluster-administration/system-logs.md) In Kubernetes clusters created by the `kube-up.sh` script, log rotation is configured by the `logrotate` tool.
[m6] (tasks/administer-cluster/configure-upgrade-etcd.md) - Kubernetes v1.6.0: new clusters created with `kube-up.sh` default to etcd3,
[m7] (tasks/administer-cluster/configure-upgrade-etcd.md) If your cluster was created via `kube-up.sh` and is still using etcd2 as its
[m8] (tasks/debug-application-cluster/logging-stackdriver.md) creating using `kube-up.sh`, do the following:
[m9] (tasks/debug-application-cluster/logging-stackdriver.md) If you're not using `kube-up.sh`,
[m10] (tasks/debug-application-cluster/monitor-node-health.md) `KUBE_ENABLE_NODE_PROBLEM_DETECTOR` before `kube-up.sh`.
[m11] (tasks/debug-application-cluster/resource-metrics-pipeline.md) By default, it is deployed in clusters created by `kube-up.sh` script

### candidate_id: 6e8a9e46c148f861

Term: `kubeadm init phase`  
Kind: inline_code/command

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) The [`kubeadm init phase`]() command allows users to invoke each task individually, and ultimately offers a reusable and composable
[m2] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) `kubeadm init phase` enables you to invoke atomic steps of the bootstrap process.
[m3] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) `kubeadm init phase` is consistent with the [kubeadm init workflow](),
[m4] (reference/setup-tools/kubeadm/kubeadm-init.md) Kubeadm allows you to create a control-plane node in phases using the `kubeadm init phase` command.

### candidate_id: 631fe4d8408fb722

Term: `kubeadm reset`  
Kind: inline_code/command

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-config.md) `kubeadm join`, `kubeadm reset` and `kubeadm upgrade`.
[m2] (reference/setup-tools/kubeadm/kubeadm-reset.md) `kubeadm reset` is responsible for cleaning up a node local file system from files that were created using
[m3] (reference/setup-tools/kubeadm/kubeadm-reset.md) `kubeadm reset` will not delete any etcd data if external etcd is used.
[m4] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) You can use `kubeadm reset` on the control plane host to trigger a best-effort
[m5] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) See the [`kubeadm reset`]()
[m6] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) A possible solution is to restart the Docker service and then re-run `kubeadm reset`:
[m7] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) If `/var/lib/kubelet` is being mounted, performing a `kubeadm reset` will effectively unmount it.
[m8] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) To workaround the issue, re-mount the `/var/lib/kubelet` directory after performing the `kubeadm reset` operation.

