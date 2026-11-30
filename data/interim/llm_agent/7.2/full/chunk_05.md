# 7.2 input chunk_05 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: 0fa9af5d5c0ca3e3

Term: `approve`  
Kind: inline_code/other

Sentences:

[m1] (contribute/participate/_index.md) - When a pull request has both the `lgtm` and `approve` labels, has no `hold`
[m2] (reference/access-authn-authz/admission-controllers.md) authorization checks to ensure the approving user has permission to `approve` certificate requests with the
[m3] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `approve`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`

### candidate_id: c06c1b64891982f8

Term: `apps/v1`  
Kind: inline_code/api_version

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) In API version `apps/v1`, a Deployment's label selector is immutable after it gets created.
[m2] (concepts/workloads/controllers/deployment.md) In API version `apps/v1`, `.spec.selector` and `.metadata.labels` do not default to `.spec.template.metadata.labels` if not set.
[m3] (concepts/workloads/controllers/deployment.md) Also note that `.spec.selector` is immutable after creation of the Deployment in `apps/v1`.
[m4] (concepts/workloads/controllers/replicaset.md) In Kubernetes 1.9 the API version `apps/v1` on the ReplicaSet kind is the current version and is enabled by default.
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) for a request to update the `scale` subresource of an `apps/v1` `Deployment`:
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) Match `CREATE` or `UPDATE` requests to `apps/v1` and `apps/v1beta1` `deployments` and `replicasets`:
[m7] (reference/access-authn-authz/extensible-admission-controllers.md) via `extensions/v1beta1`, `apps/v1beta1`, `apps/v1beta2`, and `apps/v1` APIs.
[m8] (reference/access-authn-authz/extensible-admission-controllers.md) In the example given above, the webhook that only registered for `apps/v1` could use `matchPolicy`:
[m9] (reference/access-authn-authz/extensible-admission-controllers.md) * `matchPolicy: Equivalent` means the `extensions/v1beta1` request would be sent to the webhook (with the objects converted to a version the webhook had specified: `apps/v1`)
[m10] (reference/access-authn-authz/extensible-admission-controllers.md) does not intercept deployments created via `apps/v1` APIs.
[m11] (reference/access-authn-authz/extensible-admission-controllers.md) and is always sent an `apps/v1` `Deployment` object:

### candidate_id: 24012c0a79ed146b

Term: `args`  
Kind: inline_code/other

Sentences:

[m1] (tasks/configure-pod-container/assign-cpu-resource.md) The `args` section of the configuration file provides arguments for the container when it starts.
[m2] (tasks/configure-pod-container/assign-memory-resource.md) The `args` section in the configuration file provides arguments for the Container when it starts.
[m3] (tasks/configure-pod-container/assign-memory-resource.md) In the `args` section of the configuration file, you can see that the Container
[m4] (tasks/configure-pod-container/configure-pod-configmap.md) You can use ConfigMap-defined environment variables in the `command` and `args` of a container using the `$(VAR_NAME)` Kubernetes substitution syntax.
[m5] (tasks/debug-application-cluster/determine-reason-pod-failure.md) In the YAML file, in the `cmd` and `args` fields, you can see that the
[m6] (tasks/inject-data-application/define-command-argument-container.md) the `args` field in the configuration file.
[m7] (tasks/inject-data-application/define-command-argument-container.md) required for the variable to be expanded in the `command` or `args` field.
[m8] (tasks/inject-data-application/define-command-argument-container.md) * If you do not supply `command` or `args` for a Container, the defaults defined
[m9] (tasks/inject-data-application/define-command-argument-container.md) * If you supply a `command` but no `args` for a Container, only the supplied
[m10] (tasks/inject-data-application/define-command-argument-container.md) * If you supply only `args` for a Container, the default Entrypoint defined in
[m11] (tasks/inject-data-application/define-command-argument-container.md) the Docker image is run with the `args` that you supplied.
[m12] (tasks/inject-data-application/define-command-argument-container.md) * If you supply a `command` and `args`, the default Entrypoint and the default
[m13] (tasks/inject-data-application/define-command-argument-container.md) `args`.
[m14] (tasks/inject-data-application/environment-variable-expose-pod-information.md) To see why these values are in the log, look at the `command` and `args` fields
[m15] (tasks/manage-kubernetes-objects/declarative-config.md) For example, `containers`, `ports`, and `args` are lists.
[m16] (tasks/manage-kubernetes-objects/declarative-config.md) **Example:** Use `kubectl apply` to update the `args` field of a Container in a Pod.
[m17] (tasks/manage-kubernetes-objects/declarative-config.md) the value of `args` in the live configuration to the value in the configuration file.
[m18] (tasks/manage-kubernetes-objects/declarative-config.md) Any `args` elements that had previously been added to the live configuration are lost.
[m19] (tasks/manage-kubernetes-objects/declarative-config.md) The order of the `args` elements defined in the configuration file is
[m20] (tasks/manage-kubernetes-objects/declarative-config.md) - The container named "nginx-helper-b" retained the changes to `args`
[m21] (tasks/manage-kubernetes-objects/declarative-config.md) had different values (no `args` in the configuration file).

### candidate_id: ed1561945a201fbd

Term: `automountServiceAccountToken`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/secret.md) You can also check the `automountServiceAccountToken` field and the
[m2] (reference/access-authn-authz/service-accounts-admin.md) if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's
[m3] (reference/access-authn-authz/service-accounts-admin.md) `automountServiceAccountToken` is set to `false`.
[m4] (tasks/configure-pod-container/configure-service-account.md) The pod spec takes precedence over the service account if both specify a `automountServiceAccountToken` value.

### candidate_id: b91e46287e639106

Term: `ca.crt`  
Kind: inline_code/dotted_name

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `ca.crt`, `ca.key` for the Kubernetes certificate authority
[m2] (reference/setup-tools/kubeadm/implementation-details.md) - A self signed certificate authority for the Kubernetes cluster saved into `ca.crt` file and `ca.key` private key file
[m3] (reference/setup-tools/kubeadm/implementation-details.md) - A serving certificate for the API server, generated using `ca.crt` as the CA, and saved into `apiserver.crt` file with
[m4] (reference/setup-tools/kubeadm/implementation-details.md) - A client certificate for the API server to connect to the kubelets securely, generated using `ca.crt` as the CA and saved into
[m5] (reference/setup-tools/kubeadm/implementation-details.md) Only for the CA, it is possible to provide the `ca.crt` file but not the `ca.key` file, if all other certificates and kubeconfig files
[m6] (reference/setup-tools/kubeadm/implementation-details.md) `ca.crt` certificate is embedded in all the kubeconfig files.
[m7] (reference/setup-tools/kubeadm/implementation-details.md) - `--client-ca-file` to `ca.crt`
[m8] (reference/setup-tools/kubeadm/implementation-details.md) - `--root-ca-file` to `ca.crt`
[m9] (reference/setup-tools/kubeadm/implementation-details.md) - `--cluster-signing-cert-file` to `ca.crt`, if External CA mode is disabled, otherwise to `""`
[m10] (reference/setup-tools/kubeadm/implementation-details.md) - The credentials (`ca.crt` and `token`) to the control plane come from the ServiceAccount
[m11] (reference/setup-tools/kubeadm/implementation-details.md) The request is then automatically approved and the operation completes saving `ca.crt` file and `kubelet.conf` file to be used
[m12] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) It is also possible to provide just the `ca.crt` file and not the
[m13] (tasks/tls/manual-rotation-of-ca-certificates.md) (ex: `ca.crt`, `ca.key`, `front-proxy-ca.crt`, and `front-proxy-ca.key`)
[m14] (tasks/tls/manual-rotation-of-ca-certificates.md) If these flags and `--root-ca-file` point to the same `ca.crt` file which is now a
[m15] (tasks/tls/manual-rotation-of-ca-certificates.md) Once `ca.crt` is no longer
[m16] (tasks/tls/manual-rotation-of-ca-certificates.md) a bundle you can restore the problem flags to point to `ca.crt` and delete the copy.

### candidate_id: 18a0ad3536c0c227

Term: `ca.key`  
Kind: inline_code/dotted_name

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `ca.crt`, `ca.key` for the Kubernetes certificate authority
[m2] (reference/setup-tools/kubeadm/implementation-details.md) - A self signed certificate authority for the Kubernetes cluster saved into `ca.crt` file and `ca.key` private key file
[m3] (reference/setup-tools/kubeadm/implementation-details.md) Only for the CA, it is possible to provide the `ca.crt` file but not the `ca.key` file, if all other certificates and kubeconfig files
[m4] (reference/setup-tools/kubeadm/implementation-details.md) - `--cluster-signing-key-file` to `ca.key`, if External CA mode is disabled, otherwise to `""`
[m5] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) `ca.key` file (this is only available for the root CA file, not other cert pairs).
[m6] (tasks/tls/manual-rotation-of-ca-certificates.md) (ex: `ca.crt`, `ca.key`, `front-proxy-ca.crt`, and `front-proxy-ca.key`)

### candidate_id: f879e8bd36ee1380

Term: `cbr0`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/networking.md) A linux bridge (called `cbr0`) is configured to exist
[m2] (concepts/cluster-administration/networking.md) each other and `Nodes` over the `cbr0` bridge.
[m3] (concepts/extend-kubernetes/compute-storage-net/network-plugins.md) * Kubenet plugin: implements basic `cbr0` using the `bridge` and `host-local` CNI plugins
[m4] (concepts/extend-kubernetes/compute-storage-net/network-plugins.md) Kubenet creates a Linux bridge named `cbr0` and creates a veth pair for each pod with the host end of each pair connected to `cbr0`.
[m5] (concepts/extend-kubernetes/compute-storage-net/network-plugins.md) `cbr0` is assigned an MTU matching the smallest MTU of an enabled normal interface on the host.
[m6] (tasks/debug-application-cluster/debug-service.md) If `cbr0` bridge is

### candidate_id: 0fb785d299c0c13f

Term: `certificate-authority-data`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/bootstrap-tokens.md) `certificate-authority-data`.
[m2] (reference/setup-tools/kubeadm/implementation-details.md) file with only `server` and `certificate-authority-data` attributes set, as described in [`kubeadm join`]() reference doc;
[m3] (tasks/access-application-cluster/configure-access-multiple-clusters.md) `certificate-authority-data`, `client-certificate-data`, `client-key-data`.
[m4] (tasks/tls/manual-rotation-of-ca-certificates.md) Additionally, update the `certificate-authority-data` section in the kubeconfig files,
[m5] (tasks/tls/manual-rotation-of-ca-certificates.md) `certificate-authority-data` in kubelet.conf to use both the old and new CA on all nodes.

### candidate_id: 9b29eb35dfa91043

Term: `certificates.k8s.io`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/cluster-administration/certificates.md) You can use the `certificates.k8s.io` API to provision
[m2] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `create`, `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m3] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m4] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/approval`
[m5] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `approve`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
[m6] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m7] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/status`
[m8] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `sign`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
[m9] (tasks/tls/managing-tls-in-a-cluster.md) Kubernetes provides a `certificates.k8s.io` API, which lets you provision TLS
[m10] (tasks/tls/managing-tls-in-a-cluster.md) `certificates.k8s.io` API uses a protocol that is similar to the [ACME
[m11] (tasks/tls/managing-tls-in-a-cluster.md) Certificates created using the `certificates.k8s.io` API are signed by a

### candidate_id: 0e626f24c2ba59ab

Term: `cfssl`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/certificates.md) manually through `easyrsa`, `openssl` or `cfssl`.
[m2] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) * In `cfssl` you specify
[m3] (tasks/tls/manual-rotation-of-ca-certificates.md) You can also use [`cfssl`]().

### candidate_id: 1401fc88b58a98d3

Term: `cgroupfs`  
Kind: inline_code/other

Sentences:

[m1] (setup/production-environment/container-runtimes.md) to configure your container runtime and the kubelet to use `cgroupfs`.
[m2] (setup/production-environment/container-runtimes.md) Using `cgroupfs` alongside
[m3] (setup/production-environment/container-runtimes.md) In the field, people have reported cases where nodes that are configured to use `cgroupfs`
[m4] (setup/production-environment/tools/kubeadm/install-kubeadm.md) is not `cgroupfs`, because that is the default value in the kubelet already.
[m5] (tasks/administer-cluster/reserve-compute-resources.md) * `cgroupfs` is the default driver that performs direct manipulation of the

### candidate_id: 4de3913dea9f5dfe

Term: `client-certificate-data`  
Kind: inline_code/other

Sentences:

[m1] (tasks/access-application-cluster/configure-access-multiple-clusters.md) `certificate-authority-data`, `client-certificate-data`, `client-key-data`.
[m2] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) rotated kubelet client certificates, by replacing `client-certificate-data` and `client-key-data` with:
[m3] (tasks/tls/manual-rotation-of-ca-certificates.md) Update certificates for user accounts by replacing the content of `client-certificate-data` and `client-key-data` respectively.
[m4] (tasks/tls/manual-rotation-of-ca-certificates.md) If your kubelet is not using client certificate rotation update `client-certificate-data` and

### candidate_id: 43171730a3d71b85

Term: `client-key-data`  
Kind: inline_code/other

Sentences:

[m1] (tasks/access-application-cluster/configure-access-multiple-clusters.md) `certificate-authority-data`, `client-certificate-data`, `client-key-data`.
[m2] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) rotated kubelet client certificates, by replacing `client-certificate-data` and `client-key-data` with:
[m3] (tasks/tls/manual-rotation-of-ca-certificates.md) Update certificates for user accounts by replacing the content of `client-certificate-data` and `client-key-data` respectively.
[m4] (tasks/tls/manual-rotation-of-ca-certificates.md) `client-key-data` in kubelet.conf on all nodes along with the kubelet client certificate file

### candidate_id: 73a60744d16905bf

Term: `cloud-controller-manager`  
Kind: inline_code/other

Sentences:

[m1] (setup/release/version-skew-policy.md) `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` must not be newer than the `kube-apiserver` instances they communicate with.
[m2] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at ** ** and ** **
[m3] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` communicate with a load balancer that can route to any `kube-apiserver` instance
[m4] (setup/release/version-skew-policy.md) * `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at ** ** (** ** is not supported because that would be newer than the `kube-apiserver` instance at version ** **)
[m5] (setup/release/version-skew-policy.md) * The `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` instances that communicate with this server are at version ** ** (this ensures they are not newer than the existing API server version, and are within 1 minor version of the new API server version)
[m6] (setup/release/version-skew-policy.md) Upgrade `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` to ** **
[m7] (tasks/administer-cluster/developing-cloud-controller-manager.md) Since cloud providers develop and release at a different pace compared to the Kubernetes project, abstracting the provider-specific code to the `cloud-controller-manager` binary allows cloud vendors to evolve independently from the core Kubernetes code.
[m8] (tasks/administer-cluster/running-cloud-controller.md) Since cloud providers develop and release at a different pace compared to the Kubernetes project, abstracting the provider-specific code to the `cloud-controller-manager` binary allows cloud vendors to evolve independently from the core Kubernetes code.
[m9] (tasks/administer-cluster/running-cloud-controller.md) The `cloud-controller-manager` can be linked to any cloud provider that satisfies [cloudprovider.Interface]().

### candidate_id: 0048d4ce31621d82

Term: `cluster-info`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/bootstrap-tokens.md) `cluster-info` ConfigMap as described below.
[m2] (reference/access-authn-authz/bootstrap-tokens.md) The ConfigMap that is signed is `cluster-info` in the `kube-public` namespace.
[m3] (reference/kubectl/overview.md) `cluster-info` | `kubectl cluster-info [flags]` | Display endpoint information about the master and services in the cluster.
[m4] (reference/setup-tools/kubeadm/implementation-details.md) This phase creates the `cluster-info` ConfigMap in the `kube-public` namespace.
[m5] (reference/setup-tools/kubeadm/implementation-details.md) The access to the `cluster-info` ConfigMap _is not_ rate-limited.
[m6] (reference/setup-tools/kubeadm/implementation-details.md) can handle to serving the `cluster-info` ConfigMap.
[m7] (reference/setup-tools/kubeadm/implementation-details.md) the cluster CA certificates from the `cluster-info` ConfigMap in the `kube-public` namespace.
[m8] (reference/setup-tools/kubeadm/implementation-details.md) - First, the CA certificate is retrieved via insecure connection (this is possible because `kubeadm init` granted access to `cluster-info` users for `system:unauthenticated` )
[m9] (reference/setup-tools/kubeadm/implementation-details.md) when the connection with the cluster is established, kubeadm try to access the `cluster-info` ConfigMap, and if available, uses it.
[m10] (reference/setup-tools/kubeadm/kubeadm-join.md) * Fetch the `cluster-info` file from the API Server:
[m11] (reference/setup-tools/kubeadm/kubeadm-join.md) * Turn off public access to the `cluster-info` ConfigMap:
[m12] (tasks/tls/manual-rotation-of-ca-certificates.md) If your cluster is using bootstrap tokens to join nodes, update the ConfigMap `cluster-info` in the `kube-public` namespace with new CA.

### candidate_id: ab365d70632a80e0

Term: `cluster.local`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/cluster-administration/certificates.md) The sample below also assumes that you are using `cluster.local` as the default
[m2] (concepts/cluster-administration/certificates.md) The sample below also assumes that you are using `cluster.local` as the default
[m3] (concepts/cluster-administration/certificates.md) The sample below also assumes that you are using `cluster.local` as the default
[m4] (concepts/services-networking/dns-pod-service.md) and the domain name for your cluster is `cluster.local`, then the Pod has a DNS name:
[m5] (concepts/workloads/controllers/statefulset.md) Cluster Domain will be set to `cluster.local` unless
[m6] (reference/setup-tools/kubeadm/implementation-details.md) `kubernetes.default.svc.cluster.local` if `--service-dns-domain` flag value is `cluster.local`, plus default DNS names `kubernetes.default.svc`, `kubernetes.default`, `kubernetes`

### candidate_id: a12777d6a1d0e2a6

Term: `clusterroles`  
Kind: inline_code/other

Sentences:

[m1] (reference/access-authn-authz/authorization.md) * `bind` and `escalate` verbs on `roles` and `clusterroles` resources in the `rbac.authorization.k8s.io` API group.
[m2] (reference/access-authn-authz/rbac.md) You are granted explicit permission to perform the `escalate` verb on the `roles` or `clusterroles` resource in the `rbac.authorization.k8s.io` API group.
[m3] (reference/access-authn-authz/rbac.md) * or explicitly allow specifying any permission in a `Role` or `ClusterRole` by giving them permission to perform the `escalate` verb on `roles` or `clusterroles` resources in the `rbac.authorization.k8s.io` API group
[m4] (reference/kubectl/overview.md) | `clusterroles` | | rbac.authorization.k8s.io | false | ClusterRole |

### candidate_id: 5d315aca608885d7

Term: `command`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/overview.md) where `command`, `TYPE`, `NAME`, and `flags` are:
[m2] (reference/kubectl/overview.md) * `command`: Specifies the operation that you want to perform on one or more resources,
[m3] (tasks/configure-pod-container/configure-pod-configmap.md) You can use ConfigMap-defined environment variables in the `command` and `args` of a container using the `$(VAR_NAME)` Kubernetes substitution syntax.
[m4] (tasks/configure-pod-container/configure-pod-configmap.md) The `command` section lists directory files with names that match the keys in ConfigMap.
[m5] (tasks/debug-application-cluster/debug-application.md) For example, if you misspelled `command` as `commnd` then the pod will be created but
[m6] (tasks/debug-application-cluster/debug-application.md) If you misspelled `command` as `commnd` then will give an error like this:
[m7] (tasks/inject-data-application/define-command-argument-container.md) To define a command, include the `command`
[m8] (tasks/inject-data-application/define-command-argument-container.md) The `command` field corresponds to `entrypoint` in some container
[m9] (tasks/inject-data-application/define-command-argument-container.md) required for the variable to be expanded in the `command` or `args` field.
[m10] (tasks/inject-data-application/define-command-argument-container.md) * If you do not supply `command` or `args` for a Container, the defaults defined
[m11] (tasks/inject-data-application/define-command-argument-container.md) * If you supply a `command` but no `args` for a Container, only the supplied
[m12] (tasks/inject-data-application/define-command-argument-container.md) `command` is used.
[m13] (tasks/inject-data-application/define-command-argument-container.md) * If you supply a `command` and `args`, the default Entrypoint and the default
[m14] (tasks/inject-data-application/define-command-argument-container.md) Your `command` is run with your
[m15] (tasks/inject-data-application/environment-variable-expose-pod-information.md) To see why these values are in the log, look at the `command` and `args` fields

### candidate_id: 2b6c3df12a3332f1

Term: `config`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/organize-cluster-access-kubeconfig.md) By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
[m2] (reference/kubectl/overview.md) For configuration, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
[m3] (reference/kubectl/overview.md) `config` | `kubectl config SUBCOMMAND [flags]` | Modifies kubeconfig files.
[m4] (tasks/access-application-cluster/configure-access-multiple-clusters.md) the cluster, then you probably have a file named `config` in the `$HOME/.kube`
[m5] (tasks/access-application-cluster/configure-access-multiple-clusters.md) `config`.

### candidate_id: 8b6b30b48ed9bc15

Term: `configMap`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/storage/ephemeral-volumes.md) `emptyDir`, `configMap`, `downwardAPI`, `secret` are provided as
[m2] (concepts/storage/ephemeral-volumes.md) Conceptually, CSI ephemeral volumes are similar to `configMap`,
[m3] (concepts/storage/volumes.md) `configMap` and then consumed by containerized applications running in a pod.
[m4] (concepts/storage/volumes.md) * [`configMap`]()
[m5] (tasks/configure-pod-container/configure-projected-volume-storage.md) Currently, `secret`, `configMap`, `downwardAPI`,
[m6] (tasks/configure-pod-container/security-context.md) [`configMap`](),

### candidate_id: 844fd5c0f09cc446

Term: `configmaps`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) built-in controllers (in particular, requests for `endpoints`, `configmaps`,
[m2] (concepts/policy/resource-quotas.md) | `configmaps` | The total number of ConfigMaps that can exist in the namespace.
[m3] (reference/kubectl/overview.md) | `configmaps` | `cm` | | true | ConfigMap |

### candidate_id: 265333ab6f532693

Term: `container`  
Kind: inline_code/other

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) identifying containers using `pod`, `namespace`, and `container` prometheus labels.
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) to the object (like adding a `container` to a `pod`), and other mutating plugins which have already
[m3] (tasks/administer-cluster/topology-manager.md) at the `pod` or `container` level).
[m4] (tasks/administer-cluster/topology-manager.md) * `container` (default)
[m5] (tasks/administer-cluster/topology-manager.md) The `container` scope is used by default.
[m6] (tasks/debug-application-cluster/logging-stackdriver.md) The resource type of a container log is `container`, which is named

### candidate_id: e48fcc1fda940cf3

Term: `containers`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/pods/init-containers.md) You can specify init containers in the Pod specification alongside the `containers`
[m2] (concepts/workloads/pods/init-containers.md) alongside the app `containers` array.
[m3] (tasks/manage-kubernetes-objects/declarative-config.md) For example, `containers`, `ports`, and `args` are lists.
[m4] (tasks/manage-kubernetes-objects/declarative-config.md) **Example:** Use `kubectl apply` to update the `containers` field of a PodSpec.
[m5] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) Notice that the patch did not replace the `containers` list.
[m6] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) The `containers` list that you specified in the patch has only one Container.
[m7] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) The output shows that your list of one Container replaced the existing `containers` list.

### candidate_id: 371e520380cafe5a

Term: `coredns`  
Kind: inline_code/other

Sentences:

[m1] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) `coredns` (or `kube-dns`) should be in the `Pending` state
[m2] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) after deploying the network solution and nothing happens to `coredns` (or `kube-dns`),
[m3] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) where the `coredns` pods are not starting.
[m4] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) - Modify the `coredns` deployment to set `allowPrivilegeEscalation` to `true`:
[m5] (tasks/administer-cluster/dns-debugging-resolution.md) The CoreDNS Corefile is held in a ConfigMap named `coredns`.
[m6] (tasks/administer-cluster/dns-horizontal-autoscaling.md) and look for a deployment named `coredns` or `kube-dns`.

### candidate_id: 578d84697dda920d

Term: `cpu`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) - the name of the resource (for example, `cpu`)
[m2] (concepts/configuration/manage-resources-containers.md) This is different from the `memory` and `cpu` resources.
[m3] (concepts/policy/limit-range.md) - If a LimitRange is activated in a namespace for compute resources like `cpu` and `memory`, users must specify
[m4] (concepts/policy/resource-quotas.md) - If quota is enabled in a namespace for compute resources like `cpu` and `memory`, users must specify
[m5] (concepts/policy/resource-quotas.md) | `cpu` | Same as `requests.cpu` |
[m6] (concepts/policy/resource-quotas.md) * `cpu`
[m7] (concepts/policy/resource-quotas.md) * `cpu`
[m8] (tasks/administer-cluster/cpu-management-policies.md) equal `limits` and the `cpu` quantity is not specified.
[m9] (tasks/administer-cluster/reserve-compute-resources.md) In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
[m10] (tasks/administer-cluster/reserve-compute-resources.md) In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
[m11] (tasks/manage-gpus/scheduling-gpus.md) `<vendor>.com/gpu` just like you request `cpu` or `memory`.
[m12] (tasks/manage-hugepages/scheduling-hugepages.md) to other compute resources like `cpu` or `memory` using the `hugepages-<size>`
[m13] (tasks/run-application/horizontal-pod-autoscale.md) When defining the pod specification the resource requests like `cpu` and `memory` should

### candidate_id: 4ed1ce3841754241

Term: `create`  
Kind: inline_code/other

Sentences:

[m1] (concepts/security/controlling-access.md) If Bob makes a request to write (`create` or `update`) to the objects in the `projectCaribou` namespace, his authorization is denied.
[m2] (concepts/storage/storage-classes.md) add the `create` permission of resource `secret` for clusterrole
[m3] (reference/access-authn-authz/authorization.md) * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests.
[m4] (reference/access-authn-authz/certificate-signing-requests.md) * Verbs: `create`, `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
[m5] (reference/access-authn-authz/rbac.md) You cannot restrict `create` or `deletecollection` requests by resourceName.
[m6] (reference/access-authn-authz/rbac.md) For `create`, this
[m7] (reference/kubectl/overview.md) for example `create`, `get`, `describe`, `delete`.
[m8] (reference/kubectl/overview.md) `create` | `kubectl create -f FILENAME [flags]` | Create one or more resources from a file or stdin.
[m9] (tasks/debug-application-cluster/crictl.md) `create` | `create` | Create a new container |
[m10] (tasks/manage-kubernetes-objects/declarative-config.md) `create` and `replace` is not supported.
[m11] (tasks/manage-kubernetes-objects/declarative-config.md) This is because `create`
[m12] (tasks/manage-kubernetes-objects/imperative-command.md) Some objects types have subtypes that you can specify in the `create` command.
[m13] (tasks/manage-kubernetes-objects/imperative-command.md) in a `create` command.
[m14] (tasks/manage-kubernetes-objects/imperative-command.md) `set` and `create` to specify a value for the field before object
[m15] (tasks/manage-kubernetes-objects/imperative-command.md) This is done by piping the output of the `create` command to the
[m16] (tasks/manage-kubernetes-objects/imperative-command.md) `set` command, and then back to the `create` command.
[m17] (tasks/manage-kubernetes-objects/imperative-config.md) The `create`, `replace`, and `delete` commands work well when each object's

### candidate_id: ca9b8ff2459fdcfe

Term: `crictl`  
Kind: inline_code/command

Sentences:

[m1] (concepts/scheduling-eviction/pod-overhead.md) In the following example, [`crictl`]()
[m2] (reference/setup-tools/kubeadm/implementation-details.md) - [warning] if `ebtables`, `ethtool`, `socat`, `tc`, `touch`, `crictl` commands are not present in the command path
[m3] (tasks/debug-application-cluster/crictl.md) `crictl` is a command-line interface for CRI-compatible container runtimes.
[m4] (tasks/debug-application-cluster/crictl.md) `crictl` and its source are hosted in the
[m5] (tasks/debug-application-cluster/crictl.md) `crictl` requires a Linux operating system with a CRI runtime.
[m6] (tasks/debug-application-cluster/crictl.md) You can download a compressed archive `crictl` from the cri-tools [release
[m7] (tasks/debug-application-cluster/crictl.md) The `crictl` command has several subcommands and runtime flags.
[m8] (tasks/debug-application-cluster/crictl.md) `crictl` connects to `unix:///var/run/dockershim.sock` by default.
[m9] (tasks/debug-application-cluster/crictl.md) The following examples show some `crictl` commands and example output.
[m10] (tasks/debug-application-cluster/crictl.md) If you use `crictl` to create pod sandboxes or containers on a running
[m11] (tasks/debug-application-cluster/crictl.md) `crictl` is not a
[m12] (tasks/debug-application-cluster/crictl.md) Using `crictl` to run a pod sandbox is useful for debugging container runtimes.
[m13] (tasks/debug-application-cluster/crictl.md) Using `crictl` to create a container is useful for debugging container runtimes.

### candidate_id: 9cb37d3bc10722de

Term: `curl`  
Kind: inline_code/command

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) Here is an example showing how to use `curl` to form an HTTP request that
[m2] (setup/production-environment/windows/user-guide-windows-containers.md) * Node-to-pod communication across the network, `curl` port 80 of your pod IPs from the Linux master to check for a web server response
[m3] (setup/production-environment/windows/user-guide-windows-containers.md) * Service-to-pod communication, `curl` the virtual service IP (seen under `kubectl get services`) from the Linux master and from individual pods
[m4] (setup/production-environment/windows/user-guide-windows-containers.md) * Service discovery, `curl` the service name with the Kubernetes [default DNS suffix]()
[m5] (setup/production-environment/windows/user-guide-windows-containers.md) * Inbound connectivity, `curl` the NodePort from the Linux master or machines outside of the cluster
[m6] (setup/production-environment/windows/user-guide-windows-containers.md) * Outbound connectivity, `curl` external IPs from inside the pod using kubectl exec
[m7] (tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md) Use `curl` to send a GET request to the nginx server:
[m8] (tasks/administer-cluster/access-cluster-api.md) `curl` or `wget`, or a browser, there are multiple ways you can locate and authenticate against the API server:
[m9] (tasks/administer-cluster/safely-drain-node.md) You can attempt an eviction using `curl`:
[m10] (tasks/extend-kubernetes/http-proxy-access-api.md) When the proxy server is running, you can explore the API using `curl`, `wget`,
[m11] (tasks/tools/install-kubectl.md) Or if you have `curl` installed, use this command:
[m12] (tutorials/clusters/seccomp.md) Now you can `curl` the endpoint from inside the kind control plane container at
[m13] (tutorials/clusters/seccomp.md) `curl` the endpoint in the control plane container you will see more written.
[m14] (tutorials/clusters/seccomp.md) `curl` the endpoint from inside the kind control plane container:
[m15] (tutorials/services/source-ip.md) Use `curl` to fetch the `/healthz` endpoint on various nodes:
[m16] (tutorials/services/source-ip.md) then use `curl` to query the IPv4 address of the load balancer:
[m17] (tutorials/stateful-application/basic-stateful-set.md) before retrying the `curl` command above.

### candidate_id: 68dfc0407dc7e300

Term: `data`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/configmap.md) Kubernetes objects that have a `spec`, a ConfigMap has `data` and `binaryData`
[m2] (concepts/configuration/configmap.md) Both the `data`
[m3] (concepts/configuration/configmap.md) The `data` field is designed to
[m4] (concepts/configuration/configmap.md) Each key under the `data` or the `binaryData` field must consist of
[m5] (concepts/configuration/configmap.md) Each key in the ConfigMap `data` map becomes the filename
[m6] (concepts/configuration/configmap.md) nor to mutate the contents of the `data` or the `binaryData` field.
[m7] (concepts/configuration/secret.md) You can specify the `data` and/or the `stringData` field when creating a
[m8] (concepts/configuration/secret.md) The `data` and the `stringData` fields are optional.
[m9] (concepts/configuration/secret.md) The values for all keys in the `data` field have to be base64-encoded strings.
[m10] (concepts/configuration/secret.md) The keys of `data` and `stringData` must consist of alphanumeric characters,
[m11] (concepts/configuration/secret.md) merged into the `data` field.
[m12] (concepts/configuration/secret.md) If a key appears in both the `data` and the
[m13] (concepts/configuration/secret.md) `token` key in the `data` field set to actual token content.
[m14] (concepts/configuration/secret.md) When using this Secret type, you have to ensure the Secret `data` field
[m15] (concepts/configuration/secret.md) When using this Secret type, the `data` field of the Secret object must
[m16] (concepts/configuration/secret.md) server checks whether the expected key does exists in the `data` field, and
[m17] (concepts/configuration/secret.md) If you dump the `.dockerconfigjson` content from the `data` field, you will
[m18] (concepts/configuration/secret.md) When using this Secret type, the `data` field of the
[m19] (concepts/configuration/secret.md) `ssh-privatekey` key-value pair in the `data` (or `stringData`) field
[m20] (concepts/configuration/secret.md) in the `data` (or `stringData`) field of the Secret configuration, although the API
[m21] (concepts/configuration/secret.md) A bootstrap type Secret has the following keys specified under `data`:
[m22] (concepts/configuration/secret.md) This will open the default configured editor and allow for updating the base64 encoded Secret values in the `data` field:
[m23] (concepts/configuration/secret.md) Each key in the secret `data` map becomes the filename under `mountPath`.
[m24] (concepts/configuration/secret.md) nor to mutate the contents of the `data` field.
[m25] (tasks/configmap-secret/managing-secret-using-config-file.md) resource contains two maps: `data` and `stringData`.
[m26] (tasks/configmap-secret/managing-secret-using-config-file.md) The `data` field is used to store arbitrary data, encoded using base64.
[m27] (tasks/configmap-secret/managing-secret-using-config-file.md) The keys of `data` and `stringData` must consist of alphanumeric characters,
[m28] (tasks/configmap-secret/managing-secret-using-config-file.md) For example, to store two strings in a Secret using the `data` field, convert
[m29] (tasks/configmap-secret/managing-secret-using-config-file.md) If a field, such as `username`, is specified in both `data` and `stringData`,
[m30] (tasks/configure-pod-container/configure-pod-configmap.md) The `game.properties` and `ui.properties` files in the `configure-pod-container/configmap/` directory are represented in the `data` section of the ConfigMap.
[m31] (tasks/configure-pod-container/configure-pod-configmap.md) You can define a key other than the file name to use in the `data` section of your ConfigMap when using the `--from-file` argument:
[m32] (tasks/configure-pod-container/configure-pod-configmap.md) Each pair provided on the command line is represented as a separate entry in the `data` section of the ConfigMap.
[m33] (tasks/configure-pod-container/configure-pod-configmap.md) As explained in [Create ConfigMaps from files](), when you create a ConfigMap using ``--from-file``, the filename becomes a key stored in the `data` section of the ConfigMap.
[m34] (tasks/configure-pod-container/configure-pod-configmap.md) The ConfigMap's `data` field contains the configuration data.

### candidate_id: e11a0c2d5a976588

Term: `default-scheduler`  
Kind: inline_code/other

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) `default-scheduler`, without any `addedAffinity`.
[m2] (reference/scheduling/config.md) By default, one profile with the scheduler name `default-scheduler` is created.
[m3] (reference/scheduling/config.md) `default-scheduler`.
[m4] (tasks/extend-kubernetes/configure-multiple-schedulers.md) - Pod spec with `default-scheduler`
[m5] (tasks/extend-kubernetes/configure-multiple-schedulers.md) default scheduler which is `default-scheduler`.

### candidate_id: d55674deeda9c95f

Term: `delete`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/overview.md) - Use label selectors for `get` and `delete` operations instead of specific object names.
[m2] (reference/access-authn-authz/authorization.md) * **API request verb** - API verbs like `get`, `list`, `create`, `update`, `patch`, `watch`, `delete`, and `deletecollection` are used for resource requests.
[m3] (reference/access-authn-authz/authorization.md) * **HTTP request verb** - Lowercased HTTP methods like `get`, `post`, `put`, and `delete` are used for non-resource requests.
[m4] (reference/access-authn-authz/authorization.md) * **Resource** - The ID or name of the resource that is being accessed (for resource requests only) -- For resource requests using `get`, `update`, `patch`, and `delete` verbs, you must provide the resource name.
[m5] (reference/kubectl/overview.md) for example `create`, `get`, `describe`, `delete`.
[m6] (reference/kubectl/overview.md) `delete` | <code>kubectl delete (-f FILENAME &#124; TYPE [NAME &#124; /NAME &#124; -l label &#124; --all]) [flags]</code> | Delete resources either from a file, stdin, or specifying label selectors, names, resource selectors, or resources.
[m7] (tasks/manage-kubernetes-objects/imperative-command.md) You can use the `delete` command to delete an object from a cluster:
[m8] (tasks/manage-kubernetes-objects/imperative-config.md) The `create`, `replace`, and `delete` commands work well when each object's

### candidate_id: 51d45c2461933510

Term: `description`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/pod-priority-preemption.md) PriorityClass also has two optional fields: `globalDefault` and `description`.
[m2] (concepts/configuration/pod-priority-preemption.md) The `description` field is an arbitrary string.
[m3] (concepts/configuration/secret.md) - `description`: A human-readable string that describes what the token is
[m4] (concepts/storage/storage-classes.md) * `description`: The description to assign to volumes that were created dynamically.
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) does not set `description`, `type`, `default`, `additionalProperties`, `nullable` within an `allOf`, `anyOf`, `oneOf` or `not`, with the exception of the two pattern for `x-kubernetes-int-or-string: true` (see below).
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - `description`

### candidate_id: a139f2ae54aba89e

Term: `development`  
Kind: inline_code/other

Sentences:

[m1] (tasks/access-application-cluster/configure-access-multiple-clusters.md) In the `development` cluster, your frontend developers work in a namespace called `frontend`,
[m2] (tasks/access-application-cluster/configure-access-multiple-clusters.md) user to access the `frontend` namespace of the `development` cluster".
[m3] (tasks/access-application-cluster/configure-access-multiple-clusters.md) `development` cluster.
[m4] (tasks/administer-cluster/namespaces-walkthrough.md) One pattern this organization could follow is to partition the Kubernetes cluster into two namespaces: `development` and `production`.
[m5] (tasks/administer-cluster/namespaces-walkthrough.md) Use the file [`namespace-dev.json`]() which describes a `development` namespace:
[m6] (tasks/administer-cluster/namespaces-walkthrough.md) Create the `development` namespace using kubectl.
[m7] (tasks/administer-cluster/namespaces-walkthrough.md) To demonstrate this, let's spin up a simple Deployment and Pods in the `development` namespace.
[m8] (tasks/administer-cluster/namespaces-walkthrough.md) Let's switch to operate in the `development` namespace.
[m9] (tasks/administer-cluster/namespaces-walkthrough.md) At this point, all requests we make to the Kubernetes cluster from the command line are scoped to the `development` namespace.
[m10] (tasks/administer-cluster/namespaces.md) One pattern this organization could follow is to partition the Kubernetes cluster into two namespaces: `development` and `production`.
[m11] (tasks/administer-cluster/namespaces.md) Create the `development` namespace using kubectl:
[m12] (tasks/administer-cluster/namespaces.md) To demonstrate this, let's spin up a simple Deployment and Pods in the `development` namespace.

### candidate_id: 0f468bac809bbdca

Term: `diff`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/object-management.md) You can first `diff` to see what changes are going to be
[m2] (reference/kubectl/overview.md) `diff` | `kubectl diff -f FILENAME [flags]`| Diff file or stdin against live configuration.
[m3] (tasks/manage-kubernetes-objects/declarative-config.md) `diff` uses [server-side dry-run](),
[m4] (tasks/manage-kubernetes-objects/declarative-config.md) Since `diff` performs a server-side apply request in dry-run mode,

### candidate_id: 94fd62fd7d404ec7

Term: `docker`  
Kind: inline_code/command

Sentences:

[m1] (concepts/containers/images.md) as `docker` and `podman`).
[m2] (setup/production-environment/container-runtimes.md) If you want the `docker` service to start on boot, run the following command:
[m3] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) when booting `dockerd` with `systemd` and restart `docker`.
[m4] (tasks/administer-cluster/out-of-resource.md) If a system daemon (such as `kubelet`, `docker`, and `journald`) is consuming more resources than were reserved via `system-reserved` or `kube-reserved` allocations, and the node only has `Guaranteed` or `Burstable` Pods using less than requests remaining, then the node must choose to evict such a Pod in order to prese…
[m5] (tasks/administer-cluster/reserve-compute-resources.md) cgroup driver provided by the `docker` runtime, the `kubelet` must

### candidate_id: dc8ee44984fe7a9a

Term: `downwardAPI`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/storage/ephemeral-volumes.md) `emptyDir`, `configMap`, `downwardAPI`, `secret` are provided as
[m2] (concepts/storage/ephemeral-volumes.md) `downwardAPI` and `secret` volume types: the storage is managed locally on each
[m3] (concepts/storage/volumes.md) A `downwardAPI` volume makes downward API data available to applications.
[m4] (concepts/storage/volumes.md) * [`downwardAPI`]()
[m5] (concepts/storage/volumes.md) The `hostPath` volume takes the `Pod` name from the `downwardAPI`.
[m6] (tasks/configure-pod-container/configure-projected-volume-storage.md) Currently, `secret`, `configMap`, `downwardAPI`,
[m7] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) In the configuration file, you can see that the Pod has a `downwardAPI` Volume,
[m8] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) Look at the `items` array under `downwardAPI`.
[m9] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) In the configuration file, you can see that the Pod has a `downwardAPI` Volume,
[m10] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) Look at the `items` array under `downwardAPI`.
[m11] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) variables and `downwardAPI` volumes:
[m12] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) `downwardAPI` volume `fieldRef`:

### candidate_id: 00e91b68069c1147

Term: `edit`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) Alternatively, you can `edit` the Deployment and change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`:
[m2] (reference/access-authn-authz/rbac.md) namespaces using RoleBindings (`admin`, `edit`, `view`).
[m3] (reference/access-authn-authz/rbac.md) To add rules to the `admin`, `edit`, or `view` roles, create
[m4] (reference/access-authn-authz/rbac.md) For example, this ClusterRole and RoleBinding would allow `user-1` to grant other users the `admin`, `edit`, and `view` roles in the namespace `user-1-namespace`:
[m5] (reference/kubectl/overview.md) `edit` | <code>kubectl edit (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) [flags]</code> | Edit and update the definition of one or more resources on the server by using the default editor.
[m6] (tasks/manage-kubernetes-objects/imperative-command.md) - `edit`: Directly edit the raw configuration of a live object by opening its configuration in an editor.

### candidate_id: bcb1867b6eae55b5

Term: `emptyDir`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) mount [`emptyDir`]()
[m2] (concepts/configuration/manage-resources-containers.md) (`emptyDir` volumes, writeable layers, container images, logs) into one filesystem.
[m3] (concepts/configuration/manage-resources-containers.md) comes from running Pods: logs, and `emptyDir` volumes.
[m4] (concepts/configuration/manage-resources-containers.md) - `emptyDir` volumes, except _tmpfs_ `emptyDir` volumes
[m5] (concepts/configuration/manage-resources-containers.md) the local ephemeral storage usage from all containers and also the Pod's `emptyDir`
[m6] (concepts/configuration/manage-resources-containers.md) or `emptyDir` volumes falls low, the node
[m7] (concepts/configuration/manage-resources-containers.md) `emptyDir` volume, container log directory, and writeable container layer.
[m8] (concepts/configuration/manage-resources-containers.md) If you (or a container) create a file inside an `emptyDir` volume,
[m9] (concepts/configuration/manage-resources-containers.md) backing the `emptyDir` volumes, on the node, provides project quota support.
[m10] (concepts/storage/ephemeral-volumes.md) `emptyDir`, `configMap`, `downwardAPI`, `secret` are provided as
[m11] (concepts/storage/ephemeral-volumes.md) Generic ephemeral volumes are similar to `emptyDir` volumes, just more
[m12] (concepts/storage/storage-classes.md) `emptyDir` use case can set this value to true and
[m13] (concepts/storage/volumes.md) `emptyDir`, which is erased when a pod is removed, the contents of an EBS
[m14] (concepts/storage/volumes.md) Unlike `emptyDir`, which is erased when a pod is
[m15] (concepts/storage/volumes.md) An `emptyDir` volume is first created when a Pod is assigned to a node, and
[m16] (concepts/storage/volumes.md) `emptyDir` volume is initially empty.
[m17] (concepts/storage/volumes.md) files in the `emptyDir` volume, though that volume can be mounted at the same
[m18] (concepts/storage/volumes.md) any reason, the data in the `emptyDir` is deleted permanently.
[m19] (concepts/storage/volumes.md) The data in an `emptyDir` volume
[m20] (concepts/storage/volumes.md) Some uses for an `emptyDir` are:
[m21] (concepts/storage/volumes.md) Depending on your environment, `emptyDir` volumes are stored on whatever medium that backs the
[m22] (concepts/storage/volumes.md) Unlike `emptyDir`, which is erased when a pod is removed, the contents of a PD are
[m23] (concepts/storage/volumes.md) `emptyDir`, which is erased when a Pod is removed, the contents of a
[m24] (concepts/storage/volumes.md) Unlike `emptyDir`, which is erased when a Pod is removed, the
[m25] (concepts/storage/volumes.md) Unlike `emptyDir`, which is erased when a Pod is
[m26] (concepts/storage/volumes.md) Unlike `emptyDir`, which is erased when a pod is removed, the contents of
[m27] (concepts/storage/volumes.md) The storage media (such as Disk or SSD) of an `emptyDir` volume is determined by the
[m28] (concepts/storage/volumes.md) There is no limit on how much space an `emptyDir` or
[m29] (tasks/configure-pod-container/configure-volume-storage.md) * In addition to the local disk storage provided by `emptyDir`, Kubernetes
[m30] (tasks/configure-pod-container/security-context.md) Here is a configuration file for a Pod that has a `securityContext` and an `emptyDir` volume:
[m31] (tasks/debug-application-cluster/get-shell-running-container.md) has an `emptyDir` volume, and the container mounts the volume

### candidate_id: 9d1f1e8ce4cb61a2

Term: `endpoints`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/flow-control.md) built-in controllers (in particular, requests for `endpoints`, `configmaps`,
[m2] (concepts/services-networking/connect-applications-service.md) exposed through `endpoints`.
[m3] (concepts/workloads/controllers/daemonset.md) and then discover DaemonSets using the `endpoints` resource or retrieve multiple A records from
[m4] (reference/kubectl/overview.md) | `endpoints` | `ep` | | true | Endpoints |
[m5] (tasks/debug-application-cluster/debug-application.md) For every Service object, the apiserver makes an `endpoints` resource available.
[m6] (tasks/extend-kubernetes/configure-multiple-schedulers.md) Add your scheduler name to the resourceNames of the rule applied for `endpoints` and `leases` resources, as in the following example:

### candidate_id: 4890ddab2297f379

Term: `env`  
Kind: inline_code/other

Sentences:

[m1] (tasks/inject-data-application/define-environment-variable-container.md) To set environment variables, include the `env` or
[m2] (tasks/inject-data-application/define-environment-variable-container.md) The environment variables set using the `env` or `envFrom` field
[m3] (tasks/inject-data-application/define-interdependent-environment-variables.md) To set dependent environment variables, you can use $(VAR_NAME) in the `value` of `env` in the configuration file.
[m4] (tasks/inject-data-application/environment-variable-expose-pod-information.md) The `env`
[m5] (tasks/inject-data-application/environment-variable-expose-pod-information.md) The `env`

