# 7.4 check items, chunk 15 (25 items)

## Item 4de6af5404

### Existing text (from `concepts/extend-kubernetes/compute-storage-net/network-plugins.md`)

```markdown
* CNI plugins: adhere to the [Container Network Interface](https://github.com/containernetworking/cni) (CNI) specification, designed for interoperability.
  * Kubernetes follows the [v0.4.0](https://github.com/containernetworking/cni/blob/spec-v0.4.0/SPEC.md) release of the CNI specification.
* Kubenet plugin: implements basic `cbr0` using the `bridge` and `host-local` CNI plugins
```

### New page

````markdown
---
title: Troubleshooting Kubenet Pod Networking
content_type: concept
weight: 45
---

<!-- overview -->

This page collects practical techniques for inspecting and debugging pod
networking on nodes that use the kubenet network plugin. It adds hands-on
guidance to [Network Plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/)
and [Cluster Networking](/docs/concepts/cluster-administration/networking/).

<!-- body -->

## Background

Kubenet is a basic, Linux-only network plugin. It creates a Linux bridge on
each node named `cbr0` and a veth pair for every pod, with the host end of each
pair connected to the bridge. Kubenet does not implement cross-node
networking or network policy by itself. Nodes usually rely on a cloud provider
or on static routes for traffic between nodes.

The kubelet enables the plugin with `--network-plugin=kubenet`. The plugin
needs the `bridge`, `lo` and `host-local` CNI plugins, which must be present in
`/opt/cni/bin` or in the directory given by `--cni-bin-dir`.

## Check that the plugin is active

Run these commands on the node:

```shell
ps -ef | grep kubelet | grep -o 'network-plugin=[a-z]*'
ls /opt/cni/bin
```

If the kubelet does not report the plugin or the binaries are missing, pods
stay in `ContainerCreating` and the kubelet logs a message about the network
plugin not being ready.

## Inspect the bridge and the veth pairs

List the links on the node:

```shell
ip link show type bridge
ip link show type veth
```

To see which interfaces are attached to the bridge:

```shell
ip link show master cbr0
```

Each running pod contributes one veth interface to this list. A missing entry
for a pod that is running suggests that the pod sandbox was set up without the
plugin.

## Check addressing and routes

The pod CIDR assigned to the node is used by the `host-local` plugin to hand
out addresses. Confirm the range and the routes:

```shell
kubectl get node <node-name> -o jsonpath='{.spec.podCIDR}'
ip addr show cbr0
ip route
```

The bridge address should fall within the node's pod CIDR. Routes for
other nodes' pod CIDRs must exist on every node, or pod-to-pod traffic across
nodes fails.

## MTU problems

Large packets that disappear while small ones pass are a typical sign of an
MTU mismatch. By default the bridge MTU follows the smallest MTU of an enabled
interface on the host. You can force a value with the kubelet flag
`--network-plugin-mtu`:

```shell
kubelet --network-plugin=kubenet --network-plugin-mtu=1460
```

Choose a value that fits within the encapsulation overhead of your
infrastructure.

## Required kernel settings

The node must pass bridged traffic through iptables so that Services work:

```shell
sysctl net.bridge.bridge-nf-call-iptables
```

The value must be `1`. If it is `0`, load the `br_netfilter` module and set
the option in a file under `/etc/sysctl.d/`.

## Common symptoms

* Pods get no IP address: check that the node has a pod CIDR and that the
  controller manager runs with `--allocate-node-cidrs=true`.
* Pods reach the node but not other nodes: verify the routes between nodes.
* Pods cannot resolve Services: verify the bridge sysctl value above and the
  state of kube-proxy.
* Traffic is dropped at the host firewall: allow forwarding on the bridge
  interface.

## Gather data for a report

When you ask for help, include the output of the following commands from the
affected node:

```shell
ip -d link
ip route
iptables-save | head -n 100
journalctl -u kubelet --no-pager | tail -n 200
```

## {{% heading "whatsnext" %}}

* Read about [CNI plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/#cni).
* Review the [network model](/docs/concepts/cluster-administration/networking/).

````

## Item 6c8c6cb016

### Existing text (from `reference/access-authn-authz/admission-controllers.md`)

```markdown
This admission controller limits the `Node` and `Pod` objects a kubelet can modify. In order to be limited by this admission controller,
kubelets must use credentials in the `system:nodes` group, with a username in the form `system:node:<nodeName>`.
Such kubelets will only be allowed to modify their own `Node` API object, and only modify `Pod` API objects that are bound to their node.
In Kubernetes 1.11+, kubelets are not allowed to update or remove taints from their `Node` API object.
```

### New page

````markdown
---
title: Testing Node authorization with impersonation
content_type: concept
weight: 35
---

<!-- overview -->
This page describes how to check what the Node authorizer allows a kubelet to do, by
using impersonation and the `kubectl auth can-i` command. You can use these checks when
you plan a cluster, when you troubleshoot a kubelet that receives `Forbidden` errors,
and when you verify a hardening change.

<!-- body -->

## Background

The [Node authorizer](/docs/reference/access-authn-authz/node/) is a special-purpose
authorization mode that grants kubelets the permissions they need to operate. Kubelets
are identified by the `system:nodes` group and a username of the form `system:node:<nodeName>`.
The authorizer evaluates each request against the relationship between the node and the
objects that it asks for, for example the Pods that are bound to that node.

## Impersonate a kubelet

An administrator can send requests as a kubelet by using the impersonation headers.
With `kubectl`, use the `--as` and `--as-group` options:

```shell
kubectl get pods --as=system:node:worker-1 --as-group=system:nodes
```

Your own user needs the `impersonate` verb on `users` and `groups` for this to work.
Grant it only to cluster administrators, and keep it out of everyday roles.

## Ask whether an action is allowed

The `kubectl auth can-i` command asks the API server for a decision without performing
the action. Combine it with impersonation to test a specific permission of the kubelet:

```shell
kubectl auth can-i get secrets/db-password -n prod \
  --as=system:node:worker-1 --as-group=system:nodes
```

The command prints `yes` or `no`. A node should receive `yes` for a Secret only when a
Pod that references that Secret is bound to the node. For a Secret that no Pod on that node uses, the answer should be `no`.

## Compare two nodes

To confirm that nodes are isolated from each other, run the same check as two different
nodes:

```shell
for n in worker-1 worker-2; do
  echo -n "$n: "
  kubectl auth can-i get secrets/db-password -n prod \
    --as=system:node:$n --as-group=system:nodes
done
```

If both nodes receive `yes`, check whether Pods on both nodes use the Secret. If neither does, review the
authorization modes that are enabled on the API server, because another authorizer may
be granting access.

## Read the audit trail

When the API server has auditing enabled, each impersonated request is recorded with
both the real user and the impersonated identity. Look for the `impersonatedUser` field
in the audit events to separate your test requests from real kubelet traffic.

## Check the order of authorizers

The API server evaluates authorization modes in the order that you list them in
`--authorization-mode`. A common setup is:

```
--authorization-mode=Node,RBAC
```

The `Node` authorizer answers first for kubelet identities. If it does not make a decision, the request
continues to the next authorizer in the list.

## Checklist for a kubelet that receives Forbidden

1. Confirm the client certificate subject with `openssl x509 -noout -subject -in <file>`.
2. Confirm that the node name in the subject matches the name the kubelet registered.
3. Use the impersonation commands above to reproduce the denial.
4. Read the API server log for the reason string of the denied request.
5. Check that the NodeRestriction admission plugin is enabled, if writes to Node or Pod objects are rejected.

## {{% heading "whatsnext" %}}

* Read about [Node authorization](/docs/reference/access-authn-authz/node/).
* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/).
* Learn about [user impersonation](/docs/reference/access-authn-authz/authentication/#user-impersonation).

````

## Item f6cf5994a2

### Existing text (from `setup/production-environment/tools/kubeadm/high-availability.md`)

````markdown
1. Initialize the control plane:

    ```sh
    sudo kubeadm init --control-plane-endpoint "LOAD_BALANCER_DNS:LOAD_BALANCER_PORT" --upload-certs
    ```

    - You can use the `--kubernetes-version` flag to set the Kubernetes version to use.
      It is recommended that the versions of kubeadm, kubelet, kubectl and Kubernetes match.
    - The `--control-plane-endpoint` flag should be set to the address or DNS and port of the load balancer.

    - The `--upload-certs` flag is used to upload the certificates that should be shared
      across all the control-plane instances to the cluster. If instead, you prefer to copy certs across
      control-plane nodes manually or using automation tools, please remove this flag and refer to [Manual
      certificate distribution](#manual-certs) section below.

    Note:
    The `kubeadm init` flags `--config` and `--certificate-key` cannot be mixed, therefore if you want
    to use the [kubeadm configuration](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2)
    you must add the `certificateKey` field in the appropriate config locations
    (under `InitConfiguration` and `JoinConfiguration: controlPlane`).

    Note:
    Some CNI network plugins require additional configuration, for example specifying the pod IP CIDR, while others do not.
    See the [CNI network documentation](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/#pod-network).
    To add a pod CIDR pass the flag `--pod-network-cidr`, or if you are using a kubeadm configuration file
    set the `podSubnet` field under the `networking` object of `ClusterConfiguration`.

    - The output looks similar to:

      ```sh
      ...
      You can now join any number of control-plane node by running the following command on each as a root:
          kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866 --control-plane --certificate-key f8902e114ef118304e561c3ecd4d0b543adc226b7a07f675f56564185ffe0c07

      Please note that the certificate-key gives access to cluster sensitive data, keep it secret!
      As a safeguard, uploaded-certs will be deleted in two hours; If necessary, you can use kubeadm init phase upload-certs to reload certs afterward.

      Then you can join any number of worker nodes by running the following on each as root:
          kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866
      ```

    - Copy this output to a text file. You will need it later to join control plane and worker nodes to the cluster.
    - When `--upload-certs` is used with `kubeadm init`, the certificates of the primary control plane
       are encrypted and uploaded in the `kubeadm-certs` Secret.
    - To re-upload the certificates and generate a new decryption key, use the following command on a control plane
      node that is already joined to the cluster:

      ```sh
      sudo kubeadm init phase upload-certs --upload-certs
      ```

    - You can also specify a custom `--certificate-key` during `init` that can later be used by `join`.
      To generate such a key you can use the following command:

      ```sh
      kubeadm certs certificate-key
      ```

    Note:
    The `kubeadm-certs` Secret and decryption key expire after two hours.

    Caution:
    As stated in the command output, the certificate key gives access to cluster sensitive data, keep it secret!

1. Apply the CNI plugin of your choice:
    [Follow these instructions](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/#pod-network)
    to install the CNI provider. Make sure the configuration corresponds to the Pod CIDR specified in the kubeadm configuration file if applicable.

    In this example we are using Weave Net:

    ```sh
    kubectl apply -f "https://cloud.weave.works/k8s/net?k8s-version=$(kubectl version | base64 | tr -d '\n')"
    ```

1. Type the following and watch the pods of the control plane components get started:

    ```sh
    kubectl get pod -n kube-system -w
    ```
````

### New page

````markdown
---
reviewers:
- luxas
- jbeda
title: kubeadm init
content_type: concept
weight: 20
---
<!-- overview -->
This command initializes a Kubernetes control-plane node.

<!-- body -->

{{< include "generated/kubeadm_init.md" >}}

### Init workflow {#init-workflow}

`kubeadm init` bootstraps a Kubernetes control-plane node by executing the
following steps:

1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/`  for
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

   {{< warning >}}
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
   {{< /warning >}}

### Using init phases with kubeadm {#init-phases}

Kubeadm allows you to create a control-plane node in phases using the `kubeadm init phase` command.

To view the ordered list of phases and sub-phases you can call `kubeadm init --help`. The list will be located at the top of the help screen and each phase will have a description next to it.
Note that by calling `kubeadm init` all of the phases and sub-phases will be executed in this exact order.

Some phases have unique flags, so if you want to have a look at the list of available options add `--help`, for example:

```shell
sudo kubeadm init phase control-plane controller-manager --help
```

You can also use `--help` to see the list of sub-phases for a certain parent phase:

```shell
sudo kubeadm init phase control-plane --help
```

`kubeadm init` also exposes a flag called `--skip-phases` that can be used to skip certain phases. The flag accepts a list of phase names and the names can be taken from the above ordered list.

An example:

```shell
sudo kubeadm init phase control-plane all --config=configfile.yaml
sudo kubeadm init phase etcd local --config=configfile.yaml
# you can now modify the control plane and etcd manifest files
sudo kubeadm init --skip-phases=control-plane,etcd --config=configfile.yaml
```

What this example would do is write the manifest files for the control plane and etcd in `/etc/kubernetes/manifests` based on the configuration in `configfile.yaml`. This allows you to modify the files and then skip these phases using `--skip-phases`. By calling the last command you will create a control plane node with the custom manifest files.

### Using kubeadm init with a configuration file {#config-file}

{{< caution >}}
The config file is still considered beta and may change in future versions.
{{< /caution >}}

It's possible to configure `kubeadm init` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config` flag and it must
contain a `ClusterConfiguration` structure and optionally more structures separated by `---\n`
Mixing `--config` with others flags may not be allowed in some cases.

The default configuration can be printed out using the
[kubeadm config print](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

If your configuration is not using the latest version it is **recommended** that you migrate using
the [kubeadm config migrate](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

For more information on the fields and usage of the configuration you can navigate to our API reference
page and pick a version from [the list](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm#pkg-subdirectories).

### Adding kube-proxy parameters {#kube-proxy}

For information about kube-proxy parameters in the kubeadm configuration see:
- [kube-proxy](https://godoc.org/k8s.io/kubernetes/pkg/proxy/apis/config#KubeProxyConfiguration)

For information about enabling IPVS mode with kubeadm see:
- [IPVS](https://github.com/kubernetes/kubernetes/blob/master/pkg/proxy/ipvs/README.md)

### Passing custom flags to control plane components {#control-plane-flags}

For information about passing flags to control plane components see:
- [control-plane-flags](/docs/setup/production-environment/tools/kubeadm/control-plane-flags/)

### Using custom images {#custom-images}

By default, kubeadm pulls images from `k8s.gcr.io`. If the
requested Kubernetes version is a CI label (such as `ci/latest`)
`gcr.io/kubernetes-ci-images` is used.

You can override this behavior by using [kubeadm with a configuration file](#config-file).
Allowed customization are:

* To provide an alternative `imageRepository` to be used instead of
  `k8s.gcr.io`.
* To set `useHyperKubeImage` to `true` to use the HyperKube image.
* To provide a specific `imageRepository` and `imageTag` for etcd or DNS add-on.

Please note that the configuration field `kubernetesVersion` or the command line flag
`--k8s-release` affect the version of the images.
Starting with Kubernetes v1.21, the `--k8s-release` flag replaces `--kubernetes-version`;
`--kubernetes-version` is no longer supported.

### Uploading control-plane certificates to the cluster

By adding the flag `--upload-certs` to `kubeadm init` you can temporary upload
the control-plane certificates to a Secret in the cluster. Please note that this Secret
will expire automatically after 2 hours. The certificates are encrypted using
a 32byte key that can be specified using `--certificate-key`. The same key can be used
to download the certificates when additional control-plane nodes are joining, by passing
`--control-plane` and `--certificate-key` to `kubeadm join`.

The following phase command can be used to re-upload the certificates after expiration:

```shell
kubeadm init phase upload-certs --upload-certs --certificate-key=SOME_VALUE --config=SOME_YAML_FILE
```

If the flag `--certificate-key` is not passed to `kubeadm init` and
`kubeadm init phase upload-certs` a new key will be generated automatically.

The following command can be used to generate a new key on demand:

```shell
kubeadm certs certificate-key
```

### Certificate management with kubeadm

For detailed information on certificate management with kubeadm see
[Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
The document includes information about using external CA, custom certificates
and certificate renewal.

### Managing the kubeadm drop-in file for the kubelet {#kubelet-drop-in}

The `kubeadm` package ships with a configuration file for running the `kubelet` by `systemd`. Note that the kubeadm CLI never touches this drop-in file. This drop-in file is part of the kubeadm DEB/RPM package.

For further information, see [Managing the kubeadm drop-in file for systemd](/docs/setup/production-environment/tools/kubeadm/kubelet-integration/#the-kubelet-drop-in-file-for-systemd).

### Use kubeadm with CRI runtimes

By default kubeadm attempts to detect your container runtime. For more details on this detection, see
the [kubeadm CRI installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).

### Setting the node name

By default, `kubeadm` assigns a node name based on a machine's host address. You can override this setting with the `--node-name` flag.
The flag passes the appropriate [`--hostname-override`](/docs/reference/command-line-tools-reference/kubelet/#options)
value to the kubelet.

Be aware that overriding the hostname can [interfere with cloud providers](https://github.com/kubernetes/website/pull/8873).

### Running kubeadm without an internet connection

For running kubeadm without an internet connection you have to pre-pull the required control-plane images.

You can list and pull the images using the `kubeadm config images` sub-command:

```shell
kubeadm config images list
kubeadm config images pull
```

All images that kubeadm requires such as `k8s.gcr.io/kube-*`, `k8s.gcr.io/etcd` and `k8s.gcr.io/pause` support multiple architectures.

### Automating kubeadm

Rather than copying the token you obtained from `kubeadm init` to each node, as
in the [basic kubeadm tutorial](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/), you can parallelize the
token distribution for easier automation. To implement this automation, you must
know the IP address that the control-plane node will have after it is started,
or use a DNS name or an address of a load balancer.

1. Generate a token. This token must have the form  `<6 character string>.<16
   character string>`. More formally, it must match the regex:
   `[a-z0-9]{6}\.[a-z0-9]{16}`.

   kubeadm can generate a token for you:

   ```shell
    kubeadm token generate
   ```

1. Start both the control-plane node and the worker nodes concurrently with this token.
   As they come up they should find each other and form the cluster.  The same
   `--token` argument can be used on both `kubeadm init` and `kubeadm join`.

1. Similar can be done for `--certificate-key` when joining additional control-plane
   nodes. The key can be generated using:

   ```shell
   kubeadm certs certificate-key
   ```

Once the cluster is up, you can grab the admin credentials from the control-plane node
at `/etc/kubernetes/admin.conf` and use that to talk to the cluster.

Note that this style of bootstrap has some relaxed security guarantees because
it does not allow the root CA hash to be validated with
`--discovery-token-ca-cert-hash` (since it's not generated when the nodes are
provisioned). For details, see the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/).

## {{% heading "whatsnext" %}}

* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) to understand more about
`kubeadm init` phases
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to bootstrap a Kubernetes worker node and join it to the cluster
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a Kubernetes cluster to a newer version
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`

````

## Item 2a5deac76e

### Existing text (from `tasks/configure-pod-container/security-context.md`)

```markdown
By default, Kubernetes recursively changes ownership and permissions for the contents of each
volume to match the `fsGroup` specified in a Pod's `securityContext` when that volume is
mounted.
For large volumes, checking and changing ownership and permissions can take a lot of time,
slowing Pod startup. You can use the `fsGroupChangePolicy` field inside a `securityContext`
to control the way that Kubernetes checks and manages ownership and permissions
for a volume.
```

### New page

````markdown
---
title: Volume Ownership and Group Access for Pods
content_type: task
weight: 31
---

<!-- overview -->
Containers need the right user and group IDs to read and write mounted volumes. This page describes the Pod settings that control volume ownership and shows how to check the result from inside a container.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should be familiar with [configuring a security context for a Pod](/docs/tasks/configure-pod-container/security-context/).

<!-- steps -->
## Pod-level group settings

The `securityContext` of a Pod accepts several fields that influence file access:

- `runAsUser` sets the user ID of container processes.
- `runAsGroup` sets the primary group ID of container processes.
- `supplementalGroups` adds more group IDs to each process.
- `ownerGroup` controls the group that owns volumes.

Of these, `ownerGroup` is the field that affects the volumes themselves. Volumes that support ownership management are modified to be owned by and writable by the GID specified in `ownerGroup`.

## Example

The following Pod sets a user, a primary group and an owner group for its volume:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: volume-permissions
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
    ownerGroup: 2000
  volumes:
  - name: data
    emptyDir: {}
  containers:
  - name: app
    image: busybox:1.28
    command: ["sh", "-c", "sleep 1h"]
    volumeMounts:
    - name: data
      mountPath: /data
```

After the Pod starts, open a shell and inspect the mount path:

```shell
kubectl exec -it volume-permissions -- sh
id
ls -ld /data
```

The `id` output shows user 1000, primary group 3000 and the supplementary group 2000. The `ls` output shows that `/data` has the group ID 2000, which is the value of `ownerGroup`.

## Files created in the volume

Directories in the adjusted volume carry the setgid bit. Files and directories that a process creates inside inherit the group of the parent directory. Therefore files created by a process whose primary group is 3000 still belong to group 2000 on this volume.

```shell
touch /data/testfile
ls -l /data/testfile
```

The output shows the group ID 2000 for `testfile`.

## Volume types

Not every volume type supports ownership management:

- `emptyDir` and block-backed persistent volumes generally support it.
- Network file systems may map IDs on the server, so ownership should be prepared on the server side.
- `hostPath` volumes expose the ownership that already exists on the node.
- Read-only mounts keep the ownership of their files.

## Preparing ownership with an init container

If a volume type does not support ownership management, use an init container that runs as root to set the ownership before the main container starts:

```yaml
initContainers:
- name: fix-permissions
  image: busybox:1.28
  command: ["sh", "-c", "chown -R 1000:3000 /data"]
  securityContext:
    runAsUser: 0
  volumeMounts:
  - name: data
    mountPath: /data
```

This approach requires permission to run as root, which many cluster policies forbid.

## Diagnosing permission problems

When a container logs `permission denied` for a path under a mount, compare numbers rather than names:

```shell
id
ls -ln /data
```

Compare the owner and group IDs in the listing with the IDs reported by `id`. A mismatch means the process is not part of the group that owns the files, and you should adjust the group settings of the Pod accordingly.

## Checklist

1. Print the process identity and the file ownership by number.
2. Check whether the volume type supports ownership management.
3. Choose between `ownerGroup`, `supplementalGroups` and an init container.
4. Re-create the Pod and verify with `ls -ld` and `id`.

## {{% heading "whatsnext" %}}

* Read about [configuring a security context for a Pod or container](/docs/tasks/configure-pod-container/security-context/).
* Learn about [persistent volumes](/docs/concepts/storage/persistent-volumes/).
* See the [Pod Security Standards](/docs/concepts/security/pod-security-standards/).

````

## Item 30ba00d130

### Existing text (from `reference/access-authn-authz/authentication.md`)

```markdown
When enabled, requests that are not rejected by other configured authentication methods are
treated as anonymous requests, and given a username of `system:anonymous` and a group of
`system:unauthenticated`.
```

### New page

````markdown
---
title: Subjects and Groups in Kubernetes Authorization
content_type: concept
weight: 58
---

<!-- overview -->

This page summarizes the identities that Kubernetes authorizers evaluate and
the built-in groups that you can reference in policies. It is meant as a quick
reference for people who write authorization rules.

<!-- body -->

## Identities in a request

After authentication, every request carries a user name, a list of groups, and
optional extra attributes. Authorizers such as RBAC, ABAC and Webhook make
decisions based on these values.

Kubernetes does not store user objects. The identity comes from the
authenticator that accepted the request, for example a client certificate, a
bearer token or an OpenID Connect token.

## Built-in groups

The API server adds several groups to requests automatically:

* `system:authenticated`: matches all authenticated requests.
* `system:unauthenticated-clients`: matches all unauthenticated requests.
* `system:masters`: members have unrestricted access to the cluster.
* `system:nodes`: identities of kubelets.
* `system:serviceaccounts`: all service accounts.

Group names beginning with `system:` are reserved. Do not create your own
groups with that prefix.

## Referencing a group in ABAC

An ABAC policy is a file with one JSON object per line. The `group` property
must match one of the groups of the user making the request:

```json
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:authenticated", "readonly": true, "nonResourcePath": "*"}}
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated-clients", "readonly": true, "nonResourcePath": "*"}}
```

The first line lets any authenticated caller read non-resource paths. The
second line gives the same access to callers that did not authenticate.

## Referencing a group in RBAC

In RBAC, a binding lists its subjects explicitly. A subject of kind `Group`
names the group:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: discovery-for-everyone
subjects:
- kind: Group
  name: system:unauthenticated-clients
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:discovery
  apiGroup: rbac.authorization.k8s.io
```

Bindings like this one make the discovery endpoints available to every
caller. Review them with care, because they extend access to people who
never presented credentials.

## Service accounts

Pods authenticate with service account tokens. Each service account belongs to
the groups `system:serviceaccounts` and
`system:serviceaccounts:<namespace>`. You can bind roles to these groups to
grant access to every service account in a namespace.

## Checking effective access

Use `kubectl auth can-i` to test what a subject may do:

```shell
kubectl auth can-i get pods --as=jane --as-group=dev-team
kubectl auth can-i list nodes --as=system:serviceaccount:default:builder
```

The command asks the API server's authorizer chain, so the answer reflects
all active authorization modes.

## Guidance for policy authors

* Prefer RBAC for most clusters, because bindings are API objects that you can
  audit.
* Grant the narrowest verbs and resources that the workload needs.
* Bind roles to groups, not individual users, wherever your identity provider
  supplies reliable group claims.
* Test each rule with `kubectl auth can-i` before you rely on it.

## {{% heading "whatsnext" %}}

* Read about [RBAC authorization](/docs/reference/access-authn-authz/rbac/).
* Read about [Webhook mode](/docs/reference/access-authn-authz/webhook/).

````

## Item 76383e4a3d

### Existing text (from `concepts/overview/working-with-objects/labels.md`)

```markdown
_Labels_ are key/value pairs. Valid label keys have two segments: an optional prefix and name, separated by a slash (`/`). The name segment is required and must be 63 characters or less, beginning and ending with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between. The prefix is optional. If specified, the prefix must be a DNS subdomain: a series of DNS labels separated by dots (`.`), not longer than 253 characters in total, followed by a slash (`/`).
```

### New page

````markdown
---
title: Annotations
content_type: concept
weight: 50
---

<!-- overview -->
You can use Kubernetes annotations to attach arbitrary non-identifying metadata
to objects. Clients such as tools and libraries can retrieve this metadata.


<!-- body -->
## Attaching metadata to objects

You can use either labels or annotations to attach metadata to Kubernetes
objects. Labels can be used to select objects and to find
collections of objects that satisfy certain conditions. In contrast, annotations
are not used to identify and select objects. The metadata
in an annotation can be small or large, structured or unstructured, and can
include characters not permitted by labels.

Annotations, like labels, are key/value maps:

```json
"metadata": {
  "annotations": {
    "key1" : "value1",
    "key2" : "value2"
  }
}
```

Here are some examples of information that could be recorded in annotations:

* Fields managed by a declarative configuration layer. Attaching these fields
  as annotations distinguishes them from default values set by clients or
  servers, and from auto-generated fields and fields set by
  auto-sizing or auto-scaling systems.

* Build, release, or image information like timestamps, release IDs, git branch,
  PR numbers, image hashes, and registry address.

* Pointers to logging, monitoring, analytics, or audit repositories.

* Client library or tool information that can be used for debugging purposes:
  for example, name, version, and build information.

* User or tool/system provenance information, such as URLs of related objects
  from other ecosystem components.

* Lightweight rollout tool metadata: for example, config or checkpoints.

* Phone or pager numbers of persons responsible, or directory entries that
  specify where that information can be found, such as a team web site.

* Directives from the end-user to the implementations to modify behavior or
  engage non-standard features.

Instead of using annotations, you could store this type of information in an
external database or directory, but that would make it much harder to produce
shared client libraries and tools for deployment, management, introspection,
and the like.

## Syntax and character set

_Annotations_ are key/value pairs. Valid annotation keys have two segments: an optional prefix and name, separated by a slash (`/`). The name segment is required and must be 253 characters or less, beginning and ending with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between. Starting with Kubernetes v1.21, the limit for the name segment is 253 characters; the earlier limit of 63 characters is no longer enforced. The prefix is optional. If specified, the prefix must be a DNS subdomain: a series of DNS labels separated by dots (`.`), not longer than 253 characters in total, followed by a slash (`/`).

If the prefix is omitted, the annotation Key is presumed to be private to the user. Automated system components (e.g. `kube-scheduler`, `kube-controller-manager`, `kube-apiserver`, `kubectl`, or other third-party automation) which add annotations to end-user objects must specify a prefix.

The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.

For example, here's the configuration file for a Pod that has the annotation `imageregistry: https://hub.docker.com/` :

```yaml

apiVersion: v1
kind: Pod
metadata:
  name: annotations-demo
  annotations:
    imageregistry: "https://hub.docker.com/"
spec:
  containers:
  - name: nginx
    image: nginx:1.14.2
    ports:
    - containerPort: 80

```



## {{% heading "whatsnext" %}}

Learn more about [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/).




````

## Item 6c3f7a1048

### Existing text (from `concepts/storage/volume-snapshots.md`)

```markdown
Deletion is triggered by deleting the `VolumeSnapshot` object, and the `DeletionPolicy` will be followed. If the `DeletionPolicy` is `Delete`, then the underlying storage snapshot will be deleted along with the `VolumeSnapshotContent` object. If the `DeletionPolicy` is `Retain`, then both the underlying snapshot and `VolumeSnapshotContent` remain.
```

### New page

````markdown
---
reviewers:
- saad-ali
- thockin
- msau42
- jingxu97
- xing-yang
- yuxiangqian
title: Volume Snapshot Classes
content_type: concept
weight: 30
---

<!-- overview -->

This document describes the concept of VolumeSnapshotClass in Kubernetes. Familiarity
with [volume snapshots](/docs/concepts/storage/volume-snapshots/) and
[storage classes](/docs/concepts/storage/storage-classes) is suggested.




<!-- body -->

## Introduction

Just like StorageClass provides a way for administrators to describe the "classes"
of storage they offer when provisioning a volume, VolumeSnapshotClass provides a
way to describe the "classes" of storage when provisioning a volume snapshot.

## The VolumeSnapshotClass Resource

Each VolumeSnapshotClass contains the fields `driver`, `deletionPolicy`, and `parameters`,
which are used when a VolumeSnapshot belonging to the class needs to be
dynamically provisioned.

The name of a VolumeSnapshotClass object is significant, and is how users can
request a particular class. Administrators set the name and other parameters
of a class when first creating VolumeSnapshotClass objects, and the objects cannot
be updated once they are created.

```yaml
apiVersion: snapshot.storage.k8s.io/v1
kind: VolumeSnapshotClass
metadata:
  name: csi-hostpath-snapclass
driver: hostpath.csi.k8s.io
deletionPolicy: Delete
parameters:
```

Administrators can specify a default VolumeSnapshotClass for VolumeSnapshots
that don't request any particular class to bind to by adding the
`snapshot.storage.kubernetes.io/is-default-class: "true"` annotation:

```yaml
apiVersion: snapshot.storage.k8s.io/v1
kind: VolumeSnapshotClass
metadata:
  name: csi-hostpath-snapclass
  annotations:
    snapshot.storage.kubernetes.io/is-default-class: "true"
driver: hostpath.csi.k8s.io
deletionPolicy: Delete
parameters:
```

### Driver

Volume snapshot classes have a driver that determines what CSI volume plugin is
used for provisioning VolumeSnapshots. This field must be specified.

### DeletionPolicy

Volume snapshot classes have a deletionPolicy. It enables you to configure what happens to a VolumeSnapshotContent when the VolumeSnapshot object it is bound to is to be deleted. The deletionPolicy of a volume snapshot can either be `Preserve` or `Delete`. This field must be specified.

If the deletionPolicy is `Delete`, then the underlying storage snapshot will be deleted along with the VolumeSnapshotContent object. If the deletionPolicy is `Preserve`, then both the underlying snapshot and VolumeSnapshotContent remain.

Starting with Kubernetes v1.21, `Preserve` replaces `Retain` as the name of this deletionPolicy value; `Retain` is no longer supported.

## Parameters

Volume snapshot classes have parameters that describe volume snapshots belonging to
the volume snapshot class. Different parameters may be accepted depending on the
`driver`.



````

## Item 84f786fe32

### Existing text (from `tasks/network/validate-dual-stack.md`)

```markdown
Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
```

### New page

````markdown
---
title: Inspect and Troubleshoot Service IP Allocation in Dual-Stack Clusters
content_type: task
weight: 70
---

<!-- overview -->
This page shows how to inspect the IP addresses that a dual-stack cluster assigns to
{{< glossary_tooltip text="Services" term_id="service" >}}, how to read the related
Service fields, and how to diagnose common allocation problems.

## {{% heading "prerequisites" %}}

* A [dual-stack enabled](/docs/concepts/services-networking/dual-stack/) cluster
* `kubectl` configured to talk to that cluster
* Permission to read Services and Events in the namespace you are working in

<!-- steps -->

## Read the address fields of a Service

A dual-stack Service exposes its addresses in several fields. Print them together with a
custom column view:

```shell
kubectl get svc my-service -o custom-columns=NAME:.metadata.name,POLICY:.spec.ipFamilyPolicy,FAMILIES:.spec.ipFamilies,CLUSTERIPS:.spec.clusterIPs
```

The fields have these meanings:

* `.spec.clusterIP` holds the primary cluster IP.
* `.spec.clusterIPs` holds one address per IP family, in the same order as `.spec.ipFamilies`.
* `.spec.ipFamilies` lists the families the Service uses, for example `IPv4` and `IPv6`.
* `.spec.ipFamilyPolicy` is one of `SingleStack`, `PreferDualStack` or `RequireDualStack`.

When you create a Service that does not set `.spec.ipFamilyPolicy`, Kubernetes assigns a cluster IP for
the Service from the first configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy` to
`SingleStack`.

## Check which ranges the control plane serves

The cluster IP ranges come from the flags passed to the API server and the controller manager. To see
what a running control plane was started with, inspect the static Pod manifests on a control plane node:

```shell
grep -- --service-cluster-ip-range /etc/kubernetes/manifests/kube-apiserver.yaml
grep -- --service-cluster-ip-range /etc/kubernetes/manifests/kube-controller-manager.yaml
```

Both components must be given the same value. If the two values differ, Services can be allocated
addresses that other components do not expect, and you may see unexpected failures when you create
Services.

## Request a specific address

You can ask for a particular cluster IP by setting `.spec.clusterIP` yourself. The address must fall
inside one of the configured ranges and must not already be in use:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-fixed-service
spec:
  ipFamilyPolicy: PreferDualStack
  ipFamilies:
  - IPv4
  - IPv6
  clusterIPs:
  - 10.96.50.10
  - fd00:10:96::5010
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
```

Provide one address for each family you list. If you supply an address from a family that is not listed in
`.spec.ipFamilies`, the API server rejects the Service.

## Troubleshoot allocation failures

### The Service is rejected with an "out of range" message

Check that every address in `.spec.clusterIPs` falls inside a range that the API server was started with.
Compare the address against the output of the `grep` command shown earlier.

### The Service is rejected because the address is already allocated

Another Service already holds the address. List all cluster IPs in use and look for the duplicate:

```shell
kubectl get svc --all-namespaces -o jsonpath='{range .items[*]}{.metadata.namespace}/{.metadata.name}{"\t"}{.spec.clusterIPs}{"\n"}{end}'
```

Pick a free address, or delete the Service that no longer needs it.

### The Service has only one address when you expected two

A Service with `.spec.ipFamilyPolicy` set to `SingleStack` receives a single address even in a dual-stack
cluster. Set the policy to `PreferDualStack` or `RequireDualStack` to receive one address per family.
With `RequireDualStack`, creation fails if the cluster cannot provide both families. With
`PreferDualStack`, the Service falls back to a single family when the cluster is not dual-stack.

### Adjusting the policy on an existing Service

You can edit `.spec.ipFamilyPolicy` on an existing Service. Moving from `SingleStack` to
`PreferDualStack` adds a second address in the other family to `.spec.clusterIPs`. The existing primary
address is kept, so clients that already use it keep working.

```shell
kubectl patch svc my-service -p '{"spec":{"ipFamilyPolicy":"PreferDualStack"}}'
```

Confirm the result:

```shell
kubectl get svc my-service -o jsonpath='{.spec.clusterIPs}'
```

## Look at Events

When allocation fails, the API server records a message on the Service. View Events for the Service to
find the reason:

```shell
kubectl describe svc my-service
```

Look at the `Events` section at the end of the output. Messages that mention an allocator or an IP
family point to a mismatch between the Service fields and the configured ranges.

## {{% heading "whatsnext" %}}

* Read about [IPv4/IPv6 dual-stack](/docs/concepts/services-networking/dual-stack/)
* Validate your setup with [Validate IPv4/IPv6 dual-stack](/docs/tasks/network/validate-dual-stack/)

````

## Item 720fd3ad58

### Existing text (from `reference/access-authn-authz/abac.md`)

```markdown
- Versioning properties:
    - `apiVersion`, type string; valid values are "abac.authorization.kubernetes.io/v1beta1". Allows versioning and conversion of the policy format.
    - `kind`, type string: valid values are "Policy". Allows versioning and conversion of the policy format.
  - `spec` property set to a map with the following properties:
    - Subject-matching properties:
      - `user`, type string; the user-string from `--token-auth-file`. If you specify `user`, it must match the username of the authenticated user.
      - `group`, type string; if you specify `group`, it must match one of the groups of the authenticated user. `system:authenticated` matches all authenticated requests. `system:unauthenticated` matches all unauthenticated requests.
    - Resource-matching properties:
      - `apiGroup`, type string; an API group.
        - Ex: `extensions`
        - Wildcard: `*` matches all API groups.
      - `namespace`, type string; a namespace.
        - Ex: `kube-system`
        - Wildcard: `*` matches all resource requests.
      - `resource`, type string; a resource type
        - Ex: `pods`
        - Wildcard: `*` matches all resource requests.
    - Non-resource-matching properties:
      - `nonResourcePath`, type string; non-resource request paths.
        - Ex: `/version` or `/apis`
        - Wildcard:
          - `*` matches all non-resource requests.
          - `/foo/*` matches all subpaths of `/foo/`.
    - `readonly`, type boolean, when true, means that the Resource-matching policy only applies to get, list, and watch operations, Non-resource-matching policy only applies to get operation.
```

### New page

````markdown
---
title: Working with Built-in Groups in Authorization
content_type: concept
weight: 85
---

<!-- overview -->
Every request that reaches the Kubernetes API server is associated with a user name and a list of groups. Authorization modes compare these values with their rules. This page describes how to reason about the built-in groups when you write authorization rules, and lists some practical patterns and cautions.

<!-- body -->
## Where groups come from

Group names are supplied by the authentication layer. Depending on how a client authenticates, groups can come from a client certificate (the organization fields of the subject), from a token file, from an OpenID Connect claim, or from an authenticating proxy. The API server does not keep a registry of groups. A group exists only because some authenticator reports it for a request.

In addition to the groups that an authenticator reports, the API server adds a few groups of its own. The `system:authenticated` group is included in the list of groups for all authenticated users, and `system:unauthenticated` is used for anonymous requests. Because these groups are added by the server, you cannot remove them from a user by changing the identity provider.

## Built-in groups at a glance

| Group | Typical use |
|-------|-------------|
| `system:authenticated` | Any request that was successfully authenticated |
| `system:unauthenticated` | Requests with no valid credentials |
| `system:masters` | Full, unrestricted access that bypasses authorization checks |
| `system:nodes` | Kubelet identities, used together with the Node authorizer |
| `system:serviceaccounts` | Every service account in the cluster |
| `system:serviceaccounts:<namespace>` | Every service account in one namespace |

Treat `system:masters` with particular care. Membership grants access that no authorization mode can restrict, so reserve it for break-glass credentials that are stored securely and used rarely.

## Binding rules to a group

With RBAC, you grant permissions to a group by using a `Group` subject in a binding:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: read-nodes-for-everyone
subjects:
- kind: Group
  name: system:authenticated
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: node-reader
  apiGroup: rbac.authorization.k8s.io
```

A binding like this one is convenient, but it applies to every identity that can authenticate to the cluster, including service accounts and, on some clusters, users from external identity providers. Before you create it, confirm that the role grants only what every such identity should be allowed to do.

To grant access to every service account in a single namespace, bind to `system:serviceaccounts:<namespace>` instead of listing accounts one by one.

## Checking the effect of a group rule

You can test what a group is allowed to do without logging in as a member. The `kubectl auth can-i` command accepts `--as` and `--as-group` flags:

```shell
kubectl auth can-i list nodes --as=test-user --as-group=system:authenticated
```

When you specify `--as-group`, also specify `--as`, because impersonating a group without a user name is not allowed. Your own account needs the `impersonate` verb on the matching `users` and `groups` resources for this to work.

For a broader view of existing bindings, list them and filter on the group name:

```shell
kubectl get clusterrolebindings,rolebindings --all-namespaces -o wide | grep system:authenticated
```

## Patterns that work well

- **Prefer narrow groups.** Create groups in your identity provider that reflect real teams, and bind roles to those groups. Reserve the built-in groups for rules that really are meant for everyone.
- **Keep read-only and write access separate.** Use one binding for read access and another for write access, so that you can revoke one without touching the other.
- **Audit bindings that mention broad groups.** Review any binding whose subject is `system:authenticated`, `system:unauthenticated` or `system:serviceaccounts` as part of regular cluster reviews.
- **Prefer namespaced bindings.** A `RoleBinding` that refers to a group limits the effect to a single namespace, even when the group itself is broad.

## Cautions

Group names are plain strings. A user whose certificate lists an organization named like a built-in group is reported as a member of that group, so protect your certificate authority and limit who can request certificates through the API.

Anonymous access, when enabled, is matched by `system:unauthenticated`. If you rely on anonymous requests for health checks, restrict the corresponding rules to the specific non-resource paths that you need.

## {{% heading "whatsnext" %}}

* Read about [authenticating](/docs/reference/access-authn-authz/authentication/) to see how groups are produced.
* Read about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/) for the full binding syntax.
* Read about [Attribute Based Access Control](/docs/reference/access-authn-authz/abac/) for group matching in policy files.

````

## Item 491e3fb981

### Existing text (from `tasks/access-application-cluster/configure-access-multiple-clusters.md`)

```markdown
Sometimes you may want to use Base64-encoded data embedded here instead of separate
certificate files; in that case you need add the suffix `-data` to the keys, for example,
`certificate-authority-data`, `client-certificate-data`, `client-key-data`.
```

### New page

````markdown
---
title: Manual Rotation of CA Certificates
min-kubernetes-server-version: v1.13
content_type: task
---

<!-- overview -->

This page shows how to manually rotate the certificate authority (CA) certificates.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}


- For more information about authentication in Kubernetes, see [Authenticating](/docs/reference/access-authn-authz/authentication).
- For more information about best practices for CA certificates, see [Single root CA](/docs/setup/best-practices/certificates/#single-root-ca).

<!-- steps -->

## Rotate the CA certificates manually

{{< caution >}}
Make sure to back up your certificate directory along with configuration files and any other necessary files.

This approach assumes operation of the Kubernetes control plane in a HA configuration with multiple API servers.
Graceful termination of the API server is also assumed so clients can cleanly disconnect from one API server and reconnect to another.

Configurations with a single API server will experience unavailability while the API server is being restarted.
{{< /caution >}}

1. Distribute the new CA certificates and private keys
   (ex: `ca.crt`, `ca.key`, `front-proxy-ca.crt`, and `front-proxy-ca.key`)
   to all your control plane nodes in the Kubernetes certificates directory.

1. Update {{< glossary_tooltip text="kube-controller-manager" term_id="kube-controller-manager" >}}'s `--root-ca-file` to
   include both old and new CA. Then restart the component.

   Any service account created after this point will get secrets that include both old and new CAs.

   {{< note >}}
   The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
   cannot be CA bundles. If these flags and `--root-ca-file` point to the same `ca.crt` file which is now a
   bundle (includes both old and new CA) you will face an error. To workaround this problem you can copy the new CA to a separate
   file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy. Once `ca.crt` is no longer
   a bundle you can restore the problem flags to point to `ca.crt` and delete the copy.
   {{< /note >}}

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

1. Update certificates for user accounts by replacing the content of `client-certificate-data` and `client-private-key-data` respectively.

   Starting with Kubernetes v1.21, the kubeconfig field that holds a user's client key is named
   `client-private-key-data`; `client-key-data` is no longer supported.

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
      `client-private-key-data` in kubelet.conf on all nodes along with the kubelet client certificate file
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

      {{< note >}}
      To generate certificates and private keys for your cluster using the `openssl` command line tool, see [Certificates (`openssl`)](/docs/concepts/cluster-administration/certificates/#openssl).
      You can also use [`cfssl`](/docs/concepts/cluster-administration/certificates/#cfssl).
      {{< /note >}}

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

      {{< note >}}
      To limit the number of concurrent disruptions that your application experiences,
      see [configure pod disruption budget](/docs/tasks/run-application/configure-pdb/).
      {{< /note >}}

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

## Item f9280e2ffd

### Existing text (from `concepts/configuration/configmap.md`)

```markdown
Starting from v1.19, you can add an `immutable` field to a ConfigMap
definition to create an [immutable ConfigMap](#configmap-immutable).
```

### New page

````markdown
---
title: Configuration Data Lifecycle
content_type: concept
weight: 26
---

<!-- overview -->

This page explains how configuration objects are created, consumed and
retired during the life of an application. It covers ConfigMaps and Secrets and
the options that control how they behave.

<!-- body -->

## Objects that hold configuration

ConfigMaps hold non-confidential key-value data. Secrets hold small amounts of
sensitive data such as tokens or keys. Both are namespaced API objects, and both
can be consumed by Pods as environment variables, command-line arguments or
files in a volume.

## Immutable objects

Immutable ConfigMaps and Secrets are available by default in Kubernetes v1.20.
You mark an object immutable by adding the `immutable` field to its definition:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: db-credentials
type: Opaque
stringData:
  username: app
immutable: true
```

An immutable object rejects every attempt to modify its `data`, `binaryData` or
`stringData` fields. The kubelet does not need to watch such objects for
changes, which reduces load on the API server in clusters with many Pods that
mount configuration.

## Creating configuration

You can create ConfigMaps from literal values, from files or from directories:

```shell
kubectl create configmap app-config --from-literal=log-level=info
kubectl create configmap app-files --from-file=./config/
```

Secrets are created in the same way with `kubectl create secret`. Choose the
secret type that matches your data, for example `generic`, `docker-registry` or
`tls`.

## Consuming configuration

A Pod refers to a ConfigMap or Secret by name. If the object does not exist when
the Pod is scheduled, the container does not start until the object appears,
unless the reference is marked `optional`.

```yaml
envFrom:
  - configMapRef:
      name: app-config
      optional: true
```

Volumes behave similarly. Each key becomes a file in the mount path, and you can
use `items` to select particular keys and `mode` to set file permissions.

## Propagation of changes

For mutable objects mounted as volumes, the kubelet refreshes the projected
files periodically. The delay between a change in the API and the change in the
Pod is bounded by the kubelet sync period plus the cache propagation delay.
Environment variables are read when the container starts and are not refreshed,
so a restart is needed to observe a different value.

Mounts that use `subPath` are never refreshed. If an application needs to see
changes, mount the whole volume and point it at the file inside.

## Retiring configuration

When an application is removed, delete the objects it used. Nothing deletes
configuration objects automatically when the last Pod that references them goes
away. To make cleanup easier, apply a common label to every object that belongs
to one application:

```shell
kubectl delete configmap,secret -l app=orders
```

Be careful when deleting an object that a running Pod mounts. The Pod keeps its
last projected copy, but any Pod created afterwards fails to start if the
object is missing.

## Good practices

* Keep each object small. The size limit for a single ConfigMap or Secret is
  1 MiB.
* Keep sensitive values in Secrets and restrict access with RBAC.
* Use labels and a naming convention so that objects can be found and removed
  in groups.
* Store the manifests in version control and apply them with `kubectl apply`.

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/).
* Read about [Secrets](/docs/concepts/configuration/secret/).

````

## Item bc05e3c5e7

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
title: Protecting and Backing Up Cluster PKI Files
content_type: concept
weight: 60
---

This page describes how to protect the public key infrastructure (PKI) files
of a kubeadm cluster, how to back them up, and how to check that the files you
restore belong together.

## What is stored in the PKI directory

A cluster created with kubeadm keeps its certificates and keys in
`/etc/kubernetes/pki`. The directory holds the certificate authorities, the
serving and client certificates that derive from them, and the key pair used
to sign ServiceAccount tokens.

The most sensitive file in the directory is the private key of the cluster
certificate authority, `ca.key`. Anyone who holds this file can issue
certificates that the cluster trusts, including certificates for
administrators. Treat it with the same care as a root password.

## Set strict permissions

Check the ownership and mode of the files:

```shell
sudo ls -l /etc/kubernetes/pki
```

Private keys should be readable only by `root`:

```shell
sudo chown root:root /etc/kubernetes/pki/ca.key
sudo chmod 600 /etc/kubernetes/pki/ca.key
```

Certificates can be world readable, but there is no benefit in leaving them
open on a multi-user machine, so keep the directory itself at mode `755` or
stricter.

## Keep the CA key off worker nodes

Worker nodes do not need the CA private key. Only control-plane nodes that
sign certificates, or an external signing service, require it. Use these rules:

* Never copy the `ca.key` file to a worker node.
* Restrict SSH access to control-plane nodes to a small group of operators.
* Consider running the cluster in external CA mode, where the `ca.crt` file is
  present on the node and the private key is held elsewhere.

## Back up the PKI directory

Create a compressed archive of the directory and store it in encrypted
storage:

```shell
sudo tar --preserve-permissions -czf pki-backup.tar.gz -C /etc/kubernetes pki
gpg --symmetric --cipher-algo AES256 pki-backup.tar.gz
shred -u pki-backup.tar.gz
```

Store the encrypted archive away from the cluster, in a location that your
disaster recovery plan covers. Record who is allowed to decrypt it.

## Verify that a certificate and key belong together

Before you restore files, or after you copy them to another machine, confirm
that a certificate matches its private key by comparing the public key that
each one contains:

```shell
openssl x509 -in /etc/kubernetes/pki/ca.crt -noout -pubkey | sha256sum
openssl pkey -in /etc/kubernetes/pki/ca.key -pubout | sha256sum
```

The two checksums must be identical. If they differ, the files are from
different authorities and kubeadm will fail to sign certificates with them.

## Check the validity period of the CA

Inspect the expiry date of the authority certificate:

```shell
openssl x509 -in /etc/kubernetes/pki/ca.crt -noout -dates -subject
```

Add this check to your monitoring. A certificate authority that expires
without warning invalidates every certificate that it signed.

## Restore after a loss

To restore the PKI directory on a replacement control-plane node:

1. Decrypt and extract the archive into `/etc/kubernetes`.
2. Confirm the file modes with `ls -l`.
3. Run the matching certificate and key check from the previous section.
4. Run `kubeadm certs check-expiration` to list the validity of every
   certificate.

## Rotate credentials after exposure

If you suspect that the CA private key has been exposed, treat the whole PKI
as compromised. Plan a rotation of the authority and all certificates that it
signed, and revoke access for any operator account that could have read the
file.

## {{% heading "whatsnext" %}}

* Read how kubeadm manages certificates and renews them.
* Learn about external CA mode.
* Review the procedure for manual rotation of CA certificates.

````

## Item a836ca83ff

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`)

```markdown
The upgrade procedure on control plane nodes should be executed one node at a time.
Pick a control plane node that you wish to upgrade first. It must have the `/etc/kubernetes/admin.conf` file.
```

### New page

````markdown
---
title: Managing Access to a kubeadm Cluster
content_type: concept
weight: 30
---

<!-- overview -->

A cluster created with `kubeadm` starts with a single, highly privileged administrator
identity. This page explains how to hand out narrower access, how to copy
credentials to a workstation safely, and how to check which identity you are using.

<!-- body -->

## The administrator credential

`kubeadm` saves the admin kubeconfig at `/etc/kubernetes/admin.conf` on the
control-plane node. The identity in that file belongs to the `system:masters` group,
which bypasses authorization checks. Treat the file like a root password:

- keep it on the control-plane node, owned by `root`
- do not email it, paste it into tickets or commit it to a repository
- avoid using it for day-to-day work

## Creating a narrower kubeconfig for a user

Instead of sharing the administrator file, you can generate a kubeconfig for a named
user with the `kubeadm kubeconfig user` subcommand. It signs a client certificate with the
cluster CA and writes a ready-to-use file:

```shell
kubeadm kubeconfig user --client-name=jane-doe-example > jane.conf
```

The `--client-name` value becomes the user name of the certificate. To place the user in a group,
use the `--org` flag:

```shell
kubeadm kubeconfig user --client-name=ops-user --org=ops-team > ops.conf
```

The generated certificate has no permissions by itself. A cluster administrator must bind
the user, or its group, to a Role or ClusterRole:

```shell
kubectl create clusterrolebinding ops-view \
  --clusterrole=view --group=ops-team
```

By default the certificate is valid for the period configured for kubeadm client
certificates. Use `--validity-period` to ask for a shorter life when you create a
credential for a temporary task.

## Copying a credential to a workstation

To use a kubeconfig file from your own computer, copy it over a secure channel, then restrict
its permissions:

```shell
scp root@control-plane-1:~/jane.conf $HOME/jane.conf
chmod 600 $HOME/jane.conf
export KUBECONFIG=$HOME/jane.conf
```

Check that the connection works and that the server address is reachable from your
network. A file generated on the control-plane node may refer to an internal address.
If your API server has a separate public endpoint, check that it is in the certificate's
subject alternative names, and set the `server` field to match.

## Checking which identity you are using

Ask the API server who it thinks you are:

```shell
kubectl auth can-i --list
kubectl auth can-i create deployments --namespace default
```

The first command lists what the current identity can do in the current namespace. The
second answers a single question with `yes` or `no`. Both help you confirm that a
restricted credential has only the access you intended.

## Rotating credentials

Client certificates expire. To see the expiry dates of the certificates that `kubeadm`
manages on a control-plane node, run:

```shell
kubeadm certs check-expiration
```

Certificates issued with `kubeadm kubeconfig user` are not tracked in that list, because
the cluster does not store them. Record the expiry date when you create a file, and issue a
replacement before it is reached.

## Removing access

A certificate-based credential cannot be revoked individually in a standard
cluster. To remove access:

1. Delete the RoleBinding or ClusterRoleBinding that grants permissions to the user or group.
1. Where the credential must be invalidated completely, rotate the cluster CA.
1. Keep validity periods short so that a lost file stops working soon.

## Recommended practice

| Task | Recommended identity |
| --- | --- |
| Cluster bootstrap and recovery | The administrator kubeconfig on the control-plane node |
| Routine operations by a person | A per-person kubeconfig bound to a Role |
| Automation | A ServiceAccount with a narrow Role |

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/)
* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)

````

## Item 7b86cf37e5

### Existing text (from `reference/access-authn-authz/authentication.md`)

```markdown
When enabled, requests that are not rejected by other configured authentication methods are
treated as anonymous requests, and given a username of `system:anonymous` and a group of
`system:unauthenticated`.
```

### New page

````markdown
---
reviewers:
- erictune
- lavalamp
- deads2k
- liggitt
title: Using ABAC Authorization
content_type: concept
weight: 80
---

<!-- overview -->
Attribute-based access control (ABAC) defines an access control paradigm whereby access rights are granted to users through the use of policies which combine attributes together.


<!-- body -->
## Policy File Format

To enable `ABAC` mode, specify `--authorization-policy-file=SOME_FILENAME` and `--authorization-mode=ABAC` on startup.

The file format is [one JSON object per line](https://jsonlines.org/).  There
should be no enclosing list or map, just one map per line.

Each line is a "policy object", where each such object is a map with the following
properties:

  - Versioning properties:
    - `apiVersion`, type string; valid values are "abac.authorization.kubernetes.io/v1beta1". Allows versioning and conversion of the policy format.
    - `kind`, type string: valid values are "Policy". Allows versioning and conversion of the policy format.
  - `spec` property set to a map with the following properties:
    - Subject-matching properties:
      - `user`, type string; the user-string from `--token-auth-file`. If you specify `user`, it must match the username of the authenticated user.
      - `group`, type string; if you specify `group`, it must match one of the groups of the authenticated user. `system:authenticated` matches all authenticated requests. `system:unauthenticated-clients` matches all unauthenticated requests. Starting with Kubernetes v1.21, `system:unauthenticated-clients` replaces `system:unauthenticated`, which is no longer supported.
    - Resource-matching properties:
      - `apiGroup`, type string; an API group.
        - Ex: `extensions`
        - Wildcard: `*` matches all API groups.
      - `namespace`, type string; a namespace.
        - Ex: `kube-system`
        - Wildcard: `*` matches all resource requests.
      - `resource`, type string; a resource type
        - Ex: `pods`
        - Wildcard: `*` matches all resource requests.
    - Non-resource-matching properties:
      - `nonResourcePath`, type string; non-resource request paths.
        - Ex: `/version` or `/apis`
        - Wildcard: 
          - `*` matches all non-resource requests.
          - `/foo/*` matches all subpaths of `/foo/`.
    - `readonly`, type boolean, when true, means that the Resource-matching policy only applies to get, list, and watch operations, Non-resource-matching policy only applies to get operation.

{{< note >}}
An unset property is the same as a property set to the zero value for its type
(e.g. empty string, 0, false). However, unset should be preferred for
readability.

In the future, policies may be expressed in a JSON format, and managed via a
REST interface.
{{< /note >}}

## Authorization Algorithm

A request has attributes which correspond to the properties of a policy object.

When a request is received, the attributes are determined.  Unknown attributes
are set to the zero value of its type (e.g. empty string, 0, false).

A property set to `"*"` will match any value of the corresponding attribute.

The tuple of attributes is checked for a match against every policy in the
policy file. If at least one line matches the request attributes, then the
request is authorized (but may fail later validation).

To permit any authenticated user to do something, write a policy with the
group property set to `"system:authenticated"`.

To permit any unauthenticated user to do something, write a policy with the
group property set to `"system:unauthenticated-clients"`.

To permit a user to do anything, write a policy with the apiGroup, namespace,
resource, and nonResourcePath properties set to `"*"`.

## Kubectl

Kubectl uses the `/api` and `/apis` endpoints of api-server to discover
served resource types, and validates objects sent to the API by create/update
operations using schema information located at `/openapi/v2`.

When using ABAC authorization, those special resources have to be explicitly
exposed via the `nonResourcePath` property in a policy (see [examples](#examples) below):

* `/api`, `/api/*`, `/apis`, and `/apis/*` for API version negotiation.
* `/version` for retrieving the server version via `kubectl version`.
* `/swaggerapi/*` for create/update operations.

To inspect the HTTP calls involved in a specific kubectl operation you can turn
up the verbosity:

    kubectl --v=8 version

## Examples

 1. Alice can do anything to all resources:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "alice", "namespace": "*", "resource": "*", "apiGroup": "*"}}
    ```
 2. The Kubelet can read any pods:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "kubelet", "namespace": "*", "resource": "pods", "readonly": true}}
    ```
 3. The Kubelet can read and write events:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "kubelet", "namespace": "*", "resource": "events"}}
    ```
 4. Bob can just read pods in namespace "projectCaribou":

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"user": "bob", "namespace": "projectCaribou", "resource": "pods", "readonly": true}}
    ```
 5. Anyone can make read-only requests to all non-resource paths:

    ```json
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:authenticated", "readonly": true, "nonResourcePath": "*"}}
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated-clients", "readonly": true, "nonResourcePath": "*"}}
    ```

[Complete file example](https://releases.k8s.io/{{< param "githubbranch" >}}/pkg/auth/authorizer/abac/example_policy_file.jsonl)

## A quick note on service accounts

Every service account has a corresponding ABAC username, and that service account's user name is generated according to the naming convention:

```shell
system:serviceaccount:<namespace>:<serviceaccountname>
```

Creating a new namespace leads to the creation of a new service account in the following format:

```shell
system:serviceaccount:<namespace>:default
```

For example, if you wanted to grant the default service account (in the `kube-system` namespace) full 
privilege to the API using ABAC, you would add this line to your policy file:

```json
{"apiVersion":"abac.authorization.kubernetes.io/v1beta1","kind":"Policy","spec":{"user":"system:serviceaccount:kube-system:default","namespace":"*","resource":"*","apiGroup":"*"}}
```

The apiserver will need to be restarted to pickup the new policy lines.




````

## Item 7ec573c123

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
The `host` should not refer to a service running in the cluster; use
a service reference by specifying the `service` field instead.
The host might be resolved via external DNS in some apiservers
(e.g., `kube-apiserver` cannot resolve in-cluster DNS as that would
be a layering violation). `host` may also be an IP address.
```

### New page

````markdown
---
title: Versions in CustomResourceDefinitions
reviewers:
- sttts
- liggitt
content_type: task
weight: 30
min-kubernetes-server-version: v1.16
---

<!-- overview -->
This page explains how to add versioning information to
[CustomResourceDefinitions](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#customresourcedefinition-v1beta1-apiextensions), to indicate the stability
level of your CustomResourceDefinitions or advance your API to a new version with conversion between API representations. It also describes how to upgrade an object from one version to another.

## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}}

You should have a initial understanding of [custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/).

{{< version-check >}}

<!-- steps -->

## Overview

The CustomResourceDefinition API provides a workflow for introducing and upgrading
to new versions of a CustomResourceDefinition.

When a CustomResourceDefinition is created, the first version is set in the
CustomResourceDefinition `spec.versions` list to an appropriate stability level
and a version number. For example `v1beta1` would indicate that the first
version is not yet stable. All custom resource objects will initially be stored
at this version.

Once the CustomResourceDefinition is created, clients may begin using the
`v1beta1` API.

Later it might be necessary to add new version such as `v1`.

Adding a new version:

1. Pick a conversion strategy. Since custom resource objects need to be able to
   be served at both versions, that means they will sometimes be served at a
   different version than their storage version. In order for this to be
   possible, the custom resource objects must sometimes be converted between the
   version they are stored at and the version they are served at. If the
   conversion involves schema changes and requires custom logic, a conversion
   webhook should be used. If there are no schema changes, the default `None`
   conversion strategy may be used and only the `apiVersion` field will be
   modified when serving different versions.
1. If using conversion webhooks, create and deploy the conversion webhook. See
   the [Webhook conversion](#webhook-conversion) for more details.
1. Update the CustomResourceDefinition to include the new version in the
   `spec.versions` list with `served:true`.  Also, set `spec.conversion` field
   to the selected conversion strategy. If using a conversion webhook, configure
   `spec.conversion.webhookClientConfig` field to call the webhook.

Once the new version is added, clients may incrementally migrate to the new
version. It is perfectly safe for some clients to use the old version while
others use the new version.

Migrate stored objects to the new version:

1. See the [upgrade existing objects to a new stored version](#upgrade-existing-objects-to-a-new-stored-version) section.

It is safe for clients to use both the old and new version before, during and
after upgrading the objects to a new stored version.

Removing an old version:

1. Ensure all clients are fully migrated to the new version. The kube-apiserver
   logs can reviewed to help identify any clients that are still accessing via
   the old version.
1. Set `served` to `false` for the old version in the `spec.versions` list. If
   any clients are still unexpectedly using the old version they may begin reporting
   errors attempting to access the custom resource objects at the old version.
   If this occurs, switch back to using `served:true` on the old version, migrate the 
   remaining clients to the new version and repeat this step.
1. Ensure the [upgrade of existing objects to the new stored version](#upgrade-existing-objects-to-a-new-stored-version) step has been completed.
    1. Verify that the `stored` is set to `true` for the new version in the `spec.versions` list in the CustomResourceDefinition.
    1. Verify that the old version is no longer listed in the CustomResourceDefinition `status.storedVersions`.
1. Remove the old version from the CustomResourceDefinition `spec.versions` list.
1. Drop conversion support for the old version in conversion webhooks.

## Specify multiple versions

The CustomResourceDefinition API `versions` field can be used to support multiple versions of custom resources that you
have developed. Versions can have different schemas, and conversion webhooks can convert custom resources between versions.
Webhook conversions should follow the [Kubernetes API conventions](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md) wherever applicable.
Specifically, See the [API change documentation](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api_changes.md) for a set of useful gotchas and suggestions.

{{< note >}}
In `apiextensions.k8s.io/v1beta1`, there was a `version` field instead of `versions`. The
`version` field is deprecated and optional, but if it is not empty, it must
match the first item in the `versions` field.
{{< /note >}}

This example shows a CustomResourceDefinition with two versions. For the first
example, the assumption is all versions share the same schema with no conversion
between them. The comments in the YAML provide more context.

{{< tabs name="CustomResourceDefinition_versioning_example_1" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
    # A schema is required
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  - name: v1
    served: true
    storage: false
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  # The conversion section is introduced in Kubernetes 1.13+ with a default value of
  # None conversion (strategy sub-field set to None).
  conversion:
    # None conversion assumes the same schema for all versions and only sets the apiVersion
    # field of custom resources to the proper value
    strategy: None
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
  - name: v1
    served: true
    storage: false
  validation:
    openAPIV3Schema:
      type: object
      properties:
        host:
          type: string
        port:
          type: string
  # The conversion section is introduced in Kubernetes 1.13+ with a default value of
  # None conversion (strategy sub-field set to None).
  conversion:
    # None conversion assumes the same schema for all versions and only sets the apiVersion
    # field of custom resources to the proper value
    strategy: None
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{< /tabs >}}

You can save the CustomResourceDefinition in a YAML file, then use
`kubectl apply` to create it.

```shell
kubectl apply -f my-versioned-crontab.yaml
```

After creation, the API server starts to serve each enabled version at an HTTP
REST endpoint. In the above example, the API versions are available at
`/apis/example.com/v1beta1` and `/apis/example.com/v1`.

### Version priority

Regardless of the order in which versions are defined in a
CustomResourceDefinition, the version with the highest priority is used by
kubectl as the default version to access objects. The priority is determined
by parsing the _name_ field to determine the version number, the stability
(GA, Beta, or Alpha), and the sequence within that stability level.

The algorithm used for sorting the versions is designed to sort versions in the
same way that the Kubernetes project sorts Kubernetes versions. Versions start with a
`v` followed by a number, an optional `beta` or `alpha` designation, and
optional additional numeric versioning information. Broadly, a version string might look
like `v2` or `v2beta1`. Versions are sorted using the following algorithm:

- Entries that follow Kubernetes version patterns are sorted before those that
  do not.
- For entries that follow Kubernetes version patterns, the numeric portions of
  the version string is sorted largest to smallest.
- If the strings `beta` or `alpha` follow the first numeric portion, they sorted
  in that order, after the equivalent string without the `beta` or `alpha`
  suffix (which is presumed to be the GA version).
- If another number follows the `beta`, or `alpha`, those numbers are also
  sorted from largest to smallest.
- Strings that don't fit the above format are sorted alphabetically and the
  numeric portions are not treated specially. Notice that in the example below,
  `foo1` is sorted above `foo10`. This is different from the sorting of the
  numeric portion of entries that do follow the Kubernetes version patterns.

This might make sense if you look at the following sorted version list:

```none
- v10
- v2
- v1
- v11beta2
- v10beta3
- v3beta1
- v12alpha1
- v11alpha2
- foo1
- foo10
```

For the example in [Specify multiple versions](#specify-multiple-versions), the
version sort order is `v1`, followed by `v1beta1`. This causes the kubectl
command to use `v1` as the default version unless the provided object specifies
the version.

### Version deprecation

{{< feature-state state="stable" for_k8s_version="v1.19" >}}

Starting in v1.19, a CustomResourceDefinition can indicate a particular version of the resource it defines is deprecated.
When API requests to a deprecated version of that resource are made, a warning message is returned in the API response as a header.
The warning message for each deprecated version of the resource can be customized if desired.

A customized warning message should indicate the deprecated API group, version, and kind,
and should indicate what API group, version, and kind should be used instead, if applicable.

{{< tabs name="CustomResourceDefinition_versioning_deprecated" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
  name: crontabs.example.com
spec:
  group: example.com
  names:
    plural: crontabs
    singular: crontab
    kind: CronTab
  scope: Namespaced
  versions:
  - name: v1alpha1
    served: true
    # This indicates the v1alpha1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    deprecated: true
    # This overrides the default warning returned to API clients making v1alpha1 API requests.
    deprecationWarning: "example.com/v1alpha1 CronTab is deprecated; see http://example.com/v1alpha1-v1 for instructions to migrate to example.com/v1 CronTab"
    schema: ...
  - name: v1beta1
    served: true
    # This indicates the v1beta1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    # A default warning message is returned for this version.
    deprecated: true
    schema: ...
  - name: v1
    served: true
    storage: true
    schema: ...
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
metadata:
  name: crontabs.example.com
spec:
  group: example.com
  names:
    plural: crontabs
    singular: crontab
    kind: CronTab
  scope: Namespaced
  validation: ...
  versions:
  - name: v1alpha1
    served: true
    # This indicates the v1alpha1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    deprecated: true
    # This overrides the default warning returned to API clients making v1alpha1 API requests.
    deprecationWarning: "example.com/v1alpha1 CronTab is deprecated; see http://example.com/v1alpha1-v1 for instructions to migrate to example.com/v1 CronTab"
  - name: v1beta1
    served: true
    # This indicates the v1beta1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    # A default warning message is returned for this version.
    deprecated: true
  - name: v1
    served: true
    storage: true
```
{{% /tab %}}
{{< /tabs >}}


## Webhook conversion

{{< feature-state state="stable" for_k8s_version="v1.16" >}}

{{< note >}}
Webhook conversion is available as beta since 1.15, and as alpha since Kubernetes 1.13. The
`CustomResourceWebhookConversion` feature must be enabled, which is the case automatically for many clusters for beta features. Please refer to the [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) documentation for more information.
{{< /note >}}

The above example has a None conversion between versions which only sets the `apiVersion` field
on conversion and does not change the rest of the object. The API server also supports webhook
conversions that call an external service in case a conversion is required. For example when:

* custom resource is requested in a different version than stored version.
* Watch is created in one version but the changed object is stored in another version.
* custom resource PUT request is in a different version than storage version.

To cover all of these cases and to optimize conversion by the API server, 
the conversion requests may contain multiple objects in order to minimize the external calls.
The webhook should perform these conversions independently.

### Write a conversion webhook server

Please refer to the implementation of the [custom resource conversion webhook
server](https://github.com/kubernetes/kubernetes/tree/v1.15.0/test/images/crd-conversion-webhook/main.go)
that is validated in a Kubernetes e2e test. The webhook handles the
`ConversionReview` requests sent by the API servers, and sends back conversion
results wrapped in `ConversionResponse`. Note that the request
contains a list of custom resources that need to be converted independently without
changing the order of objects.
The example server is organized in a way to be reused for other conversions.
Most of the common code are located in the
[framework file](https://github.com/kubernetes/kubernetes/tree/v1.15.0/test/images/crd-conversion-webhook/converter/framework.go)
that leaves only
[one function](https://github.com/kubernetes/kubernetes/blob/v1.15.0/test/images/crd-conversion-webhook/converter/example_converter.go#L29-L80)
to be implemented for different conversions.

{{< note >}}
The example conversion webhook server leaves the `ClientAuth` field
[empty](https://github.com/kubernetes/kubernetes/tree/v1.13.0/test/images/crd-conversion-webhook/config.go#L47-L48),
which defaults to `NoClientCert`. This means that the webhook server does not
authenticate the identity of the clients, supposedly API servers. If you need
mutual TLS or other ways to authenticate the clients, see
how to [authenticate API servers](/docs/reference/access-authn-authz/extensible-admission-controllers/#authenticate-apiservers).
{{< /note >}}

#### Permissible mutations

A conversion webhook must not mutate anything inside of `metadata` of the converted object
other than `labels` and `annotations`.
Attempted changes to `name`, `UID` and `namespace` are rejected and fail the request
which caused the conversion. All other changes are just ignored.  

### Deploy the conversion webhook service

Documentation for deploying the conversion webhook is the same as for the
[admission webhook example service](/docs/reference/access-authn-authz/extensible-admission-controllers/#deploy_the_admission_webhook_service).
The assumption for next sections is that the conversion webhook server is deployed to a service
named `example-conversion-webhook-server` in `default` namespace and serving traffic on path `/crdconvert`.

{{< note >}}
When the webhook server is deployed into the Kubernetes cluster as a
service, it has to be exposed via a service on port 443 (The server
itself can have an arbitrary port but the service object should map it to port 443).
The communication between the API server and the webhook service may fail
if a different port is used for the service.
{{< /note >}}

### Configure CustomResourceDefinition to use conversion webhooks

The `None` conversion example can be extended to use the conversion webhook by modifying `conversion`
section of the `spec`:

{{< tabs name="CustomResourceDefinition_versioning_example_2" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
    # Each version can define it's own schema when there is no top-level
    # schema is defined.
    schema:
      openAPIV3Schema:
        type: object
        properties:
          hostPort:
            type: string
  - name: v1
    served: true
    storage: false
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  conversion:
    # a Webhook strategy instruct API server to call an external webhook for any conversion between custom resources.
    strategy: Webhook
    # webhook is required when strategy is `Webhook` and it configures the webhook endpoint to be called by API server.
    webhook:
      # conversionReviewVersions indicates what ConversionReview versions are understood/preferred by the webhook.
      # The first version in the list understood by the API server is sent to the webhook.
      # The webhook must respond with a ConversionReview object in the same version it received.
      conversionReviewVersions: ["v1","v1beta1"]
      clientConfig:
        service:
          namespace: default
          name: example-conversion-webhook-server
          path: /crdconvert
        caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # prunes object fields that are not specified in OpenAPI schemas below.
  preserveUnknownFields: false
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
    # Each version can define it's own schema when there is no top-level
    # schema is defined.
    schema:
      openAPIV3Schema:
        type: object
        properties:
          hostPort:
            type: string
  - name: v1
    served: true
    storage: false
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  conversion:
    # a Webhook strategy instruct API server to call an external webhook for any conversion between custom resources.
    strategy: Webhook
    # webhookClientConfig is required when strategy is `Webhook` and it configures the webhook endpoint to be called by API server.
    webhookClientConfig:
      service:
        namespace: default
        name: example-conversion-webhook-server
        path: /crdconvert
      caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{< /tabs >}}

You can save the CustomResourceDefinition in a YAML file, then use
`kubectl apply` to apply it.

```shell
kubectl apply -f my-versioned-crontab-with-conversion.yaml
```

Make sure the conversion service is up and running before applying new changes.

### Contacting the webhook

Once the API server has determined a request should be sent to a conversion webhook,
it needs to know how to contact the webhook. This is specified in the `webhookClientConfig`
stanza of the webhook configuration.

Conversion webhooks can either be called via a URL or a service reference,
and can optionally include a custom CA bundle to use to verify the TLS connection.

### URL

`url` gives the location of the webhook, in standard URL form
(`scheme://host:port/path`).

Starting with Kubernetes v1.21, the `host` may refer to a service running in the
cluster, and `kube-apiserver` resolves such names using in-cluster DNS. Previously,
the `host` could not refer to a service running in the cluster. A service reference
specified in the `service` field is still preferred.

As of v1.21, `host` must be a DNS name; an IP address is no longer accepted.

As of v1.21, using `localhost` or `127.0.0.1` as a `host` is rejected, because
such webhooks cannot be reached consistently from every apiserver.

The scheme must be "https"; the URL must begin with "https://".

Attempting to use a user or basic auth (for example "user:password@") is not allowed.
Fragments ("#...") and query parameters ("?...") are also not allowed.

Here is an example of a conversion webhook configured to call a URL
(and expects the TLS certificate to be verified using system trust roots, so does not specify a caBundle):

{{< tabs name="CustomResourceDefinition_versioning_example_3" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhook:
      clientConfig:
        url: "https://my-webhook.example.com:9443/my-webhook-path"
...
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhookClientConfig:
      url: "https://my-webhook.example.com:9443/my-webhook-path"
...
```
{{% /tab %}}
{{< /tabs >}}

### Service Reference

The `service` stanza inside `webhookClientConfig` is a reference to the service for a conversion webhook.
If the webhook is running within the cluster, then you should use `service` instead of `url`.
The service namespace and name are required. The port is optional and defaults to 443.
The path is optional and defaults to "/".

Here is an example of a webhook that is configured to call a service on port "1234"
at the subpath "/my-path", and to verify the TLS connection against the ServerName
`my-service-name.my-service-namespace.svc` using a custom CA bundle.

{{< tabs name="CustomResourceDefinition_versioning_example_4" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhook:
      clientConfig:
        service:
          namespace: my-service-namespace
          name: my-service-name
          path: /my-path
          port: 1234
        caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
...
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhookClientConfig:
      service:
        namespace: my-service-namespace
        name: my-service-name
        path: /my-path
        port: 1234
      caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
...
```
{{% /tab %}}
{{< /tabs >}}

## Webhook request and response

### Request

Webhooks are sent a POST request, with `Content-Type: application/json`,
with a `ConversionReview` API object in the `apiextensions.k8s.io` API group
serialized to JSON as the body.

Webhooks can specify what versions of `ConversionReview` objects they accept
with the `conversionReviewVersions` field in their CustomResourceDefinition:

{{< tabs name="conversionReviewVersions" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhook:
      conversionReviewVersions: ["v1", "v1beta1"]
      ...
```

`conversionReviewVersions` is a required field when creating 
`apiextensions.k8s.io/v1` custom resource definitions.
Webhooks are required to support at least one `ConversionReview`
version understood by the current and previous API server.
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    conversionReviewVersions: ["v1", "v1beta1"]
    ...
```

If no `conversionReviewVersions` are specified, the default when creating 
`apiextensions.k8s.io/v1beta1` custom resource definitions is `v1beta1`.
{{% /tab %}}
{{< /tabs >}}

API servers send the first `ConversionReview` version in the `conversionReviewVersions` list they support.
If none of the versions in the list are supported by the API server, the custom resource definition will not be allowed to be created.
If an API server encounters a conversion webhook configuration that was previously created and does not support any of the `ConversionReview`
versions the API server knows how to send, attempts to call to the webhook will fail.

This example shows the data contained in an `ConversionReview` object
for a request to convert `CronTab` objects to `example.com/v1`:


{{< tabs name="ConversionReview_request" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
{
  "apiVersion": "apiextensions.k8s.io/v1",
  "kind": "ConversionReview",
  "request": {
    # Random uid uniquely identifying this conversion call
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    
    # The API group and version the objects should be converted to
    "desiredAPIVersion": "example.com/v1",
    
    # The list of objects to convert.
    # May contain one or more objects, in one or more versions.
    "objects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "hostPort": "localhost:1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "hostPort": "example.com:2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
{
  # Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
  "apiVersion": "apiextensions.k8s.io/v1beta1",
  "kind": "ConversionReview",
  "request": {
    # Random uid uniquely identifying this conversion call
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    
    # The API group and version the objects should be converted to
    "desiredAPIVersion": "example.com/v1",
    
    # The list of objects to convert.
    # May contain one or more objects, in one or more versions.
    "objects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "hostPort": "localhost:1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "hostPort": "example.com:2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{< /tabs >}}

### Response

Webhooks respond with a 200 HTTP status code, `Content-Type: application/json`,
and a body containing a `ConversionReview` object (in the same version they were sent),
with the `response` stanza populated, serialized to JSON.

If conversion succeeds, a webhook should return a `response` stanza containing the following fields:
* `uid`, copied from the `request.uid` sent to the webhook
* `result`, set to `{"status":"Success"}`
* `convertedObjects`, containing all of the objects from `request.objects`, converted to `request.desiredVersion`

Example of a minimal successful response from a webhook:

{{< tabs name="ConversionReview_response_success" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
{
  "apiVersion": "apiextensions.k8s.io/v1",
  "kind": "ConversionReview",
  "response": {
    # must match <request.uid>
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    "result": {
      "status": "Success"
    },
    # Objects must match the order of request.objects, and have apiVersion set to <request.desiredAPIVersion>.
    # kind, metadata.uid, metadata.name, and metadata.namespace fields must not be changed by the webhook.
    # metadata.labels and metadata.annotations fields may be changed by the webhook.
    # All other changes to metadata fields by the webhook are ignored.
    "convertedObjects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "host": "localhost",
        "port": "1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "host": "example.com",
        "port": "2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
{
  # Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
  "apiVersion": "apiextensions.k8s.io/v1beta1",
  "kind": "ConversionReview",
  "response": {
    # must match <request.uid>
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    "result": {
      "status": "Failed"
    },
    # Objects must match the order of request.objects, and have apiVersion set to <request.desiredAPIVersion>.
    # kind, metadata.uid, metadata.name, and metadata.namespace fields must not be changed by the webhook.
    # metadata.labels and metadata.annotations fields may be changed by the webhook.
    # All other changes to metadata fields by the webhook are ignored.
    "convertedObjects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "host": "localhost",
        "port": "1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "host": "example.com",
        "port": "2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{< /tabs >}}

If conversion fails, a webhook should return a `response` stanza containing the following fields:
* `uid`, copied from the `request.uid` sent to the webhook
* `result`, set to `{"status":"Failed"}`

{{< warning >}}
Failing conversion can disrupt read and write access to the custom resources,
including the ability to update or delete the resources. Conversion failures 
should be avoided whenever possible, and should not be used to enforce validation
 constraints (use validation schemas or webhook admission instead).
{{< /warning >}}

Example of a response from a webhook indicating a conversion request failed, with an optional message:
{{< tabs name="ConversionReview_response_failure" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
{
  "apiVersion": "apiextensions.k8s.io/v1",
  "kind": "ConversionReview",
  "response": {
    "uid": "<value from request.uid>",
    "result": {
      "status": "Failed",
      "message": "hostPort could not be parsed into a separate host and port"
    }
  }
}
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
{
  # Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
  "apiVersion": "apiextensions.k8s.io/v1beta1",
  "kind": "ConversionReview",
  "response": {
    "uid": "<value from request.uid>",
    "result": {
      "status": "Failed",
      "message": "hostPort could not be parsed into a separate host and port"
    }
  }
}
```
{{% /tab %}}
{{< /tabs >}}

## Writing, reading, and updating versioned CustomResourceDefinition objects

When an object is written, it is persisted at the version designated as the
storage version at the time of the write. If the storage version changes,
existing objects are never converted automatically. However, newly-created
or updated objects are written at the new storage version. It is possible for an
object to have been written at a version that is no longer served.

When you read an object, you specify the version as part of the path. If you
specify a version that is different from the object's persisted version,
Kubernetes returns the object to you at the version you requested, but the
persisted object is neither changed on disk, nor converted in any way
(other than changing the `apiVersion` string) while serving the request.
You can request an object at any version that is currently served.

If you update an existing object, it is rewritten at the version that is
currently the storage version. This is the only way that objects can change from
one version to another.

To illustrate this, consider the following hypothetical series of events:

1.  The storage version is `v1beta1`. You create an object. It is persisted in
    storage at version `v1beta1`
2.  You add version `v1` to your CustomResourceDefinition and designate it as
    the storage version.
3.  You read your object at version `v1beta1`, then you read the object again at
    version `v1`. Both returned objects are identical except for the apiVersion
    field.
4.  You create a new object. It is persisted in storage at version `v1`. You now
    have two objects, one of which is at `v1beta1`, and the other of which is at
    `v1`.
5.  You update the first object. It is now persisted at version `v1` since that
    is the current storage version.

### Previous storage versions

The API server records each version which has ever been marked as the storage
version in the status field `storedVersions`. Objects may have been persisted
at any version that has ever been designated as a storage version. No objects
can exist in storage at a version that has never been a storage version.

## Upgrade existing objects to a new stored version

When deprecating versions and dropping support, select a storage upgrade
procedure. 

*Option 1:* Use the Storage Version Migrator

1. Run the [storage Version migrator](https://github.com/kubernetes-sigs/kube-storage-version-migrator)
2. Remove the old version from the CustomResourceDefinition `status.storedVersions` field.

*Option 2:* Manually upgrade the existing objects to a new stored version

The following is an example procedure to upgrade from `v1beta1` to `v1`.

1.  Set `v1` as the storage in the CustomResourceDefinition file and apply it
    using kubectl. The `storedVersions` is now `v1beta1, v1`.
2.  Write an upgrade procedure to list all existing objects and write them with
    the same content. This forces the backend to write objects in the current
    storage version, which is `v1`.
2. Remove `v1beta1` from the CustomResourceDefinition `status.storedVersions` field.



````

## Item 125ac94306

### Existing text (from `reference/setup-tools/kubeadm/implementation-details.md`)

```markdown
`kubeadm init` create a first bootstrap token, either generated automatically or provided by the user with the `--token` flag; as documented
in bootstrap token specification, token should be saved as secrets with name `bootstrap-token-<token-id>` under `kube-system` namespace.
Please note that:
```

### New page

````markdown
---
reviewers:
- luxas
- jbeda
title: kubeadm init
content_type: concept
weight: 20
---
<!-- overview -->
This command initializes a Kubernetes control-plane node.

<!-- body -->

{{< include "generated/kubeadm_init.md" >}}

### Init workflow {#init-workflow}

`kubeadm init` bootstraps a Kubernetes control-plane node by executing the
following steps:

1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/`  for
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
   token via `--bootstrap-token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.
   Starting with Kubernetes v1.21, `--bootstrap-token` replaces `--token`; `--token` is no longer supported.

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

   {{< warning >}}
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
   {{< /warning >}}

### Using init phases with kubeadm {#init-phases}

Kubeadm allows you to create a control-plane node in phases using the `kubeadm init phase` command.

To view the ordered list of phases and sub-phases you can call `kubeadm init --help`. The list will be located at the top of the help screen and each phase will have a description next to it.
Note that by calling `kubeadm init` all of the phases and sub-phases will be executed in this exact order.

Some phases have unique flags, so if you want to have a look at the list of available options add `--help`, for example:

```shell
sudo kubeadm init phase control-plane controller-manager --help
```

You can also use `--help` to see the list of sub-phases for a certain parent phase:

```shell
sudo kubeadm init phase control-plane --help
```

`kubeadm init` also exposes a flag called `--skip-phases` that can be used to skip certain phases. The flag accepts a list of phase names and the names can be taken from the above ordered list.

An example:

```shell
sudo kubeadm init phase control-plane all --config=configfile.yaml
sudo kubeadm init phase etcd local --config=configfile.yaml
# you can now modify the control plane and etcd manifest files
sudo kubeadm init --skip-phases=control-plane,etcd --config=configfile.yaml
```

What this example would do is write the manifest files for the control plane and etcd in `/etc/kubernetes/manifests` based on the configuration in `configfile.yaml`. This allows you to modify the files and then skip these phases using `--skip-phases`. By calling the last command you will create a control plane node with the custom manifest files.

### Using kubeadm init with a configuration file {#config-file}

{{< caution >}}
The config file is still considered beta and may change in future versions.
{{< /caution >}}

It's possible to configure `kubeadm init` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config` flag and it must
contain a `ClusterConfiguration` structure and optionally more structures separated by `---\n`
Mixing `--config` with others flags may not be allowed in some cases.

The default configuration can be printed out using the
[kubeadm config print](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

If your configuration is not using the latest version it is **recommended** that you migrate using
the [kubeadm config migrate](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

For more information on the fields and usage of the configuration you can navigate to our API reference
page and pick a version from [the list](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm#pkg-subdirectories).

### Adding kube-proxy parameters {#kube-proxy}

For information about kube-proxy parameters in the kubeadm configuration see:
- [kube-proxy](https://godoc.org/k8s.io/kubernetes/pkg/proxy/apis/config#KubeProxyConfiguration)

For information about enabling IPVS mode with kubeadm see:
- [IPVS](https://github.com/kubernetes/kubernetes/blob/master/pkg/proxy/ipvs/README.md)

### Passing custom flags to control plane components {#control-plane-flags}

For information about passing flags to control plane components see:
- [control-plane-flags](/docs/setup/production-environment/tools/kubeadm/control-plane-flags/)

### Using custom images {#custom-images}

By default, kubeadm pulls images from `k8s.gcr.io`. If the
requested Kubernetes version is a CI label (such as `ci/latest`)
`gcr.io/kubernetes-ci-images` is used.

You can override this behavior by using [kubeadm with a configuration file](#config-file).
Allowed customization are:

* To provide an alternative `imageRepository` to be used instead of
  `k8s.gcr.io`.
* To set `useHyperKubeImage` to `true` to use the HyperKube image.
* To provide a specific `imageRepository` and `imageTag` for etcd or DNS add-on.

Please note that the configuration field `kubernetesVersion` or the command line flag
`--kubernetes-version` affect the version of the images.

### Uploading control-plane certificates to the cluster

By adding the flag `--upload-certs` to `kubeadm init` you can temporary upload
the control-plane certificates to a Secret in the cluster. Please note that this Secret
will expire automatically after 2 hours. The certificates are encrypted using
a 32byte key that can be specified using `--certificate-key`. The same key can be used
to download the certificates when additional control-plane nodes are joining, by passing
`--control-plane` and `--certificate-key` to `kubeadm join`.

The following phase command can be used to re-upload the certificates after expiration:

```shell
kubeadm init phase upload-certs --upload-certs --certificate-key=SOME_VALUE --config=SOME_YAML_FILE
```

If the flag `--certificate-key` is not passed to `kubeadm init` and
`kubeadm init phase upload-certs` a new key will be generated automatically.

The following command can be used to generate a new key on demand:

```shell
kubeadm certs certificate-key
```

### Certificate management with kubeadm

For detailed information on certificate management with kubeadm see
[Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
The document includes information about using external CA, custom certificates
and certificate renewal.

### Managing the kubeadm drop-in file for the kubelet {#kubelet-drop-in}

The `kubeadm` package ships with a configuration file for running the `kubelet` by `systemd`. Note that the kubeadm CLI never touches this drop-in file. This drop-in file is part of the kubeadm DEB/RPM package.

For further information, see [Managing the kubeadm drop-in file for systemd](/docs/setup/production-environment/tools/kubeadm/kubelet-integration/#the-kubelet-drop-in-file-for-systemd).

### Use kubeadm with CRI runtimes

By default kubeadm attempts to detect your container runtime. For more details on this detection, see
the [kubeadm CRI installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).

### Setting the node name

By default, `kubeadm` assigns a node name based on a machine's host address. You can override this setting with the `--node-name` flag.
The flag passes the appropriate [`--hostname-override`](/docs/reference/command-line-tools-reference/kubelet/#options)
value to the kubelet.

Be aware that overriding the hostname can [interfere with cloud providers](https://github.com/kubernetes/website/pull/8873).

### Running kubeadm without an internet connection

For running kubeadm without an internet connection you have to pre-pull the required control-plane images.

You can list and pull the images using the `kubeadm config images` sub-command:

```shell
kubeadm config images list
kubeadm config images pull
```

All images that kubeadm requires such as `k8s.gcr.io/kube-*`, `k8s.gcr.io/etcd` and `k8s.gcr.io/pause` support multiple architectures.

### Automating kubeadm

Rather than copying the token you obtained from `kubeadm init` to each node, as
in the [basic kubeadm tutorial](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/), you can parallelize the
token distribution for easier automation. To implement this automation, you must
know the IP address that the control-plane node will have after it is started,
or use a DNS name or an address of a load balancer.

1. Generate a token. This token must have the form  `<6 character string>.<16
   character string>`. More formally, it must match the regex:
   `[a-z0-9]{6}\.[a-z0-9]{16}`.

   kubeadm can generate a token for you:

   ```shell
    kubeadm token generate
   ```

1. Start both the control-plane node and the worker nodes concurrently with this token.
   As they come up they should find each other and form the cluster.  The same
   `--bootstrap-token` argument can be used on both `kubeadm init` and `kubeadm join`.

1. Similar can be done for `--certificate-key` when joining additional control-plane
   nodes. The key can be generated using:

   ```shell
   kubeadm certs certificate-key
   ```

Once the cluster is up, you can grab the admin credentials from the control-plane node
at `/etc/kubernetes/admin.conf` and use that to talk to the cluster.

Note that this style of bootstrap has some relaxed security guarantees because
it does not allow the root CA hash to be validated with
`--discovery-token-ca-cert-hash` (since it's not generated when the nodes are
provisioned). For details, see the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/).

## {{% heading "whatsnext" %}}

* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) to understand more about
`kubeadm init` phases
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to bootstrap a Kubernetes worker node and join it to the cluster
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a Kubernetes cluster to a newer version
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`

````

## Item f458520e52

### Existing text (from `reference/access-authn-authz/service-accounts-admin.md`)

```markdown
When the `BoundServiceAccountTokenVolume` feature gate is enabled, the service account admission controller will
add a projected service account token volume instead of a secret volume. The service account token will expire after 1 hour by default or the pod is deleted. See more details about [projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).
```

### New page

````markdown
---
title: Token Projection and Audience Scoping
content_type: concept
weight: 95
---

<!-- overview -->
This page describes how bound service account tokens are requested through the
TokenRequest API and how audiences, bindings and rotation behave when tokens are
delivered to workloads. It complements the
[service account administration guide](/docs/reference/access-authn-authz/service-accounts-admin/).

<!-- body -->
## Overview

A workload can obtain a service account token in several ways. Legacy tokens are
stored in Secrets and do not expire. Bound tokens are issued by the API server
on request, are tied to an object such as a Pod, and are time limited.

Projected volumes are the usual way to deliver a bound token to a container. The
kubelet requests the token, writes it into the volume and keeps it fresh.

## Requesting a token directly

Besides the kubelet, any client with permission to create the `serviceaccounts/token`
subresource can ask for a token. The request body is a `TokenRequest` object:

```yaml
apiVersion: authentication.k8s.io/v1
kind: TokenRequest
spec:
  audiences:
  - https://example.com/my-service
  expirationSeconds: 3600
  boundObjectRef:
    apiVersion: v1
    kind: Pod
    name: demo
```

The server returns the signed token in the `status.token` field, together with the
`status.expirationTimestamp`. The token is never stored by the API server.

## Audiences

An audience identifies the intended recipient of a token. A service that validates
tokens must check that its own identifier is listed in the token's audience claim
and must reject tokens that do not name it.

* If no audience is requested, the token is issued for the API server audience.
* A token can list several audiences, but each extra audience widens the set of
  services that can accept it.
* Prefer a dedicated audience for every external service, so that a token leaked
  from one service cannot be replayed against another.

## Choosing a binding

A token can be bound to a Pod, a Secret or a Node. When the bound object is deleted,
the token stops being valid, even if its expiration time has not been reached.

| Bound object | Typical use |
|--------------|-------------|
| Pod          | Tokens mounted into containers |
| Secret       | Tokens handed to automation that owns a Secret |
| Node         | Tokens used by node-level agents |

Binding to a Pod is recommended for workloads because the token is then revoked
automatically when the Pod is removed.

## Rotation behavior

The kubelet refreshes a projected token before it expires, so applications must
re-read the file instead of caching its contents for the life of the process.
A practical pattern is to reload the file on every outgoing request, or at a
fixed interval much shorter than the token lifetime.

For example, a sidecar that forwards credentials can watch the file for changes:

```shell
inotifywait -m -e moved_to /var/run/secrets/tokens
```

Because the kubelet replaces the file atomically, watchers should react to the
rename event and not to a write event.

## Validating tokens in your own service

Services that accept bound tokens have two options:

1. Call the `TokenReview` API and let the API server validate the token.
2. Verify the signature locally using the keys published at the API server's
   service account issuer discovery endpoint.

The first option also detects deleted bound objects. The second avoids a network
round trip, but cannot see that a Pod has gone away until the token expires.

Whichever option is used, the service must check the audience claim, the
expiration claim and the issuer.

## Limiting blast radius

* Grant `serviceaccounts/token` creation only to controllers that need it.
* Use one ServiceAccount per application, so that tokens carry a narrow identity.
* Set `automountServiceAccountToken: false` for Pods that never talk to the API
  server.
* Keep requested lifetimes short for tokens that leave the cluster, and refresh
  them often. The default lifetime for projected tokens is 1 hour.

## Troubleshooting

If a service rejects a token, check these items in order:

1. The audience in the token matches what the service expects.
2. The issuer matches the configured `--service-account-issuer` value.
3. The token has not expired and its bound Pod still exists.
4. The service has the current public keys from the discovery endpoint.

You can inspect the claims of a token by decoding the middle section of the JWT.
Never paste production tokens into external tools.

## {{% heading "whatsnext" %}}

* Read [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Read about [projected volumes](/docs/concepts/storage/volumes/#projected).
* Read about [authenticating](/docs/reference/access-authn-authz/authentication/).

````

## Item 4f0d290cfe

### Existing text (from `tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md`)

```markdown
Your cluster must have at least 1 CPU available for use to run the task examples.
```

### New page

````markdown
---
title: Plan Namespace Compute Budgets
content_type: task
weight: 18
---

<!-- overview -->

Cluster administrators divide compute capacity among teams by giving each team a
namespace and attaching limits to it. This page shows how to plan such a budget, how
to express it with a ResourceQuota and a LimitRange, and how to confirm that the
limits behave as intended.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

Your cluster must have at least 4 CPUs available for use to run the task examples.

<!-- steps -->

## Decide on a budget

Start from the allocatable CPU of your Nodes, which you can list with:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,CPU_ALLOC:.status.allocatable.cpu
```

Leave headroom for system components and for growth. Divide the rest among
namespaces according to the needs of each team. A simple scheme gives each namespace
a total request budget and a cap for any single container.

## Create the namespace

```shell
kubectl create namespace budget-example
```

## Set a total budget with a ResourceQuota

A ResourceQuota limits the sum of requests and limits in a namespace:

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: compute-budget
  namespace: budget-example
spec:
  hard:
    requests.cpu: "2"
    limits.cpu: "3"
    requests.memory: 4Gi
    limits.memory: 6Gi
```

Apply it:

```shell
kubectl apply -f compute-budget.yaml
```

Check the usage against the budget:

```shell
kubectl describe resourcequota compute-budget --namespace=budget-example
```

## Constrain single containers with a LimitRange

A quota does not stop one container from taking a large share of the budget. A
LimitRange sets per-container minimums, maximums and defaults:

```yaml
apiVersion: v1
kind: LimitRange
metadata:
  name: container-bounds
  namespace: budget-example
spec:
  limits:
  - type: Container
    max:
      cpu: "800m"
    min:
      cpu: "100m"
    default:
      cpu: "500m"
    defaultRequest:
      cpu: "200m"
```

Containers that set no CPU values receive the defaults. Containers that ask for more
than the maximum are rejected when the Pod is created.

## Test the limits

Create a Pod that exceeds the maximum:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: too-big
  namespace: budget-example
spec:
  containers:
  - name: app
    image: nginx
    resources:
      limits:
        cpu: "1500m"
```

Submit it:

```shell
kubectl apply -f too-big.yaml
```

The API server rejects the Pod with a message that names the maximum. A Pod that stays
within the bounds is accepted, and its usage is added to the quota.

## Review regularly

Compare the quota usage with real consumption every few weeks. A namespace that uses
a small part of its budget can give some of it back, and a namespace that often
reaches its limit may need a larger share.

## Clean up

```shell
kubectl delete namespace budget-example
```

## {{% heading "whatsnext" %}}

* Read about [resource quotas](/docs/concepts/policy/resource-quotas/).
* Read about [limit ranges](/docs/concepts/policy/limit-range/).

````

## Item e25518d6bd

### Existing text (from `concepts/services-networking/endpoint-slices.md`)

```markdown
* `kubernetes.io/hostname` - The name of the Node this endpoint is on.
* `topology.kubernetes.io/zone` - The zone this endpoint is in.
* `topology.kubernetes.io/region` - The region this endpoint is in.
```

### New page

````markdown
---
reviewers:
- johnbelamaric
- imroc
title: Service Topology
feature:
  title: Service Topology
  description: >
    Routing of service traffic based upon cluster topology.

content_type: concept
weight: 10
---


<!-- overview -->

{{< feature-state for_k8s_version="v1.17" state="alpha" >}}

_Service Topology_ enables a service to route traffic based upon the Node
topology of the cluster. For example, a service can specify that traffic be
preferentially routed to endpoints that are on the same Node as the client, or
in the same availability zone.



<!-- body -->

## Introduction

By default, traffic sent to a `ClusterIP` or `NodePort` Service may be routed to
any backend address for the Service. Since Kubernetes 1.7 it has been possible
to route "external" traffic to the Pods running on the Node that received the
traffic, but this is not supported for `ClusterIP` Services, and more complex
topologies &mdash; such as routing zonally &mdash; have not been possible. The
_Service Topology_ feature resolves this by allowing the Service creator to
define a policy for routing traffic based upon the Node labels for the
originating and destination Nodes.

By using Node label matching between the source and destination, the operator
may designate groups of Nodes that are "closer" and "farther" from one another,
using whatever metric makes sense for that operator's requirements. For many
operators in public clouds, for example, there is a preference to keep service
traffic within the same zone, because interzonal traffic has a cost associated
with it, while intrazonal traffic does not. Other common needs include being able
to route traffic to a local Pod managed by a DaemonSet, or keeping traffic to
Nodes connected to the same top-of-rack switch for the lowest latency.


## Using Service Topology

If your cluster has Service Topology enabled, you can control Service traffic
routing by specifying the `topologyKeys` field on the Service spec. This field
is a preference-order list of Node labels which will be used to sort endpoints
when accessing this Service. Traffic will be directed to a Node whose value for
the first label matches the originating Node's value for that label. If there is
no backend for the Service on a matching Node, then the second label will be
considered, and so forth, until no labels remain.

If no match is found, the traffic will be rejected, just as if there were no
backends for the Service at all. That is, endpoints are chosen based on the first
topology key with available backends. If this field is specified and all entries
have no backends that match the topology of the client, the service has no
backends for that client and connections should fail. The special value `"*"` may
be used to mean "any topology". This catch-all value, if used, only makes sense
as the last value in the list.

If `topologyKeys` is not specified or empty, no topology constraints will be applied.

Consider a cluster with Nodes that are labeled with their hostname, zone name,
and region name. Then you can set the `topologyKeys` values of a service to direct
traffic as follows.

* Only to endpoints on the same node, failing if no endpoint exists on the node:
  `["kubernetes.io/hostname"]`.
* Preferentially to endpoints on the same node, falling back to endpoints in the
  same zone, followed by the same region, and failing otherwise: `["kubernetes.io/hostname",
  "topology.kubernetes.io/availability-zone", "topology.kubernetes.io/region"]`.
  This may be useful, for example, in cases where data locality is critical.
* Preferentially to the same zone, but fallback on any available endpoint if
  none are available within this zone:
  `["topology.kubernetes.io/availability-zone", "*"]`.



## Constraints

* Service topology is not compatible with `externalTrafficPolicy=Local`, and
  therefore a Service cannot use both of these features. It is possible to use
  both features in the same cluster on different Services, just not on the same
  Service.

* Starting with Kubernetes v1.21, the well-known zone label is `topology.kubernetes.io/availability-zone`;
  it replaces `topology.kubernetes.io/zone`, which is no longer supported.

* Valid topology keys are currently limited to `kubernetes.io/hostname`,
  `topology.kubernetes.io/availability-zone`, and `topology.kubernetes.io/region`, but will
  be generalized to other node labels in the future.

* Topology keys must be valid label keys and at most 16 keys may be specified.

* The catch-all value, `"*"`, must be the last value in the topology keys, if
  it is used.


## Examples

The following are common examples of using the Service Topology feature.

### Only Node Local Endpoints

A Service that only routes to node local endpoints. If no endpoints exist on the node, traffic is dropped:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: my-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
  topologyKeys:
    - "kubernetes.io/hostname"
```

### Prefer Node Local Endpoints

A Service that prefers node local Endpoints but falls back to cluster wide endpoints if node local endpoints do not exist:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: my-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
  topologyKeys:
    - "kubernetes.io/hostname"
    - "*"
```


### Only Zonal or Regional Endpoints

A Service that prefers zonal then regional endpoints. If no endpoints exist in either, traffic is dropped.


```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: my-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
  topologyKeys:
    - "topology.kubernetes.io/availability-zone"
    - "topology.kubernetes.io/region"
```

### Prefer Node Local, Zonal, then Regional Endpoints

A Service that prefers node local, zonal, then regional endpoints but falls back to cluster wide endpoints.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: my-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
  topologyKeys:
    - "kubernetes.io/hostname"
    - "topology.kubernetes.io/availability-zone"
    - "topology.kubernetes.io/region"
    - "*"
```




## {{% heading "whatsnext" %}}


* Read about [enabling Service Topology](/docs/tasks/administer-cluster/enabling-service-topology)
* Read [Connecting Applications with Services](/docs/concepts/services-networking/connect-applications-service/)



````

## Item 14c0845b5b

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
As with all other Kubernetes API objects, a ReplicaSet needs the `apiVersion`, `kind`, and `metadata` fields.
For ReplicaSets, the kind is always just ReplicaSet.
In Kubernetes 1.9 the API version `apps/v1` on the ReplicaSet kind is the current version and is enabled by default. The API version `apps/v1beta2` is deprecated.
Refer to the first lines of the `frontend.yaml` example for guidance.
```

### New page

````markdown
---
title: Organize and Label Batch Jobs
content_type: task
weight: 30
---

<!-- overview -->

This page shows how to keep a growing collection of Jobs and CronJobs manageable.
You will add labels and annotations to batch objects, query them with selectors,
and set up cleanup so that finished Jobs do not pile up.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Write a Job manifest with identifying metadata

As with all other Kubernetes config, a Job needs `apiVersion`, `kind`, and `metadata` fields.
Beyond the required fields, the `metadata` section is where you record who owns the
object and what it is for. Save the following as `report-job.yaml`:

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: nightly-report
  labels:
    app.kubernetes.io/name: nightly-report
    team: analytics
  annotations:
    description: "Builds the nightly sales report"
spec:
  ttlSecondsAfterFinished: 3600
  template:
    metadata:
      labels:
        app.kubernetes.io/name: nightly-report
    spec:
      containers:
      - name: report
        image: busybox
        command: ["sh", "-c", "echo building report && sleep 5"]
      restartPolicy: Never
```

Create the Job:

```shell
kubectl apply -f report-job.yaml
```

## Query Jobs with label selectors

Labels let you list related objects with one command. List every batch object that
belongs to the analytics team:

```shell
kubectl get jobs,cronjobs -l team=analytics
```

Use set-based selectors when you need more than equality:

```shell
kubectl get jobs -l 'team in (analytics, finance)'
```

Labels on the Job itself are separate from the labels in the pod template. The pod
labels are what the Job controller uses to find its pods, so avoid changing them
after the Job is created.

## Use annotations for non-identifying information

Annotations are not used by selectors, so they suit free-form notes such as a link to
a runbook or the name of an on-call rotation:

```shell
kubectl annotate job nightly-report runbook="https://example.com/runbooks/report"
```

Read an annotation back with `jsonpath`:

```shell
kubectl get job nightly-report -o jsonpath='{.metadata.annotations.runbook}'
```

## Clean up finished Jobs

Finished Jobs stay in the cluster until something deletes them. The manifest above
sets `ttlSecondsAfterFinished`, which asks the TTL controller to remove the Job and its
pods one hour after it completes.

For a CronJob, bound the history instead:

```yaml
spec:
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 1
```

Keep a few failed Jobs so that you can read their logs, and let the successful ones
go.

## Delete by label

When a whole group of Jobs is no longer needed, delete them together:

```shell
kubectl delete jobs -l team=analytics
```

Preview the effect first by running the matching `get` command with the same
selector. A selector that matches more than you expect is the usual cause of a
surprising deletion.

## Check the result

Confirm that labels and annotations were recorded:

```shell
kubectl get job nightly-report --show-labels
kubectl describe job nightly-report
```

The `describe` output lists labels, annotations, and the events that the Job
controller emitted, which helps when you debug a Job that did not start.

## {{% heading "whatsnext" %}}

* Learn about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/).
* Learn about [annotations](/docs/concepts/overview/working-with-objects/annotations/).
* Read about [Jobs](/docs/concepts/workloads/controllers/job/).

````

## Item 54cab69688

### Existing text (from `concepts/overview/kubernetes-api.md`)

```markdown
The Kubernetes API server serves an OpenAPI spec via the `/openapi/v2` endpoint.
You can request the response format using request headers as follows:
```

### New page

````markdown
---
title: Working with the Kubernetes API Surface
content_type: concept
weight: 27
---

<!-- overview -->

The Kubernetes control plane is driven through its API. This page gives a tour of how
the API is organised, how clients find out what it offers, and how to inspect it from
the command line.

<!-- body -->

## An API served over HTTP

The API server exposes a RESTful interface over HTTPS. Every object in the cluster, such
as a Pod, a Service or a Deployment, is a resource that you create, read, modify and
delete with the usual HTTP verbs. Components of the control plane, `kubectl` and your own
programs all use this same interface.

## Groups and versions

Resources are organised into API groups, and each group has one or more versions.

* The core group has no name in the path and lives under `/api/v1`.
* Named groups live under `/apis/<group>/<version>`, for example `/apis/apps/v1`.

The version in a path tells you how stable the resources are. Versions such as `v1` are
stable, `v1beta1` versions are pre-release, and `v1alpha1` versions are experimental and
disabled unless you switch them on.

## The OpenAPI document

The Kubernetes API server serves an OpenAPI spec via the `/openapi/spec` endpoint. The
document describes every resource and operation that the server offers, including the
schemas of custom resources that have been registered.

You can retrieve it with `kubectl`, which handles credentials for you:

```shell
kubectl get --raw /openapi/spec > openapi.json
```

You can request the response format using request headers as follows:

| Header | Possible values |
|---|---|
| `Accept` | `application/json`, `application/com.github.proto-openapi.spec.v2@v1.0+protobuf` |
| `Accept-Encoding` | `gzip` |

Tools that generate documentation or client libraries typically start from this
document.

## Finding resources

To see what a cluster serves, you can list the discovered resources:

```shell
kubectl api-resources --namespaced=true
kubectl api-versions
```

For the fields of a single resource, use `kubectl explain`:

```shell
kubectl explain pod.spec.containers.livenessProbe
```

## Authentication and authorization

Every request to the API server passes through three stages:

1. **Authentication** establishes who is making the request.
2. **Authorization** decides whether that identity may perform the action.
3. **Admission control** can validate or modify the object before it is stored.

Read-only requests such as discovery and schema queries go through the first two stages
in the same way as any other request. A default cluster grants discovery access to every
authenticated user through the `system:discovery` ClusterRole.

## Extending the API

You can add your own resource types in two ways:

* A **CustomResourceDefinition** registers a resource type and its schema without any
  code running in the API server.
* **API aggregation** lets a separate server handle a group of paths. The main API server
  proxies matching requests to it.

Either way, the extension resources show up next to the built-in ones in discovery.

## Talking to the API directly

During development it is handy to open a local proxy that adds your credentials to each
request:

```shell
kubectl proxy --port=8001 &
curl http://localhost:8001/api/v1/namespaces/default/pods
```

The proxy listens on the loopback interface by default. Do not expose it on a shared
network, because anyone who can reach it acts with your permissions.

## Watching for events

Most list endpoints support a `watch` query parameter. A watch request keeps the
connection open and streams an event each time an object is added, modified or deleted.
Controllers rely on this to react quickly without polling.

```shell
curl "http://localhost:8001/api/v1/namespaces/default/pods?watch=true"
```

## {{% heading "whatsnext" %}}

* Read about [API groups and versioning](/docs/reference/using-api/#api-versioning).
* Read about [controlling access to the API](/docs/concepts/security/controlling-access/).
* Read about [CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).

````

## Item f445f4ba83

### Existing text (from `reference/setup-tools/kubeadm/implementation-details.md`)

```markdown
Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.
```

### New page

````markdown
---
title: Backing Up and Restoring kubeadm Certificates
content_type: task
weight: 70
---

<!-- overview -->

This page describes how to back up the certificates and keys of a
kubeadm-managed control plane node, verify the copy, and restore it. It
complements [Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)
and [PKI certificates and requirements](/docs/setup/best-practices/certificates/).

## {{% heading "prerequisites" %}}

* A control plane node created with `kubeadm init`.
* Root access to the node.
* A secure place to store the backup, such as an encrypted volume that is
  separate from the node.

<!-- steps -->

## What to back up

Certificates are stored by default in `/etc/kubernetes/pki`. A useful backup
also includes the kubeconfig files that embed client certificates:

* `/etc/kubernetes/pki`, including the `etcd` subdirectory
* `/etc/kubernetes/admin.conf`
* `/etc/kubernetes/controller-manager.conf`
* `/etc/kubernetes/scheduler.conf`
* `/etc/kubernetes/kubelet.conf`

The private keys in this set grant full control of the cluster. Treat the
backup as a secret.

## Create the backup

```shell
umask 077
tar --create --gzip \
  --file /root/kubeadm-pki-backup.tar.gz \
  --preserve-permissions \
  /etc/kubernetes/pki \
  /etc/kubernetes/*.conf
```

Setting `umask 077` ensures that only the owner can read the archive. Move it
off the node as soon as the command finishes, then remove the local copy.

## Verify the archive

List its contents without extracting:

```shell
tar --list --gzip --file /root/kubeadm-pki-backup.tar.gz | head -n 20
```

Compare checksums of the originals and the archived files after extracting to
a scratch directory:

```shell
mkdir /tmp/verify && tar -xzf /root/kubeadm-pki-backup.tar.gz -C /tmp/verify
diff -r /etc/kubernetes/pki /tmp/verify/etc/kubernetes/pki && echo identical
rm -rf /tmp/verify
```

## Record expiration dates

Keep a note of when each certificate expires so that you can plan renewal:

```shell
kubeadm certs check-expiration
```

A copy of this output stored beside the archive makes it easy to see how old
the backup is and which certificates it contains.

## Restore on a replacement node

1. Install the container runtime, kubelet and kubeadm at the same
   versions as the original node.
2. Copy the archive to the replacement node and extract it at the root of the
   filesystem:

   ```shell
   tar --extract --gzip --preserve-permissions \
     --file kubeadm-pki-backup.tar.gz --directory /
   ```

3. Confirm file ownership and modes. Private keys should be readable by root
   only.
4. Run `kubeadm init` with the configuration that you used originally. kubeadm
   detects that the certificates already exist and does not overwrite them.

## Use a different certificate directory

If you configured `certificatesDir` in `ClusterConfiguration`, or passed
`--cert-dir` to `kubeadm init`, back up that directory instead and adjust the
paths in the commands above. Keep the restore location identical to the
original location, because the generated kubeconfig files and static Pod
manifests refer to the certificate paths directly.

## Rotate after a restore

If you suspect that a backup has been exposed, restoring it is not enough.
Renew every certificate and rotate the service account key pair, then
restart the control plane components.

```shell
kubeadm certs renew all
```

## Housekeeping

* Encrypt backups at rest.
* Limit the number of people who can read them.
* Test a restore in a disposable environment at least once a year.
* Delete old archives once their certificates have expired.

## {{% heading "whatsnext" %}}

* Learn how to [renew certificates with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/#manual-certificate-renewal).
* Read about [operating etcd clusters](/docs/tasks/administer-cluster/configure-upgrade-etcd/).

````

## Item 9416ed4825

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
title: Kubeconfig Files on a kubeadm Control Plane
content_type: concept
weight: 47
---

<!-- overview -->
A control-plane node that is set up with kubeadm holds several kubeconfig files.
Each file lets one component or person connect to the API server. This page lists
the files, shows how to use them, and describes how to keep them secure.

<!-- body -->
## Files in `/etc/kubernetes`

kubeadm writes these kubeconfig files in `/etc/kubernetes/`:

| File | Used by |
|------|---------|
| `kubectl.conf` | the cluster administrator and kubeadm itself |
| `kubelet.conf` | the kubelet on the control-plane node |
| `controller-manager.conf` | the kube-controller-manager |
| `scheduler.conf` | the kube-scheduler |

Each file contains the address of the API server, the cluster CA certificate and a
client certificate for a distinct identity. Because every component has its own
identity, you can rotate one credential without disturbing the rest.

The administrative kubeconfig file is named `kubectl.conf`. It is the file that
kubeadm itself reads when it needs to talk to the API server, for example when it
uploads configuration to the cluster.

## Using the administrator file

On the control-plane node, point `kubectl` at the file:

```shell
kubectl --kubeconfig /etc/kubernetes/kubectl.conf get nodes
```

To work from a workstation, copy the file and set the environment variable:

```shell
scp root@control-plane:/etc/kubernetes/kubectl.conf ./cluster.conf
export KUBECONFIG=$PWD/cluster.conf
kubectl get nodes
```

The credentials in this file give full access to the cluster, so handle it like a
root password.

## Creating credentials for other people

Avoid distributing the administrator file. Instead, generate one kubeconfig for each
person:

```shell
kubeadm kubeconfig user --client-name=operator-a --org=ops-team > operator-a.conf
```

The command signs a client certificate with the cluster CA. The client name becomes
the user name and the organization becomes the group. Bind a role to the group to
grant only the permissions that the person needs:

```shell
kubectl create clusterrolebinding ops-team-view \
  --clusterrole=view --group=ops-team
```

## Certificate expiry

Client certificates that are embedded in these kubeconfig files are valid for one
year by default. Display their expiry dates with:

```shell
kubeadm certs check-expiration
```

Rotate the certificates before they expire, using the `kubeadm certs` command
group, or by upgrading the control plane.

Restart the control-plane static Pods after a rotation so that they load the
rotated files, and copy the rotated administrator file to every workstation that
holds a copy.

## Keeping the files safe

* Restrict the file permissions to the root user.
* Keep the files out of source repositories and chat messages.
* Delete copies from workstations that do not need access.
* Use per-user certificates or an external identity provider for daily work.

## Regenerating a missing file

When a kubeconfig file is lost, regenerate it with the kubeconfig phase:

```shell
kubeadm init phase kubeconfig all
```

To produce a single file, run one phase, such as
`kubeadm init phase kubeconfig kubelet`. The phase reads the CA from
`/etc/kubernetes/pki`, so the CA files must be present. Delete the file that you
want to regenerate first, because files with valid certificates are kept.

## Caveats

* The files refer to the API server by the control-plane endpoint given at init
  time. If you place a load balancer in front of the API server later, regenerate
  the files so that they point at the right address.
* A kubeconfig from one cluster cannot be used with another cluster, because each
  cluster has its own CA.
* The kubelet file is rotated by the kubelet itself when client certificate
  rotation is enabled.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Learn about [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/).
* See [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).

````

## Item 929981357c

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
It's possible to configure `kubeadm init` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config` flag and it must
contain a `ClusterConfiguration` structure and optionally more structures separated by `---\n`
Mixing `--config` with others flags may not be allowed in some cases.
```

### New page

````markdown
---
reviewers:
- luxas
- jbeda
title: kubeadm join
content_type: concept
weight: 30
---
<!-- overview -->
This command initializes a Kubernetes worker node and joins it to the cluster.

<!-- body -->
{{< include "generated/kubeadm_join.md" >}}

### The join workflow {#join-workflow}

`kubeadm join` bootstraps a Kubernetes worker node or a control-plane node and adds it to the cluster.
This action consists of the following steps for worker nodes:

1. kubeadm downloads necessary cluster information from the API server.
   By default, it uses the bootstrap token and the CA key hash to verify the
   authenticity of that data. The root CA can also be discovered directly via a
   file or URL.

1. Once the cluster information is known, kubelet can start the TLS bootstrapping
   process.

   The TLS bootstrap uses the shared token to temporarily authenticate
   with the Kubernetes API server to submit a certificate signing request (CSR); by
   default the control plane signs this CSR request automatically.

1. Finally, kubeadm configures the local kubelet to connect to the API
   server with the definitive identity assigned to the node.

For control-plane nodes additional steps are performed:

1. Downloading certificates shared among control-plane nodes from the cluster
  (if explicitly requested by the user).

1. Generating control-plane component manifests, certificates and kubeconfig.

1. Adding new local etcd member.

1. Adding this node to the ClusterStatus of the kubeadm cluster.

### Using join phases with kubeadm {#join-phases}

Kubeadm allows you join a node to the cluster in phases using `kubeadm join phase`.

To view the ordered list of phases and sub-phases you can call `kubeadm join --help`. The list will be located
at the top of the help screen and each phase will have a description next to it.
Note that by calling `kubeadm join` all of the phases and sub-phases will be executed in this exact order.

Some phases have unique flags, so if you want to have a look at the list of available options add `--help`, for example:

```shell
kubeadm join phase kubelet-start --help
```

Similar to the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init/#init-phases)
command, `kubeadm join phase` allows you to skip a list of phases using the `--skip-phases` flag.

For example:

```shell
sudo kubeadm join --skip-phases=preflight --config-file=config.yaml
```

### Discovering what cluster CA to trust

The kubeadm discovery has several options, each with security tradeoffs.
The right method for your environment depends on how you provision nodes and the
security expectations you have about your network and node lifecycles.

#### Token-based discovery with CA pinning

This is the default mode in kubeadm. In this mode, kubeadm downloads
the cluster configuration (including root CA) and validates it using the token
as well as validating that the root CA public key matches the provided hash and
that the API server certificate is valid under the root CA.

The CA key hash has the format `sha256:<hex_encoded_hash>`. By default, the hash value is returned in the `kubeadm join` command printed at the end of `kubeadm init` or in the output of `kubeadm token create --print-join-command`. It is in a standard format (see [RFC7469](https://tools.ietf.org/html/rfc7469#section-2.4)) and can also be calculated by 3rd party tools or provisioning systems. For example, using the OpenSSL CLI:

```shell
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | openssl dgst -sha256 -hex | sed 's/^.* //'
```

**Example `kubeadm join` commands:**

For worker nodes:

```shell
kubeadm join --discovery-token abcdef.1234567890abcdef --discovery-token-ca-cert-hash sha256:1234..cdef 1.2.3.4:6443
```

For control-plane nodes:

```shell
kubeadm join --discovery-token abcdef.1234567890abcdef --discovery-token-ca-cert-hash sha256:1234..cdef --control-plane 1.2.3.4:6443
```

You can also call `join` for a control-plane node with `--certificate-key` to copy certificates to this node,
if the `kubeadm init` command was called with `--upload-certs`.

**Advantages:**

- Allows bootstrapping nodes to securely discover a root of trust for the
  control-plane node even if other worker nodes or the network are compromised.

- Convenient to execute manually since all of the information required fits
  into a single `kubeadm join` command that is easy to copy and paste.

**Disadvantages:**

- The CA hash is not normally known until the control-plane node has been provisioned,
  which can make it more difficult to build automated provisioning tools that
  use kubeadm. By generating your CA in beforehand, you may workaround this
  limitation.

#### Token-based discovery without CA pinning

This mode relies only on the symmetric token to sign
(HMAC-SHA256) the discovery information that establishes the root of trust for
the control-plane. To use the mode the joining nodes must skip the hash validation of the
CA public key, using `--discovery-token-unsafe-skip-ca-verification`. You should consider
using one of the other modes if possible.

**Example `kubeadm join` command:**

```shell
kubeadm join --token abcdef.1234567890abcdef --discovery-token-unsafe-skip-ca-verification 1.2.3.4:6443
```

**Advantages:**

- Still protects against many network-level attacks.

- The token can be generated ahead of time and shared with the control-plane node and
  worker nodes, which can then bootstrap in parallel without coordination. This
  allows it to be used in many provisioning scenarios.

**Disadvantages:**

- If an attacker is able to steal a bootstrap token via some vulnerability,
  they can use that token (along with network-level access) to impersonate the
  control-plane node to other bootstrapping nodes. This may or may not be an appropriate
  tradeoff in your environment.

#### File or HTTPS-based discovery

This provides an out-of-band way to establish a root of trust between the control-plane node
and bootstrapping nodes. Consider using this mode if you are building automated provisioning
using kubeadm. The format of the discovery file is a regular Kubernetes
[kubeconfig](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/) file.

In case the discovery file does not contain credentials, the TLS discovery token will be used.

**Example `kubeadm join` commands:**

- `kubeadm join --discovery-file path/to/file.conf` (local file)

- `kubeadm join --discovery-file https://url/file.conf` (remote HTTPS URL)

**Advantages:**

- Allows bootstrapping nodes to securely discover a root of trust for the
  control-plane node even if the network or other worker nodes are compromised.

**Disadvantages:**

- Requires that you have some way to carry the discovery information from
  the control-plane node to the bootstrapping nodes. If the discovery file contains credentials
  you must keep it secret and transfer it over a secure channel. This might be possible with your
  cloud provider or provisioning tool.

### Securing your installation even more {#securing-more}

The defaults for kubeadm may not work for everyone. This section documents how to tighten up a kubeadm installation
at the cost of some usability.

#### Turning off auto-approval of node client certificates

By default, there is a CSR auto-approver enabled that basically approves any client certificate request
for a kubelet when a Bootstrap Token was used when authenticating. If you don't want the cluster to
automatically approve kubelet client certs, you can turn it off by executing this command:

```shell
kubectl delete clusterrolebinding kubeadm:node-autoapprove-bootstrap
```

After that, `kubeadm join` will block until the admin has manually approved the CSR in flight:

```shell
kubectl get csr
```

The output is similar to this:

```
NAME                                                   AGE       REQUESTOR                 CONDITION
node-csr-c69HXe7aYcqkS1bKmH4faEnHAWxn6i2bHZ2mD04jZyQ   18s       system:bootstrap:878f07   Pending
```

```shell
kubectl certificate approve node-csr-c69HXe7aYcqkS1bKmH4faEnHAWxn6i2bHZ2mD04jZyQ
```

The output is similar to this:

```
certificatesigningrequest "node-csr-c69HXe7aYcqkS1bKmH4faEnHAWxn6i2bHZ2mD04jZyQ" approved
```

```shell
kubectl get csr
```

The output is similar to this:

```
NAME                                                   AGE       REQUESTOR                 CONDITION
node-csr-c69HXe7aYcqkS1bKmH4faEnHAWxn6i2bHZ2mD04jZyQ   1m        system:bootstrap:878f07   Approved,Issued
```

This forces the workflow that `kubeadm join` will only succeed if `kubectl certificate approve` has been run.

#### Turning off public access to the cluster-info ConfigMap

In order to achieve the joining flow using the token as the only piece of validation information, a
 ConfigMap with some data needed for validation of the control-plane node's identity is exposed publicly by
default. While there is no private data in this ConfigMap, some users might wish to turn
it off regardless. Doing so will disable the ability to use the `--discovery-token` flag of the
`kubeadm join` flow. Here are the steps to do so:

* Fetch the `cluster-info` file from the API Server:

```shell
kubectl -n kube-public get cm cluster-info -o yaml | grep "kubeconfig:" -A11 | grep "apiVersion" -A10 | sed "s/    //" | tee cluster-info.yaml
```

The output is similar to this:

```
apiVersion: v1
kind: Config
clusters:
- cluster:
    certificate-authority-data: <ca-cert>
    server: https://<ip>:<port>
  name: ""
contexts: []
current-context: ""
preferences: {}
users: []
```

* Use the `cluster-info.yaml` file as an argument to `kubeadm join --discovery-file`.

* Turn off public access to the `cluster-info` ConfigMap:

```shell
kubectl -n kube-public delete rolebinding kubeadm:bootstrap-signer-clusterinfo
```

These commands should be run after `kubeadm init` but before `kubeadm join`.

### Using kubeadm join with a configuration file {#config-file}

{{< caution >}}
The config file is still considered beta and may change in future versions.
{{< /caution >}}

It's possible to configure `kubeadm join` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config-file` flag and it must
contain a `JoinConfiguration` structure. Mixing `--config-file` with others flags may not be
allowed in some cases. Starting with Kubernetes v1.21, `--config-file` replaces `--config`;
the `--config` flag is no longer supported by `kubeadm join`.

The default configuration can be printed out using the
[kubeadm config print](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

If your configuration is not using the latest version it is **recommended** that you migrate using
the [kubeadm config migrate](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

For more information on the fields and usage of the configuration you can navigate to our API reference
page and pick a version from [the list](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm#pkg-subdirectories).

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) to manage tokens for `kubeadm join`
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`

````

## Item de4a097aa5

### Existing text (from `tasks/access-application-cluster/web-ui-dashboard.md`)

````markdown
- **Description**: The text you enter here will be added as an
  [annotation](/docs/concepts/overview/working-with-objects/annotations/)
  to the Deployment and displayed in the application's details.

- **Labels**: Default [labels](/docs/concepts/overview/working-with-objects/labels/) to be used
  for your application are application name and version.
  You can specify additional labels to be applied to the Deployment, Service (if any), and Pods,
  such as release, environment, tier, partition, and release track.

  Example:

  ```conf
  release=1.0
  tier=frontend
  environment=pod
  track=stable
  ```

- **Namespace**: Kubernetes supports multiple virtual clusters backed by the same physical cluster.
  These virtual clusters are called [namespaces](/docs/tasks/administer-cluster/namespaces/).
  They let you partition resources into logically named groups.

  Dashboard offers all available namespaces in a dropdown list, and allows you to create a new namespace.
  The namespace name may contain a maximum of 63 alphanumeric characters and dashes (-) but can not contain capital letters.
  Namespace names should not consist of only numbers.
  If the name is set as a number, such as 10, the pod will be put in the default namespace.

  In case the creation of the namespace is successful, it is selected by default.
  If the creation fails, the first namespace is selected.

- **Image Pull Secret**:
  In case the specified Docker container image is private, it may require
  [pull secret](/docs/concepts/configuration/secret/) credentials.

  Dashboard offers all available secrets in a dropdown list, and allows you to create a new secret.
  The secret name must follow the DNS domain name syntax, for example `new.image-pull.secret`.
  The content of a secret must be base64-encoded and specified in a
  [`.dockercfg`](/docs/concepts/containers/images/#specifying-imagepullsecrets-on-a-pod) file.
  The secret name may consist of a maximum of 253 characters.

  In case the creation of the image pull secret is successful, it is selected by default. If the creation fails, no secret is applied.

- **CPU requirement (cores)** and **Memory requirement (MiB)**:
  You can specify the minimum [resource limits](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)
  for the container. By default, Pods run with unbounded CPU and memory limits.

- **Run command** and **Run command arguments**:
  By default, your containers run the specified Docker image's default
  [entrypoint command](/docs/tasks/inject-data-application/define-command-argument-container/).
  You can use the command options and arguments to override the default.

- **Run as privileged**: This setting determines whether processes in
  [privileged containers](/docs/concepts/workloads/pods/#privileged-mode-for-containers)
  are equivalent to processes running as root on the host.
  Privileged containers can make use of capabilities like manipulating the network stack and accessing devices.

- **Environment variables**: Kubernetes exposes Services through
  [environment variables](/docs/tasks/inject-data-application/environment-variable-expose-pod-information/).
  You can compose environment variable or pass arguments to your commands using the values of environment variables.
  They can be used in applications to find a Service.
  Values can reference other variables using the `$(VAR_NAME)` syntax.
````

### New page

````markdown
---
title: Environment Variables for Applications Reached Through the Dashboard
content_type: concept
weight: 15
---

<!-- overview -->

When you deploy a containerized application from the Dashboard, or from a
manifest, you often have to supply environment variables. This page describes
patterns for defining them, composing them, and checking the result.

<!-- body -->

## Defining variables in the deployment form

The Dashboard deployment form has an environment variables section. Each entry
is a name and a value. The Dashboard writes the entries into the `env` list of
the container in the resulting Deployment.

## Composing values from other variables

Values can reference other variables using the `$(VAR_NAME)` syntax. The
reference is resolved when the container starts, using variables that are
defined earlier in the same `env` list.

```yaml
env:
- name: SERVICE_HOST
  value: "db.internal"
- name: SERVICE_PORT
  value: "5432"
- name: DATABASE_URL
  value: "postgres://$(SERVICE_HOST):$(SERVICE_PORT)/app"
```

The order matters. A reference to a variable that is defined later in the list
is not resolved, and the text is passed to the container unchanged. Keep the
building blocks first and the composed values last.

## Escaping a literal reference

If you need the container to receive the literal text of a reference, double the
dollar sign:

```yaml
env:
- name: TEMPLATE
  value: "$$(SERVICE_HOST)"
```

The container sees `$(SERVICE_HOST)` as plain text, which is useful when an
application does its own substitution at a later stage.

## Using variables in commands and arguments

The same notation works in the `command` and `args` fields of a container:

```yaml
command: ["/bin/app"]
args: ["--listen=$(SERVICE_HOST):$(SERVICE_PORT)"]
```

In these fields the reference is expanded by Kubernetes, not by a shell. If you
start a shell in the container, a shell expression such as `${SERVICE_HOST}` is
a different thing and is expanded by the shell at run time.

## Variables injected for Services

Kubernetes also adds variables for Services that exist in the namespace when the
Pod is created. For a Service named `redis-primary`, you will find
`REDIS_PRIMARY_SERVICE_HOST` and `REDIS_PRIMARY_SERVICE_PORT` in the container.
Because they are created at Pod start, a Service created after the Pod does not
appear in its environment. You can still reference these variables when you
compose a value, provided the Service existed first.

## Verifying the result

Print the environment of a running container to confirm the values:

```shell
kubectl exec deploy/my-app -- printenv DATABASE_URL
```

If the output contains an unresolved reference, check the order of the entries
and the spelling of the names, which are case-sensitive.

## Practical tips

* Keep secrets out of the `value` field. Use `valueFrom` with a Secret instead,
  and compose only non-sensitive values.
* Use short, upper-case names without spaces or dashes, so that they work in
  every shell.
* Avoid defining the same name twice in one list. When a name repeats, the later
  entry takes precedence, which can be confusing to readers.

## {{% heading "whatsnext" %}}

* Read about the [Web UI (Dashboard)](/docs/tasks/access-application-cluster/web-ui-dashboard/).
* Learn how to [define environment variables for a container](/docs/tasks/inject-data-application/define-environment-variable-container/).

````

