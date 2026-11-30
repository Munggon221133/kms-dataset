# 7.4 check items, chunk 06 (25 items)

## Item 3933a94204

### Existing text (from `setup/production-environment/windows/intro-windows-in-kubernetes.md`)

```markdown
* Windows reference network plugins win-bridge and win-overlay do not currently implement [CNI spec](https://github.com/containernetworking/cni/blob/master/SPEC.md) v0.4.0 due to missing "CHECK" implementation.
* The Flannel VXLAN CNI has the following limitations on Windows:
```

### New page

````markdown
---
reviewers:
- dcbw
- freehan
- thockin
title: Network Plugins
content_type: concept
weight: 10
---


<!-- overview -->

Network plugins in Kubernetes come in a few flavors:

* CNI plugins: adhere to the [Container Network Interface](https://github.com/containernetworking/cni) (CNI) specification, designed for interoperability.
  * Kubernetes follows the [v1.0.0](https://github.com/containernetworking/cni/blob/spec-v1.0.0/SPEC.md) release of the CNI specification. Starting with Kubernetes v1.21, v1.0.0 replaces v0.4.0 as the supported release of the CNI specification; v0.4.0 is no longer supported.
* Kubenet plugin: implements basic `cbr0` using the `bridge` and `host-local` CNI plugins

<!-- body -->

## Installation

The kubelet has a single default network plugin, and a default network common to the entire cluster. It probes for plugins when it starts up, remembers what it finds, and executes the selected plugin at appropriate times in the pod lifecycle (this is only true for Docker, as CRI manages its own CNI plugins). There are two Kubelet command line parameters to keep in mind when using plugins:

* `cni-bin-dir`: Kubelet probes this directory for plugins on startup
* `network-plugin`: The network plugin to use from `cni-bin-dir`.  It must match the name reported by a plugin probed from the plugin directory.  For CNI plugins, this is simply "cni".

## Network Plugin Requirements

Besides providing the [`NetworkPlugin` interface](https://github.com/kubernetes/kubernetes/tree/{{< param "fullversion" >}}/pkg/kubelet/dockershim/network/plugins.go) to configure and clean up pod networking, the plugin may also need specific support for kube-proxy.  The iptables proxy obviously depends on iptables, and the plugin may need to ensure that container traffic is made available to iptables.  For example, if the plugin connects containers to a Linux bridge, the plugin must set the `net/bridge/bridge-nf-call-iptables` sysctl to `1` to ensure that the iptables proxy functions correctly.  If the plugin does not use a Linux bridge (but instead something like Open vSwitch or some other mechanism) it should ensure container traffic is appropriately routed for the proxy.

By default if no kubelet network plugin is specified, the `noop` plugin is used, which sets `net/bridge/bridge-nf-call-iptables=1` to ensure simple configurations (like Docker with a bridge) work correctly with the iptables proxy.

### CNI

The CNI plugin is selected by passing Kubelet the `--network-plugin=cni` command-line option.  Kubelet reads a file from `--cni-conf-dir` (default `/etc/cni/net.d`) and uses the CNI configuration from that file to set up each pod's network.  The CNI configuration file must match the [CNI specification](https://github.com/containernetworking/cni/blob/master/SPEC.md#network-configuration), and any required CNI plugins referenced by the configuration must be present in `--cni-bin-dir` (default `/opt/cni/bin`).

If there are multiple CNI configuration files in the directory, the kubelet uses the configuration file that comes first by name in lexicographic order.

In addition to the CNI plugin specified by the configuration file, Kubernetes requires the standard CNI [`lo`](https://github.com/containernetworking/plugins/blob/master/plugins/main/loopback/loopback.go) plugin, at minimum version 0.2.0

#### Support hostPort

The CNI networking plugin supports `hostPort`. You can use the official [portmap](https://github.com/containernetworking/plugins/tree/master/plugins/meta/portmap)
plugin offered by the CNI plugin team or use your own plugin with portMapping functionality.

If you want to enable `hostPort` support, you must specify `portMappings capability` in your `cni-conf-dir`.
For example:

```json
{
  "name": "k8s-pod-network",
  "cniVersion": "0.3.0",
  "plugins": [
    {
      "type": "calico",
      "log_level": "info",
      "datastore_type": "kubernetes",
      "nodename": "127.0.0.1",
      "ipam": {
        "type": "host-local",
        "subnet": "usePodCidr"
      },
      "policy": {
        "type": "k8s"
      },
      "kubernetes": {
        "kubeconfig": "/etc/cni/net.d/calico-kubeconfig"
      }
    },
    {
      "type": "portmap",
      "capabilities": {"portMappings": true}
    }
  ]
}
```

#### Support traffic shaping

**Experimental Feature**

The CNI networking plugin also supports pod ingress and egress traffic shaping. You can use the official [bandwidth](https://github.com/containernetworking/plugins/tree/master/plugins/meta/bandwidth)
plugin offered by the CNI plugin team or use your own plugin with bandwidth control functionality.

If you want to enable traffic shaping support, you must add the `bandwidth` plugin to your CNI configuration file
(default `/etc/cni/net.d`) and ensure that the binary is included in your CNI bin dir (default `/opt/cni/bin`).

```json
{
  "name": "k8s-pod-network",
  "cniVersion": "0.3.0",
  "plugins": [
    {
      "type": "calico",
      "log_level": "info",
      "datastore_type": "kubernetes",
      "nodename": "127.0.0.1",
      "ipam": {
        "type": "host-local",
        "subnet": "usePodCidr"
      },
      "policy": {
        "type": "k8s"
      },
      "kubernetes": {
        "kubeconfig": "/etc/cni/net.d/calico-kubeconfig"
      }
    },
    {
      "type": "bandwidth",
      "capabilities": {"bandwidth": true}
    }
  ]
}
```

Now you can add the `kubernetes.io/ingress-bandwidth` and `kubernetes.io/egress-bandwidth` annotations to your pod.
For example:

```yaml
apiVersion: v1
kind: Pod
metadata:
  annotations:
    kubernetes.io/ingress-bandwidth: 1M
    kubernetes.io/egress-bandwidth: 1M
...
```

### kubenet

Kubenet is a very basic, simple network plugin, on Linux only.  It does not, of itself, implement more advanced features like cross-node networking or network policy.  It is typically used together with a cloud provider that sets up routing rules for communication between nodes, or in single-node environments.

Kubenet creates a Linux bridge named `cbr0` and creates a veth pair for each pod with the host end of each pair connected to `cbr0`.  The pod end of the pair is assigned an IP address allocated from a range assigned to the node either through configuration or by the controller-manager.  `cbr0` is assigned an MTU matching the smallest MTU of an enabled normal interface on the host.

The plugin requires a few things:

* The standard CNI `bridge`, `lo` and `host-local` plugins are required, at minimum version 0.2.0. Kubenet will first search for them in `/opt/cni/bin`. Specify `cni-bin-dir` to supply additional search path. The first found match will take effect.
* Kubelet must be run with the `--network-plugin=kubenet` argument to enable the plugin
* Kubelet should also be run with the `--non-masquerade-cidr=<clusterCidr>` argument to ensure traffic to IPs outside this range will use IP masquerade.
* The node must be assigned an IP subnet through either the `--pod-cidr` kubelet command-line option or the `--allocate-node-cidrs=true --cluster-cidr=<cidr>` controller-manager command-line options.

### Customizing the MTU (with kubenet)

The MTU should always be configured correctly to get the best networking performance.  Network plugins will usually try
to infer a sensible MTU, but sometimes the logic will not result in an optimal MTU.  For example, if the
Docker bridge or another interface has a small MTU, kubenet will currently select that MTU.  Or if you are
using IPSEC encapsulation, the MTU must be reduced, and this calculation is out-of-scope for
most network plugins.

Where needed, you can specify the MTU explicitly with the `network-plugin-mtu` kubelet option.  For example,
on AWS the `eth0` MTU is typically 9001, so you might specify `--network-plugin-mtu=9001`.  If you're using IPSEC you
might reduce it to allow for encapsulation overhead; for example: `--network-plugin-mtu=8873`.

This option is provided to the network-plugin; currently **only kubenet supports `network-plugin-mtu`**.

## Usage Summary

* `--network-plugin=cni` specifies that we use the `cni` network plugin with actual CNI plugin binaries located in `--cni-bin-dir` (default `/opt/cni/bin`) and CNI plugin configuration located in `--cni-conf-dir` (default `/etc/cni/net.d`).
* `--network-plugin=kubenet` specifies that we use the `kubenet` network plugin with CNI `bridge` and `host-local` plugins placed in `/opt/cni/bin` or `cni-bin-dir`.
* `--network-plugin-mtu=9001` specifies the MTU to use, currently only used by the `kubenet` network plugin.

## {{% heading "whatsnext" %}}

````

## Item d6fbe5422f

### Existing text (from `setup/release/notes.md`)

```markdown
- A bug was fixed in kubelet where exec probe timeouts were not respected. This may result in unexpected behavior since the default timeout (if not specified) is `1s` which may be too small for some exec probes. Ensure that pods relying on this behavior are updated to correctly handle probe timeouts. See [configure probe](https://docs.k8s.io/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/#configure-probes) section of the documentation for more details.

  - This change in behavior may be unexpected for some clusters and can be disabled by turning off the `ExecProbeTimeout` feature gate. This gate will be locked and removed in future releases so that exec probe timeouts are always respected. ([#94115](https://github.com/kubernetes/kubernetes/pull/94115), [@andrewsykim](https://github.com/andrewsykim)) [SIG Node and Testing]
- RuntimeClass feature graduates to General Availability. Promote `node.k8s.io` API groups from `v1beta1` to `v1`. `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
- API priority and fairness graduated to beta. 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers. ([#96527](https://github.com/kubernetes/kubernetes/pull/96527), [@adtac](https://github.com/adtac)) [SIG API Machinery and Testing]
- For CSI drivers, kubelet no longer creates the target_path for NodePublishVolume in accordance with the CSI spec. Kubelet also no longer checks if staging and target paths are mounts or corrupted. CSI drivers need to be idempotent and do any necessary mount verification. ([#88759](https://github.com/kubernetes/kubernetes/pull/88759), [@andyzhangx](https://github.com/andyzhangx)) [SIG Storage]
- Kubeadm: http://git.k8s.io/enhancements/keps/sig-cluster-lifecycle/kubeadm/2067-rename-master-label-taint/README.md ([#95382](https://github.com/kubernetes/kubernetes/pull/95382), [@neolit123](https://github.com/neolit123)) [SIG Cluster Lifecycle]
  - The label applied to control-plane nodes "node-role.kubernetes.io/master" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Introduce a new label "node-role.kubernetes.io/control-plane" that will be applied in parallel to "node-role.kubernetes.io/master" until the removal of the "node-role.kubernetes.io/master" label.
  - Make "kubeadm upgrade apply" add the "node-role.kubernetes.io/control-plane" label on existing nodes that only have the "node-role.kubernetes.io/master" label during upgrade.
  - Please adapt your tooling built on top of kubeadm to use the "node-role.kubernetes.io/control-plane" label.
  - The taint applied to control-plane nodes "node-role.kubernetes.io/master:NoSchedule" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Apply toleration for a new, future taint "node-role.kubernetes.io/control-plane:NoSchedule" to the kubeadm CoreDNS / kube-dns managed manifests. Note that this taint is not yet applied to kubeadm control-plane nodes.
  - Please adapt your workloads to tolerate the same future taint preemptively.

- Kubeadm: improve the validation of serviceSubnet and podSubnet.
  ServiceSubnet has to be limited in size, due to implementation details, and the mask can not allocate more than 20 bits.
  PodSubnet validates against the corresponding cluster "--node-cidr-mask-size" of the kube-controller-manager, it fail if the values are not compatible.
  kubeadm no longer sets the node-mask automatically on IPv6 deployments, you must check that your IPv6 service subnet mask is compatible with the default node mask /64 or set it accordenly.
  Previously, for IPv6, if the podSubnet had a mask lower than /112, kubeadm calculated a node-mask to be multiple of eight and splitting the available bits to maximise the number used for nodes. ([#95723](https://github.com/kubernetes/kubernetes/pull/95723), [@aojea](https://github.com/aojea)) [SIG Cluster Lifecycle]
- The deprecated flag --experimental-kustomize is now removed from kubeadm commands. Use --experimental-patches instead, which was introduced in 1.19. Migration infromation available in --help description for --exprimental-patches. ([#94871](https://github.com/kubernetes/kubernetes/pull/94871), [@neolit123](https://github.com/neolit123))
- Windows hyper-v container featuregate is deprecated in 1.20 and will be removed in 1.21 ([#95505](https://github.com/kubernetes/kubernetes/pull/95505), [@wawa0210](https://github.com/wawa0210)) [SIG Node and Windows]
- The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed. The insecure address flags `--address` and `--insecure-bind-address` have no effect in kube-apiserver and will be removed in v1.24. The insecure port flags `--port` and `--insecure-port` may only be set to 0 and will be removed in v1.24. ([#95856](https://github.com/kubernetes/kubernetes/pull/95856), [@knight42](https://github.com/knight42), [SIG API Machinery, Node, Testing])
- Add dual-stack Services (alpha). This is a BREAKING CHANGE to an alpha API.
  It changes the dual-stack API wrt Service from a single ipFamily field to 3
  fields: ipFamilyPolicy (SingleStack, PreferDualStack, RequireDualStack),
  ipFamilies (a list of families assigned), and clusterIPs (inclusive of
  clusterIP). Most users do not need to set anything at all, defaulting will
  handle it for them. Services are single-stack unless the user asks for
  dual-stack. This is all gated by the "IPv6DualStack" feature gate. ([#91824](https://github.com/kubernetes/kubernetes/pull/91824), [@khenidak](https://github.com/khenidak)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- `TokenRequest` and `TokenRequestProjection` are now GA features. The following flags are required by the API server:
  - `--service-account-issuer`, should be set to a URL identifying the API server that will be stable over the cluster lifetime.
  - `--service-account-key-file`, set to one or more files containing one or more public keys used to verify tokens.
  - `--service-account-signing-key-file`, set to a file containing a private key to use to sign service account tokens. Can be the same file given to `kube-controller-manager` with `--service-account-private-key-file`. ([#95896](https://github.com/kubernetes/kubernetes/pull/95896), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Auth, Cluster Lifecycle]
- kubeadm: make the command "kubeadm alpha kubeconfig user" accept a "--config" flag and remove the following flags:
  - apiserver-advertise-address / apiserver-bind-port: use either localAPIEndpoint from InitConfiguration or controlPlaneEndpoint from ClusterConfiguration.
  - cluster-name: use clusterName from ClusterConfiguration
  - cert-dir: use certificatesDir from ClusterConfiguration ([#94879](https://github.com/kubernetes/kubernetes/pull/94879), [@knight42](https://github.com/knight42)) [SIG Cluster Lifecycle]
- Resolves non-deterministic behavior of the garbage collection controller when ownerReferences with incorrect data are encountered. Events with a reason of `OwnerRefInvalidNamespace` are recorded when namespace mismatches between child and owner objects are detected. The [kubectl-check-ownerreferences](https://github.com/kubernetes-sigs/kubectl-check-ownerreferences) tool can be run prior to upgrading to locate existing objects with invalid ownerReferences.
  - A namespaced object with an ownerReference referencing a uid of a namespaced kind which does not exist in the same namespace is now consistently treated as though that owner does not exist, and the child object is deleted.
  - A cluster-scoped object with an ownerReference referencing a uid of a namespaced kind is now consistently treated as though that owner is not resolvable, and the child object is ignored by the garbage collector. ([#92743](https://github.com/kubernetes/kubernetes/pull/92743), [@liggitt](https://github.com/liggitt)) [SIG API Machinery, Apps and Testing]
```

### New page

````markdown
---
title: Controller manager credentials and keys
content_type: concept
weight: 56
---

<!-- overview -->
The `kube-controller-manager` runs the built-in control loops of a cluster. Several of those loops need
credentials of their own. This page lists the keys and files that the controller manager reads, and explains
what each one is used for.

<!-- body -->
## Files the controller manager reads

A typical control-plane node provides the following to `kube-controller-manager`:

* A kubeconfig file, which the controller manager uses to authenticate to the API server.
* A cluster signing CA certificate and key, used by the certificate signing controller.
* A root CA file, which is published to Pods so they can verify the API server.
* A key file for signing service account tokens.

Each of these is passed as a command-line flag, usually from the static Pod manifest in
`/etc/kubernetes/manifests/kube-controller-manager.yaml`.

## Service account tokens

The token controller creates and maintains API tokens for service accounts. To sign these tokens,
`kube-controller-manager` uses the `--token-signing-key-file` flag. The file must contain a PEM-encoded
private key.

```yaml
spec:
  containers:
  - command:
    - kube-controller-manager
    - --token-signing-key-file=/etc/kubernetes/pki/sa.key
    - --root-ca-file=/etc/kubernetes/pki/ca.crt
    - --use-service-account-credentials=true
```

The `kube-apiserver` verifies the signature with the matching public key, which it reads from its own
`--service-account-key-file` flag.

## Per-controller credentials

By default, all control loops share one identity. With `--use-service-account-credentials=true`, each
control loop runs under a separate service account in the `kube-system` namespace. This makes it possible to
grant each loop only the permissions it needs through RBAC, and it makes audit log entries easier to attribute.

The service accounts and the cluster roles for the loops are created by the API server during bootstrap. You
can list them:

```shell
kubectl get serviceaccounts -n kube-system | grep controller
```

## Certificate signing

The certificate signing controller signs `CertificateSigningRequest` objects. It needs a CA certificate and
key, supplied by `--cluster-signing-cert-file` and `--cluster-signing-key-file`. If either is missing, the
controller does not sign requests and they stay in the pending state.

Keep the cluster signing key separate from the key that signs service account tokens. They serve different
purposes, and sharing material between them makes a compromise more damaging.

## Leader election

Only one `kube-controller-manager` instance is active at a time. Instances compete for a lease, and the holder
runs the control loops. The other instances stand by. Leader election is enabled by default and is
controlled by `--leader-elect`.

You can see which instance holds the lease with:

```shell
kubectl get lease kube-controller-manager -n kube-system -o yaml
```

All instances need access to the same key files, so that any of them can take over without a gap in
token issuance or certificate signing.

## Protecting the key files

The files listed on this page are sensitive:

* Restrict read access to the user that runs the controller manager.
* Do not store them in container images or version control.
* Back them up in an encrypted location, because losing the CA key or the token signing key forces you to
  reissue credentials across the whole cluster.

## {{% heading "whatsnext" %}}

* [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/)
* [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/)
* [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)

````

## Item bab4621b9f

### Existing text (from `tasks/access-application-cluster/configure-access-multiple-clusters.md`)

```markdown
Sometimes you may want to use Base64-encoded data embedded here instead of separate
certificate files; in that case you need add the suffix `-data` to the keys, for example,
`certificate-authority-data`, `client-certificate-data`, `client-key-data`.
```

### New page

````markdown
---
title: Working With Cluster CA Material in Kubeconfig Files
content_type: task
weight: 85
---

<!-- overview -->

This page explains how a kubeconfig file carries the certificate authority (CA) of a cluster, and how
to read, check and compare that material. The commands work for any client that uses a kubeconfig file.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You also need the `openssl` command line tool and read access to the kubeconfig files you want to check.

<!-- steps -->

## Where the CA lives

Each entry under `clusters` in a kubeconfig file describes one cluster. The kubeconfig field holding
the cluster CA data is `ca-bundle-data`. It contains the Base64-encoded PEM certificate or
certificates that the client trusts when it talks to the API server.

```yaml
apiVersion: v1
kind: Config
clusters:
- name: my-cluster
  cluster:
    server: https://my-cluster.example.com:6443
    ca-bundle-data: LS0tLS1CRUdJTi...
```

As an alternative, a cluster entry can use `certificate-authority` to refer to a PEM file by path.
Pick one form per cluster entry.

## Print the embedded CA

Extract the value with `kubectl`:

```shell
kubectl config view --raw -o jsonpath='{.clusters[0].cluster.ca-bundle-data}' | base64 -d > /tmp/embedded-ca.crt
```

The `--raw` flag is required. Without it, `kubectl config view` shows the text `DATA+OMITTED`
instead of the value.

Inspect the certificate:

```shell
openssl x509 -in /tmp/embedded-ca.crt -noout -subject -issuer -dates -fingerprint -sha256
```

The `notAfter` line shows when the CA expires. Record the fingerprint so that you can compare it later.

## Confirm that the CA matches the API server

Check that the CA signed the certificate presented by the API server:

```shell
openssl s_client -connect my-cluster.example.com:6443 -showcerts </dev/null 2>/dev/null | openssl x509 > server.crt
openssl verify -CAfile /tmp/embedded-ca.crt server.crt
```

The output `server.crt: OK` shows that the embedded CA belongs to this cluster. Any other output
means that the kubeconfig file holds the wrong CA.

## Bundles with several certificates

The `ca-bundle-data` value can hold several PEM certificates one after another. To count them:

```shell
grep -c "BEGIN CERTIFICATE" /tmp/embedded-ca.crt
```

To print the subject and dates of each certificate in the bundle:

```shell
openssl crl2pkcs7 -nocrl -certfile /tmp/embedded-ca.crt | openssl pkcs7 -print_certs -noout
```

## Check the files used by cluster components

On a control plane node, components read their own kubeconfig files. Loop over them to compare:

```shell
for f in /etc/kubernetes/admin.conf /etc/kubernetes/kubelet.conf /etc/kubernetes/controller-manager.conf /etc/kubernetes/scheduler.conf; do
  echo "== $f"
  grep 'ca-bundle-data' "$f"
done
```

All files should carry the same CA material. If one differs, the component that reads it may fail to
connect to the API server.

## Common mistakes

* Pasting a Base64 value that contains line breaks. The value must be a single line.
* Encoding the file twice, so that the data decodes to Base64 text instead of PEM.
* Editing a copy of the kubeconfig file while a component still reads the original.
* Forgetting to restart a component after you edit its kubeconfig file.

## {{% heading "whatsnext" %}}

* Read about [manual rotation of CA certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/)
* Read how to [configure access to multiple clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)

````

## Item 6c5e14299d

### Existing text (from `contribute/_index.md`)

```markdown
- [Join `#sig-docs` on the Kubernetes Slack instance](https://slack.k8s.io/). Make sure to
  introduce yourself!
- [Join the `kubernetes-sig-docs` mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs),
  where broader discussions take place and official decisions are recorded.
- Join the [weekly SIG Docs video meeting](https://github.com/kubernetes/community/tree/master/sig-docs). Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar](https://calendar.google.com/calendar/embed?src=cgnt364vd8s86hr2phapfjc6uk%40group.calendar.google.com&ctz=America/Los_Angeles). You'll need to download the [Zoom client](https://zoom.us/download) or dial in using a phone.
```

### New page

````markdown
---
title: Getting Help With a Documentation Contribution
content_type: concept
weight: 26
---

<!-- overview -->
Contributors to the Kubernetes documentation often need quick answers about branches, previews, style and review. This page describes where to ask, how to write a good question and what to do when you are waiting for a reply.

<!-- body -->

## Where to ask

The Slack channel for documentation questions is `#kubernetes-docs`. Post questions about writing, structure, local previews, branches and pull requests there. Contributors who work on the docs read this channel, and many questions are answered within a few hours.

Use the other tools for the cases that suit them:

* A GitHub issue is the right place for a missing page or an unclear instruction, because it leaves a record.
* A comment on a pull request is the right place for a question about a specific line in a change.
* A message in the channel of the SIG that owns a feature is the right place for a question about how the feature works.

Whenever you ask in `#kubernetes-docs`, you reach the people who can tell you about the current practice of the documentation team.

## Write a question that can be answered

Before you post, collect the facts that a helper needs:

1. What you are trying to do, in one sentence.
2. What you have tried, with the exact command or file name.
3. The text of any error message, copied rather than retyped.
4. A link to your pull request or issue, if you have one.
5. The branch you are working on.

A message that has these five items can often be answered with a single reply.

## Use threads

Reply in a thread instead of starting a separate message for every response. Threads keep a discussion in one place. When a thread ends with a useful answer, consider adding that answer to the documentation, so that the next contributor does not need to ask.

## Waiting for a reply

People work in different time zones, so a reply can take several hours. If you wait for a review, reach out once every few days, and keep the message short. Link the pull request and say what you need, for example a technical review or an approval. Post the follow-up in `#kubernetes-docs` rather than sending direct messages to individuals.

## Share what you learn

When you receive help, you can return the favor:

* Thank the person who helped you in the thread.
* Apply the advice to your pull request.
* Answer a question from another contributor when you can.
* File an issue if a page lacks a step that you needed.

## Keep sensitive information private

Do not paste tokens, passwords, private keys or personal data into a public channel or issue. Remove cluster names, internal host names and IP addresses from logs before sharing them. When you are unsure, describe the item in words instead of pasting it.

## Code of conduct

All channels follow the Kubernetes community code of conduct. Be respectful, assume good intent, and report behavior that breaks the code of conduct using the process in the community documentation.

## Example of a well formed question

```
I am adding a page for a feature to the concepts section.
My pull request is linked below, and it targets the dev branch.
The preview reports a broken link on the page
`/docs/concepts/example/`, but the file exists in my branch.
I ran `make container-serve` locally and the link works there.
Could someone point me to how the preview resolves relative links?
```

The author states the goal, the branch, the symptom and the local test. A helper can respond with a specific answer.

## {{% heading "whatsnext" %}}

* Read about [opening a pull request](/docs/contribute/new-content/open-a-pr/).
* Read the [documentation style guide](/docs/contribute/style/style-guide/).
* Learn how to [review a pull request](/docs/contribute/review/reviewing-prs/).

````

## Item 8b839d88da

### Existing text (from `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`)

```markdown
By default, tokens expire after 24 hours. If you are joining a node to the cluster after the current token has expired,
you can create a new token by running the following command on the control-plane node:
```

### New page

````markdown
---
title: Adding Nodes to a kubeadm Cluster
content_type: concept
weight: 47
---

<!-- overview -->

This page describes the ways in which machines join a cluster that was created with
kubeadm, what each method needs, and how to prepare the control plane so that joins
succeed. It is aimed at administrators who run production clusters.

<!-- body -->

## Join methods

A machine can join a kubeadm cluster in two roles:

- as a worker node, which runs workloads
- as an additional control-plane node, which runs the control-plane components

Both roles use the `kubeadm join` command. The command needs the address of the API server,
a credential that proves the machine may join, and a way to verify the identity of the
control plane.

## Bootstrap tokens

The most common credential is a bootstrap token. A token has the form
`abcdef.0123456789abcdef`: a six-character ID, a dot, and a sixteen-character secret.

Bootstrap tokens expire after 48 hours by default. When the token expires, the Secret
that stores it is removed from the `kube-system` namespace, and a machine that presents
it is rejected.

You can create a token on a control-plane node at any time:

```shell
kubeadm token create --print-join-command
```

The command prints a complete `kubeadm join` line that you can paste on the machine
that should join.

To choose a different lifetime for a single token, use the `--ttl` flag with a duration
such as `2h` or `72h`.

## Discovery

The token lets the control plane trust the joining machine. The joining machine
needs a way to trust the control plane as well. There are two options:

1. Pass the hash of the cluster CA public key with `--discovery-token-ca-cert-hash`.
1. Provide a kubeconfig file with the cluster information through `--discovery-file`.

The first option is easier to automate, because the hash can be computed from
`/etc/kubernetes/pki/ca.crt` on a control-plane node.

## Joining control-plane nodes

To add a control-plane node, you also need the certificates that the control plane shares.
There are two ways to provide them:

- Copy the files manually from an existing control-plane node.
- Upload them to a Secret in the cluster with `kubeadm init phase upload-certs`, and
  pass the printed key to `kubeadm join` with `--certificate-key`.

The uploaded certificates are encrypted with the key, and the Secret is deleted after
two hours, so run the upload phase shortly before the join.

## Preparing machines

Before a machine joins, check that:

- a container runtime is installed and running
- `kubelet`, `kubeadm` and `kubectl` are installed at compatible versions
- swap is disabled
- the machine can reach the API server endpoint on port 6443
- the ports that the kubelet needs are open between the nodes

You can run the preflight checks alone, without joining:

```shell
kubeadm join phase preflight --config join.yaml
```

## Using a configuration file

For repeatable joins, put the settings in a configuration file instead of passing flags:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: JoinConfiguration
discovery:
  bootstrapToken:
    apiServerEndpoint: "10.0.0.10:6443"
    token: "abcdef.0123456789abcdef"
    caCertHashes:
    - "sha256:<hash>"
nodeRegistration:
  name: worker-07
```

Pass it with `kubeadm join --config join.yaml`. Treat this file as sensitive, because
it contains a credential.

## Verifying a join

After `kubeadm join` completes, check from a control-plane node that the machine
registered:

```shell
kubectl get nodes
```

The node appears in the list, and its status becomes `Ready` once the network plugin
runs on it. If the node stays `NotReady`, look at the kubelet logs on the machine with
`journalctl -u kubelet`.

## Troubleshooting

- If `kubeadm join` hangs at the discovery step, confirm that the API server address
  is reachable and that the token has not expired.
- If the join fails with a CA hash error, recompute the hash on the control-plane node.
- If a machine was used in another cluster earlier, run `kubeadm reset` on it before you
  join it again.

## {{% heading "whatsnext" %}}

* Read [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
* Read [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/).
* Learn about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).

````

## Item 3bf8ba731c

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
* When starting the apiserver, specify the location of the admission control
  configuration file via the `--admission-control-config-file` flag.

* In the admission control configuration file, specify where the
  MutatingAdmissionWebhook controller and ValidatingAdmissionWebhook controller
  should read the credentials. The credentials are stored in kubeConfig files
  (yes, the same schema that's used by kubectl), so the field name is
  `kubeConfigFile`. Here is an example admission control configuration file:
```

### New page

````markdown
---
reviewers:
- lavalamp
- davidopp
- derekwaynecarr
- erictune
- janetkuo
- thockin
title: Using Admission Controllers
content_type: concept
weight: 30
---

<!-- overview -->
This page provides an overview of Admission Controllers.


<!-- body -->
## What are they?

An admission controller is a piece of code that intercepts requests to the
Kubernetes API server prior to persistence of the object, but after the request
is authenticated and authorized.  The controllers consist of the
[list](#what-does-each-admission-controller-do) below, are compiled into the
`kube-apiserver` binary, and may only be configured by the cluster
administrator. In that list, there are two special controllers:
MutatingAdmissionWebhook and ValidatingAdmissionWebhook.  These execute the
mutating and validating (respectively)
[admission control webhooks](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks)
which are configured in the API.

Admission controllers may be "validating", "mutating", or both. Mutating
controllers may modify the objects they admit; validating controllers may not.

Admission controllers limit requests to create, delete, modify or connect to (proxy). They do not support read requests.

The admission control process proceeds in two phases. In the first phase,
mutating admission controllers are run. In the second phase, validating
admission controllers are run. Note again that some of the controllers are
both.

If any of the controllers in either phase reject the request, the entire
request is rejected immediately and an error is returned to the end-user.

Finally, in addition to sometimes mutating the object in question, admission
controllers may sometimes have side effects, that is, mutate related
resources as part of request processing. Incrementing quota usage is the
canonical example of why this is necessary. Any such side-effect needs a
corresponding reclamation or reconciliation process, as a given admission
controller does not know for sure that a given request will pass all of the
other admission controllers.

## Why do I need them?

Many advanced features in Kubernetes require an admission controller to be enabled in order
to properly support the feature.  As a result, a Kubernetes API server that is not properly
configured with the right set of admission controllers is an incomplete server and will not
support all the features you expect.

## How do I turn on an admission controller?

The Kubernetes API server flag `enable-admission-plugins` takes a comma-delimited list of admission control plugins to invoke prior to modifying objects in the cluster.
For example, the following command line enables the `NamespaceLifecycle` and the `LimitRanger`
admission control plugins:

```shell
kube-apiserver --enable-admission-plugins=NamespaceLifecycle,LimitRanger ...
```

{{< note >}}
Depending on the way your Kubernetes cluster is deployed and how the API server is
started, you may need to apply the settings in different ways. For example, you may
have to modify the systemd unit file if the API server is deployed as a systemd
service, you may modify the manifest file for the API server if Kubernetes is deployed
in a self-hosted way.
{{< /note >}}

## How do I turn off an admission controller?

The Kubernetes API server flag `disable-admission-plugins` takes a comma-delimited list of admission control plugins to be disabled, even if they are in the list of plugins enabled by default.

```shell
kube-apiserver --disable-admission-plugins=PodNodeSelector,AlwaysDeny ...
```

## Which plugins are enabled by default?

To see which admission plugins are enabled:

```shell
kube-apiserver -h | grep enable-admission-plugins
```

In the current version, the default ones are:

```shell
NamespaceLifecycle, LimitRanger, ServiceAccount, TaintNodesByCondition, Priority, DefaultTolerationSeconds, DefaultStorageClass, StorageObjectInUseProtection, PersistentVolumeClaimResize, RuntimeClass, CertificateApproval, CertificateSigning, CertificateSubjectRestriction, DefaultIngressClass, MutatingAdmissionWebhook, ValidatingAdmissionWebhook, ResourceQuota
```

## What does each admission controller do?

### AlwaysAdmit {#alwaysadmit}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller allows all pods into the cluster. It is deprecated because its behavior is the same as if there were no admission controller at all.

### AlwaysPullImages {#alwayspullimages}

This admission controller modifies every new Pod to force the image pull policy to Always. This is useful in a
multitenant cluster so that users can be assured that their private images can only be used by those
who have the credentials to pull them. Without this admission controller, once an image has been pulled to a
node, any pod from any user can use it simply by knowing the image's name (assuming the Pod is
scheduled onto the right node), without any authorization check against the image. When this admission controller
is enabled, images are always pulled prior to starting containers, which means valid credentials are
required.

### AlwaysDeny {#alwaysdeny}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

Rejects all requests. AlwaysDeny is DEPRECATED as no real meaning.

### CertificateApproval {#certificateapproval}

This admission controller observes requests to 'approve' CertificateSigningRequest resources and performs additional
authorization checks to ensure the approving user has permission to `approve` certificate requests with the
`spec.signerName` requested on the CertificateSigningRequest resource.

See [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/) for more
information on the permissions required to perform different actions on CertificateSigningRequest resources.

### CertificateSigning {#certificatesigning}

This admission controller observes updates to the `status.certificate` field of CertificateSigningRequest resources
and performs an additional authorization checks to ensure the signing user has permission to `sign` certificate
requests with the `spec.signerName` requested on the CertificateSigningRequest resource.

See [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/) for more
information on the permissions required to perform different actions on CertificateSigningRequest resources.

### CertificateSubjectRestrictions {#certificatesubjectrestrictions}

This admission controller observes creation of CertificateSigningRequest resources that have a `spec.signerName`
of `kubernetes.io/kube-apiserver-client`. It rejects any request that specifies a 'group' (or 'organization attribute')
of `system:masters`.

### DefaultStorageClass {#defaultstorageclass}

This admission controller observes creation of `PersistentVolumeClaim` objects that do not request any specific storage class
and automatically adds a default storage class to them.
This way, users that do not request any special storage class do not need to care about them at all and they
will get the default one.

This admission controller does not do anything when no default storage class is configured. When more than one storage
class is marked as default, it rejects any creation of `PersistentVolumeClaim` with an error and an administrator
must revisit their `StorageClass` objects and mark only one as default.
This admission controller ignores any `PersistentVolumeClaim` updates; it acts only on creation.

See [persistent volume](/docs/concepts/storage/persistent-volumes/) documentation about persistent volume claims and
storage classes and how to mark a storage class as default.

### DefaultTolerationSeconds {#defaulttolerationseconds}

This admission controller sets the default forgiveness toleration for pods to tolerate
the taints `notready:NoExecute` and `unreachable:NoExecute` based on the k8s-apiserver input parameters
`default-not-ready-toleration-seconds` and `default-unreachable-toleration-seconds` if the pods don't already 
have toleration for taints `node.kubernetes.io/not-ready:NoExecute` or
`node.kubernetes.io/unreachable:NoExecute`.
The default value for `default-not-ready-toleration-seconds` and `default-unreachable-toleration-seconds` is 5 minutes.

### DenyExecOnPrivileged {#denyexeconprivileged}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller will intercept all requests to exec a command in a pod if that pod has a privileged container.

This functionality has been merged into [DenyEscalatingExec](#denyescalatingexec).
The DenyExecOnPrivileged admission plugin is deprecated and will be removed in v1.18.

Use of a policy-based admission plugin (like [PodSecurityPolicy](#podsecuritypolicy) or a custom admission plugin)
which can be targeted at specific users or Namespaces and also protects against creation of overly privileged Pods
is recommended instead.

### DenyEscalatingExec {#denyescalatingexec}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller will deny exec and attach commands to pods that run with escalated privileges that
allow host access.  This includes pods that run as privileged, have access to the host IPC namespace, and
have access to the host PID namespace.

The DenyEscalatingExec admission plugin is deprecated and will be removed in v1.18.

Use of a policy-based admission plugin (like [PodSecurityPolicy](#podsecuritypolicy) or a custom admission plugin)
which can be targeted at specific users or Namespaces and also protects against creation of overly privileged Pods
is recommended instead.

### EventRateLimit {#eventratelimit}

{{< feature-state for_k8s_version="v1.13" state="alpha" >}}

This admission controller mitigates the problem where the API server gets flooded by
event requests. The cluster admin can specify event rate limits by:

 * Enabling the `EventRateLimit` admission controller;
 * Referencing an `EventRateLimit` configuration file from the file provided to the API
   server's command line flag `--admission-config-file`:

   Starting with Kubernetes v1.21, `--admission-config-file` replaces `--admission-control-config-file`; the old flag is no longer supported.

{{< tabs name="eventratelimit_example" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: EventRateLimit
  path: eventconfig.yaml
...
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: EventRateLimit
  path: eventconfig.yaml
...
```
{{% /tab %}}
{{< /tabs >}}

There are four types of limits that can be specified in the configuration:

 * `Server`: All event requests received by the API server share a single bucket.
 * `Namespace`: Each namespace has a dedicated bucket.
 * `User`: Each user is allocated a bucket.
 * `SourceAndObject`: A bucket is assigned by each combination of source and
   involved object of the event.

Below is a sample `eventconfig.yaml` for such a configuration:

```yaml
apiVersion: eventratelimit.admission.k8s.io/v1alpha1
kind: Configuration
limits:
- type: Namespace
  qps: 50
  burst: 100
  cacheSize: 2000
- type: User
  qps: 10
  burst: 50
```

See the [EventRateLimit proposal](https://git.k8s.io/community/contributors/design-proposals/api-machinery/admission_control_event_rate_limit.md)
for more details.

### ExtendedResourceToleration {#extendedresourcetoleration}

This plug-in facilitates creation of dedicated nodes with extended resources.
If operators want to create dedicated nodes with extended resources (like GPUs, FPGAs etc.), they are expected to
[taint the node](/docs/concepts/scheduling-eviction/taint-and-toleration/#example-use-cases) with the extended resource
name as the key. This admission controller, if enabled, automatically
adds tolerations for such taints to pods requesting extended resources, so users don't have to manually
add these tolerations.

### ImagePolicyWebhook {#imagepolicywebhook}

The ImagePolicyWebhook admission controller allows a backend webhook to make admission decisions.

#### Configuration File Format

ImagePolicyWebhook uses a configuration file to set options for the behavior of the backend.
This file may be json or yaml and has the following format:

```yaml
imagePolicy:
  kubeConfigFile: /path/to/kubeconfig/for/backend
  # time in s to cache approval
  allowTTL: 50
  # time in s to cache denial
  denyTTL: 50
  # time in ms to wait between retries
  retryBackoff: 500
  # determines behavior if the webhook backend fails
  defaultAllow: true
```

Reference the ImagePolicyWebhook configuration file from the file provided to the API server's command line flag `--admission-config-file`:

{{< tabs name="imagepolicywebhook_example1" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  path: imagepolicyconfig.yaml
...
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  path: imagepolicyconfig.yaml
...
```
{{% /tab %}}
{{< /tabs >}}

Alternatively, you can embed the configuration directly in the file:

{{< tabs name="imagepolicywebhook_example2" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  configuration:
    imagePolicy:
      kubeConfigFile: <path-to-kubeconfig-file>
      allowTTL: 50
      denyTTL: 50
      retryBackoff: 500
      defaultAllow: true
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  configuration:
    imagePolicy:
      kubeConfigFile: <path-to-kubeconfig-file>
      allowTTL: 50
      denyTTL: 50
      retryBackoff: 500
      defaultAllow: true
```
{{% /tab %}}
{{< /tabs >}}

The ImagePolicyWebhook config file must reference a
[kubeconfig](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
formatted file which sets up the connection to the backend.
It is required that the backend communicate over TLS.

The kubeconfig file's cluster field must point to the remote service, and the user field must contain the returned authorizer.

```yaml
# clusters refers to the remote service.
clusters:
- name: name-of-remote-imagepolicy-service
  cluster:
    certificate-authority: /path/to/ca.pem    # CA for verifying the remote service.
    server: https://images.example.com/policy # URL of remote service to query. Must use 'https'.

# users refers to the API server's webhook configuration.
users:
- name: name-of-api-server
  user:
    client-certificate: /path/to/cert.pem # cert for the webhook admission controller to use
    client-key: /path/to/key.pem          # key matching the cert
```

For additional HTTP configuration, refer to the
[kubeconfig](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/) documentation.

#### Request Payloads

When faced with an admission decision, the API Server POSTs a JSON serialized `imagepolicy.k8s.io/v1alpha1` `ImageReview` object describing the action. This object contains fields describing the containers being admitted, as well as any pod annotations that match `*.image-policy.k8s.io/*`.

Note that webhook API objects are subject to the same versioning compatibility rules as other Kubernetes API objects. Implementers should be aware of looser compatibility promises for alpha objects and check the "apiVersion" field of the request to ensure correct deserialization. Additionally, the API Server must enable the imagepolicy.k8s.io/v1alpha1 API extensions group (`--runtime-config=imagepolicy.k8s.io/v1alpha1=true`).

An example request body:

```json
{
  "apiVersion":"imagepolicy.k8s.io/v1alpha1",
  "kind":"ImageReview",
  "spec":{
    "containers":[
      {
        "image":"myrepo/myimage:v1"
      },
      {
        "image":"myrepo/myimage@sha256:beb6bd6a68f114c1dc2ea4b28db81bdf91de202a9014972bec5e4d9171d90ed"
      }
    ],
    "annotations":{
      "mycluster.image-policy.k8s.io/ticket-1234": "break-glass"
    },
    "namespace":"mynamespace"
  }
}
```

The remote service is expected to fill the `ImageReviewStatus` field of the request and respond to either allow or disallow access. The response body's "spec" field is ignored and may be omitted. A permissive response would return:

```json
{
  "apiVersion": "imagepolicy.k8s.io/v1alpha1",
  "kind": "ImageReview",
  "status": {
    "allowed": true
  }
}
```

To disallow access, the service would return:

```json
{
  "apiVersion": "imagepolicy.k8s.io/v1alpha1",
  "kind": "ImageReview",
  "status": {
    "allowed": false,
    "reason": "image currently blacklisted"
  }
}
```

For further documentation refer to the `imagepolicy.v1alpha1` API objects and `plugin/pkg/admission/imagepolicy/admission.go`.

#### Extending with Annotations

All annotations on a Pod that match `*.image-policy.k8s.io/*` are sent to the webhook. Sending annotations allows users who are aware of the image policy backend to send extra information to it, and for different backends implementations to accept different information.

Examples of information you might put here are:

 * request to "break glass" to override a policy, in case of emergency.
 * a ticket number from a ticket system that documents the break-glass request
 * provide a hint to the policy server as to the imageID of the image being provided, to save it a lookup

In any case, the annotations are provided by the user and are not validated by Kubernetes in any way. In the future, if an annotation is determined to be widely useful, it may be promoted to a named field of `ImageReviewSpec`.

### LimitPodHardAntiAffinityTopology {#limitpodhardantiaffinitytopology}

This admission controller denies any pod that defines `AntiAffinity` topology key other than
`kubernetes.io/hostname` in `requiredDuringSchedulingRequiredDuringExecution`.

### LimitRanger {#limitranger}

This admission controller will observe the incoming request and ensure that it does not violate any of the constraints
enumerated in the `LimitRange` object in a `Namespace`.  If you are using `LimitRange` objects in
your Kubernetes deployment, you MUST use this admission controller to enforce those constraints. LimitRanger can also
be used to apply default resource requests to Pods that don't specify any; currently, the default LimitRanger
applies a 0.1 CPU requirement to all Pods in the `default` namespace.

See the [limitRange design doc](https://git.k8s.io/community/contributors/design-proposals/resource-management/admission_control_limit_range.md)
and the [example of Limit Range](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/) for more details.

### MutatingAdmissionWebhook {#mutatingadmissionwebhook}

{{< feature-state for_k8s_version="v1.13" state="beta" >}}

This admission controller calls any mutating webhooks which match the request. Matching
webhooks are called in serial; each one may modify the object if it desires.

This admission controller (as implied by the name) only runs in the mutating phase.

If a webhook called by this has side effects (for example, decrementing quota) it
*must* have a reconciliation system, as it is not guaranteed that subsequent
webhooks or validating admission controllers will permit the request to finish.

If you disable the MutatingAdmissionWebhook, you must also disable the
`MutatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
group/version via the `--runtime-config` flag (both are on by default in
versions >= 1.9).

#### Use caution when authoring and installing mutating webhooks

 * Users may be confused when the objects they try to create are different from
   what they get back.
 * Built in control loops may break when the objects they try to create are
   different when read back.
   * Setting originally unset fields is less likely to cause problems than
     overwriting fields set in the original request. Avoid doing the latter.
 * This is a beta feature. Future versions of Kubernetes may restrict the types of
   mutations these webhooks can make.
 * Future changes to control loops for built-in resources or third-party resources
   may break webhooks that work well today. Even when the webhook installation API
   is finalized, not all possible webhook behaviors will be guaranteed to be supported
   indefinitely.

### NamespaceAutoProvision {#namespaceautoprovision}

This admission controller examines all incoming requests on namespaced resources and checks
if the referenced namespace does exist.
It creates a namespace if it cannot be found.
This admission controller is useful in deployments that do not want to restrict creation of
a namespace prior to its usage.

### NamespaceExists {#namespaceexists}

This admission controller checks all requests on namespaced resources other than `Namespace` itself.
If the namespace referenced from a request doesn't exist, the request is rejected.

### NamespaceLifecycle {#namespacelifecycle}

This admission controller enforces that a `Namespace` that is undergoing termination cannot have new objects created in it,
and ensures that requests in a non-existent `Namespace` are rejected. This admission controller also prevents deletion of
three system reserved namespaces `default`, `kube-system`, `kube-public`.

A `Namespace` deletion kicks off a sequence of operations that remove all objects (pods, services, etc.) in that
namespace.  In order to enforce integrity of that process, we strongly recommend running this admission controller.

### NodeRestriction {#noderestriction}

This admission controller limits the `Node` and `Pod` objects a kubelet can modify. In order to be limited by this admission controller,
kubelets must use credentials in the `system:nodes` group, with a username in the form `system:node:<nodeName>`.
Such kubelets will only be allowed to modify their own `Node` API object, and only modify `Pod` API objects that are bound to their node.
In Kubernetes 1.11+, kubelets are not allowed to update or remove taints from their `Node` API object.

In Kubernetes 1.13+, the `NodeRestriction` admission plugin prevents kubelets from deleting their `Node` API object,
and enforces kubelet modification of labels under the `kubernetes.io/` or `k8s.io/` prefixes as follows:

* **Prevents** kubelets from adding/removing/updating labels with a `node-restriction.kubernetes.io/` prefix.
This label prefix is reserved for administrators to label their `Node` objects for workload isolation purposes,
and kubelets will not be allowed to modify labels with that prefix.
* **Allows** kubelets to add/remove/update these labels and label prefixes:
  * `kubernetes.io/hostname`
  * `kubernetes.io/arch`
  * `kubernetes.io/os`
  * `beta.kubernetes.io/instance-type`
  * `node.kubernetes.io/instance-type`
  * `failure-domain.beta.kubernetes.io/region` (deprecated)
  * `failure-domain.beta.kubernetes.io/zone` (deprecated)
  * `topology.kubernetes.io/region`
  * `topology.kubernetes.io/zone`
  * `kubelet.kubernetes.io/`-prefixed labels
  * `node.kubernetes.io/`-prefixed labels

Use of any other labels under the `kubernetes.io` or `k8s.io` prefixes by kubelets is reserved, and may be disallowed or allowed by the `NodeRestriction` admission plugin in the future.

Future versions may add additional restrictions to ensure kubelets have the minimal set of permissions required to operate correctly.

### OwnerReferencesPermissionEnforcement {#ownerreferencespermissionenforcement}

This admission controller protects the access to the `metadata.ownerReferences` of an object
so that only users with "delete" permission to the object can change it.
This admission controller also protects the access to `metadata.ownerReferences[x].blockOwnerDeletion`
of an object, so that only users with "update" permission to the `finalizers`
subresource of the referenced *owner* can change it.

### PersistentVolumeLabel {#persistentvolumelabel}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller automatically attaches region or zone labels to PersistentVolumes
as defined by the cloud provider (for example, GCE or AWS).
It helps ensure the Pods and the PersistentVolumes mounted are in the same
region and/or zone.
If the admission controller doesn't support automatic labelling your PersistentVolumes, you
may need to add the labels manually to prevent pods from mounting volumes from
a different zone. PersistentVolumeLabel is DEPRECATED and labeling persistent volumes has been taken over by
the {{< glossary_tooltip text="cloud-controller-manager" term_id="cloud-controller-manager" >}}.
Starting from 1.11, this admission controller is disabled by default.

### PodNodeSelector {#podnodeselector}

This admission controller defaults and limits what node selectors may be used within a namespace by reading a namespace annotation and a global configuration.

#### Configuration File Format

`PodNodeSelector` uses a configuration file to set options for the behavior of the backend.
Note that the configuration file format will move to a versioned file in a future release.
This file may be json or yaml and has the following format:

```yaml
podNodeSelectorPluginConfig:
 clusterDefaultNodeSelector: name-of-node-selector
 namespace1: name-of-node-selector
 namespace2: name-of-node-selector
```

Reference the `PodNodeSelector` configuration file from the file provided to the API server's command line flag `--admission-config-file`:

{{< tabs name="podnodeselector_example1" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: PodNodeSelector
  path: podnodeselector.yaml
...
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: PodNodeSelector
  path: podnodeselector.yaml
...
```
{{% /tab %}}
{{< /tabs >}}

#### Configuration Annotation Format
`PodNodeSelector` uses the annotation key `scheduler.alpha.kubernetes.io/node-selector` to assign node selectors to namespaces.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  annotations:
    scheduler.alpha.kubernetes.io/node-selector: name-of-node-selector
  name: namespace3
```

#### Internal Behavior
This admission controller has the following behavior:

1. If the `Namespace` has an annotation with a key `scheduler.alpha.kubernetes.io/node-selector`, use its value as the
node selector.
2. If the namespace lacks such an annotation, use the `clusterDefaultNodeSelector` defined in the `PodNodeSelector`
plugin configuration file as the node selector.
3. Evaluate the pod's node selector against the namespace node selector for conflicts. Conflicts result in rejection.
4. Evaluate the pod's node selector against the namespace-specific allowed selector defined the plugin configuration file.
Conflicts result in rejection.

{{< note >}}
PodNodeSelector allows forcing pods to run on specifically labeled nodes. Also see the PodTolerationRestriction
admission plugin, which allows preventing pods from running on specifically tainted nodes.
{{< /note >}}

### PersistentVolumeClaimResize {#persistentvolumeclaimresize}

This admission controller implements additional validations for checking incoming `PersistentVolumeClaim` resize requests.

{{< note >}}
Support for volume resizing is available as an alpha feature. Admins must set the feature gate `ExpandPersistentVolumes`
to `true` to enable resizing.
{{< /note >}}

After enabling the `ExpandPersistentVolumes` feature gate, enabling the `PersistentVolumeClaimResize` admission
controller is recommended, too. This admission controller prevents resizing of all claims by default unless a claim's `StorageClass`
 explicitly enables resizing by setting `allowVolumeExpansion` to `true`.

For example: all `PersistentVolumeClaim`s created from the following `StorageClass` support volume expansion:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: gluster-vol-default
provisioner: kubernetes.io/glusterfs
parameters:
  resturl: "http://192.168.10.100:8080"
  restuser: ""
  secretNamespace: ""
  secretName: ""
allowVolumeExpansion: true
```

For more information about persistent volume claims, see [PersistentVolumeClaims](/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims).

### PodPreset {#podpreset}

This admission controller injects a pod with the fields specified in a matching PodPreset.
See also [PodPreset concept](/docs/concepts/workloads/pods/podpreset/) and
[Inject Information into Pods Using a PodPreset](/docs/tasks/inject-data-application/podpreset)
for more information.

### PodSecurityPolicy {#podsecuritypolicy}

This admission controller acts on creation and modification of the pod and determines if it should be admitted
based on the requested security context and the available Pod Security Policies.

See also [Pod Security Policy documentation](/docs/concepts/policy/pod-security-policy/)
for more information.

### PodTolerationRestriction {#podtolerationrestriction}

The PodTolerationRestriction admission controller verifies any conflict between tolerations of a pod and the tolerations of its namespace.
It rejects the pod request if there is a conflict.
It then merges the tolerations annotated on the namespace into the tolerations of the pod.
The resulting tolerations are checked against a list of allowed tolerations annotated to the namespace.
If the check succeeds, the pod request is admitted otherwise it is rejected.

If the namespace of the pod does not have any associated default tolerations or allowed
tolerations annotated, the cluster-level default tolerations or cluster-level list of allowed tolerations are used
instead if they are specified.

Tolerations to a namespace are assigned via the `scheduler.alpha.kubernetes.io/defaultTolerations` annotation key.
The list of allowed tolerations can be added via the `scheduler.alpha.kubernetes.io/tolerationsWhitelist` annotation key.

Example for namespace annotations:

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: apps-that-need-nodes-exclusively
  annotations:
    scheduler.alpha.kubernetes.io/defaultTolerations: '[{"operator": "Exists", "effect": "NoSchedule", "key": "dedicated-node"}]'
    scheduler.alpha.kubernetes.io/tolerationsWhitelist: '[{"operator": "Exists", "effect": "NoSchedule", "key": "dedicated-node"}]'
```

### Priority {#priority}

The priority admission controller uses the `priorityClassName` field and populates the integer value of the priority. If the priority class is not found, the Pod is rejected.

### ResourceQuota {#resourcequota}

This admission controller will observe the incoming request and ensure that it does not violate any of the constraints
enumerated in the `ResourceQuota` object in a `Namespace`.  If you are using `ResourceQuota`
objects in your Kubernetes deployment, you MUST use this admission controller to enforce quota constraints.

See the [resourceQuota design doc](https://git.k8s.io/community/contributors/design-proposals/resource-management/admission_control_resource_quota.md) and the [example of Resource Quota](/docs/concepts/policy/resource-quotas/) for more details.

### RuntimeClass {#runtimeclass}

{{< feature-state for_k8s_version="v1.20" state="stable" >}}

If you enable the `PodOverhead` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/), and define a RuntimeClass with [Pod overhead](/docs/concepts/scheduling-eviction/pod-overhead/) configured, this admission controller checks incoming
Pods. When enabled, this admission controller rejects any Pod create requests that have the overhead already set.
For Pods that have a  RuntimeClass is configured and selected in their `.spec`, this admission controller sets `.spec.overhead` in the Pod based on the value defined in the corresponding RuntimeClass.

{{< note >}}
The `.spec.overhead` field for Pod and the `.overhead` field for RuntimeClass are both in beta. If you do not enable the `PodOverhead` feature gate, all Pods are treated as if `.spec.overhead` is unset.
{{< /note >}}

See also [Pod Overhead](/docs/concepts/scheduling-eviction/pod-overhead/)
for more information.

### SecurityContextDeny {#securitycontextdeny}

This admission controller will deny any pod that attempts to set certain escalating
[SecurityContext](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#securitycontext-v1-core)
fields, as shown in the
[Configure a Security Context for a Pod or Container](/docs/tasks/configure-pod-container/security-context/)
task.
This should be enabled if a cluster doesn't utilize 
[pod security policies](/docs/concepts/policy/pod-security-policy/)
to restrict the set of values a security context can take.

### ServiceAccount {#serviceaccount}

This admission controller implements automation for
[serviceAccounts](/docs/tasks/configure-pod-container/configure-service-account/).
We strongly recommend using this admission controller if you intend to make use of Kubernetes `ServiceAccount` objects.

### StorageObjectInUseProtection

The `StorageObjectInUseProtection` plugin adds the `kubernetes.io/pvc-protection` or `kubernetes.io/pv-protection`
finalizers to newly created Persistent Volume Claims (PVCs) or Persistent Volumes (PV).
In case a user deletes a PVC or PV the PVC or PV is not removed until the finalizer is removed
from the PVC or PV by PVC or PV Protection Controller. 
Refer to the
[Storage Object in Use Protection](/docs/concepts/storage/persistent-volumes/#storage-object-in-use-protection)
for more detailed information.

### TaintNodesByCondition {#taintnodesbycondition}

{{< feature-state for_k8s_version="v1.12" state="beta" >}}

This admission controller {{< glossary_tooltip text="taints" term_id="taint" >}} newly created Nodes as `NotReady` and `NoSchedule`. That tainting avoids a race condition that could cause Pods to be scheduled on new Nodes before their taints were updated to accurately reflect their reported conditions.

### ValidatingAdmissionWebhook {#validatingadmissionwebhook}

{{< feature-state for_k8s_version="v1.13" state="beta" >}}

This admission controller calls any validating webhooks which match the request. Matching
webhooks are called in parallel; if any of them rejects the request, the request
fails. This admission controller only runs in the validation phase; the webhooks it calls may not
mutate the object, as opposed to the webhooks called by the `MutatingAdmissionWebhook` admission controller.

If a webhook called by this has side effects (for example, decrementing quota) it
*must* have a reconciliation system, as it is not guaranteed that subsequent
webhooks or other validating admission controllers will permit the request to finish.

If you disable the ValidatingAdmissionWebhook, you must also disable the
`ValidatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
group/version via the `--runtime-config` flag (both are on by default in
versions 1.9 and later).


## Is there a recommended set of admission controllers to use?

Yes. For Kubernetes version 1.10 and later, the recommended admission controllers are enabled by default (shown [here](/docs/reference/command-line-tools-reference/kube-apiserver/#options)), so you do not need to explicitly specify them. You can enable additional admission controllers beyond the default set using the `--enable-admission-plugins` flag (**order doesn't matter**).

{{< note >}}
`--admission-control` was deprecated in 1.10 and replaced with `--enable-admission-plugins`.
{{< /note >}}

For Kubernetes 1.9 and earlier, we recommend running the following set of admission controllers using the `--admission-control` flag (**order matters**).

* v1.9

  ```shell
  --admission-control=NamespaceLifecycle,LimitRanger,ServiceAccount,DefaultStorageClass,DefaultTolerationSeconds,MutatingAdmissionWebhook,ValidatingAdmissionWebhook,ResourceQuota
  ```

  * It's worth reiterating that in 1.9, these happen in a mutating phase
and a validating phase, and that for example `ResourceQuota` runs in the validating
phase, and therefore is the last admission controller to run.
`MutatingAdmissionWebhook` appears before it in this list, because it runs
in the mutating phase.

    For earlier versions, there was no concept of validating versus mutating and the
admission controllers ran in the exact order specified.

````

## Item a7828e2452

### Existing text (from `concepts/policy/pod-security-policy.md`)

```markdown
- `unconfined` - Seccomp is not applied to the container processes (this is the
  default in Kubernetes), if no alternative is provided.
- `runtime/default` - The default container runtime profile is used.
- `docker/default` - The Docker default seccomp profile is used. Deprecated as
  of Kubernetes 1.11. Use `runtime/default` instead.
- `localhost/<path>` - Specify a profile as a file on the node located at
  `<seccomp_root>/<path>`, where `<seccomp_root>` is defined via the
  `--seccomp-profile-root` flag on the Kubelet. If the `--seccomp-profile-root`
  flag is not defined, the default path will be used, which is
  `<root-dir>/seccomp` where `<root-dir>` is specified by the `--root-dir` flag.
```

### New page

````markdown
---
reviewers:
- stclair
title: Restrict a Container's Access to Resources with AppArmor
content_type: tutorial
weight: 10
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.4" state="beta" >}}


AppArmor is a Linux kernel security module that supplements the standard Linux user and group based
permissions to confine programs to a limited set of resources. AppArmor can be configured for any
application to reduce its potential attack surface and provide greater in-depth defense. It is
configured through profiles tuned to allow the access needed by a specific program or container,
such as Linux capabilities, network access, file permissions, etc. Each profile can be run in either
*enforcing* mode, which blocks access to disallowed resources, or *complain* mode, which only reports
violations.

AppArmor can help you to run a more secure deployment by restricting what containers are allowed to
do, and/or provide better auditing through system logs. However, it is important to keep in mind
that AppArmor is not a silver bullet and can only do so much to protect against exploits in your
application code. It is important to provide good, restrictive profiles, and harden your
applications and cluster from other angles as well.



## {{% heading "objectives" %}}


* See an example of how to load a profile on a node
* Learn how to enforce the profile on a Pod
* Learn how to check that the profile is loaded
* See what happens when a profile is violated
* See what happens when a profile cannot be loaded



## {{% heading "prerequisites" %}}


Make sure:

1. Kubernetes version is at least v1.4 -- Kubernetes support for AppArmor was added in
   v1.4. Kubernetes components older than v1.4 are not aware of the new AppArmor annotations, and
   will **silently ignore** any AppArmor settings that are provided. To ensure that your Pods are
   receiving the expected protections, it is important to verify the Kubelet version of your nodes:

   ```shell
   kubectl get nodes -o=jsonpath=$'{range .items[*]}{@.metadata.name}: {@.status.nodeInfo.kubeletVersion}\n{end}'
   ```
   ```
   gke-test-default-pool-239f5d02-gyn2: v1.4.0
   gke-test-default-pool-239f5d02-x1kf: v1.4.0
   gke-test-default-pool-239f5d02-xwux: v1.4.0
   ```

2. AppArmor kernel module is enabled -- For the Linux kernel to enforce an AppArmor profile, the
   AppArmor kernel module must be installed and enabled. Several distributions enable the module by
   default, such as Ubuntu and SUSE, and many others provide optional support. To check whether the
   module is enabled, check the `/sys/module/apparmor/parameters/enabled` file:

   ```shell
   cat /sys/module/apparmor/parameters/enabled
   Y
   ```

   If the Kubelet contains AppArmor support (>= v1.4), it will refuse to run a Pod with AppArmor
   options if the kernel module is not enabled.

  {{< note >}}
  Ubuntu carries many AppArmor patches that have not been merged into the upstream Linux
  kernel, including patches that add additional hooks and features. Kubernetes has only been
  tested with the upstream version, and does not promise support for other features.
  {{< /note >}}

3. Container runtime supports AppArmor -- Currently all common Kubernetes-supported container
   runtimes should support AppArmor, like {{< glossary_tooltip term_id="docker">}},
   {{< glossary_tooltip term_id="cri-o" >}} or {{< glossary_tooltip term_id="containerd" >}}.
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

As long as the Kubelet version includes AppArmor support (>= v1.4), the Kubelet will reject a Pod
with AppArmor options if any of the prerequisites are not met. You can also verify AppArmor support
on nodes by checking the node ready condition message (though this is likely to be removed in a
later release):

```shell
kubectl get nodes -o=jsonpath=$'{range .items[*]}{@.metadata.name}: {.status.conditions[?(@.reason=="KubeletReady")].message}\n{end}'
```
```
gke-test-default-pool-239f5d02-gyn2: kubelet is posting ready status. AppArmor enabled
gke-test-default-pool-239f5d02-x1kf: kubelet is posting ready status. AppArmor enabled
gke-test-default-pool-239f5d02-xwux: kubelet is posting ready status. AppArmor enabled
```



<!-- lessoncontent -->

## Securing a Pod

{{< note >}}
AppArmor is currently in beta, so options are specified as annotations. Once support graduates to
general availability, the annotations will be replaced with first-class fields (more details in
[Upgrade path to GA](#upgrade-path-to-general-availability)).
{{< /note >}}

AppArmor profiles are specified *per-container*. To specify the AppArmor profile to run a Pod
container with, add an annotation to the Pod's metadata:

```yaml
container.apparmor.security.beta.kubernetes.io/<container_name>: <profile_ref>
```

Where `<container_name>` is the name of the container to apply the profile to, and `<profile_ref>`
specifies the profile to apply. The `profile_ref` can be one of:

* `runtime/system-default` to apply the runtime's default profile (starting with Kubernetes v1.21,
  `runtime/system-default` replaces `runtime/default`; the old name is no longer supported)
* `localhost/<profile_name>` to apply the profile loaded on the host with the name `<profile_name>`
* `unconfined` to indicate that no profiles will be loaded

See the [API Reference](#api-reference) for the full details on the annotation and profile name formats.

Kubernetes AppArmor enforcement works by first checking that all the prerequisites have been
met, and then forwarding the profile selection to the container runtime for enforcement. If the
prerequisites have not been met, the Pod will be rejected, and will not run.

To verify that the profile was applied, you can look for the AppArmor security option listed in the container created event:

```shell
kubectl get events | grep Created
```
```
22s        22s         1         hello-apparmor     Pod       spec.containers{hello}   Normal    Created     {kubelet e2e-test-stclair-node-pool-31nt}   Created container with docker id 269a53b202d3; Security:[seccomp=unconfined apparmor=k8s-apparmor-example-deny-write]
```

You can also verify directly that the container's root process is running with the correct profile by checking its proc attr:

```shell
kubectl exec <pod_name> cat /proc/1/attr/current
```
```
k8s-apparmor-example-deny-write (enforce)
```

## Example

*This example assumes you have already set up a cluster with AppArmor support.*

First, we need to load the profile we want to use onto our nodes. The profile we'll use simply
denies all file writes:

```shell
#include <tunables/global>

profile k8s-apparmor-example-deny-write flags=(attach_disconnected) {
  #include <abstractions/base>

  file,

  # Deny all file writes.
  deny /** w,
}
```

Since we don't know where the Pod will be scheduled, we'll need to load the profile on all our
nodes. For this example we'll just use SSH to install the profiles, but other approaches are
discussed in [Setting up nodes with profiles](#setting-up-nodes-with-profiles).

```shell
NODES=(
    # The SSH-accessible domain names of your nodes
    gke-test-default-pool-239f5d02-gyn2.us-central1-a.my-k8s
    gke-test-default-pool-239f5d02-x1kf.us-central1-a.my-k8s
    gke-test-default-pool-239f5d02-xwux.us-central1-a.my-k8s)
for NODE in ${NODES[*]}; do ssh $NODE 'sudo apparmor_parser -q <<EOF
#include <tunables/global>

profile k8s-apparmor-example-deny-write flags=(attach_disconnected) {
  #include <abstractions/base>

  file,

  # Deny all file writes.
  deny /** w,
}
EOF'
done
```

Next, we'll run a simple "Hello AppArmor" pod with the deny-write profile:

{{< codenew file="pods/security/hello-apparmor.yaml" >}}

```shell
kubectl create -f ./hello-apparmor.yaml
```

If we look at the pod events, we can see that the Pod container was created with the AppArmor
profile "k8s-apparmor-example-deny-write":

```shell
kubectl get events | grep hello-apparmor
```
```
14s        14s         1         hello-apparmor   Pod                                Normal    Scheduled   {default-scheduler }                           Successfully assigned hello-apparmor to gke-test-default-pool-239f5d02-gyn2
14s        14s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Pulling     {kubelet gke-test-default-pool-239f5d02-gyn2}   pulling image "busybox"
13s        13s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Pulled      {kubelet gke-test-default-pool-239f5d02-gyn2}   Successfully pulled image "busybox"
13s        13s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Created     {kubelet gke-test-default-pool-239f5d02-gyn2}   Created container with docker id 06b6cd1c0989; Security:[seccomp=unconfined apparmor=k8s-apparmor-example-deny-write]
13s        13s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Started     {kubelet gke-test-default-pool-239f5d02-gyn2}   Started container with docker id 06b6cd1c0989
```

We can verify that the container is actually running with that profile by checking its proc attr:

```shell
kubectl exec hello-apparmor cat /proc/1/attr/current
```
```
k8s-apparmor-example-deny-write (enforce)
```

Finally, we can see what happens if we try to violate the profile by writing to a file:

```shell
kubectl exec hello-apparmor touch /tmp/test
```
```
touch: /tmp/test: Permission denied
error: error executing remote command: command terminated with non-zero exit code: Error executing in Docker Container: 1
```

To wrap up, let's look at what happens if we try to specify a profile that hasn't been loaded:

```shell
kubectl create -f /dev/stdin <<EOF
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hello-apparmor-2
  annotations:
    container.apparmor.security.beta.kubernetes.io/hello: localhost/k8s-apparmor-example-allow-write
spec:
  containers:
  - name: hello
    image: busybox
    command: [ "sh", "-c", "echo 'Hello AppArmor!' && sleep 1h" ]
EOF
pod/hello-apparmor-2 created
```

```shell
kubectl describe pod hello-apparmor-2
```
```
Name:          hello-apparmor-2
Namespace:     default
Node:          gke-test-default-pool-239f5d02-x1kf/
Start Time:    Tue, 30 Aug 2016 17:58:56 -0700
Labels:        <none>
Annotations:   container.apparmor.security.beta.kubernetes.io/hello=localhost/k8s-apparmor-example-allow-write
Status:        Pending
Reason:        AppArmor
Message:       Pod Cannot enforce AppArmor: profile "k8s-apparmor-example-allow-write" is not loaded
IP:
Controllers:   <none>
Containers:
  hello:
    Container ID:
    Image:     busybox
    Image ID:
    Port:
    Command:
      sh
      -c
      echo 'Hello AppArmor!' && sleep 1h
    State:              Waiting
      Reason:           Blocked
    Ready:              False
    Restart Count:      0
    Environment:        <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from default-token-dnz7v (ro)
Conditions:
  Type          Status
  Initialized   True
  Ready         False
  PodScheduled  True
Volumes:
  default-token-dnz7v:
    Type:    Secret (a volume populated by a Secret)
    SecretName:    default-token-dnz7v
    Optional:   false
QoS Class:      BestEffort
Node-Selectors: <none>
Tolerations:    <none>
Events:
  FirstSeen    LastSeen    Count    From                        SubobjectPath    Type        Reason        Message
  ---------    --------    -----    ----                        -------------    --------    ------        -------
  23s          23s         1        {default-scheduler }                         Normal      Scheduled     Successfully assigned hello-apparmor-2 to e2e-test-stclair-node-pool-t1f5
  23s          23s         1        {kubelet e2e-test-stclair-node-pool-t1f5}             Warning        AppArmor    Cannot enforce AppArmor: profile "k8s-apparmor-example-allow-write" is not loaded
```

Note the pod status is Failed, with a helpful error message: `Pod Cannot enforce AppArmor: profile
"k8s-apparmor-example-allow-write" is not loaded`. An event was also recorded with the same message.

## Administration

### Setting up nodes with profiles

Kubernetes does not currently provide any native mechanisms for loading AppArmor profiles onto
nodes. There are lots of ways to setup the profiles though, such as:

* Through a [DaemonSet](/docs/concepts/workloads/controllers/daemonset/) that runs a Pod on each node to
  ensure the correct profiles are loaded. An example implementation can be found
  [here](https://git.k8s.io/kubernetes/test/images/apparmor-loader).
* At node initialization time, using your node initialization scripts (e.g. Salt, Ansible, etc.) or
  image.
* By copying the profiles to each node and loading them through SSH, as demonstrated in the
  [Example](#example).

The scheduler is not aware of which profiles are loaded onto which node, so the full set of profiles
must be loaded onto every node.  An alternative approach is to add a node label for each profile (or
class of profiles) on the node, and use a
[node selector](/docs/concepts/scheduling-eviction/assign-pod-node/) to ensure the Pod is run on a
node with the required profile.

### Restricting profiles with the PodSecurityPolicy

If the PodSecurityPolicy extension is enabled, cluster-wide AppArmor restrictions can be applied. To
enable the PodSecurityPolicy, the following flag must be set on the `apiserver`:

```
--enable-admission-plugins=PodSecurityPolicy[,others...]
```

The AppArmor options can be specified as annotations on the PodSecurityPolicy:

```yaml
apparmor.security.beta.kubernetes.io/defaultProfileName: <profile_ref>
apparmor.security.beta.kubernetes.io/allowedProfileNames: <profile_ref>[,others...]
```

The default profile name option specifies the profile to apply to containers by default when none is
specified. The allowed profile names option specifies a list of profiles that Pod containers are
allowed to be run with. If both options are provided, the default must be allowed. The profiles are
specified in the same format as on containers. See the [API Reference](#api-reference) for the full
specification.

### Disabling AppArmor

If you do not want AppArmor to be available on your cluster, it can be disabled by a command-line flag:

```
--feature-gates=AppArmor=false
```

When disabled, any Pod that includes an AppArmor profile will fail validation with a "Forbidden"
error. Note that by default docker always enables the "docker-default" profile on non-privileged
pods (if the AppArmor kernel module is enabled), and will continue to do so even if the feature-gate
is disabled. The option to disable AppArmor will be removed when AppArmor graduates to general
availability (GA).

### Upgrading to Kubernetes v1.4 with AppArmor

No action is required with respect to AppArmor to upgrade your cluster to v1.4. However, if any
existing pods had an AppArmor annotation, they will not go through validation (or PodSecurityPolicy
admission). If permissive profiles are loaded on the nodes, a malicious user could pre-apply a
permissive profile to escalate the pod privileges above the docker-default. If this is a concern, it
is recommended to scrub the cluster of any pods containing an annotation with
`apparmor.security.beta.kubernetes.io`.

### Upgrade path to General Availability

When AppArmor is ready to be graduated to general availability (GA), the options currently specified
through annotations will be converted to fields. Supporting all the upgrade and downgrade paths
through the transition is very nuanced, and will be explained in detail when the transition
occurs. We will commit to supporting both fields and annotations for at least 2 releases, and will
explicitly reject the annotations for at least 2 releases after that.

## Authoring Profiles

Getting AppArmor profiles specified correctly can be a tricky business. Fortunately there are some
tools to help with that:

* `aa-genprof` and `aa-logprof` generate profile rules by monitoring an application's activity and
  logs, and admitting the actions it takes. Further instructions are provided by the
  [AppArmor documentation](https://gitlab.com/apparmor/apparmor/wikis/Profiling_with_tools).
* [bane](https://github.com/jfrazelle/bane) is an AppArmor profile generator for Docker that uses a
  simplified profile language.

It is recommended to run your application through Docker on a development workstation to generate
the profiles, but there is nothing preventing running the tools on the Kubernetes node where your
Pod is running.

To debug problems with AppArmor, you can check the system logs to see what, specifically, was
denied. AppArmor logs verbose messages to `dmesg`, and errors can usually be found in the system
logs or through `journalctl`. More information is provided in
[AppArmor failures](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Failures).


## API Reference

### Pod Annotation

Specifying the profile a container will run with:

- **key**: `container.apparmor.security.beta.kubernetes.io/<container_name>`
  Where `<container_name>` matches the name of a container in the Pod.
  A separate profile can be specified for each container in the Pod.
- **value**: a profile reference, described below

### Profile Reference

- `runtime/system-default`: Refers to the default runtime profile.
  - As of Kubernetes v1.21, this name replaces `runtime/default`, which is no longer supported.
  - Equivalent to not specifying a profile (without a PodSecurityPolicy default), except it still
    requires AppArmor to be enabled.
  - For Docker, this resolves to the
    [`docker-default`](https://docs.docker.com/engine/security/apparmor/) profile for non-privileged
    containers, and unconfined (no profile) for privileged containers.
- `localhost/<profile_name>`: Refers to a profile loaded on the node (localhost) by name.
  - The possible profile names are detailed in the
    [core policy reference](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Core_Policy_Reference#profile-names-and-attachment-specifications).
- `unconfined`: This effectively disables AppArmor on the container.

Any other profile reference format is invalid.

### PodSecurityPolicy Annotations

Specifying the default profile to apply to containers when none is provided:

* **key**: `apparmor.security.beta.kubernetes.io/defaultProfileName`
* **value**: a profile reference, described above

Specifying the list of profiles Pod containers is allowed to specify:

* **key**: `apparmor.security.beta.kubernetes.io/allowedProfileNames`
* **value**: a comma-separated list of profile references (described above)
  - Although an escaped comma is a legal character in a profile name, it cannot be explicitly
    allowed here.



## {{% heading "whatsnext" %}}


Additional resources:

* [Quick guide to the AppArmor profile language](https://gitlab.com/apparmor/apparmor/wikis/QuickProfileLanguage)
* [AppArmor core policy reference](https://gitlab.com/apparmor/apparmor/wikis/Policy_Layout)



````

## Item 59dae7a5d8

### Existing text (from `tasks/debug-application-cluster/debug-application.md`)

```markdown
If a Pod is stuck in the `Waiting` state, then it has been scheduled to a worker node, but it can't run on that machine.
Again, the information from `kubectl describe ...` should be informative. The most common cause of `Waiting` pods is a failure to pull the image. There are three things to check:
```

### New page

````markdown
---
reviewers:
- bprashanth
title: Debug Pods and ReplicationControllers
content_type: task
---

<!-- overview -->

This page shows how to debug Pods and ReplicationControllers.

## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

* You should be familiar with the basics of
  {{< glossary_tooltip text="Pods" term_id="pod" >}} and with 
  Pods' [lifecycles](/docs/concepts/workloads/pods/pod-lifecycle/).

<!-- steps -->

## Debugging Pods

The first step in debugging a pod is taking a look at it. Check the current
state of the pod and recent events with the following command:

```shell
kubectl describe pods ${POD_NAME}
```

Look at the state of the containers in the pod. Are they all `Running`?  Have
there been recent restarts?

Continue debugging depending on the state of the pods.

### My pod stays pending

If a pod is stuck in `Pending` it means that it can not be scheduled onto a
node. Generally this is because there are insufficient resources of one type or
another that prevent scheduling. Look at the output of the `kubectl describe
...` command above. There should be messages from the scheduler about why it
can not schedule your pod. Reasons include:

#### Insufficient resources

You may have exhausted the supply of CPU or Memory in your cluster. In this
case you can try several things:

* Add more nodes to the cluster.

* [Terminate unneeded pods](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
  to make room for pending pods.

* Check that the pod is not larger than your nodes. For example, if all
  nodes have a capacity of `cpu:1`, then a pod with a request of `cpu: 1.1`
  will never be scheduled.

    You can check node capacities with the `kubectl get nodes -o <format>`
    command. Here are some example command lines that extract just the necessary
    information:

    ```shell
    kubectl get nodes -o yaml | egrep '\sname:|cpu:|memory:'
    kubectl get nodes -o json | jq '.items[] | {name: .metadata.name, cap: .status.capacity}'
    ```

  The [resource quota](/docs/concepts/policy/resource-quotas/)
  feature can be configured to limit the total amount of
  resources that can be consumed. If used in conjunction with namespaces, it can
  prevent one team from hogging all the resources.

#### Using hostPort

When you bind a pod to a `hostPort` there are a limited number of places that
the pod can be scheduled. In most cases, `hostPort` is unnecessary; try using a
service object to expose your pod. If you do require `hostPort` then you can
only schedule as many pods as there are nodes in your container cluster.

### My pod stays in ContainerCreating

Starting with Kubernetes v1.21, the state of a pod that has been assigned to a node but whose
containers have not started is reported as `ContainerCreating`; `Waiting` is no longer used
for this case. If a pod is stuck in the `ContainerCreating` state, then it has been scheduled to a
worker node, but it can't run on that machine. Again, the information from
`kubectl describe ...` should be informative. The most common cause of
`ContainerCreating` pods is a failure to pull the image. There are three things to check:

* Make sure that you have the name of the image correct.
* Have you pushed the image to the repository?
* Run a manual `docker pull <image>` on your machine to see if the image can be
  pulled.

### My pod is crashing or otherwise unhealthy

Once your pod has been scheduled, the methods described in [Debug Running Pods](
/docs/tasks/debug-application-cluster/debug-running-pod/) are available for debugging.


## Debugging ReplicationControllers

ReplicationControllers are fairly straightforward. They can either create pods
or they can't. If they can't create pods, then please refer to the
[instructions above](#debugging-pods) to debug your pods.

You can also use `kubectl describe rc ${CONTROLLER_NAME}` to inspect events
related to the replication controller.



````

## Item 155b75e5c7

### Existing text (from `reference/kubectl/overview.md`)

```markdown
The kubectl command line tool lets you control Kubernetes clusters.
For configuration, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other [kubeconfig](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)
files by setting the KUBECONFIG environment variable or by setting the
[`--kubeconfig`](/docs/concepts/configuration/organize-cluster-access-kubeconfig/) flag.
```

### New page

````markdown
---
title: Organizing Cluster Access Using kubeconfig Files
content_type: concept
weight: 60
---

<!-- overview -->

Use kubeconfig files to organize information about clusters, users, namespaces, and
authentication mechanisms. The `kubectl` command-line tool uses kubeconfig files to
find the information it needs to choose a cluster and communicate with the API server
of a cluster.

{{< note >}}
A file that is used to configure access to clusters is called
a *kubeconfig file*. This is a generic way of referring to configuration files.
It does not mean that there is a file named `kubeconfig`.
{{< /note >}}

Starting with Kubernetes v1.21, `kubectl` looks for a file named `config` in the `$HOME/.config/kube` directory by default.
The `$HOME/.kube` directory is no longer searched.
You can specify other kubeconfig files by setting the `KUBECONFIG` environment
variable or by setting the
[`--kubeconfig`](/docs/reference/generated/kubectl/kubectl/) flag.

For step-by-step instructions on creating and specifying kubeconfig files, see
[Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters).




<!-- body -->

## Supporting multiple clusters, users, and authentication mechanisms

Suppose you have several clusters, and your users and components authenticate
in a variety of ways. For example:

- A running kubelet might authenticate using certificates.
- A user might authenticate using tokens.
- Administrators might have sets of certificates that they provide to individual users.

With kubeconfig files, you can organize your clusters, users, and namespaces.
You can also define contexts to quickly and easily switch between
clusters and namespaces.

## Context

A *context* element in a kubeconfig file is used to group access parameters
under a convenient name. Each context has three parameters: cluster, namespace, and user.
By default, the `kubectl` command-line tool uses parameters from
the *current context* to communicate with the cluster. 

To choose the current context:
```
kubectl config use-context
```

## The KUBECONFIG environment variable

The `KUBECONFIG` environment variable holds a list of kubeconfig files.
For Linux and Mac, the list is colon-delimited. For Windows, the list
is semicolon-delimited. The `KUBECONFIG` environment variable is not
required. If the `KUBECONFIG` environment variable doesn't exist,
`kubectl` uses the default kubeconfig file, `$HOME/.config/kube/config`.

If the `KUBECONFIG` environment variable does exist, `kubectl` uses
an effective configuration that is the result of merging the files
listed in the `KUBECONFIG` environment variable.

## Merging kubeconfig files

To see your configuration, enter this command:

```shell
kubectl config view
```

As described previously, the output might be from a single kubeconfig file,
or it might be the result of merging several kubeconfig files.

Here are the rules that `kubectl` uses when it merges kubeconfig files:

1. If the `--kubeconfig` flag is set, use only the specified file. Do not merge.
   Only one instance of this flag is allowed.

   Otherwise, if the `KUBECONFIG` environment variable is set, use it as a
   list of files that should be merged.
   Merge the files listed in the `KUBECONFIG` environment variable
   according to these rules:

   * Ignore empty filenames.
   * Produce errors for files with content that cannot be deserialized.
   * The first file to set a particular value or map key wins.
   * Never change the value or map key.
     Example: Preserve the context of the first file to set `current-context`.
     Example: If two files specify a `red-user`, use only values from the first file's `red-user`.
     Even if the second file has non-conflicting entries under `red-user`, discard them.

   For an example of setting the `KUBECONFIG` environment variable, see
   [Setting the KUBECONFIG environment variable](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/#set-the-kubeconfig-environment-variable).

   Otherwise, use the default kubeconfig file, `$HOME/.config/kube/config`, with no merging.

1. Determine the context to use based on the first hit in this chain:

    1. Use the `--context` command-line flag if it exists.
    1. Use the `current-context` from the merged kubeconfig files.

   An empty context is allowed at this point.

1. Determine the cluster and user. At this point, there might or might not be a context.
   Determine the cluster and user based on the first hit in this chain,
   which is run twice: once for user and once for cluster:

   1. Use a command-line flag if it exists: `--user` or `--cluster`.
   1. If the context is non-empty, take the user or cluster from the context.

   The user and cluster can be empty at this point.

1. Determine the actual cluster information to use. At this point, there might or
   might not be cluster information.
   Build each piece of the cluster information based on this chain; the first hit wins:

   1. Use command line flags if they exist: `--server`, `--certificate-authority`, `--insecure-skip-tls-verify`.
   1. If any cluster information attributes exist from the merged kubeconfig files, use them.
   1. If there is no server location, fail.

1. Determine the actual user information to use. Build user information using the same
   rules as cluster information, except allow only one authentication
   technique per user:

   1. Use command line flags if they exist: `--client-certificate`, `--client-key`, `--username`, `--password`, `--token`.
   1. Use the `user` fields from the merged kubeconfig files.
   1. If there are two conflicting techniques, fail.

1. For any information still missing, use default values and potentially
   prompt for authentication information.

## File references

File and path references in a kubeconfig file are relative to the location of the kubeconfig file.
File references on the command line are relative to the current working directory.
In `$HOME/.config/kube/config`, relative paths are stored relatively, and absolute paths
are stored absolutely.




## {{% heading "whatsnext" %}}


* [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
* [`kubectl config`](/docs/reference/generated/kubectl/kubectl-commands#config)





````

## Item 785c020ac7

### Existing text (from `concepts/configuration/overview.md`)

```markdown
- Use `kubectl apply -f <directory>`. This looks for Kubernetes configuration in all `.yaml`, `.yml`, and `.json` files in `<directory>` and passes it to `apply`.

- Use label selectors for `get` and `delete` operations instead of specific object names. See the sections on [label selectors](/docs/concepts/overview/working-with-objects/labels/#label-selectors) and [using labels effectively](/docs/concepts/cluster-administration/manage-deployment/#using-labels-effectively).

- Use `kubectl create deployment` and `kubectl expose` to quickly create single-container Deployments and Services. See [Use a Service to Access an Application in a Cluster](/docs/tasks/access-application-cluster/service-access-application-cluster/) for an example.
```

### New page

````markdown
---
title: Working with Manifest Directories
content_type: concept
weight: 30
---

<!-- overview -->
This page explains how to group manifests into directories and how `kubectl`
treats the files in them, so that a set of objects can be applied together.

<!-- body -->

## Grouping manifests

Instead of applying files one by one, you can place related manifests in a
directory and pass the directory to `kubectl`:

```shell
kubectl apply -f ./app-config/
```

The command reads each file in the directory and creates or changes the objects
that the files describe.

## Which files are read

`kubectl` reads files with the suffixes `.yaml`, `.json`, or `.toml` when you
pass a directory. Files with other suffixes are ignored. Keep this in mind when
you name files: a manifest called `service.txt` is skipped without a message.

A typical directory looks like this:

```
app-config/
  namespace.yaml
  service.yaml
  deployment.json
  limits.toml
```

## Mixed formats

A directory can contain files in different formats. Each file is parsed
according to its suffix, and a file with a syntax error stops the command with
a message that names the file and the line.

Use one format for all files in a project when you can. A single format makes
reviews easier and lets editors apply the same validation to every file.

## Multi-document files

A file can contain more than one object when the objects are separated by a
line with three dashes. All objects in the file are applied in the order in
which they appear.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-settings
data:
  LOG_LEVEL: info
---
apiVersion: v1
kind: Service
metadata:
  name: app
spec:
  selector:
    app: app
  ports:
  - port: 8080
```

## Recursion

To include subdirectories, add the `-R` option:

```shell
kubectl apply -R -f ./app-config/
```

Without this option only the files at the top level are read.

## Review before you apply

Two commands help you check a directory before you change the cluster:

```shell
kubectl diff -f ./app-config/
kubectl apply -f ./app-config/ --dry-run=server
```

The first command shows the difference between the files and the live objects.
The second validates the objects on the server without storing them.

## Delete what a directory created

To remove the objects that the files describe, use the same directory with
`delete`:

```shell
kubectl delete -f ./app-config/
```

This is convenient for test environments, where a whole application can be
created and removed with two commands.

## Store manifests in version control

Keep the manifest directories in a version control system. A reviewed change to
a file is then the only way a configuration reaches the cluster. Tag releases of
the directory so that you can return to a known good state:

```shell
git tag release-12
git checkout release-12
kubectl apply -f ./app-config/
```

## Naming conventions

Choose file names that state the kind of object and its purpose, such as
`deployment-web.yaml`. Avoid spaces in names, because they complicate shell
commands. Use lower-case letters and dashes for consistency.

## {{% heading "whatsnext" %}}

* Read [Configuration Best Practices](/docs/concepts/configuration/overview/)
* Read [Managing Resources](/docs/concepts/cluster-administration/manage-deployment/)
* Read about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/)

````

## Item 80fa65f46b

### Existing text (from `reference/setup-tools/kubeadm/implementation-details.md`)

```markdown
1. The default token created by `kubeadm init` will be used to validate temporary user during TLS bootstrap process; those users will
   be member of `system:bootstrappers:kubeadm:default-node-token` group
2. The token has a limited validity, default 24 hours (the interval may be changed with the `—token-ttl` flag)
3. Additional tokens can be created with the [`kubeadm token`](/docs/reference/setup-tools/kubeadm/kubeadm-token/) command, that provide as well other useful functions
   for token management
```

### New page

````markdown
---
reviewers:
- sig-cluster-lifecycle
title: Creating a cluster with kubeadm
content_type: task
weight: 30
---

<!-- overview -->

<img src="https://raw.githubusercontent.com/kubernetes/kubeadm/master/logos/stacked/color/kubeadm-stacked-color.png" align="right" width="150px">Creating a minimum viable Kubernetes cluster that conforms to best practices. In fact, you can use `kubeadm` to set up a cluster that will pass the [Kubernetes Conformance tests](https://kubernetes.io/blog/2017/10/software-conformance-certification).
`kubeadm` also supports other cluster
lifecycle functions, such as [bootstrap tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and cluster upgrades.

The `kubeadm` tool is good if you need:

- A simple way for you to try out Kubernetes, possibly for the first time.
- A way for existing users to automate setting up a cluster and test their application.
- A building block in other ecosystem and/or installer tools with a larger
  scope.

You can install and use `kubeadm` on various machines: your laptop, a set
of cloud servers, a Raspberry Pi, and more. Whether you're deploying into the
cloud or on-premises, you can integrate `kubeadm` into provisioning systems such
as Ansible or Terraform.



## {{% heading "prerequisites" %}}


To follow this guide, you need:

- One or more machines running a deb/rpm-compatible Linux OS; for example: Ubuntu or CentOS.
- 2 GiB or more of RAM per machine--any less leaves little room for your
   apps.
- At least 2 CPUs on the machine that you use as a control-plane node.
- Full network connectivity among all machines in the cluster. You can use either a
  public or a private network.


You also need to use a version of `kubeadm` that can deploy the version
of Kubernetes that you want to use in your new cluster.

[Kubernetes' version and version skew support policy](/docs/setup/release/version-skew-policy/#supported-versions) applies to `kubeadm` as well as to Kubernetes overall.
Check that policy to learn about what versions of Kubernetes and `kubeadm`
are supported. This page is written for Kubernetes {{< param "version" >}}.

The `kubeadm` tool's overall feature state is General Availability (GA). Some sub-features are
still under active development. The implementation of creating the cluster may change
slightly as the tool evolves, but the overall implementation should be pretty stable.

{{< note >}}
Any commands under `kubeadm alpha` are, by definition, supported on an alpha level.
{{< /note >}}



<!-- steps -->

## Objectives

* Install a single control-plane Kubernetes cluster
* Install a Pod network on the cluster so that your Pods can
  talk to each other

## Instructions

### Installing kubeadm on your hosts

See ["Installing kubeadm"](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).

{{< note >}}
If you have already installed kubeadm, run `apt-get update &&
apt-get upgrade` or `yum update` to get the latest version of kubeadm.

When you upgrade, the kubelet restarts every few seconds as it waits in a crashloop for
kubeadm to tell it what to do. This crashloop is expected and normal.
After you initialize your control-plane, the kubelet runs normally.
{{< /note >}}

### Initializing your control-plane node

The control-plane node is the machine where the control plane components run, including
{{< glossary_tooltip term_id="etcd" >}} (the cluster database) and the
{{< glossary_tooltip text="API Server" term_id="kube-apiserver" >}}
(which the {{< glossary_tooltip text="kubectl" term_id="kubectl" >}} command line tool
communicates with).

1. (Recommended) If you have plans to upgrade this single control-plane `kubeadm` cluster
to high availability you should specify the `--control-plane-endpoint` to set the shared endpoint
for all control-plane nodes. Such an endpoint can be either a DNS name or an IP address of a load-balancer.
1. Choose a Pod network add-on, and verify whether it requires any arguments to
be passed to `kubeadm init`. Depending on which
third-party provider you choose, you might need to set the `--pod-network-cidr` to
a provider-specific value. See [Installing a Pod network add-on](#pod-network).
1. (Optional) Since version 1.14, `kubeadm` tries to detect the container runtime on Linux
by using a list of well known domain socket paths. To use different container runtime or
if there are more than one installed on the provisioned node, specify the `--cri-socket`
argument to `kubeadm init`. See [Installing runtime](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).
1. (Optional) Unless otherwise specified, `kubeadm` uses the network interface associated
with the default gateway to set the advertise address for this particular control-plane node's API server.
To use a different network interface, specify the `--apiserver-advertise-address=<ip-address>` argument
to `kubeadm init`. To deploy an IPv6 Kubernetes cluster using IPv6 addressing, you
must specify an IPv6 address, for example `--apiserver-advertise-address=fd00::101`
1. (Optional) Run `kubeadm config images pull` prior to `kubeadm init` to verify
connectivity to the gcr.io container image registry.

To initialize the control-plane node run:

```bash
kubeadm init <args>
```

### Considerations about apiserver-advertise-address and ControlPlaneEndpoint

While `--apiserver-advertise-address` can be used to set the advertise address for this particular
control-plane node's API server, `--control-plane-endpoint` can be used to set the shared endpoint
for all control-plane nodes.

`--control-plane-endpoint` allows both IP addresses and DNS names that can map to IP addresses.
Please contact your network administrator to evaluate possible solutions with respect to such mapping.

Here is an example mapping:

```
192.168.0.102 cluster-endpoint
```

Where `192.168.0.102` is the IP address of this node and `cluster-endpoint` is a custom DNS name that maps to this IP.
This will allow you to pass `--control-plane-endpoint=cluster-endpoint` to `kubeadm init` and pass the same DNS name to
`kubeadm join`. Later you can modify `cluster-endpoint` to point to the address of your load-balancer in an
high availability scenario.

Turning a single control plane cluster created without `--control-plane-endpoint` into a highly available cluster
is not supported by kubeadm.

### More information

For more information about `kubeadm init` arguments, see the [kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm/).

To configure `kubeadm init` with a configuration file see [Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file).

To customize control plane components, including optional IPv6 assignment to liveness probe for control plane components and etcd server, provide extra arguments to each component as documented in [custom arguments](/docs/setup/production-environment/tools/kubeadm/control-plane-flags/).

To run `kubeadm init` again, you must first [tear down the cluster](#tear-down).

If you join a node with a different architecture to your cluster, make sure that your deployed DaemonSets
have container image support for this architecture.

`kubeadm init` first runs a series of prechecks to ensure that the machine
is ready to run Kubernetes. These prechecks expose warnings and exit on errors. `kubeadm init`
then downloads and installs the cluster control plane components. This may take several minutes.
After it finishes you should see:

```none
Your Kubernetes control-plane has initialized successfully!

To start using your cluster, you need to run the following as a regular user:

  mkdir -p $HOME/.kube
  sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
  sudo chown $(id -u):$(id -g) $HOME/.kube/config

You should now deploy a Pod network to the cluster.
Run "kubectl apply -f [podnetwork].yaml" with one of the options listed at:
  /docs/concepts/cluster-administration/addons/

You can now join any number of machines by running the following on each node
as root:

  kubeadm join <control-plane-host>:<control-plane-port> --token <token> --discovery-token-ca-cert-hash sha256:<hash>
```

To make kubectl work for your non-root user, run these commands, which are
also part of the `kubeadm init` output:

```bash
mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config
```

Alternatively, if you are the `root` user, you can run:

```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
```

Make a record of the `kubeadm join` command that `kubeadm init` outputs. You
need this command to [join nodes to your cluster](#join-nodes).

The token is used for mutual authentication between the control-plane node and the joining
nodes. The token included here is secret. Keep it safe, because anyone with this
token can add authenticated nodes to your cluster. These tokens can be listed,
created, and deleted with the `kubeadm token` command. See the
[kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm-token/).

### Installing a Pod network add-on {#pod-network}

{{< caution >}}
This section contains important information about networking setup and
deployment order.
Read all of this advice carefully before proceeding.

**You must deploy a
{{< glossary_tooltip text="Container Network Interface" term_id="cni" >}}
(CNI) based Pod network add-on so that your Pods can communicate with each other.
Cluster DNS (CoreDNS) will not start up before a network is installed.**

- Take care that your Pod network must not overlap with any of the host
  networks: you are likely to see problems if there is any overlap.
  (If you find a collision between your network plugin's preferred Pod
  network and some of your host networks, you should think of a suitable
  CIDR block to use instead, then use that during `kubeadm init` with
  `--pod-network-cidr` and as a replacement in your network plugin's YAML).

- By default, `kubeadm` sets up your cluster to use and enforce use of
  [RBAC](/docs/reference/access-authn-authz/rbac/) (role based access
  control).
  Make sure that your Pod network plugin supports RBAC, and so do any manifests
  that you use to deploy it.

- If you want to use IPv6--either dual-stack, or single-stack IPv6 only
  networking--for your cluster, make sure that your Pod network plugin
  supports IPv6.
  IPv6 support was added to CNI in [v0.6.0](https://github.com/containernetworking/cni/releases/tag/v0.6.0).

{{< /caution >}}

{{< note >}}
Currently Calico is the only CNI plugin that the kubeadm project performs e2e tests against.
If you find an issue related to a CNI plugin you should log a ticket in its respective issue
tracker instead of the kubeadm or kubernetes issue trackers.
{{< /note >}}

Several external projects provide Kubernetes Pod networks using CNI, some of which also
support [Network Policy](/docs/concepts/services-networking/network-policies/).

See a list of add-ons that implement the
[Kubernetes networking model](/docs/concepts/cluster-administration/networking/#how-to-implement-the-kubernetes-networking-model).

You can install a Pod network add-on with the following command on the
control-plane node or a node that has the kubeconfig credentials:

```bash
kubectl apply -f <add-on.yaml>
```

You can install only one Pod network per cluster.

Once a Pod network has been installed, you can confirm that it is working by
checking that the CoreDNS Pod is `Running` in the output of `kubectl get pods --all-namespaces`.
And once the CoreDNS Pod is up and running, you can continue by joining your nodes.

If your network is not working or CoreDNS is not in the `Running` state, check out the
[troubleshooting guide](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/)
for `kubeadm`.

### Control plane node isolation

By default, your cluster will not schedule Pods on the control-plane node for security
reasons. If you want to be able to schedule Pods on the control-plane node, for example for a
single-machine Kubernetes cluster for development, run:

```bash
kubectl taint nodes --all node-role.kubernetes.io/master-
```

With output looking something like:

```
node "test-01" untainted
taint "node-role.kubernetes.io/master:" not found
taint "node-role.kubernetes.io/master:" not found
```

This will remove the `node-role.kubernetes.io/master` taint from any nodes that
have it, including the control-plane node, meaning that the scheduler will then be able
to schedule Pods everywhere.

### Joining your nodes {#join-nodes}

The nodes are where your workloads (containers and Pods, etc) run. To add new nodes to your cluster do the following for each machine:

* SSH to the machine
* Become root (e.g. `sudo su -`)
* Run the command that was output by `kubeadm init`. For example:

```bash
kubeadm join --token <token> <control-plane-host>:<control-plane-port> --discovery-token-ca-cert-hash sha256:<hash>
```

If you do not have the token, you can get it by running the following command on the control-plane node:

```bash
kubeadm token list
```

The output is similar to this:

```console
TOKEN                    TTL  EXPIRES              USAGES           DESCRIPTION            EXTRA GROUPS
8ewj1p.9r9hcjoqgajrj4gi  23h  2018-06-12T02:51:28Z authentication,  The default bootstrap  system:
                                                   signing          token generated by     bootstrappers:
                                                                    'kubeadm init'.        kubeadm:
                                                                                           default-node-token
```

By default, tokens expire after 8 hours. Starting with Kubernetes v1.21, the default token
lifetime is 8 hours; the earlier default of 24 hours is no longer used. If you are joining a node to the cluster after the current token has expired,
you can create a new token by running the following command on the control-plane node:

```bash
kubeadm token create
```

The output is similar to this:

```console
5didvk.d09sbcov8ph2amjw
```

If you don't have the value of `--discovery-token-ca-cert-hash`, you can get it by running the following command chain on the control-plane node:

```bash
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | \
   openssl dgst -sha256 -hex | sed 's/^.* //'
```

The output is similar to:

```console
8cb2de97839780a412b93877f8507ad6c94f73add17d5d7058e91741c9d5ec78
```

{{< note >}}
To specify an IPv6 tuple for `<control-plane-host>:<control-plane-port>`, IPv6 address must be enclosed in square brackets, for example: `[fd00::101]:2073`.
{{< /note >}}

The output should look something like:

```
[preflight] Running pre-flight checks

... (log output of join workflow) ...

Node join complete:
* Certificate signing request sent to control-plane and response
  received.
* Kubelet informed of new secure connection details.

Run 'kubectl get nodes' on control-plane to see this machine join.
```

A few seconds later, you should notice this node in the output from `kubectl get
nodes` when run on the control-plane node.

### (Optional) Controlling your cluster from machines other than the control-plane node

In order to get a kubectl on some other computer (e.g. laptop) to talk to your
cluster, you need to copy the administrator kubeconfig file from your control-plane node
to your workstation like this:

```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf get nodes
```

{{< note >}}
The example above assumes SSH access is enabled for root. If that is not the
case, you can copy the `admin.conf` file to be accessible by some other user
and `scp` using that other user instead.

The `admin.conf` file gives the user _superuser_ privileges over the cluster.
This file should be used sparingly. For normal users, it's recommended to
generate an unique credential to which you grant privileges. You can do
this with the `kubeadm alpha kubeconfig user --client-name <CN>`
command. That command will print out a KubeConfig file to STDOUT which you
should save to a file and distribute to your user. After that, grant
privileges by using `kubectl create (cluster)rolebinding`.
{{< /note >}}

### (Optional) Proxying API Server to localhost

If you want to connect to the API Server from outside the cluster you can use
`kubectl proxy`:

```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf proxy
```

You can now access the API Server locally at `http://localhost:8001/api/v1`

## Clean up {#tear-down}

If you used disposable servers for your cluster, for testing, you can
switch those off and do no further clean up. You can use
`kubectl config delete-cluster` to delete your local references to the
cluster.

However, if you want to deprovision your cluster more cleanly, you should
first [drain the node](/docs/reference/generated/kubectl/kubectl-commands#drain)
and make sure that the node is empty, then deconfigure the node.

### Remove the node

Talking to the control-plane node with the appropriate credentials, run:

```bash
kubectl drain <node name> --delete-local-data --force --ignore-daemonsets
```

Before removing the node, reset the state installed by `kubeadm`:

```bash
kubeadm reset
```

The reset process does not reset or clean up iptables rules or IPVS tables. If you wish to reset iptables, you must do so manually:

```bash
iptables -F && iptables -t nat -F && iptables -t mangle -F && iptables -X
```

If you want to reset the IPVS tables, you must run the following command:

```bash
ipvsadm -C
```

Now remove the node:
```bash
kubectl delete node <node name>
```

If you wish to start over simply run `kubeadm init` or `kubeadm join` with the
appropriate arguments.

### Clean up the control plane

You can use `kubeadm reset` on the control plane host to trigger a best-effort
clean up.

See the [`kubeadm reset`](/docs/reference/setup-tools/kubeadm/kubeadm-reset/)
reference documentation for more information about this subcommand and its
options.



<!-- discussion -->

## What's next {#whats-next}

* Verify that your cluster is running properly with [Sonobuoy](https://github.com/heptio/sonobuoy)
* <a id="lifecycle" />See [Upgrading kubeadm clusters](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/)
  for details about upgrading your cluster using `kubeadm`.
* Learn about advanced `kubeadm` usage in the [kubeadm reference documentation](/docs/reference/setup-tools/kubeadm/kubeadm)
* Learn more about Kubernetes [concepts](/docs/concepts/) and [`kubectl`](/docs/reference/kubectl/overview/).
* See the [Cluster Networking](/docs/concepts/cluster-administration/networking/) page for a bigger list
  of Pod network add-ons.
* <a id="other-addons" />See the [list of add-ons](/docs/concepts/cluster-administration/addons/) to
  explore other add-ons, including tools for logging, monitoring, network policy, visualization &amp;
  control of your Kubernetes cluster.
* Configure how your cluster handles logs for cluster events and from
  applications running in Pods.
  See [Logging Architecture](/docs/concepts/cluster-administration/logging/) for
  an overview of what is involved.

### Feedback {#feedback}

* For bugs, visit the [kubeadm GitHub issue tracker](https://github.com/kubernetes/kubeadm/issues)
* For support, visit the
  [#kubeadm](https://kubernetes.slack.com/messages/kubeadm/) Slack channel
* General SIG Cluster Lifecycle development Slack channel:
  [#sig-cluster-lifecycle](https://kubernetes.slack.com/messages/sig-cluster-lifecycle/)
* SIG Cluster Lifecycle [SIG information](https://github.com/kubernetes/community/tree/master/sig-cluster-lifecycle#readme)
* SIG Cluster Lifecycle mailing list:
  [kubernetes-sig-cluster-lifecycle](https://groups.google.com/forum/#!forum/kubernetes-sig-cluster-lifecycle)

## Version skew policy {#version-skew-policy}

The `kubeadm` tool of version v{{< skew latestVersion >}} may deploy clusters with a control plane of version v{{< skew latestVersion >}} or v{{< skew prevMinorVersion >}}.
`kubeadm` v{{< skew latestVersion >}} can also upgrade an existing kubeadm-created cluster of version v{{< skew prevMinorVersion >}}.

Due to that we can't see into the future, kubeadm CLI v{{< skew latestVersion >}} may or may not be able to deploy v{{< skew nextMinorVersion >}} clusters.

These resources provide more information on supported version skew between kubelets and the control plane, and other Kubernetes components:

* Kubernetes [version and version-skew policy](/docs/setup/release/version-skew-policy/)
* Kubeadm-specific [installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-kubeadm-kubelet-and-kubectl)

## Limitations {#limitations}

### Cluster resilience {#resilience}

The cluster created here has a single control-plane node, with a single etcd database
running on it. This means that if the control-plane node fails, your cluster may lose
data and may need to be recreated from scratch.

Workarounds:

* Regularly [back up etcd](https://coreos.com/etcd/docs/latest/admin_guide.html). The
  etcd data directory configured by kubeadm is at `/var/lib/etcd` on the control-plane node.

* Use multiple control-plane nodes. You can read
  [Options for Highly Available topology](/docs/setup/production-environment/tools/kubeadm/ha-topology/) to pick a cluster
  topology that provides [high-availability](/docs/setup/production-environment/tools/kubeadm/high-availability/).

### Platform compatibility {#multi-platform}

kubeadm deb/rpm packages and binaries are built for amd64, arm (32-bit), arm64, ppc64le, and s390x
following the [multi-platform
proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/multi-platform.md).

Multiplatform container images for the control plane and addons are also supported since v1.12.

Only some of the network providers offer solutions for all platforms. Please consult the list of
network providers above or the documentation from each provider to figure out whether the provider
supports your chosen platform.

## Troubleshooting {#troubleshooting}

If you are running into difficulties with kubeadm, please consult our [troubleshooting docs](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/).

````

## Item 1df784b155

### Existing text (from `concepts/workloads/controllers/deployment.md`)

```markdown
* A Deployment named `nginx-deployment` is created, indicated by the `.metadata.name` field.
* The Deployment creates three replicated Pods, indicated by the `.spec.replicas` field.
* The `.spec.selector` field defines how the Deployment finds which Pods to manage.
  In this case, you simply select a label that is defined in the Pod template (`app: nginx`).
  However, more sophisticated selection rules are possible,
  as long as the Pod template itself satisfies the rule.

  Note:
  The `.spec.selector.matchLabels` field is a map of {key,value} pairs.
  A single {key,value} in the `matchLabels` map is equivalent to an element of `matchExpressions`,
  whose key field is "key" the operator is "In", and the values array contains only "value".
  All of the requirements, from both `matchLabels` and `matchExpressions`, must be satisfied in order to match.

* The `template` field contains the following sub-fields:
  * The Pods are labeled `app: nginx`using the `.metadata.labels` field.
  * The Pod template's specification, or `.template.spec` field, indicates that
  the Pods run one container, `nginx`, which runs the `nginx`
  [Docker Hub](https://hub.docker.com/) image at version 1.14.2.
  * Create one container and name it `nginx` using the `.spec.template.spec.containers[0].name` field.
```

### New page

````markdown
---
title: Inspecting the Container Image of a Running Deployment
content_type: task
weight: 25
---

<!-- overview -->
This page shows how to find out which container images a Deployment runs, how to compare them
with the images you intended to run, and how to change an image safely. The examples use the nginx
Deployment from [Run a Stateless Application Using a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/),
which runs the `nginx:1.14.2` image.

## {{% heading "objectives" %}}

* Read the image of a Deployment in several ways.
* Check which image each Pod actually runs.
* Change an image and watch the rollout.

## {{% heading "prerequisites" %}}

* A running cluster and a configured `kubectl`.
* The nginx Deployment from the tutorial above, created from its YAML file.

<!-- lessoncontent -->

## Reading the image from the Deployment

The image is part of the Pod template. Print it with a JSONPath expression:

```shell
kubectl get deployment nginx-deployment -o jsonpath='{.spec.template.spec.containers[*].image}'
```

For the example Deployment the output is a single image reference. If a Pod template has several
containers, the command prints one reference per container, separated by spaces.

The `describe` command shows the same information in a readable layout:

```shell
kubectl describe deployment nginx-deployment | grep Image
```

## Reading the image from running Pods

The Deployment describes the desired state. To see what each Pod really uses, query the Pods by label:

```shell
kubectl get pods -l app=nginx -o custom-columns='NAME:.metadata.name,IMAGE:.spec.containers[*].image'
```

During a rollout the list can show two different images for a short time, because old and new Pods
exist side by side. Once the rollout finishes, all Pods show the same image.

## Image digests

A tag such as `1.14.2` can be re-pushed by the registry owner, so two Pods that use the same tag can
in rare cases run different content. To see the immutable digest that each container resolved to,
read the container status:

```shell
kubectl get pods -l app=nginx -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.status.containerStatuses[0].imageID}{"\n"}{end}'
```

If you need reproducible deployments, you can reference the image by digest in the Pod template
instead of by tag.

## Changing the image

To change the image of a running Deployment without editing a file, use `set image`:

```shell
kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1
```

The part before the equals sign is the container name from the Pod template, and the part after it is
the full image reference. Watch the rollout with:

```shell
kubectl rollout status deployment/nginx-deployment
```

If the rollout stalls, for example because the image reference is wrong, undo it:

```shell
kubectl rollout undo deployment/nginx-deployment
```

## Image pull policy

The `imagePullPolicy` field controls when the kubelet pulls the image. When a tag other than `latest`
is used, the default is `IfNotPresent`, which means that a node reuses a copy of the image that it
already has. Set the policy to `Always` if you want every Pod start to check the registry.

## Troubleshooting

* `ErrImagePull` or `ImagePullBackOff` in the Pod status indicates that the node could not fetch the
  image. Check the spelling of the reference and the registry credentials.
* If the Pods start but run an unexpected version, compare the digest values described above.
* If a change does not trigger a rollout, verify that you edited the Pod template, because changes to
  other parts of the Deployment do not restart Pods.

## {{% heading "cleanup" %}}

```shell
kubectl delete deployment nginx-deployment
```

## {{% heading "whatsnext" %}}

* [Run a Stateless Application Using a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/)
* [Deployments](/docs/concepts/workloads/controllers/deployment/)

````

## Item 1132727fb1

### Existing text (from `setup/production-environment/tools/kubeadm/kubelet-integration.md`)

```markdown
- The path to the DNS resolution file, as specified by the `--resolv-conf` kubelet
  configuration flag, may differ among operating systems, or depending on whether you are using
  `systemd-resolved`. If this path is wrong, DNS resolution will fail on the Node whose kubelet
  is configured incorrectly.

- The Node API object `.metadata.name` is set to the machine's hostname by default,
  unless you are using a cloud provider. You can use the `--hostname-override` flag to override the
  default behavior if you need to specify a Node name different from the machine's hostname.

- Currently, the kubelet cannot automatically detect the cgroup driver used by the CRI runtime,
  but the value of `--cgroup-driver` must match the cgroup driver used by the CRI runtime to ensure
  the health of the kubelet.

- Depending on the CRI runtime your cluster uses, you may need to specify different flags to the kubelet.
  For instance, when using Docker, you need to specify flags such as `--network-plugin=cni`, but if you
  are using an external runtime, you need to specify `--container-runtime=remote` and specify the CRI
  endpoint using the `--container-runtime-endpoint=<path>`.
```

### New page

````markdown
---
title: Node Naming and Kubelet Credentials
content_type: concept
weight: 93
---

<!-- overview -->
Authorization decisions for a kubelet depend on the name of the node it represents. This page explains how that name is determined, how it relates to the kubelet's credentials, and what administrators should verify when they operate a fleet of nodes.

<!-- body -->
## The node name and the kubelet identity

Each kubelet authenticates to the API server with a client certificate. The certificate subject carries the user name `system:node:<nodeName>` and the group `system:nodes`. The Node authorizer then grants access only to objects related to that specific node.

Because the identity is built from the node name, the name used when the kubelet registers its `Node` object has to be identical to the name embedded in the certificate.

## How the name is determined

By default, the kubelet uses the host name reported by the operating system. The node host name can be overridden via the kubelet `--node-name` flag. The value given to this flag is used as the registered name of the node, in the `Node` object, and in the identity the kubelet presents to the API server.

For example, a kubelet started on a machine whose host name is `ip-10-0-3-17` can register as `worker-a` by passing `--node-name=worker-a`:

```shell
kubelet --node-name=worker-a --kubeconfig=/etc/kubernetes/kubelet.conf
```

The name you choose should be unique in the cluster and should follow DNS subdomain naming rules: lowercase letters, digits, `-` and `.`.

## Configuring the flag persistently

For hosts managed by systemd, place the flag in a drop-in file so that it survives package upgrades of the main unit:

```ini
# /etc/systemd/system/kubelet.service.d/20-node-name.conf
[Service]
Environment="KUBELET_EXTRA_ARGS=--node-name=worker-a"
```

Reload systemd and restart the kubelet to apply it:

```shell
sudo systemctl daemon-reload
sudo systemctl restart kubelet
```

## Consistency checks

Administrators should periodically confirm that the names in use are consistent across the following places:

| Location | What to compare |
|----------|-----------------|
| `kubectl get nodes` | The `NAME` column |
| Client certificate subject | `CN=system:node:<nodeName>` |
| Pod `spec.nodeName` | The node a Pod is bound to |
| Node lease objects | The lease name in `kube-node-lease` |

A mismatch in any of these typically results in `Forbidden` responses from the API server, because the Node authorizer cannot relate the requested objects to the identity that made the request.

## Cloud providers

When a cloud provider integration is enabled, the provider can supply the node name from its own metadata. In that situation the provider's value is the one that is registered, and the local host name is not consulted. Review your provider documentation to learn how the names are derived before you build RBAC policies or automation around them.

## Admission and restriction

The `NodeRestriction` admission plugin limits what a kubelet can modify. With it enabled, a kubelet can only modify its own `Node` object and Pods bound to itself. The plugin identifies "itself" using the same `system:node:<nodeName>` user name. For this reason, keep the name given to `--node-name` stable for the life of the node.

## Troubleshooting

Common symptoms of naming problems include:

- The kubelet logs `node "<name>" not found` repeatedly.
- A second `Node` object appears after a machine is cloned or reimaged.
- Pods remain `Pending` even though the node appears to be healthy.
- Audit events show a kubelet user whose name differs from the registered `Node`.

To investigate, compare the audit user name with the `Node` object name, and then check the kubelet command line or its configuration drop-ins for the `--node-name` flag.

```shell
ps -o args= -C kubelet | tr ' ' '\n' | grep -e '--node-name'
```

If the value is missing, the kubelet is using the host name of the machine.

## {{% heading "whatsnext" %}}

* Read about [Node authorization](/docs/reference/access-authn-authz/node/).
* Learn about [kubelet TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).
* See the [kubelet options reference](/docs/reference/command-line-tools-reference/kubelet/).

````

## Item 66f0b573cc

### Existing text (from `tasks/service-catalog/install-service-catalog-using-helm.md`)

```markdown
* Understand the key concepts of [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/).
* Service Catalog requires a Kubernetes cluster running version 1.7 or higher.
* You must have a Kubernetes cluster with cluster DNS enabled.
    * If you are using a cloud-based Kubernetes cluster or Minikube, you may already have cluster DNS enabled.
    * If you are using `hack/local-up-cluster.sh`, ensure that the `KUBE_ENABLE_CLUSTER_DNS` environment variable is set, then run the install script.
* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) v1.7 or higher. Make sure it is configured to connect to the Kubernetes cluster.
* Install [Helm](https://helm.sh/) v2.7.0 or newer.
    * Follow the [Helm install instructions](https://helm.sh/docs/intro/install/).
    * If you already have an appropriate version of Helm installed, execute `helm init` to install Tiller, the server-side component of Helm.
```

### New page

````markdown
---
title: Verify and Troubleshoot a Service Catalog Installation
content_type: task
weight: 40
---

<!-- overview -->
This page shows how to check that a Service Catalog installation is healthy,
how to inspect the components it deploys, and how to collect the information
you need when something does not work.

## {{% heading "prerequisites" %}}

* A cluster where Service Catalog is already installed, either with
  [Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/) or
  with the [`sc` tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/).
* `kubectl` configured to connect to that cluster. As described on the
  installation pages, `kubectl` v1.7 or higher is required.
* Permission to read objects in the namespace where Service Catalog runs
  (the examples use `catalog`).

<!-- steps -->

## Check the Service Catalog components

Service Catalog consists of an API server and a controller manager. Both run
as Deployments. List them to see whether they are ready:

```shell
kubectl get deployments --namespace catalog
```

Each Deployment should report all of its replicas as available. If a Deployment
is not ready, look at its Pods:

```shell
kubectl get pods --namespace catalog
kubectl describe pod <pod-name> --namespace catalog
```

## Check the aggregated API

The Service Catalog API server is registered with the Kubernetes API
aggregation layer. You can confirm the registration by listing the APIService
objects:

```shell
kubectl get apiservices | grep servicecatalog
```

The entry for `v1beta1.servicecatalog.k8s.io` should show `True` in the
`AVAILABLE` column. A value of `False` usually means that the aggregator cannot
reach the Service Catalog API server, for example because of a network policy
or a certificate problem.

To see the reason, describe the object:

```shell
kubectl describe apiservice v1beta1.servicecatalog.k8s.io
```

## List the resources that Service Catalog adds

Once the API is available, you can query its resource types:

```shell
kubectl api-resources --api-group=servicecatalog.k8s.io
```

The output includes ClusterServiceBroker, ClusterServiceClass,
ClusterServicePlan, ServiceInstance and ServiceBinding. If the command returns
an error, the aggregated API is not working and you should return to the
previous section.

## Register a broker and wait for its catalog

A broker is registered with a ClusterServiceBroker object. After you create it,
the controller fetches the catalog of the broker and creates a
ClusterServiceClass for every service the broker offers.

```shell
kubectl get clusterservicebrokers
kubectl get clusterserviceclasses
```

The broker object has a `Ready` condition. If it stays `False`, read the
message in its status:

```shell
kubectl get clusterservicebroker <broker-name> -o yaml
```

Typical reasons are a wrong URL, a failed TLS handshake with the broker, or
missing credentials.

## Inspect instances and bindings

A ServiceInstance is provisioned asynchronously. Its `status.conditions` list
shows the current step. Use the following command to watch it:

```shell
kubectl get serviceinstances --namespace <namespace> --watch
```

After an instance is ready, create a ServiceBinding. The controller stores the
credentials returned by the broker in a Secret whose name is set by
`.spec.secretName` of the binding.

## Collect logs

Logs of the two components are the main source of information:

```shell
kubectl logs deployment/catalog-catalog-apiserver --namespace catalog --all-containers
kubectl logs deployment/catalog-catalog-controller-manager --namespace catalog
```

The names depend on the release name that you chose at install time.

## Common problems

* **The APIService is not available.** Check that the Service in front of the
  API server has endpoints and that the Pods are running.
* **The broker is not ready.** Check the URL and the credentials in the
  ClusterServiceBroker spec, and test that the Pods of the controller manager
  can reach the broker.
* **A binding stays unready.** Read the events of the binding with
  `kubectl describe servicebinding` for the error returned by the broker.

## {{% heading "whatsnext" %}}

* Read about [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/)
* Learn how to [install Service Catalog using Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/)
* Learn how to [install Service Catalog using the sc tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/)

````

## Item 43c2439e25

### Existing text (from `concepts/policy/pid-limiting.md`)

```markdown
Kubernetes allows you to reserve a number of process IDs for the system use. To
configure the reservation, use the parameter `pid=<number>` in the
`--system-reserved` and `--kube-reserved` command line options to the kubelet.
The value you specified declares that the specified number of process IDs will
be reserved for the system as a whole and for Kubernetes system daemons
respectively.
```

### New page

````markdown
---
title: Resource Reservations and Eviction Thresholds on Nodes
content_type: concept
weight: 60
---

<!-- overview -->

This page describes how the kubelet combines resource reservations with eviction
thresholds to decide how much of a Node's capacity is available to Pods, and gives
a worked example you can adapt for your own Nodes.

<!-- body -->

## Node capacity and allocatable resources

Every Node reports two sets of numbers in its status:

* `capacity`: the total resources of the machine.
* `allocatable`: the part of that capacity that the scheduler may hand out to Pods.

The kubelet computes allocatable resources like this:

```
allocatable = capacity - system-reserved - kube-reserved - eviction-threshold
```

The `--system-reserved` option sets aside resources for operating system daemons
such as `sshd` and `udev`. The `--kube-reserved` option sets aside resources for
Kubernetes system daemons such as the kubelet and the container runtime. The
eviction threshold is the amount of memory the kubelet keeps free so that it can
act before the Node runs out.

## Eviction thresholds count against allocatable memory

Hard eviction thresholds are subtracted from allocatable memory, even though they
are not a reservation in the strict sense. If you set a hard threshold such as
`memory.available<500Mi`, the scheduler sees 500Mi less memory on the Node than
the machine reports. Soft thresholds are not subtracted, because the kubelet only
acts on them after a grace period.

This is useful to know when you compare `capacity` and `allocatable` on a Node
and find that the difference is larger than your reservations alone.

## Worked example

Consider a Node with these properties:

| Resource | Capacity |
|----------|----------|
| CPU | 8 cores |
| Memory | 32Gi |
| Ephemeral storage | 100Gi |

The kubelet is started with these settings in its configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
systemReserved:
  cpu: 500m
  memory: 1Gi
kubeReserved:
  cpu: 500m
  memory: 2Gi
evictionHard:
  memory.available: "500Mi"
```

The allocatable memory is then 32Gi - 1Gi - 2Gi - 500Mi, which is about 28.5Gi. The
allocatable CPU is 8 - 0.5 - 0.5, which is 7 cores. You can check the result:

```shell
kubectl get node my-node -o jsonpath='{.status.allocatable}'
```

## Enforcing the reservations

By default, the kubelet only subtracts reservations when it reports allocatable
resources. It does not stop system daemons from using more than they reserved.
To enforce a reservation with cgroups, add the matching entries to the
`enforceNodeAllocatable` list:

```yaml
enforceNodeAllocatable:
- pods
- system-reserved
- kube-reserved
```

If you enforce `system-reserved` or `kube-reserved`, the kubelet also needs the
names of the cgroups to constrain, set with `systemReservedCgroup` and
`kubeReservedCgroup`. The kubelet does not create these cgroups. Create them before
you start the kubelet, otherwise it fails to start.

## Reserving process IDs

Reservations apply to more than CPU and memory. You can reserve process IDs by
adding a `pid` key to the reservation values, for example `pid=1000`. This keeps
a number of process IDs free for system daemons so that a runaway workload cannot
exhaust them. See [Process ID Limits And Reservations](/docs/concepts/policy/pid-limiting/)
for the details.

## Practical guidance

* Start with small reservations and watch the actual usage of system daemons on a
  representative Node before you raise them.
* Keep reservations the same on Nodes of the same size, so that the scheduler sees
  predictable allocatable values.
* Remember that a change to reservations takes effect only after the kubelet restarts.
* Avoid enforcing reservations on cgroups until you have measured the daemons, as an
  undersized cgroup can cause the daemon inside it to be killed.

## {{% heading "whatsnext" %}}

* Read [Reserve Compute Resources for System Daemons](/docs/tasks/administer-cluster/reserve-compute-resources/)
* Read [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/)
* Read [Process ID Limits And Reservations](/docs/concepts/policy/pid-limiting/)

````

## Item 1f3b5f61b5

### Existing text (from `concepts/storage/persistent-volumes.md`)

```markdown
PVCs don't necessarily have to request a class. A PVC with its `storageClassName` set
equal to `""` is always interpreted to be requesting a PV with no class, so it
can only be bound to PVs with no class (no annotation or one set equal to
`""`). A PVC with no `storageClassName` is not quite the same and is treated differently
by the cluster, depending on whether the
[`DefaultStorageClass` admission plugin](/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass)
is turned on.
```

### New page

````markdown
---
title: Choosing and Managing Default StorageClasses
content_type: concept
weight: 55
---

<!-- overview -->

This page covers practical details about how a cluster decides which
StorageClass a PersistentVolumeClaim receives, and how to audit and maintain
that choice over time. It adds operational guidance to
[Dynamic Volume Provisioning](/docs/concepts/storage/dynamic-provisioning/)
and [Persistent Volumes](/docs/concepts/storage/persistent-volumes/).

<!-- body -->

## How a claim gets its class

When you create a PersistentVolumeClaim, three cases are possible:

* The claim sets `storageClassName` to a named class. That class is used.
* The claim sets `storageClassName` to `""`. The claim asks for a volume
  with no class, and dynamic provisioning is skipped.
* The claim omits `storageClassName`. The cluster fills in the class that is
  marked as the default, if one exists.

The `DefaultStorageClass` admission controller must be enabled for the third
case to work. This page assumes that it is enabled on your API server.

## Mark a class as the default

A StorageClass becomes the default through an annotation:

```shell
kubectl patch storageclass standard \
  -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
```

To remove the mark, set the annotation to `"false"`:

```shell
kubectl patch storageclass standard \
  -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'
```

## List the classes in a cluster

```shell
kubectl get storageclass
```

The default class is shown with `(default)` after its name. Use this command
before and after any change to confirm the result.

## Avoid more than one default

If two classes carry the default annotation, the admission controller rejects
claims that omit `storageClassName`, because it cannot choose between them.
The error message looks similar to this:

```
Internal error occurred: 2 default StorageClasses were found
```

To recover, remove the annotation from every class except the one you want.
Claims that already have a class are not affected.

## Existing claims are not rewritten

Setting or changing the default class only affects claims created afterward.
A claim that was created without a class while no default existed stays
unclassed until it is bound or deleted. If your goal is to move an existing
workload to a different class, create a claim with the target class and copy
the data, for example with a Job that mounts both volumes.

## Audit the claims in a namespace

The following command lists each claim together with the class it ended up
with:

```shell
kubectl get pvc -n <namespace> \
  -o custom-columns=NAME:.metadata.name,CLASS:.spec.storageClassName,STATUS:.status.phase
```

A claim with an empty `CLASS` column was created with the empty-string class
or before a default existed. Review those claims first when you investigate
Pending volumes.

## Per-class settings that affect defaults

Two StorageClass fields matter when a class acts as the default:

* `reclaimPolicy` controls what happens to the volume after the claim is
  deleted. The value is `Delete` unless you set `Retain`.
* `volumeBindingMode` can be set to `WaitForFirstConsumer` so that a volume is
  created in the zone of the node chosen for the Pod. This avoids
  provisioning a volume in a zone where the Pod cannot run.

Choose a default class that matches the behavior that most applications on the
cluster expect. Teams with different needs can name another class explicitly.

## Checklist

1. Confirm that exactly one class is marked as the default.
2. Review the reclaim policy of that class.
3. Decide whether the binding mode should wait for the first consumer.
4. Audit claims with an empty class in each namespace.

## {{% heading "whatsnext" %}}

* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Learn how to [change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).

````

## Item b51738d2de

### Existing text (from `tasks/inject-data-application/distribute-credentials-secure.md`)

```markdown
Note:
This functionality is available in Kubernetes v1.6 and later.
```

### New page

````markdown
---
title: Configure Pods Using Secrets and ConfigMaps Together
content_type: task
weight: 58
---

<!-- overview -->

This page shows how to combine a Secret and a ConfigMap in a single Pod, so that
sensitive values and ordinary settings are both supplied to a container without
being baked into the image.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

<!-- steps -->

## Compatibility

Configuring Pods from ConfigMaps and Secrets this way is available in Kubernetes v1.3 and later.

## Create the objects

Create a ConfigMap holding a non-sensitive setting:

```shell
kubectl create configmap app-settings --from-literal=LOG_LEVEL=info
```

Create a Secret holding a sensitive value:

```shell
kubectl create secret generic app-credentials --from-literal=API_TOKEN=example-token-value
```

## Reference both in one Pod

The following Pod loads every key of the ConfigMap as an environment variable and
selects a single key from the Secret:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: combined-config
spec:
  containers:
  - name: app
    image: busybox:1.33
    command: ["sh", "-c", "env | sort; sleep 3600"]
    envFrom:
    - configMapRef:
        name: app-settings
    env:
    - name: API_TOKEN
      valueFrom:
        secretKeyRef:
          name: app-credentials
          key: API_TOKEN
```

Create the Pod:

```shell
kubectl apply -f combined-config.yaml
```

Verify the variables are present:

```shell
kubectl logs combined-config | grep -E 'LOG_LEVEL|API_TOKEN'
```

The output lists `LOG_LEVEL=info` and the Secret value for `API_TOKEN`.

## Key naming rules

Each key must be a valid environment variable name. A key that is not valid is
skipped, and the Pod emits an event naming the skipped key. You can inspect the
events with:

```shell
kubectl describe pod combined-config
```

## Handling name collisions

When the same name is defined by `env` and by `envFrom`, the value in `env`
takes precedence. When two `envFrom` sources define the same name, the last
source in the list takes precedence. Keep names distinct where you can, so the
resulting environment is easy to reason about.

## Optional references

By default, a Pod will not start if a referenced Secret or ConfigMap is missing.
To allow the Pod to start anyway, mark the reference as optional:

```yaml
envFrom:
- secretRef:
    name: maybe-present
    optional: true
```

## Volumes as an alternative

You can also project both objects into a single directory by using a `projected`
volume. This is useful when an application expects to read all of its
configuration from files under one path:

```yaml
volumes:
- name: all-config
  projected:
    sources:
    - configMap:
        name: app-settings
    - secret:
        name: app-credentials
```

Each key appears as a file under the mount path, and the file permissions can be
set with `defaultMode`.

## Cleaning up

```shell
kubectl delete pod combined-config
kubectl delete configmap app-settings
kubectl delete secret app-credentials
```

## {{% heading "whatsnext" %}}

* Read more about [Secrets](/docs/concepts/configuration/secret/).
* Read more about [ConfigMaps](/docs/concepts/configuration/configmap/).

````

## Item b64485f0ca

### Existing text (from `setup/production-environment/windows/intro-windows-in-kubernetes.md`)

```markdown
* Windows reference network plugins win-bridge and win-overlay do not currently implement [CNI spec](https://github.com/containernetworking/cni/blob/master/SPEC.md) v0.4.0 due to missing "CHECK" implementation.
* The Flannel VXLAN CNI has the following limitations on Windows:
```

### New page

```markdown
---
title: Extending Pod Networking with CNI
content_type: concept
weight: 46
---

<!-- overview -->

Kubernetes delegates the setup of Pod networking to plugins that follow a common interface. This page describes how that integration works, what a plugin has to provide, and how to choose and operate a plugin for your cluster.

<!-- body -->

## The plugin interface

Kubernetes follows the v0.3.1 release of the CNI specification. A conforming plugin is an executable that the container runtime calls with a small set of operations and a JSON configuration. The core operations are:

* `ADD`, which attaches a container to a network
* `DEL`, which detaches it and releases its resources
* `VERSION`, which reports the specification versions the plugin supports

A plugin reads its configuration from standard input and its context, such as the container identifier and the network namespace path, from environment variables. It writes a JSON result to standard output.

## What a plugin has to do

When the runtime calls `ADD`, a plugin typically:

1. Creates a network interface inside the Pod's network namespace.
2. Obtains an IP address, often by calling a separate address management plugin.
3. Configures routes so that the Pod can reach other Pods and external destinations.
4. Returns the interface, address and route details to the caller.

On `DEL`, the plugin reverses these steps and must succeed even if some of the state is already gone.

## Where files live

The kubelet reads plugin configuration from a configuration directory and looks for plugin executables in a binary directory. Both locations can be set with kubelet options. Keep these directories under configuration management, so that every node in a pool holds the same files.

## Choosing a plugin

Plugins differ in how they connect Pods. Common approaches include:

* **Bridge-based networking.** Pods on a node attach to a Linux bridge. This is simple and works well for small clusters.
* **Routed networking.** Each node advertises the Pod address range it owns, and traffic between nodes is routed without encapsulation.
* **Overlay networking.** Traffic between nodes is encapsulated, which works across networks that do not route Pod addresses.
* **Cloud-provider networking.** Pod addresses come directly from the virtual network of a cloud provider.

Consider these questions during selection:

1. Does the plugin enforce NetworkPolicy, or do you need a separate component for that?
2. What is the overhead of the data path, and does your workload tolerate it?
3. How does the plugin allocate addresses, and how large is the Pod address range?
4. What is the operational model: a daemon on each node, a central controller, or both?

## Operating a plugin

A plugin is critical infrastructure. If it fails on a node, additional Pods on that node cannot start. Plan for these cases:

* Run the plugin's node agent with a restart policy and resource requests so that it is not evicted under pressure.
* Monitor the agent and alert when it stops reporting.
* Upgrade one pool of nodes at a time, and verify Pod startup before moving on.
* Keep a rollback path for the configuration files.

## Validating a node

After installing a plugin, create two Pods on different nodes and check three paths: Pod to Pod, Pod to Service and Pod to an external address. Repeat the test whenever you change the plugin configuration. A short script that runs these checks saves time on every later change.

## Using more than one network

Some workloads need an extra interface, for example for storage or high-performance traffic. A meta-plugin can attach additional interfaces to a Pod by calling further plugins. Document which Pods receive extra interfaces, and make sure that routing on those interfaces does not interfere with the default route.

## Windows nodes

Windows nodes use plugins written for the Windows networking stack. Check the capabilities of the plugin before you schedule Windows workloads, because not every feature of the Linux plugins is available there.

## {{% heading "whatsnext" %}}

* Read about [network plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/)
* Read about [extending Kubernetes](/docs/concepts/extend-kubernetes/)

```

## Item af6f415e99

### Existing text (from `tasks/tls/manual-rotation-of-ca-certificates.md`)

````markdown
1. Distribute the new CA certificates and private keys
   (ex: `ca.crt`, `ca.key`, `front-proxy-ca.crt`, and `front-proxy-ca.key`)
   to all your control plane nodes in the Kubernetes certificates directory.

1. Update kube-controller-manager's `--root-ca-file` to
   include both old and new CA. Then restart the component.

   Any service account created after this point will get secrets that include both old and new CAs.

   Note:
   The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
   cannot be CA bundles. If these flags and `--root-ca-file` point to the same `ca.crt` file which is now a
   bundle (includes both old and new CA) you will face an error. To workaround this problem you can copy the new CA to a separate
   file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy. Once `ca.crt` is no longer
   a bundle you can restore the problem flags to point to `ca.crt` and delete the copy.

1. Update all service account tokens to include both old and new CA certificates.

   If any pods are started before new CA is used by API servers, they will get this update and trust both old and new CAs.

   ```shell
   base64_encoded_ca="$(base64 <path to file containing both old and new CAs>)"

   for namespace in $(kubectl get ns --no-headers | awk '{print $1}'); do
       for token in $(kubectl get secrets --namespace "$namespace" --field-selector type=kubernetes.io/service-account-token -o name); do
           kubectl get $token --namespace "$namespace" -o yaml | \
             /bin/sed "s/\(ca.crt:\).*/\1 ${base64_encoded_ca}" | \
             kubectl apply -f -
       done
   done
   ```

1. Restart all pods using in-cluster configs (ex: kube-proxy, coredns, etc) so they can use the updated certificate authority data from *ServiceAccount* secrets.

   * Make sure coredns, kube-proxy and other pods using in-cluster configs are working as expected.

1. Append the both old and new CA to the file against `--client-ca-file` and `--kubelet-certificate-authority` flag in the `kube-apiserver` configuration.

1. Append the both old and new CA to the file against `--client-ca-file` flag in the `kube-scheduler` configuration.

1. Update certificates for user accounts by replacing the content of `client-certificate-data` and `client-key-data` respectively.

   For information about creating certificates for individual user accounts, see
   [Configure certificates for user accounts](/docs/setup/best-practices/certificates/#configure-certificates-for-user-accounts).

   Additionally, update the `certificate-authority-data` section in the kubeconfig files,
   respectively with Base64-encoded old and new certificate authority data

1. Follow below steps in a rolling fashion.

   1. Restart any other *[aggregated api servers](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/)*
      or *webhook handlers* to trust the new CA certificates.

   1. Restart the kubelet by update the file against `clientCAFile` in kubelet configuration and
      `certificate-authority-data` in kubelet.conf to use both the old and new CA on all nodes.

      If your kubelet is not using client certificate rotation update `client-certificate-data` and
      `client-key-data` in kubelet.conf on all nodes along with the kubelet client certificate file
      usually found in `/var/lib/kubelet/pki`.

   1. Restart API servers with the certificates (`apiserver.crt`, `apiserver-kubelet-client.crt` and
      `front-proxy-client.crt`) signed by new CA.
      You can use the existing private keys or new private keys.
      If you changed the private keys then update these in the Kubernetes certificates directory as well.

      Since the pod trusts both old and new CAs, there will be a momentarily disconnection
      after which the pod's kube client will reconnect to the new API server
      that uses the certificate signed by the new CA.

      * Restart Scheduler to use the new CAs.

      * Make sure control plane components logs no TLS errors.

      Note:
      To generate certificates and private keys for your cluster using the `openssl` command line tool, see [Certificates (`openssl`)](/docs/concepts/cluster-administration/certificates/#openssl).
      You can also use [`cfssl`](/docs/concepts/cluster-administration/certificates/#cfssl).

   1. Annotate any Daemonsets and Deployments to trigger pod replacement in a safer rolling fashion.

      Example:

      ```shell
      for namespace in $(kubectl get namespace -o jsonpath='{.items[*].metadata.name}'); do
          for name in $(kubectl get deployments -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch deployment -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
          for name in $(kubectl get daemonset -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch daemonset -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
      done
      ```

      Note:
      To limit the number of concurrent disruptions that your application experiences,
      see [configure pod disruption budget](/docs/tasks/run-application/configure-pdb/).

1. If your cluster is using bootstrap tokens to join nodes, update the ConfigMap `cluster-info` in the `kube-public` namespace with new CA.

   ```shell
   base64_encoded_ca="$(base64 /etc/kubernetes/pki/ca.crt)"

   kubectl get cm/cluster-info --namespace kube-public -o yaml | \
       /bin/sed "s/\(certificate-authority-data:\).*/\1 ${base64_encoded_ca}" | \
       kubectl apply -f -
   ```

1. Verify the cluster functionality.

   1. Validate the logs from control plane components, along with the kubelet and the
      kube-proxy are not throwing any tls errors, see
      [looking at the logs](/docs/tasks/debug-application-cluster/debug-cluster/#looking-at-logs).

   1. Validate logs from any aggregated api servers and pods using in-cluster config.

1. Once the cluster functionality is successfully verified:

   1. Update all service account tokens to include new CA certificate only.

      * All pods using an in-cluster kubeconfig will eventually need to be restarted to pick up the new SA secret for the old CA to be completely untrusted.

   1. Restart the control plane components by removing the old CA from the kubeconfig files and the files against `--client-ca-file`, `--root-ca-file` flags resp.

   1. Restart kubelet by removing the old CA from file against the `clientCAFile` flag and kubelet kubeconfig file.
````

### New page

````markdown
---
title: Certificate Layout of a kubeadm Cluster
content_type: concept
weight: 65
---

This page lists the certificate and key files that make up the PKI of a
cluster managed with kubeadm, explains what each file is used for, and shows
how to inspect them.

## The PKI directory

A kubeadm cluster stores its PKI in `/etc/kubernetes/pki` on each
control-plane node. Each certificate authority has a certificate file and a
matching private key file. Other certificates are signed by one of these
authorities.

## Certificate authorities

The cluster has three certificate authorities:

| Authority | Certificate | Private key |
|-----------|-------------|-------------|
| Kubernetes CA | `ca.crt` | `ca-key.pem` |
| Front proxy CA | `front-proxy-ca.crt` | `front-proxy-ca-key.pem` |
| etcd CA | `etcd/ca.crt` | `etcd/ca-key.pem` |

The private key of the Kubernetes certificate authority is stored in the file
`ca-key.pem`. This file signs the serving and client certificates of the
control plane, so it must be protected carefully.

## Leaf certificates

The certificates that derive from the authorities are listed below:

* `apiserver.crt` and `apiserver.key`: the serving certificate of the API
  server.
* `apiserver-kubelet-client.crt` and `apiserver-kubelet-client.key`: the
  client certificate that the API server uses to talk to kubelets.
* `front-proxy-client.crt` and `front-proxy-client.key`: the client certificate
  for the front proxy.
* `etcd/server.crt` and `etcd/server.key`: the serving certificate of etcd.
* `etcd/peer.crt` and `etcd/peer.key`: the certificate that etcd members use to
  talk to each other.

## Service account keys

The controller manager signs ServiceAccount tokens with a key pair that is not
part of a certificate chain. The files are `sa.pub` and `sa.key`. They are
generated once and shared by all control-plane nodes.

## Inspect a certificate

Print the subject, issuer and validity period of any certificate file:

```shell
openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -subject -issuer -dates
```

Check which alternative names the API server certificate carries:

```shell
openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -ext subjectAltName
```

To confirm that a leaf certificate was signed by the Kubernetes authority, run:

```shell
openssl verify -CAfile /etc/kubernetes/pki/ca.crt /etc/kubernetes/pki/apiserver.crt
```

## Check expiry with kubeadm

The simplest way to see the validity of every certificate that kubeadm manages
is the following command:

```shell
sudo kubeadm certs check-expiration
```

The output lists each certificate with its expiry date and the authority that
signed it.

## Copy an authority between control-plane nodes

When you join an additional control-plane node, the authority files have to be
available on that node. Copy the certificate and the private key of each
authority, keeping the same file names and permissions:

```shell
sudo scp /etc/kubernetes/pki/ca.crt /etc/kubernetes/pki/ca-key.pem \
  <user>@<node>:/etc/kubernetes/pki/
```

Use a secure channel for the transfer and remove any temporary copies
afterwards.

## Use a custom authority

If you already operate your own authority, place its certificate and private
key in the PKI directory under the file names shown in the table, before you
run `kubeadm init`. kubeadm detects that the files exist and uses them to sign
the rest of the certificates instead of generating its own.

## Permissions

Private key files should be owned by `root` and be readable by `root` only.
Certificates may be readable by other users, but the directory should still be
restricted to administrators.

## {{% heading "whatsnext" %}}

* Read how kubeadm manages certificate expiry.
* Learn how to configure external certificate authorities.
* Review the steps for rotating the cluster certificate authority.

````

## Item 9af26a1a99

### Existing text (from `concepts/overview/working-with-objects/labels.md`)

```markdown
_Labels_ are key/value pairs. Valid label keys have two segments: an optional prefix and name, separated by a slash (`/`). The name segment is required and must be 63 characters or less, beginning and ending with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between. The prefix is optional. If specified, the prefix must be a DNS subdomain: a series of DNS labels separated by dots (`.`), not longer than 253 characters in total, followed by a slash (`/`).
```

### New page

````markdown
---
title: Designing Metadata Keys for Labels and Annotations
content_type: concept
weight: 45
---

<!-- overview -->

Labels and annotations both attach metadata to objects, and both use keys with an
optional prefix and a name. This page covers how to design a set of keys that
stays readable as a cluster grows, how to validate keys before you apply them, and
which mistakes to avoid.

<!-- body -->

## Anatomy of a key

A key has up to two segments separated by a slash (`/`):

```
example.com/team-owner
```

The part before the slash is the prefix and is optional. The part after it is the
name and is required. The name segment is required and must be 63 characters or less,
beginning and ending with an alphanumeric character, with dashes, underscores,
dots and alphanumerics between.

When you plan a naming scheme, keep the whole key short enough to read in the
output of `kubectl get --show-labels`. Long keys make wide, hard-to-scan tables.

## Choosing a prefix

Keys without a prefix are presumed to be private to the user. Shared tooling,
controllers and third-party components should always use a prefix, so that two
tools never write the same key with different meanings.

Good prefixes are:

- a domain that your organization controls, such as `example.com`
- a sub-domain for a single product or team, such as `billing.example.com`

Avoid inventing a prefix that looks like a Kubernetes domain. The `kubernetes.io/`
and `k8s.io/` prefixes are reserved for the Kubernetes core components.

## Naming conventions that scale

Some conventions help when many teams share a cluster:

1. Use lowercase words separated by dashes, for example `release-channel`.
1. Describe what the key identifies, not who set it. `owner` is better than `set-by-script`.
1. Keep the meaning of a key stable. If the meaning must differ, introduce a second key.
1. Avoid encoding several facts in one key; use one key per fact so that selectors stay simple.
1. Write the allowed values down in your team's documentation.

## Validating keys before you apply them

A key that breaks the rules is rejected by the API server when you create or update the
object. In a deployment pipeline it is cheaper to catch the problem earlier.
A client-side check with a regular expression for the name segment looks like this:

```shell
echo "team-owner" | grep -E '^([A-Za-z0-9][-A-Za-z0-9_.]*)?[A-Za-z0-9]$'
```

This pattern checks the allowed characters and the first and last character. Check
the length separately, for example with `${#key}` in a shell script.

You can also run a server-side dry run, which exercises the same validation as a real
request without persisting anything:

```shell
kubectl label pod example-pod team-owner=platform --dry-run=server
```

## Values are separate from keys

Label values have their own rules and are limited to short strings made of
alphanumerics, dashes, underscores and dots. Annotation values have no such restriction
and can hold structured data, such as a JSON document. Because of this difference, a
common pattern is to put the identifying, selectable facts in labels and the
descriptive, free-form facts in annotations.

For example, a Deployment might carry:

```yaml
metadata:
  labels:
    example.com/tier: backend
  annotations:
    example.com/runbook: "https://wiki.example.com/runbooks/backend"
    example.com/change-note: "Raised memory request after load test"
```

## Avoiding common mistakes

- **Using annotations for selection.** You cannot select objects by annotation, so
  anything you need to query with a selector belongs in a label.
- **Storing secrets in either field.** Both are visible to anyone who can read the
  object. Use a Secret for confidential data.
- **Changing the meaning of a widely used key.** Selectors in Services, Deployments and
  monitoring rules may depend on it.
- **Large annotation payloads.** The total size of all annotations on an object is limited,
  so keep each value small and link to external storage for large content.

## Reviewing keys in a running cluster

To list the distinct label keys in use on Pods in a namespace, you can combine `kubectl`
with standard tools:

```shell
kubectl get pods -o json | jq -r '.items[].metadata.labels // {} | keys[]' | sort | uniq -c
```

Reviewing this list from time to time shows keys that were created by accident, such
as a typo of an existing key, and helps you retire keys that nothing uses.

## {{% heading "whatsnext" %}}

* Read about [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/)
* Read about [Annotations](/docs/concepts/overview/working-with-objects/annotations/)

````

## Item d661d6bb5d

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

````markdown
---
title: Planning Cluster Networking Add-ons
content_type: concept
weight: 130
---

<!-- overview -->

A cluster needs a few networking add-ons before applications can find and reach each other.
This page lists the add-ons most clusters run, what each one provides, and how to check
that they are healthy.

<!-- body -->

## Add-ons at a glance

| Add-on | Purpose | Typical namespace |
|--------|---------|-------------------|
| Network plugin | Gives each Pod an IP address and connects Pods across nodes | `kube-system` |
| Cluster DNS | Resolves Service and Pod names | `kube-system` |
| kube-proxy | Programs Service virtual IPs on each node | `kube-system` |
| Ingress controller | Routes external HTTP traffic to Services | its own namespace |

## Cluster DNS

CoreDNS is the default DNS server from Kubernetes version 1.14. A cluster created with
kubeadm installs it as a Deployment named `coredns` in the `kube-system` namespace, and it is
exposed through a Service called `kube-dns`. Pods receive the ClusterIP of that Service as
their `nameserver`.

List the DNS Pods with:

```shell
kubectl get pods --namespace=kube-system -l k8s-app=kube-dns
```

The behavior of CoreDNS is controlled by a ConfigMap called `coredns` in the same namespace.
Edit it to add stub domains or upstream resolvers:

```shell
kubectl edit configmap coredns --namespace=kube-system
```

CoreDNS reloads its configuration automatically when the ConfigMap is edited, so a restart
of the Pods is normally not required.

## Network plugin

The network plugin implements the Kubernetes network model: every Pod can reach every
other Pod without address translation. Choose a plugin according to the features you need,
such as support for NetworkPolicy, encryption between nodes, or an overlay-free routing mode.

Verify that the plugin is running on every node:

```shell
kubectl get pods --namespace=kube-system -o wide
```

A node that stays in the `NotReady` state is often missing its network plugin configuration
in `/etc/cni/net.d`.

## kube-proxy

kube-proxy runs on each node and implements Services. It supports several modes, including
`iptables` and `ipvs`. The mode is set in the kube-proxy configuration file or ConfigMap.

Check the active mode by reading the proxy log:

```shell
kubectl logs --namespace=kube-system -l k8s-app=kube-proxy --tail=10
```

## Ingress controller

An Ingress controller is not installed by default. Deploy one when you need host-based or
path-based routing for HTTP traffic. Several controllers can run in one cluster; use the
`ingressClassName` field of an Ingress to select between them.

## Health checklist

Run through these checks after you install or modify any add-on:

1. All add-on Pods are `Running` and have no recent restarts.
2. A test Pod can resolve `kubernetes.default.svc.cluster.local`.
3. A test Pod can open a connection to a Service in another namespace.
4. Nodes report `Ready`.

A minimal resolution test looks like this:

```shell
kubectl run -it --rm dnstest --image=busybox:1.28 --restart=Never -- nslookup kubernetes.default
```

If the lookup fails, inspect the DNS Pod logs and the `coredns` ConfigMap first, then
look at the network plugin.

## {{% heading "whatsnext" %}}

* Read [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read [Network Policies](/docs/concepts/services-networking/network-policies/).

````

## Item 06c07f0e4e

### Existing text (from `tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`)

```markdown
A structural schema is an [OpenAPI v3.0 validation schema](#validation) which:
```

### New page

```markdown
---
title: Custom Resources
reviewers:
- enisoc
- deads2k
content_type: concept
weight: 10
---

<!-- overview -->

*Custom resources* are extensions of the Kubernetes API. This page discusses when to add a custom
resource to your Kubernetes cluster and when to use a standalone service. It describes the two
methods for adding custom resources and how to choose between them.

<!-- body -->
## Custom resources

A *resource* is an endpoint in the [Kubernetes API](/docs/concepts/overview/kubernetes-api/) that stores a collection of
[API objects](/docs/concepts/overview/working-with-objects/kubernetes-objects/) of a certain kind; for example, the built-in *pods* resource contains a collection of Pod objects.

A *custom resource* is an extension of the Kubernetes API that is not necessarily available in a default
Kubernetes installation. It represents a customization of a particular Kubernetes installation. However,
many core Kubernetes functions are now built using custom resources, making Kubernetes more modular.

Custom resources can appear and disappear in a running cluster through dynamic registration,
and cluster admins can update custom resources independently of the cluster itself.
Once a custom resource is installed, users can create and access its objects using
[kubectl](/docs/reference/kubectl/overview/), just as they do for built-in resources like
*Pods*.

## Custom controllers

On their own, custom resources simply let you store and retrieve structured data.
When you combine a custom resource with a *custom controller*, custom resources
provide a true _declarative API_.

A [declarative API](/docs/concepts/overview/kubernetes-api/)
allows you to _declare_ or specify the desired state of your resource and tries to
keep the current state of Kubernetes objects in sync with the desired state.
The controller interprets the structured data as a record of the user's
desired state, and continually maintains this state.

You can deploy and update a custom controller on a running cluster, independently
of the cluster's lifecycle. Custom controllers can work with any kind of resource,
but they are especially effective when combined with custom resources. The
[Operator pattern](https://coreos.com/blog/introducing-operators.html) combines custom
resources and custom controllers. You can use custom controllers to encode domain knowledge
for specific applications into an extension of the Kubernetes API.

## Should I add a custom resource to my Kubernetes Cluster?

When creating a new API, consider whether to
[aggregate your API with the Kubernetes cluster APIs](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/)
or let your API stand alone.

| Consider API aggregation if: | Prefer a stand-alone API if: |
| ---------------------------- | ---------------------------- |
| Your API is [Declarative](#declarative-apis). | Your API does not fit the [Declarative](#declarative-apis) model. |
| You want your new types to be readable and writable using `kubectl`.| `kubectl` support is not required |
| You want to view your new types in a Kubernetes UI, such as dashboard, alongside built-in types. | Kubernetes UI support is not required. |
| You are developing a new API. | You already have a program that serves your API and works well. |
| You are willing to accept the format restriction that Kubernetes puts on REST resource paths, such as API Groups and Namespaces. (See the [API Overview](/docs/concepts/overview/kubernetes-api/).) | You need to have specific REST paths to be compatible with an already defined REST API. |
| Your resources are naturally scoped to a cluster or namespaces of a cluster. | Cluster or namespace scoped resources are a poor fit; you need control over the specifics of resource paths. |
| You want to reuse [Kubernetes API support features](#common-features).  | You don't need those features. |

### Declarative APIs

In a Declarative API, typically:

 - Your API consists of a relatively small number of relatively small objects (resources).
 - The objects define configuration of applications or infrastructure.
 - The objects are updated relatively infrequently.
 - Humans often need to read and write the objects.
 - The main operations on the objects are CRUD-y (creating, reading, updating and deleting).
 - Transactions across objects are not required: the API represents a desired state, not an exact state.

Imperative APIs are not declarative.
Signs that your API might not be declarative include:

 - The client says "do this", and then gets a synchronous response back when it is done.
 - The client says "do this", and then gets an operation ID back, and has to check a separate Operation object to determine completion of the request.
 - You talk about Remote Procedure Calls (RPCs).
 - Directly storing large amounts of data; for example, > a few kB per object, or > 1000s of objects.
 - High bandwidth access (10s of requests per second sustained) needed.
 - Store end-user data (such as images, PII, etc.) or other large-scale data processed by applications.
 - The natural operations on the objects are not CRUD-y.
 - The API is not easily modeled as objects.
 - You chose to represent pending operations with an operation ID or an operation object.

## Should I use a configMap or a custom resource?

Use a ConfigMap if any of the following apply:

* There is an existing, well-documented config file format, such as a `mysql.cnf` or `pom.xml`.
* You want to put the entire config file into one key of a configMap.
* The main use of the config file is for a program running in a Pod on your cluster to consume the file to configure itself.
* Consumers of the file prefer to consume via file in a Pod or environment variable in a pod, rather than the Kubernetes API.
* You want to perform rolling updates via Deployment, etc., when the file is updated.

{{< note >}}
Use a [secret](/docs/concepts/configuration/secret/) for sensitive data, which is similar to a configMap but more secure.
{{< /note >}}

Use a custom resource (CRD or Aggregated API) if most of the following apply:

* You want to use Kubernetes client libraries and CLIs to create and update the new resource.
* You want top-level support from `kubectl`; for example, `kubectl get my-object object-name`.
* You want to build new automation that watches for updates on the new object, and then CRUD other objects, or vice versa.
* You want to write automation that handles updates to the object.
* You want to use Kubernetes API conventions like `.spec`, `.status`, and `.metadata`.
* You want the object to be an abstraction over a collection of controlled resources, or a summarization of other resources.

## Adding custom resources

Kubernetes provides two ways to add custom resources to your cluster:

- CRDs are simple and can be created without any programming.
- [API Aggregation](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) requires programming, but allows more control over API behaviors like how data is stored and conversion between API versions.

Kubernetes provides these two options to meet the needs of different users, so that neither ease of use nor flexibility is compromised.

Aggregated APIs are subordinate API servers that sit behind the primary API server, which acts as a proxy. This arrangement is called [API Aggregation](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) (AA). To users, it simply appears that the Kubernetes API is extended.

CRDs allow users to create new types of resources without adding another API server. You do not need to understand API Aggregation to use CRDs.

Regardless of how they are installed, the new resources are referred to as Custom Resources to distinguish them from built-in Kubernetes resources (like pods).

## CustomResourceDefinitions

The [CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)
API resource allows you to define custom resources.
Defining a CRD object creates a new custom resource with a name and schema that you specify.
The Kubernetes API serves and handles the storage of your custom resource.
The name of a CRD object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

This frees you from writing your own API server to handle the custom resource,
but the generic nature of the implementation means you have less flexibility than with
[API server aggregation](#api-server-aggregation).

Refer to the [custom controller example](https://github.com/kubernetes/sample-controller)
for an example of how to register a new custom resource, work with instances of your new resource type,
and use a controller to handle events.

## API server aggregation

Usually, each resource in the Kubernetes API requires code that handles REST requests and manages persistent storage of objects. The main Kubernetes API server handles built-in resources like *pods* and *services*, and can also generically handle custom resources through [CRDs](#customresourcedefinitions).

The [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) allows you to provide specialized
implementations for your custom resources by writing and deploying your own standalone API server.
The main API server delegates requests to you for the custom resources that you handle,
making them available to all of its clients.

## Choosing a method for adding custom resources

CRDs are easier to use. Aggregated APIs are more flexible. Choose the method that best meets your needs.

Typically, CRDs are a good fit if:

* You have a handful of fields
* You are using the resource within your company, or as part of a small open-source project (as opposed to a commercial product)

### Comparing ease of use

CRDs are easier to create than Aggregated APIs.

| CRDs                        | Aggregated API |
| --------------------------- | -------------- |
| Do not require programming. Users can choose any language for a CRD controller. | Requires programming in Go and building binary and image. |
| No additional service to run; CRDs are handled by API server. | An additional service to create and that could fail. |
| No ongoing support once the CRD is created. Any bug fixes are picked up as part of normal Kubernetes Master upgrades. | May need to periodically pickup bug fixes from upstream and rebuild and update the Aggregated API server. |
| No need to handle multiple versions of your API; for example, when you control the client for this resource, you can upgrade it in sync with the API. | You need to handle multiple versions of your API; for example, when developing an extension to share with the world. |

### Advanced features and flexibility

Aggregated APIs offer more advanced API features and customization of other features; for example, the storage layer.

| Feature | Description | CRDs | Aggregated API |
| ------- | ----------- | ---- | -------------- |
| Validation | Help users prevent errors and allow you to evolve your API independently of your clients. These features are most useful when there are many clients who can't all update at the same time. | Yes.  Most validation can be specified in the CRD using [OpenAPI v3.1 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation). Starting with Kubernetes v1.21, CustomResourceDefinition validation schemas use OpenAPI v3.1 instead of OpenAPI v3.0; OpenAPI v3.0 is no longer supported for new schemas.  Any other validations supported by addition of a [Validating Webhook](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook-alpha-in-1-8-beta-in-1-9). | Yes, arbitrary validation checks |
| Defaulting | See above | Yes, either via [OpenAPI v3.1 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#defaulting) `default` keyword (GA in 1.17), or via a [Mutating Webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) (though this will not be run when reading from etcd for old objects). | Yes |
| Multi-versioning | Allows serving the same object through two API versions. Can help ease API changes like renaming fields. Less important if you control your client versions. | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning) | Yes |
| Custom Storage | If you need storage with a different performance mode (for example, a time-series database instead of key-value store) or isolation for security (for example, encryption of sensitive information, etc.) | No | Yes |
| Custom Business Logic | Perform arbitrary checks or actions when creating, reading, updating or deleting an object | Yes, using [Webhooks](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks). | Yes |
| Scale Subresource | Allows systems like HorizontalPodAutoscaler and PodDisruptionBudget interact with your new resource | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#scale-subresource)  | Yes |
| Status Subresource | Allows fine-grained access control where user writes the spec section and the controller writes the status section. Allows incrementing object Generation on custom resource data mutation (requires separate spec and status sections in the resource) | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#status-subresource) | Yes |
| Other Subresources | Add operations other than CRUD, such as "logs" or "exec". | No | Yes |
| strategic-merge-patch | The new endpoints support PATCH with `Content-Type: application/strategic-merge-patch+json`. Useful for updating objects that may be modified both locally, and by the server. For more information, see ["Update API Objects in Place Using kubectl patch"](/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch/) | No | Yes |
| Protocol Buffers | The new resource supports clients that want to use Protocol Buffers | No | Yes |
| OpenAPI Schema | Is there an OpenAPI (swagger) schema for the types that can be dynamically fetched from the server? Is the user protected from misspelling field names by ensuring only allowed fields are set? Are types enforced (in other words, don't put an `int` in a `string` field?) | Yes, based on the [OpenAPI v3.1 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation) schema (GA in 1.16). | Yes |

### Common Features

When you create a custom resource, either via a CRD or an AA, you get many features for your API, compared to implementing it outside the Kubernetes platform:

| Feature | What it does |
| ------- | ------------ |
| CRUD | The new endpoints support CRUD basic operations via HTTP and `kubectl` |
| Watch | The new endpoints support Kubernetes Watch operations via HTTP |
| Discovery | Clients like `kubectl` and dashboard automatically offer list, display, and field edit operations on your resources |
| json-patch | The new endpoints support PATCH with `Content-Type: application/json-patch+json` |
| merge-patch | The new endpoints support PATCH with `Content-Type: application/merge-patch+json` |
| HTTPS | The new endpoints uses HTTPS |
| Built-in Authentication | Access to the extension uses the core API server (aggregation layer) for authentication |
| Built-in Authorization | Access to the extension can reuse the authorization used by the core API server; for example, RBAC. |
| Finalizers | Block deletion of extension resources until external cleanup happens. |
| Admission Webhooks | Set default values and validate extension resources during any create/update/delete operation. |
| UI/CLI Display | Kubectl, dashboard can display extension resources. |
| Unset versus Empty | Clients can distinguish unset fields from zero-valued fields. |
| Client Libraries Generation | Kubernetes provides generic client libraries, as well as tools to generate type-specific client libraries. |
| Labels and annotations | Common metadata across objects that tools know how to edit for core and custom resources. |

## Preparing to install a custom resource

There are several points to be aware of before adding a custom resource to your cluster.

### Third party code and new points of failure

While creating a CRD does not automatically add any new points of failure (for example, by causing third party code to run on your API server), packages (for example, Charts) or other installation bundles often include CRDs as well as a Deployment of third-party code that implements the business logic for a new custom resource.

Installing an Aggregated API server always involves running a new Deployment.

### Storage

Custom resources consume storage space in the same way that ConfigMaps do. Creating too many custom resources may overload your API server's storage space.

Aggregated API servers may use the same storage as the main API server, in which case the same warning applies.

### Authentication, authorization, and auditing

CRDs always use the same authentication, authorization, and audit logging as the built-in resources of your API server.

If you use RBAC for authorization, most RBAC roles will not grant access to the new resources (except the cluster-admin role or any role created with wildcard rules). You'll need to explicitly grant access to the new resources. CRDs and Aggregated APIs often come bundled with new role definitions for the types they add.

Aggregated API servers may or may not use the same authentication, authorization, and auditing as the primary API server.

## Accessing a custom resource

Kubernetes [client libraries](/docs/reference/using-api/client-libraries/) can be used to access custom resources. Not all client libraries support custom resources. The _Go_ and _Python_ client libraries do.

When you add a custom resource, you can access it using:

- `kubectl`
- The kubernetes dynamic client.
- A REST client that you write.
- A client generated using [Kubernetes client generation tools](https://github.com/kubernetes/code-generator) (generating one is an advanced undertaking, but some projects may provide a client along with the CRD or AA).



## {{% heading "whatsnext" %}}


* Learn how to [Extend the Kubernetes API with the aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).

* Learn how to [Extend the Kubernetes API with CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).



```

## Item bb5144a498

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
You can delete a ReplicaSet without affecting any of its Pods using [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete) with the `--cascade=false` option.
When using the REST API or the `client-go` library, you must set `propagationPolicy` to `Orphan`.
For example:
```

### New page

````markdown
---
reviewers:
- bprashanth
- erictune
- foxish
- janetkuo
- smarterclayton
title: Delete a StatefulSet
content_type: task
weight: 60
---

<!-- overview -->

This task shows you how to delete a {{< glossary_tooltip term_id="StatefulSet" >}}.



## {{% heading "prerequisites" %}}


* This task assumes you have an application running on your cluster represented by a StatefulSet.



<!-- steps -->

## Deleting a StatefulSet

You can delete a StatefulSet in the same way you delete other resources in Kubernetes: use the `kubectl delete` command, and specify the StatefulSet either by file or by name.

```shell
kubectl delete -f <file.yaml>
```

```shell
kubectl delete statefulsets <statefulset-name>
```

You may need to delete the associated headless service separately after the StatefulSet itself is deleted.

```shell
kubectl delete service <service-name>
```

Deleting a StatefulSet through kubectl will scale it down to 0, thereby deleting all pods that are a part of it. 
If you want to delete just the StatefulSet and not the pods, use `--cascade=orphan`.
As of Kubernetes v1.21, `--cascade=orphan` replaces `--cascade=false`; the boolean form is no longer supported.

```shell
kubectl delete -f <file.yaml> --cascade=orphan
```

By passing `--cascade=orphan` to `kubectl delete`, the Pods managed by the StatefulSet are left behind even after the StatefulSet object itself is deleted. If the pods have a label `app=myapp`, you can then delete them as follows:

```shell
kubectl delete pods -l app=myapp
```

### Persistent Volumes

Deleting the Pods in a StatefulSet will not delete the associated volumes. This is to ensure that you have the chance to copy data off the volume before deleting it. Deleting the PVC after the pods have terminated might trigger deletion of the backing Persistent Volumes depending on the storage class and reclaim policy. You should never assume ability to access a volume after claim deletion.

{{< note >}}
Use caution when deleting a PVC, as it may lead to data loss.
{{< /note >}}

### Complete deletion of a StatefulSet

To simply delete everything in a StatefulSet, including the associated pods, you can run a series of commands similar to the following:

```shell
grace=$(kubectl get pods <stateful-set-pod> --template '{{.spec.terminationGracePeriodSeconds}}')
kubectl delete statefulset -l app=myapp
sleep $grace
kubectl delete pvc -l app=myapp

```

In the example above, the Pods have the label `app=myapp`; substitute your own label as appropriate.

### Force deletion of StatefulSet pods

If you find that some pods in your StatefulSet are stuck in the 'Terminating' or 'Unknown' states for an extended period of time, you may need to manually intervene to forcefully delete the pods from the apiserver. This is a potentially dangerous task. Refer to [Force Delete StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/) for details.



## {{% heading "whatsnext" %}}


Learn more about [force deleting StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/).





````

## Item fc28352a2d

### Existing text (from `contribute/generate-ref-docs/kubernetes-api.md`)

```markdown
* Set `K8S_ROOT` to `<k8s-base>`.
* Set `WEB_ROOT` to `<web-base>`.
* Set `K8S_RELEASE` to the version of the docs you want to build.
  For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
```

### New page

````markdown
---
title: Preparing and Troubleshooting a Reference Docs Build
content_type: task
weight: 50
---

<!-- overview -->

This page collects preparation steps and troubleshooting tips for the
reference documentation build. Use it together with the pages that describe the
generation of the `kubectl` and Kubernetes API references.

<!-- body -->

## {{% heading "prerequisites" %}}

* A working Go toolchain, a recent `git`, and `make`.
* Enough free disk space for a checkout of the Kubernetes source tree, which
  is several gigabytes.
* A fork of the website repository.

## Choosing the release to build

The build is driven by environment variables. `K8S_RELEASE` selects the
version of the reference docs. For example, to build docs for Kubernetes 1.17,
set `K8S_RELEASE` to 1.17. Use the `major.minor` form without a leading `v` and
without a patch number.

Before you start, confirm that a matching release branch exists in the
Kubernetes repository:

```shell
git ls-remote --heads https://github.com/kubernetes/kubernetes.git 'release-*' | tail -n 5
```

The branch for the release you selected must be in the output. If it is
missing, the build cannot check out the source it needs.

## Set the variables in a script

Typing the variables each time invites mistakes. Keep them in a small file and
source it before every build:

```shell
# build-env.sh
export WEB_ROOT=$(go env GOPATH)/src/github.com/<your-username>/website
export K8S_ROOT=$(go env GOPATH)/src/k8s.io/kubernetes
export K8S_RELEASE=1.17
```

```shell
source build-env.sh
echo "$K8S_RELEASE $K8S_ROOT $WEB_ROOT"
```

Printing the variables takes a second and catches a missing value before the
long build begins.

## Check the working trees

The build expects clean checkouts. Verify both trees before you begin:

```shell
git -C "$K8S_ROOT" status --short
git -C "$WEB_ROOT" status --short
```

Stash or commit stray changes. Generated files left behind from an earlier
run are a frequent cause of confusing diffs.

## Estimate the time

A full build of the references takes tens of minutes on a typical
workstation. Most of the time is spent compiling the generators, so repeated
runs on the same tree are faster. Run the build in a terminal multiplexer so
that a dropped connection does not interrupt it.

## Review the generated output

After the build finishes, review what changed in the website tree:

```shell
git -C "$WEB_ROOT" status --short | head -n 30
git -C "$WEB_ROOT" diff --stat | tail -n 5
```

Check that:

1. the new versioned directory for the reference exists;
2. the index page links to that directory;
3. no unrelated files were modified.

## Troubleshooting

* **The generator fails to compile.** The Go version may not match what that
  release needs. Check the supported version in the source tree and switch
  toolchains.
* **The output directory is empty.** `K8S_RELEASE` may be unset in the shell
  that runs the build. Print it and run the build again.
* **The build cannot find a branch.** The release value may include a `v`
  prefix or a patch number. Use the `major.minor` form.
* **Links in the generated pages are broken.** The index page was not edited to
  point at the generated directory. Follow the steps for the index file in the
  generation task.

## Clean up

When you are done, remove the generated build products from the Kubernetes
tree so that the next run starts from a clean state:

```shell
git -C "$K8S_ROOT" clean -fdx -n
```

The `-n` flag lists what would be deleted. Review the list, then repeat the
command with `-f` only when you are sure.

## {{% heading "whatsnext" %}}

* Read how to generate the reference documentation for `kubectl`.
* Read how to generate the Kubernetes API reference.
* Review how to open a pull request with the generated files.

````

## Item 925c28a47c

### Existing text (from `concepts/configuration/secret.md`)

```markdown
If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per Secret.
```

### New page

````markdown
---
title: ConfigMaps
content_type: concept
weight: 20
---

<!-- overview -->

{{< glossary_definition term_id="configmap" prepend="A ConfigMap is" length="all" >}}

{{< caution >}}
ConfigMap does not provide secrecy or encryption.
If the data you want to store are confidential, use a
{{< glossary_tooltip text="Secret" term_id="secret" >}} rather than a ConfigMap,
or use additional (third party) tools to keep your data private.
{{< /caution >}}


<!-- body -->
## Motivation

Use a ConfigMap for setting configuration data separately from application code.

For example, imagine that you are developing an application that you can run on your
own computer (for development) and in the cloud (to handle real traffic).
You write the code to look in an environment variable named `DATABASE_HOST`.
Locally, you set that variable to `localhost`. In the cloud, you set it to
refer to a Kubernetes {{< glossary_tooltip text="Service" term_id="service" >}}
that exposes the database component to your cluster.
This lets you fetch a container image running in the cloud and
debug the exact same code locally if needed.

A ConfigMap is not designed to hold large chunks of data. The data stored in a
ConfigMap cannot exceed 1 MiB. If you need to store settings that are
larger than this limit, you may want to consider mounting a volume or use a
separate database or file service.

## ConfigMap object

A ConfigMap is an API [object](/docs/concepts/overview/working-with-objects/kubernetes-objects/)
that lets you store configuration for other objects to use. Unlike most
Kubernetes objects that have a `spec`, a ConfigMap has `data` and `binaryData`
fields. These fields accept key-value pairs as their values.  Both the `data`
field and the `binaryData` are optional. The `data` field is designed to
contain UTF-8 byte sequences while the `binaryData` field is designed to
contain binary data.

The name of a ConfigMap must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

Each key under the `data` or the `binaryData` field must consist of
alphanumeric characters, `-`, `_` or `.`. The keys stored in `data` must not
overlap with the keys in the `binaryData` field.

Starting from v1.19, you can add an `immutable` field to a ConfigMap
definition to create an [immutable ConfigMap](#configmap-immutable).

## ConfigMaps and Pods

You can write a Pod `spec` that refers to a ConfigMap and configures the container(s)
in that Pod based on the data in the ConfigMap. The Pod and the ConfigMap must be in
the same {{< glossary_tooltip text="namespace" term_id="namespace" >}}.

Here's an example ConfigMap that has some keys with single values,
and other keys where the value looks like a fragment of a configuration
format.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-demo
data:
  # property-like keys; each key maps to a simple value
  player_initial_lives: "3"
  ui_properties_file_name: "user-interface.properties"

  # file-like keys
  game.properties: |
    enemy.types=aliens,monsters
    player.maximum-lives=5
  user-interface.properties: |
    color.good=purple
    color.bad=yellow
    allow.textmode=true
```

There are four different ways that you can use a ConfigMap to configure
a container inside a Pod:

1. Inside a container command and args
1. Environment variables for a container
1. Add a file in read-only volume, for the application to read
1. Write code to run inside the Pod that uses the Kubernetes API to read a ConfigMap

These different methods lend themselves to different ways of modeling
the data being consumed.
For the first three methods, the
{{< glossary_tooltip text="kubelet" term_id="kubelet" >}} uses the data from
the ConfigMap when it launches container(s) for a Pod.

The fourth method means you have to write code to read the ConfigMap and its data.
However, because you're using the Kubernetes API directly, your application can
subscribe to get updates whenever the ConfigMap changes, and react
when that happens. By accessing the Kubernetes API directly, this
technique also lets you access a ConfigMap in a different namespace.

Here's an example Pod that uses values from `game-demo` to configure a Pod:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: configmap-demo-pod
spec:
  containers:
    - name: demo
      image: alpine
      command: ["sleep", "3600"]
      env:
        # Define the environment variable
        - name: PLAYER_INITIAL_LIVES # Notice that the case is different here
                                     # from the key name in the ConfigMap.
          valueFrom:
            configMapKeyRef:
              name: game-demo           # The ConfigMap this value comes from.
              key: player_initial_lives # The key to fetch.
        - name: UI_PROPERTIES_FILE_NAME
          valueFrom:
            configMapKeyRef:
              name: game-demo
              key: ui_properties_file_name
      volumeMounts:
      - name: config
        mountPath: "/config"
        readOnly: true
  volumeSources:
    # You set volumeSources at the Pod level, then mount them into containers inside that Pod
    - name: config
      configMap:
        # Provide the name of the ConfigMap you want to mount.
        name: game-demo
        # An array of keys from the ConfigMap to create as files
        items:
        - key: "game.properties"
          path: "game.properties"
        - key: "user-interface.properties"
          path: "user-interface.properties"
```

A ConfigMap doesn't differentiate between single line property values and
multi-line file-like values.
What matters is how Pods and other objects consume those values.

For this example, defining a volume and mounting it inside the `demo`
container as `/config` creates two files,
`/config/game.properties` and `/config/user-interface.properties`,
even though there are four keys in the ConfigMap. This is because the Pod
definition specifies an `items` array in the `volumes` section.
If you omit the `items` array entirely, every key  in the ConfigMap becomes
a file with the same name as the key, and you get 4 files.

## Using ConfigMaps

ConfigMaps can be mounted as data volumes. ConfigMaps can also be used by other
parts of the system, without being directly exposed to the Pod. For example,
ConfigMaps can hold data that other parts of the system should use for configuration.

The most common way to use ConfigMaps is to configure settings for
containers running in a Pod in the same namespace. You can also use a
ConfigMap separately.

For example, you
might encounter {{< glossary_tooltip text="addons" term_id="addons" >}}
or {{< glossary_tooltip text="operators" term_id="operator-pattern" >}} that
adjust their behavior based on a ConfigMap.

### Using ConfigMaps as files from a Pod

To consume a ConfigMap in a volume in a Pod:

1. Create a ConfigMap or use an existing one. Multiple Pods can reference the
   same ConfigMap.
1. Modify your Pod definition to add a volume under `.spec.volumeSources[]`. Name
   the volume anything, and have a `.spec.volumeSources[].configMap.name` field set
   to reference your ConfigMap object.
1. Add a `.spec.containers[].volumeMounts[]` to each container that needs the
   ConfigMap. Specify `.spec.containers[].volumeMounts[].readOnly = true` and
   `.spec.containers[].volumeMounts[].mountPath` to an unused directory name
   where you would like the ConfigMap to appear.
1. Modify your image or command line so that the program looks for files in
   that directory. Each key in the ConfigMap `data` map becomes the filename
   under `mountPath`.

This is an example of a Pod that mounts a ConfigMap in a volume:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mypod
spec:
  containers:
  - name: mypod
    image: redis
    volumeMounts:
    - name: foo
      mountPath: "/etc/foo"
      readOnly: true
  volumeSources:
  - name: foo
    configMap:
      name: myconfigmap
```

Starting with Kubernetes v1.21, each ConfigMap you want to use needs to be referred to in `.spec.volumeSources`; `.spec.volumes` is no longer supported for this purpose.

If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumeSources` is needed per ConfigMap.

#### Mounted ConfigMaps are updated automatically

When a ConfigMap currently consumed in a volume is updated, projected keys are eventually updated as well.
The kubelet checks whether the mounted ConfigMap is fresh on every periodic sync.
However, the kubelet uses its local cache for getting the current value of the ConfigMap.
The type of the cache is configurable using the `ConfigMapAndSecretChangeDetectionStrategy` field in
the [KubeletConfiguration struct](https://github.com/kubernetes/kubernetes/blob/{{< param "docsbranch" >}}/staging/src/k8s.io/kubelet/config/v1beta1/types.go).
A ConfigMap can be either propagated by watch (default), ttl-based, or simply redirecting
all requests directly to the API server.
As a result, the total delay from the moment when the ConfigMap is updated to the moment
when new keys are projected to the Pod can be as long as the kubelet sync period + cache
propagation delay, where the cache propagation delay depends on the chosen cache type
(it equals to watch propagation delay, ttl of cache, or zero correspondingly).

ConfigMaps consumed as environment variables are not updated automatically and require a pod restart. 
## Immutable ConfigMaps {#configmap-immutable}

{{< feature-state for_k8s_version="v1.19" state="beta" >}}

The Kubernetes beta feature _Immutable Secrets and ConfigMaps_ provides an option to set
individual Secrets and ConfigMaps as immutable. For clusters that extensively use ConfigMaps
(at least tens of thousands of unique ConfigMap to Pod mounts), preventing changes to their
data has the following advantages:

- protects you from accidental (or unwanted) updates that could cause applications outages
- improves performance of your cluster by significantly reducing load on kube-apiserver, by
  closing watches for ConfigMaps marked as immutable.

This feature is controlled by the `ImmutableEphemeralVolumes`
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/).
You can create an immutable ConfigMap by setting the `immutable` field to `true`.
For example:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  ...
data:
  ...
immutable: true
```

Once a ConfigMap is marked as immutable, it is _not_ possible to revert this change
nor to mutate the contents of the `data` or the `binaryData` field. You can
only delete and recreate the ConfigMap. Because existing Pods maintain a mount point
to the deleted ConfigMap, it is recommended to recreate these pods.

## {{% heading "whatsnext" %}}

* Read about [Secrets](/docs/concepts/configuration/secret/).
* Read [Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/).
* Read [The Twelve-Factor App](https://12factor.net/) to understand the motivation for
  separating code from configuration.



````

