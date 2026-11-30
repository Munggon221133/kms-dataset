# 7.2 input chunk_01 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: b541fa4b8ea60abd

Term: `#sig-docs`  
Kind: inline_code/other

Sentences:

[m1] (contribute/_index.md) - [Join `#sig-docs` on the Kubernetes Slack instance]().
[m2] (contribute/_index.md) Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar]().
[m3] (contribute/advanced.md) currently works is to ask in the `#sig-docs` Slack channel on
[m4] (contribute/new-content/new-features.md) After you've chosen a feature to document or assist, ask about it in the `#sig-docs`
[m5] (contribute/new-content/new-features.md) If you need help structuring your documentation, ask in the `#sig-docs` slack channel.
[m6] (contribute/new-content/open-a-pr.md) You can also post a message in the `#sig-docs` Slack channel.
[m7] (contribute/new-content/open-a-pr.md) If you need help choosing a branch, ask in the `#sig-docs` Slack channel.
[m8] (contribute/new-content/open-a-pr.md) For more information, see [Git Branching - Basic Branching and Merging](), [Advanced Merging](), or ask in the `#sig-docs` Slack channel for help.
[m9] (contribute/new-content/open-a-pr.md) For more information, see [Git Tools - Rewriting History](), or ask in the `#sig-docs` Slack channel for help.
[m10] (contribute/new-content/overview.md) If you're still not sure which branch to choose, ask in `#sig-docs` on Slack.
[m11] (contribute/review/for-approvers.md) If you have questions about triaging an issue, ask in `#sig-docs` on Slack or

### candidate_id: 5badc5f6710bd411

Term: `$(VAR_NAME)`  
Kind: inline_code/other

Sentences:

[m1] (tasks/access-application-cluster/web-ui-dashboard.md) Values can reference other variables using the `$(VAR_NAME)` syntax.
[m2] (tasks/configure-pod-container/configure-pod-configmap.md) You can use ConfigMap-defined environment variables in the `command` and `args` of a container using the `$(VAR_NAME)` Kubernetes substitution syntax.
[m3] (tasks/inject-data-application/define-interdependent-environment-variables.md) The `$(VAR_NAME)` syntax can be escaped with a double `$`, ie: `$$(VAR_NAME)`.

### candidate_id: b15560f8ca21728a

Term: `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
[m2] (contribute/generate-ref-docs/kubectl.md) base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
[m3] (contribute/generate-ref-docs/kubernetes-api.md) repository is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`

### candidate_id: 565810ff7b6872dd

Term: `$HOME/.kube`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/organize-cluster-access-kubeconfig.md) By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
[m2] (reference/kubectl/overview.md) For configuration, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
[m3] (tasks/access-application-cluster/configure-access-multiple-clusters.md) the cluster, then you probably have a file named `config` in the `$HOME/.kube`
[m4] (tasks/access-application-cluster/configure-access-multiple-clusters.md) Go to `$HOME/.kube`, and see what files are there.
[m5] (tasks/tools/install-kubectl.md) The installer creates `$HOME/.kube` and instructs it to create a config file.

### candidate_id: 2cc9fa620c49ca04

Term: `$HOME/.kube/config`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/organize-cluster-access-kubeconfig.md) `kubectl` uses the default kubeconfig file, `$HOME/.kube/config`.
[m2] (concepts/configuration/organize-cluster-access-kubeconfig.md) Otherwise, use the default kubeconfig file, `$HOME/.kube/config`, with no merging.
[m3] (concepts/configuration/organize-cluster-access-kubeconfig.md) In `$HOME/.kube/config`, relative paths are stored relatively, and absolute paths
[m4] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) - Verify that the `$HOME/.kube/config` file contains a valid certificate, and
[m5] (tasks/access-application-cluster/configure-access-multiple-clusters.md) If you have a `$HOME/.kube/config` file, and it's not already listed in your

### candidate_id: 049661f00a05609c

Term: `, and`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/secret.md) Special characters such as `$`, `\`, `*`, `=`, and `!` will be interpreted by your [shell]()) and require escaping.
[m2] (concepts/containers/images.md) characters (`_`, `-`, and `.`) inside an image tag.
[m3] (concepts/overview/working-with-objects/field-selectors.md) You can use the `=`, `==`, and `!=` operators with field selectors (`=` and `==` mean the same thing).
[m4] (tasks/configmap-secret/managing-secret-using-kubectl.md) Note that special characters such as `$`, `\`, `*`, `=`, and `!` will be
[m5] (tasks/inject-data-application/define-environment-variable-container.md) Honorable`, and `Kubernetes`, respectively.
[m6] (tutorials/stateful-application/zookeeper.md) the file, the `1`, `2`, and `3` correspond to the identifiers in the

### candidate_id: 40b6c287f0c42bd9

Term: `--admission-control-config-file`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/policy/resource-quotas.md) To enforce this, `kube-apiserver` flag `--admission-control-config-file` should be
[m2] (reference/access-authn-authz/admission-controllers.md) server's command line flag `--admission-control-config-file`:
[m3] (reference/access-authn-authz/admission-controllers.md) Reference the ImagePolicyWebhook configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:
[m4] (reference/access-authn-authz/admission-controllers.md) Reference the `PodNodeSelector` configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) configuration file via the `--admission-control-config-file` flag.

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

### candidate_id: 66090ce06055ec95

Term: `--cert-dir`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
[m3] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) `--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
[m4] (tasks/tls/certificate-rotation.md) write that to disk, in the location specified by `--cert-dir`.

### candidate_id: 40f9a50860e535f1

Term: `--certificate-key`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-certs.md) The key can be passed as `--certificate-key` to [`kubeadm init`]()
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) a 32byte key that can be specified using `--certificate-key`.
[m3] (reference/setup-tools/kubeadm/kubeadm-init.md) `--control-plane` and `--certificate-key` to `kubeadm join`.
[m4] (reference/setup-tools/kubeadm/kubeadm-init.md) If the flag `--certificate-key` is not passed to `kubeadm init` and
[m5] (reference/setup-tools/kubeadm/kubeadm-init.md) Similar can be done for `--certificate-key` when joining additional control-plane
[m6] (reference/setup-tools/kubeadm/kubeadm-join.md) You can also call `join` for a control-plane node with `--certificate-key` to copy certificates to this node,
[m7] (setup/production-environment/tools/kubeadm/high-availability.md) The `kubeadm init` flags `--config` and `--certificate-key` cannot be mixed, therefore if you want
[m8] (setup/production-environment/tools/kubeadm/high-availability.md) - You can also specify a custom `--certificate-key` during `init` that can later be used by `join`.
[m9] (setup/production-environment/tools/kubeadm/high-availability.md) - Don't forget that the decryption key from `--certificate-key` expires after two hours, by default.

### candidate_id: 714f303ca13944f7

Term: `--certificate-renewal=false`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) To opt-out, it is possible to pass the flag `--certificate-renewal=false`.
[m2] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.
[m3] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) To opt-out of certificate renewal the flag `--certificate-renewal=false` can be used.

### candidate_id: 410393d3eff0e150

Term: `--cgroup-driver`  
Kind: inline_code/flag

Sentences:

[m1] (setup/production-environment/tools/kubeadm/install-kubeadm.md) Since `--cgroup-driver` flag has been deprecated by the kubelet, if you have that in `/var/lib/kubelet/kubeadm-flags.env`
[m2] (setup/production-environment/tools/kubeadm/kubelet-integration.md) but the value of `--cgroup-driver` must match the cgroup driver used by the CRI runtime to ensure
[m3] (tasks/administer-cluster/reserve-compute-resources.md) `--cgroup-driver` flag.

### candidate_id: f150dcf1fbaf59ec

Term: `--client-ca-file`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `--client-ca-file` to `ca.crt`
[m2] (tasks/extend-kubernetes/configure-aggregation-layer.md) * `--client-ca-file`
[m3] (tasks/extend-kubernetes/configure-aggregation-layer.md) * `--client-ca-file`: When a request arrives to the Kubernetes apiserver, if this option is enabled, the Kubernetes apiserver checks the certificate of the request.
[m4] (tasks/extend-kubernetes/configure-aggregation-layer.md) If it is signed by one of the CA certificates in the file referenced by `--client-ca-file`, then the request is treated as a legitimate request, and the user is the value of the common name `CN=`, while the group is the organization `O=`.
[m5] (tasks/extend-kubernetes/configure-aggregation-layer.md) If _both_ `--client-ca-file` and `--requestheader-client-ca-file` are provided, then the request first checks the `--requestheader-client-ca-file` CA and then the `--client-ca-file`.
[m6] (tasks/extend-kubernetes/configure-aggregation-layer.md) Normally, different CAs, either root CAs or intermediate CAs, are used for each of these options; regular client requests match against `--client-ca-file`, while aggregation requests match against `--requestheader-client-ca-file`.
[m7] (tasks/extend-kubernetes/configure-aggregation-layer.md) However, if both use the _same_ CA, then client requests that normally would pass via `--client-ca-file` will fail, because the CA will match the CA in `--requestheader-client-ca-file`, but the common name `CN=` will **not** match one of the acceptable common names in `--requestheader-allowed-names`.
[m8] (tasks/extend-kubernetes/configure-aggregation-layer.md) For this reason, use different CA certs for the `--client-ca-file` option - to authorize control plane components and end-users - and the `--requestheader-client-ca-file` option - to authorize aggregation apiserver requests.
[m9] (tasks/tls/manual-rotation-of-ca-certificates.md) The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
[m10] (tasks/tls/manual-rotation-of-ca-certificates.md) file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy.
[m11] (tasks/tls/manual-rotation-of-ca-certificates.md) Append the both old and new CA to the file against `--client-ca-file` and `--kubelet-certificate-authority` flag in the `kube-apiserver` configuration.
[m12] (tasks/tls/manual-rotation-of-ca-certificates.md) Append the both old and new CA to the file against `--client-ca-file` flag in the `kube-scheduler` configuration.
[m13] (tasks/tls/manual-rotation-of-ca-certificates.md) Restart the control plane components by removing the old CA from the kubeconfig files and the files against `--client-ca-file`, `--root-ca-file` flags resp.

### candidate_id: 243fa839037e60f5

Term: `--cloud-provider`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/architecture/nodes.md) - `--cloud-provider` - How to talk to a cloud provider to read metadata about itself.
[m2] (reference/access-authn-authz/node.md) However, when using the `--cloud-provider` kubelet option, the specific hostname may be determined by the cloud provider, ignoring the local `hostname` and the `--hostname-override` option.
[m3] (reference/setup-tools/kubeadm/implementation-details.md) - If a cloud provider is specified, the corresponding `--cloud-provider` is configured, together with the `--cloud-config` path
[m4] (reference/setup-tools/kubeadm/implementation-details.md) - If a cloud provider is specified, the corresponding `--cloud-provider` is specified, together with the `--cloud-config` path
[m5] (setup/best-practices/node-conformance.md) * `--cloud-provider`: If you are using `--cloud-provider=gce`, you should
[m6] (tasks/administer-cluster/running-cloud-controller.md) * `kube-apiserver` and `kube-controller-manager` MUST NOT specify the `--cloud-provider` flag.

### candidate_id: 9c98278a38eb1d98

Term: `--cluster-dns`  
Kind: inline_code/flag

Sentences:

[m1] (setup/production-environment/tools/kubeadm/kubelet-integration.md) by the kubelet, using the `--cluster-dns` flag.
[m2] (tasks/administer-cluster/nodelocaldns.md) * If using kube-proxy in IPVS mode, `--cluster-dns` flag to kubelet needs to be modified to use `<node-local-address>` that NodeLocal DNSCache is listening on.
[m3] (tasks/administer-cluster/nodelocaldns.md) Otherwise, there is no need to modify the value of the `--cluster-dns` flag, since NodeLocal DNSCache listens on both the kube-dns service IP as well as `<node-local-address>`.
[m4] (tasks/debug-application-cluster/debug-service.md) passed into `kubelet` with the `--cluster-dns` flag.

### candidate_id: b14d0bdf8b7dfb6d

Term: `--cluster-signing-cert-file`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `--cluster-signing-cert-file` to `ca.crt`, if External CA mode is disabled, otherwise to `""`
[m2] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) To activate the built-in signer, you must pass the `--cluster-signing-cert-file` and `--cluster-signing-key-file` flags.
[m3] (tasks/tls/managing-tls-in-a-cluster.md) enable it, pass the `--cluster-signing-cert-file` and
[m4] (tasks/tls/manual-rotation-of-ca-certificates.md) The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
[m5] (tasks/tls/manual-rotation-of-ca-certificates.md) file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy.

### candidate_id: 8026f67bf4033f47

Term: `--cluster-signing-key-file`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `--cluster-signing-key-file` to `ca.key`, if External CA mode is disabled, otherwise to `""`
[m2] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) To activate the built-in signer, you must pass the `--cluster-signing-cert-file` and `--cluster-signing-key-file` flags.
[m3] (tasks/tls/managing-tls-in-a-cluster.md) `--cluster-signing-key-file` parameters to the controller manager with paths to

### candidate_id: 61c2b37e2a7c7ae5

Term: `--config`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/configuration/secret.md) `--manifest-url` flag, its `--config` flag, or its REST API (these are
[m2] (reference/setup-tools/kubeadm/implementation-details.md) the `--config` method described [here]()
[m3] (reference/setup-tools/kubeadm/kubeadm-config.md) the `--config` method described [here]()
[m4] (reference/setup-tools/kubeadm/kubeadm-init.md) This file is passed using the `--config` flag and it must
[m5] (reference/setup-tools/kubeadm/kubeadm-init.md) Mixing `--config` with others flags may not be allowed in some cases.
[m6] (reference/setup-tools/kubeadm/kubeadm-join.md) This file is passed using the `--config` flag and it must
[m7] (reference/setup-tools/kubeadm/kubeadm-join.md) Mixing `--config` with others flags may not be
[m8] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) The commands `kubeadm upgrade apply` and `kubeadm upgrade plan` have a legacy `--config`
[m9] (setup/production-environment/tools/kubeadm/high-availability.md) The `kubeadm init` flags `--config` and `--certificate-key` cannot be mixed, therefore if you want
[m10] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) file using `--config`:
[m11] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) a config file with replacement configs to `kubeadm upgrade apply` via the `--config` command line flag.
[m12] (tasks/administer-cluster/kubelet-config-file.md) Start the Kubelet with the `--config` flag set to the path of the Kubelet's config file.
[m13] (tasks/administer-cluster/kubelet-config-file.md) If `--config` is provided and the values are not specified via the command line, the
[m14] (tasks/administer-cluster/kubelet-config-file.md) feature, the combination of configuration provided via `--config` and any flags which override these values
[m15] (tasks/administer-cluster/reconfigure-kubelet.md) The new configuration completely overrides configuration provided by `--config`,

### candidate_id: cc1f2b5cdefb1faf

Term: `--discovery-token-ca-cert-hash`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - Pub key validation: using provided `--discovery-token-ca-cert-hash`.
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) `--discovery-token-ca-cert-hash` (since it's not generated when the nodes are
[m3] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) If you don't have the value of `--discovery-token-ca-cert-hash`, you can get it by running the following command chain on the control-plane node:

### candidate_id: 7aaa8cd36af8004d

Term: `--enable-admission-plugins`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/storage/persistent-volumes.md) among the comma-delimited, ordered list of values for the `--enable-admission-plugins` flag of
[m2] (reference/access-authn-authz/admission-controllers.md) You can enable additional admission controllers beyond the default set using the `--enable-admission-plugins` flag (**order doesn't matter**).
[m3] (reference/access-authn-authz/admission-controllers.md) `--admission-control` was deprecated in 1.10 and replaced with `--enable-admission-plugins`.
[m4] (reference/setup-tools/kubeadm/implementation-details.md) - `--enable-admission-plugins` to:

### candidate_id: 0170f188060d2231

Term: `--eviction-hard`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/cluster-administration/kubelet-garbage-collection.md) | `--image-gc-high-threshold` | `--eviction-hard` or `--eviction-soft` | existing eviction signals can trigger image garbage collection |
[m2] (concepts/cluster-administration/kubelet-garbage-collection.md) | `--low-diskspace-threshold-mb` | `--eviction-hard` or `eviction-soft` | eviction generalizes disk thresholds to other resources |
[m3] (setup/production-environment/windows/intro-windows-in-kubernetes.md) * `--kubelet-reserve`, `--system-reserve` , and `--eviction-hard` flags update Node Allocatable
[m4] (setup/production-environment/windows/intro-windows-in-kubernetes.md) * Eviction by using `--eviction-hard` and `--eviction-soft` are not implemented
[m5] (tasks/administer-cluster/out-of-resource.md) | `--image-gc-high-threshold` | `--eviction-hard` or `eviction-soft` |
[m6] (tasks/administer-cluster/out-of-resource.md) | `--low-diskspace-threshold-mb` | `--eviction-hard` or `eviction-soft` |
[m7] (tasks/administer-cluster/reserve-compute-resources.md) `--eviction-hard` flag, the `kubelet` attempts to `evict` pods whenever memory
[m8] (tasks/administer-cluster/reserve-compute-resources.md) * `--eviction-hard` is set to `memory.available<500Mi,nodefs.available<10%`

### candidate_id: 2138a286b4cad99b

Term: `--from-file`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/configuration/secret.md) You do not need to escape special characters in passwords from files (`--from-file`).
[m2] (tasks/configmap-secret/managing-secret-using-kubectl.md) (`--from-file`).
[m3] (tasks/configure-pod-container/configure-pod-configmap.md) You can pass in the `--from-file` argument multiple times to create a ConfigMap from multiple data sources.
[m4] (tasks/configure-pod-container/configure-pod-configmap.md) You can define a key other than the file name to use in the `data` section of your ConfigMap when using the `--from-file` argument:
[m5] (tasks/configure-pod-container/configure-pod-configmap.md) As shown in the example below, this can be simple -- like individual properties defined using `--from-literal` -- or complex -- like configuration files or JSON blobs defined using `--from-file`.

### candidate_id: bfac86fef245788f

Term: `--hostname-override`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/architecture/nodes.md) Can be overridden via the kubelet `--hostname-override` parameter.
[m2] (reference/access-authn-authz/node.md) By default, this is the host name as provided by `hostname`, or overridden via the [kubelet option]() `--hostname-override`.
[m3] (reference/access-authn-authz/node.md) However, when using the `--cloud-provider` kubelet option, the specific hostname may be determined by the cloud provider, ignoring the local `hostname` and the `--hostname-override` option.
[m4] (reference/setup-tools/kubeadm/kubeadm-init.md) The flag passes the appropriate [`--hostname-override`]()
[m5] (setup/production-environment/tools/kubeadm/kubelet-integration.md) You can use the `--hostname-override` flag to override the

### candidate_id: 6c6d66d6c9fada0a

Term: `--insecure-port`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/security/controlling-access.md) - default is port 8080, change with `--insecure-port` flag.
[m2] (reference/access-authn-authz/rbac.md) * If your API server runs with the insecure port enabled (`--insecure-port`), you can also make API calls via that port, which does not enforce authentication or authorization.
[m3] (setup/release/notes.md) The insecure port flags `--port` and `--insecure-port` may only be set to 0 and will be removed in v1.24.
[m4] (setup/release/notes.md) The insecure port flags `--port` and `--insecure-port` may only be set to 0 and will be removed in v1.24.

### candidate_id: eda366049ee9df3b

Term: `--kube-reserved`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/policy/pid-limiting.md) `--system-reserved` and `--kube-reserved` command line options to the kubelet.
[m2] (tasks/administer-cluster/cpu-management-policies.md) number of CPUs in the node minus any CPU reservations by the kubelet `--kube-reserved` or
[m3] (tasks/administer-cluster/cpu-management-policies.md) `--kube-reserved` and `--system-reserved`.
[m4] (tasks/administer-cluster/cpu-management-policies.md) using either `--kube-reserved` and/or `--system-reserved` or `--reserved-cpus` when
[m5] (tasks/administer-cluster/reserve-compute-resources.md) defined by `--kube-reserved` and `--system-reserved` options.
[m6] (tasks/administer-cluster/reserve-compute-resources.md) * `--kube-reserved` is set to `cpu=1,memory=2Gi,ephemeral-storage=1Gi`

### candidate_id: 8c3bf64092151707

Term: `--kubeconfig`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/architecture/nodes.md) - `--kubeconfig` - Path to credentials to authenticate itself to the API server.
[m2] (concepts/configuration/organize-cluster-access-kubeconfig.md) [`--kubeconfig`]() flag.
[m3] (concepts/configuration/organize-cluster-access-kubeconfig.md) If the `--kubeconfig` flag is set, use only the specified file.
[m4] (reference/kubectl/overview.md) [`--kubeconfig`]() flag.
[m5] (setup/best-practices/node-conformance.md) Work out the value of the `--kubeconfig` option for the kubelet; for example:

### candidate_id: 0050879d88b95c30

Term: `--kubernetes-version`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - [warning] If the Kubernetes version to use (specified with the `--kubernetes-version` flag) is at least one minor version higher than the kubeadm CLI version.
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) `--kubernetes-version` affect the version of the images.
[m3] (setup/production-environment/tools/kubeadm/high-availability.md) - You can use the `--kubernetes-version` flag to set the Kubernetes version to use.

### candidate_id: 958c13fbbdc01043

Term: `--node-status-update-frequency`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/architecture/nodes.md) - `--node-status-update-frequency` - Specifies how often kubelet posts node status to master.
[m2] (tasks/administer-cluster/cpu-management-policies.md) duration as `--node-status-update-frequency`.
[m3] (tasks/administer-cluster/out-of-resource.md) `--node-status-update-frequency` which defaults to `10s`.

### candidate_id: b9b6ab86c9eefffb

Term: `--pod-network-cidr`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - If kubeadm is invoked specifying a `--pod-network-cidr`, the subnet manager feature required for some CNI network plugins is enabled by
[m2] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) third-party provider you choose, you might need to set the `--pod-network-cidr` to
[m3] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) `--pod-network-cidr` and as a replacement in your network plugin's YAML).
[m4] (setup/production-environment/tools/kubeadm/high-availability.md) To add a pod CIDR pass the flag `--pod-network-cidr`, or if you are using a kubeadm configuration file

### candidate_id: fb5b09dec83c6bec

Term: `--requestheader-client-ca-file`  
Kind: inline_code/flag

Sentences:

[m1] (reference/access-authn-authz/authentication.md) * `--requestheader-client-ca-file` Required.
[m2] (reference/setup-tools/kubeadm/implementation-details.md) - `--requestheader-client-ca-file` to `front-proxy-ca.crt`
[m3] (reference/setup-tools/kubeadm/implementation-details.md) - `--requestheader-client-ca-file` to`front-proxy-ca.crt`
[m4] (tasks/extend-kubernetes/configure-aggregation-layer.md) * certificate of the CA that signed the client certificate file via `--requestheader-client-ca-file`
[m5] (tasks/extend-kubernetes/configure-aggregation-layer.md) The connection must be made using a client certificate that is signed by the CA whose certificate is in `--requestheader-client-ca-file`.
[m6] (tasks/extend-kubernetes/configure-aggregation-layer.md) * `--requestheader-client-ca-file`
[m7] (tasks/extend-kubernetes/configure-aggregation-layer.md) * `--requestheader-client-ca-file`: When a request arrives to the Kubernetes apiserver, if this option is enabled, the Kubernetes apiserver checks the certificate of the request.
[m8] (tasks/extend-kubernetes/configure-aggregation-layer.md) If it is signed by one of the CA certificates in the file reference by `--requestheader-client-ca-file`, then the request is treated as a potentially legitimate request.
[m9] (tasks/extend-kubernetes/configure-aggregation-layer.md) If _both_ `--client-ca-file` and `--requestheader-client-ca-file` are provided, then the request first checks the `--requestheader-client-ca-file` CA and then the `--client-ca-file`.
[m10] (tasks/extend-kubernetes/configure-aggregation-layer.md) Normally, different CAs, either root CAs or intermediate CAs, are used for each of these options; regular client requests match against `--client-ca-file`, while aggregation requests match against `--requestheader-client-ca-file`.
[m11] (tasks/extend-kubernetes/configure-aggregation-layer.md) However, if both use the _same_ CA, then client requests that normally would pass via `--client-ca-file` will fail, because the CA will match the CA in `--requestheader-client-ca-file`, but the common name `CN=` will **not** match one of the acceptable common names in `--requestheader-allowed-names`.
[m12] (tasks/extend-kubernetes/configure-aggregation-layer.md) For this reason, use different CA certs for the `--client-ca-file` option - to authorize control plane components and end-users - and the `--requestheader-client-ca-file` option - to authorize aggregation apiserver requests.

### candidate_id: c174fdb773f5f869

Term: `--resolv-conf`  
Kind: inline_code/flag

Sentences:

[m1] (setup/production-environment/tools/kubeadm/kubelet-integration.md) - The path to the DNS resolution file, as specified by the `--resolv-conf` kubelet
[m2] (tasks/administer-cluster/dns-custom-nameservers.md) use the kubelet's `--resolv-conf` flag.
[m3] (tasks/administer-cluster/dns-debugging-resolution.md) This can be fixed manually by using kubelet's `--resolv-conf` flag
[m4] (tasks/administer-cluster/dns-debugging-resolution.md) You can also use kubelet's `--resolv-conf` flag.

### candidate_id: 59b9f1568f93b279

Term: `--runtime-config`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/storage/storage-capacity.md) that, see the `--feature-gates` and `--runtime-config` [kube-apiserver
[m2] (reference/access-authn-authz/admission-controllers.md) group/version via the `--runtime-config` flag (both are on by default in
[m3] (reference/access-authn-authz/admission-controllers.md) group/version via the `--runtime-config` flag (both are on by default in
[m4] (reference/using-api/_index.md) disable them by setting `--runtime-config` on the API server.
[m5] (reference/using-api/_index.md) `--runtime-config` flag accepts comma separated `<key>[=<value>]` pairs
[m6] (reference/using-api/_index.md) server and controller manager to pick up the `--runtime-config` changes.
[m7] (tasks/extend-kubernetes/setup-extension-api-server.md) Make sure the APIService API is enabled (check `--runtime-config`).

### candidate_id: 77fb46b50ea90775

Term: `--service-account-key-file`  
Kind: inline_code/flag

Sentences:

[m1] (reference/access-authn-authz/authentication.md) * `--service-account-key-file` A file containing a PEM encoded key for signing bearer tokens.
[m2] (reference/access-authn-authz/service-accounts-admin.md) using the `--service-account-key-file` flag.
[m3] (reference/setup-tools/kubeadm/implementation-details.md) - `--service-account-key-file` to `sa.pub`
[m4] (setup/release/notes.md) - `--service-account-key-file`, set to one or more files containing one or more public keys used to verify tokens.
[m5] (tasks/configure-pod-container/configure-service-account.md) * `--service-account-key-file`

### candidate_id: 7235783b92a3a8cf

Term: `--service-account-private-key-file`  
Kind: inline_code/flag

Sentences:

[m1] (reference/access-authn-authz/service-accounts-admin.md) the `kube-controller-manager` using the `--service-account-private-key-file`
[m2] (reference/setup-tools/kubeadm/implementation-details.md) - `--service-account-private-key-file` to `sa.key`
[m3] (setup/release/notes.md) Can be the same file given to `kube-controller-manager` with `--service-account-private-key-file`.

### candidate_id: 80670dcf70b20000

Term: `--service-cluster-ip-range`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/cluster-administration/certificates.md) that is specified as the `--service-cluster-ip-range` argument for both the API server and
[m2] (concepts/services-networking/dual-stack.md) The address family of a Service defaults to the address family of the first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager).
[m3] (concepts/services-networking/dual-stack.md) …plane to set `.spec.ipFamilyPolicy` to `SingleStack` and set `.spec.ipFamilies` to the address family of the first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager) even though `.spec.ClusterIP` is set to `None`.…
[m4] (tasks/network/validate-dual-stack.md) The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.
[m5] (tasks/network/validate-dual-stack.md) The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv6 address from the IPv6 range set via `--service-cluster-ip-range` flag on kube-controller-manager.

### candidate_id: 9e460748692f30b4

Term: `--skip-phases`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-init.md) `kubeadm init` also exposes a flag called `--skip-phases` that can be used to skip certain phases.
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) This allows you to modify the files and then skip these phases using `--skip-phases`.
[m3] (reference/setup-tools/kubeadm/kubeadm-join.md) command, `kubeadm join phase` allows you to skip a list of phases using the `--skip-phases` flag.
[m4] (reference/setup-tools/kubeadm/kubeadm-reset.md) To skip a list of phases you can use the `--skip-phases` flag, which works in a similar way to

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

### candidate_id: 49c5fb7014eaf1e4

Term: `--token`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/configuration/organize-cluster-access-kubeconfig.md) Use command line flags if they exist: `--client-certificate`, `--client-key`, `--username`, `--password`, `--token`.
[m2] (reference/access-authn-authz/authentication.md) When using `kubectl`, use your `id_token` with the `--token` flag or add it directly to your `kubeconfig`
[m3] (reference/access-authn-authz/authentication.md) The `kubectl` command lets you pass in a token using the `--token` option.
[m4] (reference/setup-tools/kubeadm/implementation-details.md) `kubeadm init` create a first bootstrap token, either generated automatically or provided by the user with the `--token` flag; as documented
[m5] (reference/setup-tools/kubeadm/kubeadm-init.md) token via `--token`, as described in the
[m6] (reference/setup-tools/kubeadm/kubeadm-init.md) `--token` argument can be used on both `kubeadm init` and `kubeadm join`.

### candidate_id: b2362b3c19582769

Term: `--upload-certs`  
Kind: inline_code/flag

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-init.md) By adding the flag `--upload-certs` to `kubeadm init` you can temporary upload
[m2] (reference/setup-tools/kubeadm/kubeadm-join.md) if the `kubeadm init` command was called with `--upload-certs`.
[m3] (setup/production-environment/tools/kubeadm/high-availability.md) - The `--upload-certs` flag is used to upload the certificates that should be shared
[m4] (setup/production-environment/tools/kubeadm/high-availability.md) - When `--upload-certs` is used with `kubeadm init`, the certificates of the primary control plane
[m5] (setup/production-environment/tools/kubeadm/high-availability.md) If you choose to not use `kubeadm init` with the `--upload-certs` flag this means that

### candidate_id: 633fedbb218c934c

Term: `-i`  
Kind: inline_code/flag

Sentences:

[m1] (contribute/new-content/open-a-pr.md) The `-i` switch tells git you want to rebase interactively.
[m2] (tasks/debug-application-cluster/debug-running-pod.md) You can run a shell that's connected to your terminal using the `-i` and `-t`
[m3] (tasks/debug-application-cluster/debug-running-pod.md) specify the `-i`/`--interactive` argument, `kubectl` will automatically attach
[m4] (tasks/debug-application-cluster/debug-running-pod.md) * The `-i` flag causes `kubectl debug` to attach to the new container by
[m5] (tasks/debug-application-cluster/debug-running-pod.md) * The `-i` flag causes `kubectl debug` to attach to the container by default.
[m6] (tasks/debug-application-cluster/get-shell-running-container.md) The short options `-i` and `-t` are the same as the long options `--stdin` and `--tty`

