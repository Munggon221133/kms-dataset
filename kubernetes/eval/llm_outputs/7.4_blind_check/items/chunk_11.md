# 7.4 check items, chunk 11 (25 items)

## Item 536d38a90a

### Existing text (from `concepts/storage/storage-classes.md`)

```markdown
PersistentVolumes that are dynamically created by a StorageClass will have the
reclaim policy specified in the `reclaimPolicy` field of the class, which can be
either `Delete` or `Retain`. If no `reclaimPolicy` is specified when a
StorageClass object is created, it will default to `Delete`.
```

### New page

````markdown
---
title: Inspect and change the reclaim policy of a volume
content_type: task
weight: 50
---

<!-- overview -->
This page shows how to inspect the reclaim policy of PersistentVolumes in your cluster,
how to change it on an existing volume, and how to keep data safe before you delete a claim.

The reclaim policy tells the cluster what to do with a PersistentVolume after the
PersistentVolumeClaim that it was bound to is deleted. The policies are `Delete` and `Retain`.
A third value, `Recycle`, is documented for some volume types but is not recommended.

<!-- body -->

## List the reclaim policies

For each PersistentVolume, the reclaim policy is stored in `spec.persistentVolumeReclaimPolicy`.
List them with:

```shell
kubectl get pv -o custom-columns=NAME:.metadata.name,POLICY:.spec.persistentVolumeReclaimPolicy,CLAIM:.spec.claimRef.name,STATUS:.status.phase
```

The output is similar to this:

```
NAME        POLICY    CLAIM      STATUS
pvc-1a2b    Delete    data-web-0 Bound
pvc-3c4d    Retain    archive    Bound
```

The default shown for volumes that were dynamically provisioned is inherited from the
[reclaim policy of their StorageClass](/docs/concepts/storage/storage-classes/#reclaim-policy), which defaults to `Delete`.

## Change the policy of an existing volume

The reclaim policy of a StorageClass is copied to each PersistentVolume when it is
provisioned. Editing the class later does not rewrite volumes that already exist, so you
change the policy on the volume itself:

```shell
kubectl patch pv pvc-1a2b -p '{"spec":{"persistentVolumeReclaimPolicy":"Retain"}}'
```

Run the listing command again to confirm the change.

## Protect data before a delete

Before you delete a claim that holds data you care about, follow these steps:

1. Set the reclaim policy of the volume to `Retain`, as shown above.
2. Delete the claim.
3. Check that the volume is in the `Released` state:

   ```shell
   kubectl get pv pvc-1a2b
   ```

4. Copy the data you need, or keep the volume for later reuse.

The underlying storage asset is not removed while the policy is `Retain`.

## Reuse a released volume

A volume in the `Released` state still has a reference to the old claim in its `spec.claimRef`,
so it cannot bind to a different claim automatically. To make it available again, clear the reference:

```shell
kubectl patch pv pvc-1a2b --type=json -p '[{"op":"remove","path":"/spec/claimRef"}]'
```

The volume then moves to the `Available` state. Be aware that the old data is still on the volume.
Delete or scrub it before you give the volume to a different team.

## Clean up retained volumes

Retained volumes use storage that you keep paying for. Review them regularly:

```shell
kubectl get pv | grep Released
```

When you are sure the data is not needed, delete the PersistentVolume object, and then
remove the storage asset in your storage provider, because the cluster does not do it for
volumes that were retained.

## Recommendations

* Use `Retain` for volumes that hold data that is expensive to recreate.
* Use `Delete` for scratch data and for development namespaces, where the cost of leftover volumes is higher than the risk of losing data.
* Take snapshots of important volumes, regardless of the reclaim policy.
* Label volumes with an owner, so that you can find who to ask before removing a retained volume.

## {{% heading "whatsnext" %}}

* Read about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/).
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Learn about [volume snapshots](/docs/concepts/storage/volume-snapshots/).

````

## Item cbead99a20

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`)

```markdown
The upgrade procedure on control plane nodes should be executed one node at a time.
Pick a control plane node that you wish to upgrade first. It must have the `/etc/kubernetes/admin.conf` file.
```

### New page

````markdown
---
title: Files Written by kubeadm on a Control-Plane Node
content_type: reference
weight: 35
---

<!-- overview -->

When you create a control-plane node with `kubeadm`, the tool writes certificates,
kubeconfig files and static Pod manifests onto the node's file system. This page gives a
map of those files and explains how you can protect them.

<!-- body -->

## Overview of locations

| Path | Contents |
| --- | --- |
| `/etc/kubernetes/pki` | Certificates and keys for the cluster CA and components |
| `/etc/kubernetes/manifests` | Static Pod manifests for the control-plane components |
| `/etc/kubernetes/kubelet.conf` | The kubeconfig that the kubelet uses |
| `/etc/kubernetes/controller-manager.conf` | The kubeconfig for the controller manager |
| `/etc/kubernetes/scheduler.conf` | The kubeconfig for the scheduler |
| `/var/lib/kubelet` | Kubelet state and configuration |
| `/var/lib/etcd` | Data directory for a local etcd member |

## The admin kubeconfig

`kubeadm` saves the admin kubeconfig at `/var/lib/kubeadm/admin.conf`. This file holds a
client certificate for a user in the `system:masters` group, so it grants full access to the
cluster.

To use it from the control-plane node, point `kubectl` at it:

```shell
export KUBECONFIG=/var/lib/kubeadm/admin.conf
kubectl get nodes
```

To use the cluster from another computer, copy the file over a secure channel and restrict
its permissions:

```shell
scp root@control-plane-1:/var/lib/kubeadm/admin.conf $HOME/admin.conf
chmod 600 $HOME/admin.conf
```

## Component kubeconfig files

Each control-plane component has its own identity and its own kubeconfig file in
`/etc/kubernetes`. These identities have only the permissions that the component needs.
The kubelet's file is rotated by the kubelet itself when client certificate rotation is
enabled.

You normally never edit these files by hand. If a component fails to authenticate,
check that the certificate in the file is valid:

```shell
kubeadm certs check-expiration
```

## Static Pod manifests

The API server, controller manager, scheduler and, for a local etcd, etcd run as static Pods.
The kubelet watches `/etc/kubernetes/manifests` and starts a Pod for each manifest file it
finds there. To change a flag on a component, edit its manifest; the kubelet restarts the
Pod when the file changes.

Keep a copy of a manifest before you edit it, so that you can restore it if the component
fails to start.

## Protecting the files

The files described on this page are sensitive. Follow these practices:

1. Restrict `/etc/kubernetes` and `/var/lib/kubeadm` to the `root` user.
1. Back up the `pki` directory to encrypted storage.
1. Do not copy private keys to systems that do not need them.
1. Limit who can log in to control-plane nodes.
1. Monitor the files with your host integrity tooling.

## Backing up

A backup of a control-plane node should include:

- the `/etc/kubernetes/pki` directory
- the kubeconfig files in `/etc/kubernetes` and the admin kubeconfig
- a snapshot of etcd, taken with `etcdctl snapshot save`

Test restoring from a backup on a spare node, so that you know the procedure works before
you need it.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/)
* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)

````

## Item 4bf4e4af7f

### Existing text (from `reference/setup-tools/kubeadm/implementation-details.md`)

```markdown
1. The etcd image will be pulled from `k8s.gcr.io` by default. See [using custom images](/docs/reference/setup-tools/kubeadm/kubeadm-init/#custom-images) for customizing the image repository
2. in case of kubeadm is executed in the `--dry-run` mode, the etcd static Pod manifest is written in a temporary folder
3. Static Pod manifest generation for local etcd can be invoked individually with the [`kubeadm init phase etcd local`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-etcd) command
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

By default, kubeadm pulls images from `registry.k8s.io`. Starting with Kubernetes v1.21,
`registry.k8s.io` replaces `k8s.gcr.io` as the default image repository; `k8s.gcr.io` is no longer
the default. If the
requested Kubernetes version is a CI label (such as `ci/latest`)
`gcr.io/kubernetes-ci-images` is used.

You can override this behavior by using [kubeadm with a configuration file](#config-file).
Allowed customization are:

* To provide an alternative `imageRepository` to be used instead of
  `registry.k8s.io`.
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

All images that kubeadm requires such as `registry.k8s.io/kube-*`, `registry.k8s.io/etcd` and `registry.k8s.io/pause` support multiple architectures.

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

## Item 15e0379c4f

### Existing text (from `reference/access-authn-authz/service-accounts-admin.md`)

```markdown
When the `BoundServiceAccountTokenVolume` feature gate is enabled, the service account admission controller will
add a projected service account token volume instead of a secret volume. The service account token will expire after 1 hour by default or the pod is deleted. See more details about [projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).
```

### New page

````markdown
---
title: Service Account Token Lifecycle
content_type: concept
weight: 96
---

<!-- overview -->
This page explains how service account tokens are issued to Pods, how long they
remain valid, and how workloads should consume them.

<!-- body -->
## Overview

Every Pod runs with a ServiceAccount identity. The credential that proves this
identity is a JSON Web Token (JWT) signed by the API server. Workloads present
the token when they call the API server or another service that trusts the
cluster's issuer.

There are two kinds of tokens in a cluster:

* Secret-based tokens, stored in a Secret object and without an expiry.
* Projected tokens, requested by the kubelet and delivered through a volume.

This page focuses on projected tokens.

## Token lifetime

A projected service account token is valid for 90 minutes by default. The
kubelet requests a token with this lifetime when it sets up the volume, and it
renews the token before it runs out. The smallest lifetime the API server
accepts is 10 minutes.

A Pod author can ask for a different lifetime with the `expirationSeconds`
field of the projected volume source:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: token-demo
spec:
  containers:
  - name: app
    image: busybox
    command: ["sleep", "3600"]
    volumeMounts:
    - name: token
      mountPath: /var/run/secrets/tokens
  volumes:
  - name: token
    projected:
      sources:
      - serviceAccountToken:
          path: app-token
          audience: example-service
          expirationSeconds: 7200
```

If `expirationSeconds` is omitted, the 90 minute default applies.

## Renewal by the kubelet

The kubelet starts renewing a projected token when it is older than 80% of its
lifetime, or when it is older than 24 hours. The renewed token takes the place of the file
in the volume atomically, so a reader never sees a partial token.

Applications must read the token file again on a regular basis. A client that
reads the file once at startup and keeps the value in memory will fail after the
token expires.

## What invalidates a token

A projected token stops being accepted when any of these occur:

1. Its lifetime runs out.
2. The Pod it is bound to is deleted.
3. The ServiceAccount it belongs to is deleted.
4. The signing key is rotated out of the set of trusted keys.

## Consuming tokens from a client

Most official client libraries read the token from the default mount path:

```
/var/run/secrets/kubernetes.io/serviceaccount/token
```

The libraries reload the file when it changes, so no extra code is needed in
typical controllers. Custom HTTP clients should do the same.

When calling a service outside the cluster, mount a separate projected token
with its own audience, so that the credential cannot be used against the API
server.

## Choosing a lifetime

Shorter lifetimes reduce the damage from a leaked token, but they increase the
number of TokenRequest calls made by kubelets. Longer lifetimes reduce load, but
leave a larger window of exposure.

| Lifetime | Considerations |
|----------|----------------|
| 10 minutes | Highest request rate, smallest exposure |
| 90 minutes | Balanced choice for most workloads |
| 24 hours or more | Lower load, larger exposure; use with care |

Cluster operators can set an upper bound with the API server flag
`--service-account-max-token-expiration`.

## Auditing token use

API server audit logs record the ServiceAccount username for each request, in
the form `system:serviceaccount:<namespace>:<name>`. Use these entries to find
workloads that still depend on Secret-based tokens, and plan their migration to
projected tokens.

## Troubleshooting

If a workload receives `401 Unauthorized` from the API server:

1. Confirm the token file is present in the container.
2. Decode the token and check the expiration claim.
3. Check that the Pod still exists and is bound to the token.
4. Check that the audience in the token matches what the receiving service expects.

## {{% heading "whatsnext" %}}

* Read [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Read about [projected volumes](/docs/concepts/storage/volumes/#projected).

````

## Item d94a2de689

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-join.md`)

```markdown
You can also call `join` for a control-plane node with `--certificate-key` to copy certificates to this node,
if the `kubeadm init` command was called with `--upload-certs`.
```

### New page

````markdown
---
title: Joining Control-Plane Nodes with kubeadm
content_type: concept
weight: 47
---

<!-- overview -->

A highly available cluster has more than one control-plane node. This page explains the
steps that kubeadm takes to add control-plane nodes, which options you pass, and how to
check the result.

<!-- body -->

## Overview of the process

Building a control plane with several nodes follows these stages:

1. Initialize the first control-plane node with `kubeadm init`.
2. Make the shared certificates and keys available to the other control-plane nodes.
3. Run `kubeadm join` with the `--control-plane` option on each additional node.
4. Verify that every node is registered and that the control-plane components are healthy.

## Initialize the first node

For a cluster with a shared endpoint in front of several API servers, tell kubeadm the
address of that endpoint:

```shell
kubeadm init --control-plane-endpoint "lb.example.internal:6443" --upload-certs
```

The `--control-plane-endpoint` flag sets the address that all nodes use to reach the API
server, so it should be a stable DNS name or the address of a load balancer rather than
the address of one node.

## Sharing certificates

The control-plane nodes of one cluster must share certain files, for example the
certificate authority and the service account keys. With `--upload-certs`, kubeadm
encrypts these files and stores them in a Secret in the `kube-system` namespace.

The certificate decryption key is passed to kubeadm init and join with the
`--control-plane-key` flag. For example, on a joining node:

```shell
kubeadm join lb.example.internal:6443 --token <token> \
    --discovery-token-ca-cert-hash sha256:<hash> \
    --control-plane --control-plane-key <key>
```

Without the key, the joining node cannot decrypt the uploaded files. You can also supply
a key of your own to `kubeadm init` with the same flag, so that automation can know it in
advance.

## Generating a key

The key is a 32-byte value written as hexadecimal. kubeadm can print one for you:

```shell
kubeadm certs certificate-key
```

Keep the value out of shell history and version control, because it unlocks the
certificate material.

## Tokens

A bootstrap token authenticates the joining node to the cluster for the first time.
Tokens have a time-to-live, 24 hours by default. To create one and print the full join
command, run this on an existing control-plane node:

```shell
kubeadm token create --print-join-command
```

List the tokens that exist with:

```shell
kubeadm token list
```

## Verifying the result

After each node joins, check that it is registered:

```shell
kubectl get nodes
```

```
NAME     STATUS   ROLES                  AGE   VERSION
cp-1     Ready    control-plane,master   42m   v1.20.2
cp-2     Ready    control-plane,master   6m    v1.20.2
cp-3     Ready    control-plane,master   2m    v1.20.2
```

Check the control-plane Pods in the `kube-system` namespace:

```shell
kubectl get pods -n kube-system -l tier=control-plane
```

You should see an API server, a controller manager and a scheduler for every
control-plane node.

## Stacked and external etcd

kubeadm supports two topologies for the data store:

* **Stacked etcd.** Each control-plane node runs a local etcd member. kubeadm adds the
  member when the node joins.
* **External etcd.** The cluster uses an etcd cluster that runs separately. You give
  kubeadm the endpoints and client certificates in the configuration file.

With stacked etcd, keep an odd number of control-plane nodes so that the etcd cluster can
keep a quorum when one member fails.

## Troubleshooting

If a join fails:

* Use `kubeadm join --v=5` for more detailed output.
* Check that the joining node can reach the control-plane endpoint on port 6443.
* Check that the token has not expired and that the CA certificate hash is correct.
* Check that the time on the nodes is synchronized, because certificate validation
  depends on it.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.
* Read [Creating Highly Available clusters with kubeadm](/docs/setup/production-environment/tools/kubeadm/high-availability/).

````

## Item dc03e368be

### Existing text (from `concepts/configuration/organize-cluster-access-kubeconfig.md`)

```markdown
By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other kubeconfig files by setting the `KUBECONFIG` environment
variable or by setting the
[`--kubeconfig`](/docs/reference/generated/kubectl/kubectl/) flag.
```

### New page

````markdown
---
title: Working with Client Configuration Files
content_type: concept
weight: 26
---

<!-- overview -->

Command-line tools that talk to the Kubernetes API need to know which cluster to
contact and how to authenticate. In Kubernetes this information lives in
client configuration files, usually called kubeconfig files. This page explains
how those files are organized, how you can select among them, and how to keep a
team's files manageable.

<!-- body -->

## Where the file lives

The `kubectl` tool looks for a file named `config` in the `$HOME/.config/kube`
directory. If you have run any cluster setup tool on your workstation, you
probably already have a file at `$HOME/.config/kube/config`.

You can point `kubectl` at a different file in two ways:

- set the `KUBECONFIG` environment variable to one or more file paths
- pass the `--kubeconfig` flag on the command line

The flag takes precedence over the environment variable, and the environment
variable takes precedence over the file in `$HOME/.config/kube`.

## What the file contains

A client configuration file has three main lists, plus a pointer to the active
context:

- `clusters`: the API server address and the certificate authority for each cluster
- `users`: the credentials for each identity, such as a certificate, a token or a plugin
- `contexts`: named combinations of a cluster, a user and an optional namespace
- `current-context`: the context that commands use when you do not choose one

A minimal file looks like this:

```yaml
apiVersion: v1
kind: Config
clusters:
- name: demo
  cluster:
    server: https://demo.example.com:6443
    certificate-authority: /etc/demo/ca.crt
users:
- name: demo-admin
  user:
    client-certificate: /etc/demo/admin.crt
    client-key: /etc/demo/admin.key
contexts:
- name: demo
  context:
    cluster: demo
    user: demo-admin
current-context: demo
```

## Listing and switching contexts

To see every context in the merged configuration:

```shell
kubectl config get-contexts
```

To select a different context for later commands:

```shell
kubectl config use-context demo
```

This edits the `current-context` field of the file that `kubectl` is using, so
confirm which file that is before you run it on a shared workstation.

## Combining several files

When the `KUBECONFIG` variable lists several files, `kubectl` merges them into one
effective configuration. For Linux and macOS the separator is a colon, and for
Windows it is a semicolon. If two files define a context with the same name,
the first file in the list supplies the value.

To write the merged result to a single file, flatten it:

```shell
kubectl config view --flatten > merged.yaml
```

Keep the merged file somewhere that only you can read, because the flattened
output includes embedded credential data.

## Team practices

Teams that manage many clusters tend to adopt a few simple habits:

1. Give every context a name that includes the environment, such as `staging-eu`.
1. Keep one file per environment and combine them only when you need to.
1. Never share a personal file; create a separate identity for each person or job.
1. Store files used by automation in a secret store, not in a source repository.
1. Review the `users` section regularly and remove identities that are not in use.

## Checking what a command will use

When a command reaches the wrong cluster, print the active configuration for the
current context:

```shell
kubectl config view --minify
```

Check the `server` field to confirm the cluster, and the `namespace` field to
confirm the default namespace. These two values explain most surprises.

## {{% heading "whatsnext" %}}

* Read [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
* Read about [authenticating](/docs/reference/access-authn-authz/authentication/) to the API server

````

## Item bf9061d1c9

### Existing text (from `concepts/workloads/controllers/job.md`)

```markdown
There are situations where you want to fail a Job after some amount of retries
due to a logical error in configuration etc.
To do so, set `.spec.backoffLimit` to specify the number of retries before
considering a Job as failed. The back-off limit is set by default to 6. Failed
Pods associated with the Job are recreated by the Job controller with an
exponential back-off delay (10s, 20s, 40s ...) capped at six minutes. The
back-off count is reset when a Job's Pod is deleted or successful without any
other Pods for the Job failing around that time.
```

### New page

````markdown
---
title: Diagnosing Restarting Containers
content_type: concept
weight: 45
---

<!-- overview -->
A container that keeps exiting is one of the most common problems in a cluster. This page explains how to recognize a restart loop, which fields and events to inspect, and which settings influence how often a container is restarted.

<!-- body -->
## How restarts happen

The kubelet is responsible for restarting containers that exit, according to the `restartPolicy` of the Pod. Failed containers are restarted with an exponential back-off delay (10s, 20s, 40s ...), and the kubelet waits for longer after each consecutive failure. While it waits, the container is shown in the state `Waiting` with the reason `CrashLoopBackOff`.

`CrashLoopBackOff` is not an error in its own right. It describes the waiting period between restart attempts of a container that keeps failing, and the real cause is almost always found in the container's logs, its exit code or its probes.

## Reading the container status

Start with the Pod's status:

```shell
kubectl get pod example-app -o wide
kubectl describe pod example-app
```

In the output of `kubectl describe`, look at the `Containers` section. Two fields are especially helpful:

- `Last State` shows how the previous instance of the container ended, including the exit code, the reason and the start and finish times.
- `Restart Count` shows how many times the kubelet has restarted the container.

You can read the same information in a machine-friendly form:

```shell
kubectl get pod example-app -o jsonpath='{.status.containerStatuses[0].lastState}'
```

## Common exit codes

The exit code in `Last State` often points directly at the cause:

| Exit code | Typical meaning |
|-----------|-----------------|
| 0 | The process finished normally. With `restartPolicy: Always` it is still restarted. |
| 1 | The application reported a general error. |
| 126, 127 | The command could not be run or was not found in the image. |
| 137 | The process received SIGKILL, often because it exceeded its memory limit (`OOMKilled`). |
| 143 | The process received SIGTERM and stopped. |

A reason of `OOMKilled` means that the container went beyond its memory limit. Raise the limit, or reduce the memory use of the application.

## Reading logs from the previous instance

When a container has just restarted, its current log may be empty. Ask for the log of the previous instance instead:

```shell
kubectl logs example-app --previous
```

For a Pod with several containers, add `-c <container-name>` to choose one.

## Probes that cause restarts

Not every restart is caused by the application crashing. A failing liveness probe makes the kubelet stop the container and start it again. Typical causes include:

- A probe path or port that does not match what the application serves.
- A `timeoutSeconds` value that is shorter than the application needs when it is under load.
- An `initialDelaySeconds` value that is too short for a slow start-up.

For applications that need a long time to start, use a startup probe. The kubelet does not run liveness checks until the startup probe succeeds, which avoids restarts during initialization.

## Settings that influence restarts

- `restartPolicy` controls whether exited containers are restarted at all. With `Never`, the kubelet leaves a failed container as it is.
- Resource requests and limits affect whether the container is killed for memory pressure.
- `terminationGracePeriodSeconds` controls how long the kubelet waits for a clean shutdown before it forces the container to stop.

## Checking events

Events record what the kubelet and scheduler did. Sort them by time to see the sequence of failures:

```shell
kubectl get events --field-selector involvedObject.name=example-app --sort-by=.lastTimestamp
```

Look for entries with reasons such as `BackOff`, `Unhealthy` and `Killing`.

## Debugging an image that exits immediately

If the container exits so fast that you cannot inspect it, start a copy of the Pod with a different command, such as `sleep 3600`, and run the original command by hand inside the container. This separates problems with the command itself from problems with the environment.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read about [configuring liveness, readiness and startup probes](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).
* Read about [debugging Pods](/docs/tasks/debug-application-cluster/debug-application/).

````

## Item 5cbe9bfec2

### Existing text (from `tasks/configure-pod-container/configure-service-account.md`)

```markdown
The pod spec takes precedence over the service account if both specify a `automountServiceAccountToken` value.
```

### New page

````markdown
---
reviewers:
- bprashanth
- davidopp
- lavalamp
- liggitt
title: Managing Service Accounts
content_type: concept
weight: 50
---

<!-- overview -->
This is a Cluster Administrator guide to service accounts. You should be familiar with
[configuring Kubernetes service accounts](/docs/tasks/configure-pod-container/configure-service-account/).

Support for authorization and user accounts is planned but incomplete.  Sometimes
incomplete features are referred to in order to better describe service accounts.


<!-- body -->
## User accounts versus service accounts

Kubernetes distinguishes between the concept of a user account and a service account
for a number of reasons:

- User accounts are for humans. Service accounts are for processes, which run
  in pods.
- User accounts are intended to be global. Names must be unique across all
  namespaces of a cluster. Service accounts are namespaced.
- Typically, a cluster's user accounts might be synced from a corporate
  database, where new user account creation requires special privileges and is
  tied to complex business processes. Service account creation is intended to be
  more lightweight, allowing cluster users to create service accounts for
  specific tasks by following the principle of least privilege.
- Auditing considerations for humans and service accounts may differ.
- A config bundle for a complex system may include definition of various service
  accounts for components of that system. Because service accounts can be created
  without many constraints and have namespaced names, such config is portable.

## Service account automation

Three separate components cooperate to implement the automation around service accounts:

- A `ServiceAccount` admission controller
- A Token controller
- A `ServiceAccount` controller

### ServiceAccount Admission Controller

The modification of pods is implemented via a plugin
called an [Admission Controller](/docs/reference/access-authn-authz/admission-controllers/).
It is part of the API server.
It acts synchronously to modify pods as they are created or updated. When this plugin is active
(and it is by default on most distributions), then it does the following when a pod is created or modified:

  1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default`.
  1. It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
  1. If the pod does not contain any `ImagePullSecrets`, then `ImagePullSecrets` of the `ServiceAccount` are added to the pod.
  1. It adds a `volume` to the pod which contains a token for API access.
  1. It adds a `volumeSource` to each container of the pod mounted at `/var/run/secrets/kubernetes.io/serviceaccount`.

#### Bound Service Account Token Volume
{{< feature-state for_k8s_version="v1.13" state="alpha" >}}

When the `BoundServiceAccountTokenVolume` feature gate is enabled, the service account admission controller will
add a projected service account token volume instead of a secret volume. The service account token will expire after 1 hour by default or the pod is deleted. See more details about [projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).

This feature depends on the `RootCAConfigMap` feature gate enabled which publish a "kube-root-ca.crt" ConfigMap to every namespace. This ConfigMap contains a CA bundle used for verifying connections to the kube-apiserver.
1. If the pod does not have a `serviceAccountName` set, it sets the
   `serviceAccountName` to `default`.
1. It ensures that the `serviceAccountName` referenced by the pod exists, and
   otherwise rejects it.
1. If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
   of the ServiceAccount referenced by `serviceAccountName` are added to the pod.
1. It adds a `volume` to the pod which contains a token for API access
   if neither the ServiceAccount `mountServiceAccountToken` nor the Pod's
   `mountServiceAccountToken` is set to `false`.
   Starting with Kubernetes v1.21, the `mountServiceAccountToken` field replaces
   `automountServiceAccountToken`; `automountServiceAccountToken` is no longer supported.
1. It adds a `volumeSource` to each container of the pod mounted at
   `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has
   created a volume for ServiceAccount token.

You can migrate a service account volume to a projected volume when
the `BoundServiceAccountTokenVolume` feature gate is enabled.
The service account token will expire after 1 hour or the pod is deleted. See
more details about
[projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).

### Token Controller

TokenController runs as part of `kube-controller-manager`. It acts asynchronously. It:

- watches ServiceAccount creation and creates a corresponding
  ServiceAccount token Secret to allow API access.
- watches ServiceAccount deletion and deletes all corresponding ServiceAccount
  token Secrets.
- watches ServiceAccount token Secret addition, and ensures the referenced
  ServiceAccount exists, and adds a token to the Secret if needed.
- watches Secret deletion and removes a reference from the corresponding
  ServiceAccount if needed.

You must pass a service account private key file to the token controller in
the `kube-controller-manager` using the `--service-account-private-key-file`
flag. The private key is used to sign generated service account tokens.
Similarly, you must pass the corresponding public key to the `kube-apiserver`
using the `--service-account-key-file` flag. The public key will be used to
verify the tokens during authentication.

#### To create additional API tokens

A controller loop ensures a Secret with an API token exists for each
ServiceAccount. To create additional API tokens for a ServiceAccount, create a
Secret of type `kubernetes.io/service-account-token` with an annotation
referencing the ServiceAccount, and the controller will update it with a
generated token:

Below is a sample configuration for such a Secret:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecretname
  annotations:
    kubernetes.io/service-account.name: myserviceaccount
type: kubernetes.io/service-account-token
```

```shell
kubectl create -f ./secret.yaml
kubectl describe secret mysecretname
```

#### To delete/invalidate a ServiceAccount token Secret

```shell
kubectl delete secret mysecretname
```

### ServiceAccount controller

A ServiceAccount controller manages the ServiceAccounts inside namespaces, and
ensures a ServiceAccount named "default" exists in every active namespace.


````

## Item 3fa6e1e614

### Existing text (from `tasks/administer-cluster/coredns.md`)

```markdown
Warning:
In Kubernetes 1.18, kube-dns usage with kubeadm has been deprecated and will be removed in a future version.
```

### New page

````markdown
---
title: Inspecting and Tuning Cluster DNS
content_type: task
weight: 60
---

<!-- overview -->
This page shows how to find out which DNS add-on runs in a cluster, how to read its configuration, and how to check that Pods resolve names as you expect. The steps apply to clusters created with kubeadm.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a kubeadm cluster and permission to read objects in the `kube-system` namespace.

<!-- steps -->

## Find the DNS add-on

Both of the DNS add-ons that kubeadm can install keep the label `k8s-app=kube-dns` on their Pods and on their Service. This means that the label does not tell you which add-on you run. To find out, look at the image of the containers:

```shell
kubectl -n kube-system get deployment -l k8s-app=kube-dns \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.template.spec.containers[*].image}{"\n"}{end}'
```

An image whose name contains `coredns` identifies CoreDNS. An image with `kube-dns` or `dnsmasq` in the name identifies kube-dns.

The Service that Pods use to reach DNS is named `kube-dns` in both cases, and its cluster IP is the address that the kubelet writes to `/etc/resolv.conf` inside every Pod. You can check it with:

```shell
kubectl -n kube-system get service kube-dns
```

## Read the CoreDNS configuration

CoreDNS reads its configuration from a ConfigMap named `coredns`:

```shell
kubectl -n kube-system get configmap coredns -o yaml
```

The `Corefile` key contains one server block. Each line inside the block enables a plugin. The ones that matter most when you debug are:

* `kubernetes` answers names inside the cluster domain, usually `cluster.local`.
* `forward` sends other queries to an upstream resolver. By default, it uses the resolvers listed in `/etc/resolv.conf` of the node.
* `cache` stores answers for a number of seconds.
* `loop` stops CoreDNS if it detects a forwarding loop.
* `health` and `ready` expose endpoints that the kubelet uses for probes.

## Add a stub domain

If your organization runs a private resolver for an internal domain, you can send queries for that domain to it. Add a second server block to the `Corefile`:

```
example.internal:53 {
    errors
    cache 30
    forward . 192.0.2.53
}
```

Replace `192.0.2.53` with the address of your resolver. Save the ConfigMap. CoreDNS reloads its configuration without a restart, and you can check the logs to confirm:

```shell
kubectl -n kube-system logs -l k8s-app=kube-dns --tail=20
```

## Test name resolution

Start a short-lived Pod with DNS tools and run a few queries:

```shell
kubectl run dns-test --image=busybox:1.28 --restart=Never --rm -it -- nslookup kubernetes.default
```

The answer should list the cluster IP of the `kubernetes` Service. To test an internal name from the stub domain, replace the query with a host in that domain.

If the lookup fails, check these items in order:

1. The DNS Pods are running and ready.
2. The `kube-dns` Service has endpoints.
3. The Pod can reach the cluster IP of the Service on port 53.
4. The `Corefile` has no syntax error. A syntax error appears in the logs of the DNS Pods.

```shell
kubectl -n kube-system get pods -l k8s-app=kube-dns
kubectl -n kube-system get endpoints kube-dns
```

## Change the number of replicas

kubeadm starts two replicas of the DNS Deployment. For a larger cluster, you can raise the count to spread the query load:

```shell
kubectl -n kube-system scale deployment coredns --replicas=3
```

Scaling a Deployment by hand is overwritten when you run `kubeadm upgrade`, so record the value that you want in your own configuration management.

## Clean up

If you created a test Pod and it was not removed, delete it:

```shell
kubectl delete pod dns-test
```

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).

````

## Item f7e8966d79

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
title: DNS addon options in kubeadm
content_type: concept
weight: 96
---

<!-- overview -->
kubeadm installs a DNS addon in every cluster it creates, so that workloads can discover Services
by name. This page summarizes the addon types you can select and the settings that go with them.

<!-- body -->

## Supported addon types

kubeadm supports two DNS addon types:

* `CoreDNS`, which is the default
* `kube-dns`

Both types are fully supported by kubeadm. Kube-dns usage with kubeadm is supported and there is no
plan to remove it from kubeadm. You can choose either type according to the needs of your
environment, for example when your existing tooling is built around the kube-dns Pod layout.

## Selecting a type

The type is chosen in the `dns` field of the `ClusterConfiguration` object:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: "kube-dns"
```

When the field is omitted, kubeadm installs CoreDNS. Pass the file to `kubeadm init` using `--config`:

```bash
kubeadm init --config=cluster.yaml
```

## Installing only the DNS addon

If the control plane is already running, you can install just the DNS addon with the phase command:

```bash
kubeadm init phase addon coredns --config=cluster.yaml
```

The same command is used for both addon types. The configuration file decides which one is
deployed, so the command name does not need to be adjusted when you select `kube-dns`.

## Image settings

The `dns` field also accepts `imageRepository` and `imageTag`. They are applied to the DNS image only:

```yaml
dns:
  type: "kube-dns"
  imageRepository: registry.example.com/mirror
  imageTag: "1.14.13"
```

Use these settings when your nodes pull images from a private registry. Make sure every image that the
chosen addon type needs is available in that registry before you run `kubeadm init`.

## Behavior of the Pods

Both addon types label their Pods with `k8s-app=kube-dns` and expose the cluster DNS Service in the
`kube-system` namespace. Pods in the cluster receive the Service address in their `/etc/resolv.conf`,
which kubelet writes according to its `clusterDNS` and `clusterDomain` settings.

You can check the addon with:

```bash
kubectl --namespace=kube-system get pods -l k8s-app=kube-dns
kubectl --namespace=kube-system get service kube-dns
```

## Troubleshooting

* If the DNS Pods stay in `Pending`, check that a Pod network add-on is installed, because the addon
  Pods cannot be scheduled on a node that is not ready.
* If lookups time out, review the upstream resolvers that the node uses, because the DNS Pods forward
  external queries to them.
* If the Pods crash repeatedly on a node that uses a local caching resolver, check whether the node's
  `resolv.conf` points to a loopback address, which can cause forwarding loops.

## {{% heading "whatsnext" %}}

* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) for the full list of phases
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control-plane node

````

## Item 9304f0d566

### Existing text (from `concepts/configuration/overview.md`)

```markdown
- `imagePullPolicy: IfNotPresent`: the image is pulled only if it is not already present locally.

- `imagePullPolicy: Always`: every time the kubelet launches a container, the kubelet queries the container image registry to resolve the name to an image digest. If the kubelet has a container image with that exact digest cached locally, the kubelet uses its cached image; otherwise, the kubelet downloads (pulls) the image with the resolved digest, and uses that image to launch the container.

- `imagePullPolicy` is omitted and either the image tag is `:latest` or it is omitted: `Always` is applied.

- `imagePullPolicy` is omitted and the image tag is present but not `:latest`: `IfNotPresent` is applied.

- `imagePullPolicy: Never`: the image is assumed to exist locally. No attempt is made to pull the image.
```

### New page

````markdown
---
reviewers:
- erictune
- thockin
title: Images
content_type: concept
weight: 10
---

<!-- overview -->

A container image represents binary data that encapsulates an application and all its
software dependencies. Container images are executable software bundles that can run
standalone and that make very well defined assumptions about their runtime environment.

You typically create a container image of your application and push it to a registry
before referring to it in a
{{< glossary_tooltip text="Pod" term_id="pod" >}}

This page provides an outline of the container image concept.

<!-- body -->

## Image names

Container images are usually given a name such as `pause`, `example/mycontainer`, or `kube-apiserver`.
Images can also include a registry hostname; for example: `fictional.registry.example/imagename`,
and possible a port number as well; for example: `fictional.registry.example:10443/imagename`.

If you don't specify a registry hostname, Kubernetes assumes that you mean the Docker public registry.

After the image name part you can add a _tag_ (as also using with commands such
as `docker` and `podman`).
Tags let you identify different versions of the same series of images.

Image tags consist of lowercase and uppercase letters, digits, underscores (`_`),
periods (`.`), and dashes (`-`).  
There are additional rules about where you can place the separator
characters (`_`, `-`, and `.`) inside an image tag.  
If you don't specify a tag, Kubernetes assumes you mean the tag `latest`.

{{< caution >}}
You should avoid using the `latest` tag when deploying containers in production,
as it is harder to track which version of the image is running and more difficult
to roll back to a working version.

Instead, specify a meaningful tag such as `v1.42.0`.
{{< /caution >}}

## Updating images

The default pull policy is `IfNotPresent` which causes the
{{< glossary_tooltip text="kubelet" term_id="kubelet" >}} to skip
pulling an image if it already exists. If you would like to always force a pull,
you can do one of the following:

- set the `imagePullPolicy` of the container to `Always`.
- omit the `imagePullPolicy` and use `:latest` as the tag for the image to use; `IfNotPresent` is applied.
- omit the `imagePullPolicy` and the tag for the image to use; `IfNotPresent` is applied.
- enable the [AlwaysPullImages](/docs/reference/access-authn-authz/admission-controllers/#alwayspullimages) admission controller.

Starting with Kubernetes v1.21, when `imagePullPolicy` is omitted, the kubelet applies `IfNotPresent`
even if the image tag is `:latest` or omitted; `Always` is no longer applied by default.
When `imagePullPolicy` is defined without a specific value, it is also set to `IfNotPresent`.

## Multi-architecture images with image indexes

As well as providing binary images, a container registry can also serve a [container image index](https://github.com/opencontainers/image-spec/blob/master/image-index.md). An image index can point to multiple [image manifests](https://github.com/opencontainers/image-spec/blob/master/manifest.md) for architecture-specific versions of a container. The idea is that you can have a name for an image (for example: `pause`, `example/mycontainer`, `kube-apiserver`) and allow different systems to fetch the right binary image for the machine architecture they are using.

Kubernetes itself typically names container images with a suffix `-$(ARCH)`. For backward compatibility, please generate the older images with suffixes. The idea is to generate say `pause` image which has the manifest for all the arch(es) and say `pause-amd64` which is backwards compatible for older configurations or YAML files which may have hard coded the images with suffixes.

## Using a private registry

Private registries may require keys to read images from them.  
Credentials can be provided in several ways:
  - Configuring Nodes to Authenticate to a Private Registry
    - all pods can read any configured private registries
    - requires node configuration by cluster administrator
  - Pre-pulled Images
    - all pods can use any images cached on a node
    - requires root access to all nodes to setup
  - Specifying ImagePullSecrets on a Pod
    - only pods which provide own keys can access the private registry
  - Vendor-specific or local extensions
    - if you're using a custom node configuration, you (or your cloud
      provider) can implement your mechanism for authenticating the node
      to the container registry.

These options are explained in more detail below.

### Configuring nodes to authenticate to a private registry

If you run Docker on your nodes, you can configure the Docker container
runtime to authenticate to a private container registry.

This approach is suitable if you can control node configuration.

{{< note >}}
Default Kubernetes only supports the `auths` and `HttpHeaders` section in Docker configuration.
Docker credential helpers (`credHelpers` or `credsStore`) are not supported.
{{< /note >}}


Docker stores keys for private registries in the `$HOME/.dockercfg` or `$HOME/.docker/config.json` file.  If you put the same file
in the search paths list below, kubelet uses it as the credential provider when pulling images.

* `{--root-dir:-/var/lib/kubelet}/config.json`
* `{cwd of kubelet}/config.json`
* `${HOME}/.docker/config.json`
* `/.docker/config.json`
* `{--root-dir:-/var/lib/kubelet}/.dockercfg`
* `{cwd of kubelet}/.dockercfg`
* `${HOME}/.dockercfg`
* `/.dockercfg`

{{< note >}}
You may have to set `HOME=/root` explicitly in the environment of the kubelet process.
{{< /note >}}

Here are the recommended steps to configuring your nodes to use a private registry.  In this
example, run these on your desktop/laptop:

   1. Run `docker login [server]` for each set of credentials you want to use.  This updates `$HOME/.docker/config.json` on your PC.
   1. View `$HOME/.docker/config.json` in an editor to ensure it contains just the credentials you want to use.
   1. Get a list of your nodes; for example:
      - if you want the names: `nodes=$( kubectl get nodes -o jsonpath='{range.items[*].metadata}{.name} {end}' )`
      - if you want to get the IP addresses: `nodes=$( kubectl get nodes -o jsonpath='{range .items[*].status.addresses[?(@.type=="ExternalIP")]}{.address} {end}' )`
   1. Copy your local `.docker/config.json` to one of the search paths list above.
      - for example, to test this out: `for n in $nodes; do scp ~/.docker/config.json root@"$n":/var/lib/kubelet/config.json; done`

{{< note >}}
For production clusters, use a configuration management tool so that you can apply this
setting to all the nodes where you need it.
{{< /note >}}

Verify by creating a Pod that uses a private image; for example:

```shell
kubectl apply -f - <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: private-image-test-1
spec:
  containers:
    - name: uses-private-image
      image: $PRIVATE_IMAGE_NAME
      imagePullPolicy: Always
      command: [ "echo", "SUCCESS" ]
EOF
```
```
pod/private-image-test-1 created
```

If everything is working, then, after a few moments, you can run:

```shell
kubectl logs private-image-test-1
```
and see that the command outputs:
```
SUCCESS
```

If you suspect that the command failed, you can run:
```shell
kubectl describe pods/private-image-test-1 | grep 'Failed'
```
In case of failure, the output is similar to:
```
  Fri, 26 Jun 2015 15:36:13 -0700    Fri, 26 Jun 2015 15:39:13 -0700    19    {kubelet node-i2hq}    spec.containers{uses-private-image}    failed        Failed to pull image "user/privaterepo:v1": Error: image user/privaterepo:v1 not found
```


You must ensure all nodes in the cluster have the same `.docker/config.json`.  Otherwise, pods will run on
some nodes and fail to run on others.  For example, if you use node autoscaling, then each instance
template needs to include the `.docker/config.json` or mount a drive that contains it.

All pods will have read access to images in any private registry once private
registry keys are added to the `.docker/config.json`.

### Pre-pulled images

{{< note >}}
This approach is suitable if you can control node configuration.  It
will not work reliably if your cloud provider manages nodes and replaces
them automatically.
{{< /note >}}

By default, the kubelet tries to pull each image from the specified registry.
However, if the `imagePullPolicy` property of the container is set to `IfNotPresent` or `Never`,
then a local image is used (preferentially or exclusively, respectively).

If you want to rely on pre-pulled images as a substitute for registry authentication,
you must ensure all nodes in the cluster have the same pre-pulled images.

This can be used to preload certain images for speed or as an alternative to authenticating to a private registry.

All pods will have read access to any pre-pulled images.

### Specifying imagePullSecrets on a Pod

{{< note >}}
This is the recommended approach to run containers based on images
in private registries.
{{< /note >}}

Kubernetes supports specifying container image registry keys on a Pod.

#### Creating a Secret with a Docker config

Run the following command, substituting the appropriate uppercase values:

```shell
kubectl create secret docker-registry <name> --docker-server=DOCKER_REGISTRY_SERVER --docker-username=DOCKER_USER --docker-password=DOCKER_PASSWORD --docker-email=DOCKER_EMAIL
```

If you already have a Docker credentials file then, rather than using the above
command, you can import the credentials file as a Kubernetes
{{< glossary_tooltip text="Secrets" term_id="secret" >}}.  
[Create a Secret based on existing Docker credentials](/docs/tasks/configure-pod-container/pull-image-private-registry/#registry-secret-existing-credentials) explains how to set this up.

This is particularly useful if you are using multiple private container
registries, as `kubectl create secret docker-registry` creates a Secret that
only works with a single private registry.

{{< note >}}
Pods can only reference image pull secrets in their own namespace,
so this process needs to be done one time per namespace.
{{< /note >}}

#### Referring to an imagePullSecrets on a Pod

Now, you can create pods which reference that secret by adding an `imagePullSecrets`
section to a Pod definition.

For example:

```shell
cat <<EOF > pod.yaml
apiVersion: v1
kind: Pod
metadata:
  name: foo
  namespace: awesomeapps
spec:
  containers:
    - name: foo
      image: janedoe/awesomeapp:v1
  imagePullSecrets:
    - name: myregistrykey
EOF

cat <<EOF >> ./kustomization.yaml
resources:
- pod.yaml
EOF
```

This needs to be done for each pod that is using a private registry.

However, setting of this field can be automated by setting the imagePullSecrets
in a [ServiceAccount](/docs/tasks/configure-pod-container/configure-service-account/) resource.

Check [Add ImagePullSecrets to a Service Account](/docs/tasks/configure-pod-container/configure-service-account/#add-imagepullsecrets-to-a-service-account) for detailed instructions.

You can use this in conjunction with a per-node `.docker/config.json`.  The credentials
will be merged.

## Use cases

There are a number of solutions for configuring private registries.  Here are some
common use cases and suggested solutions.

1. Cluster running only non-proprietary (e.g. open-source) images.  No need to hide images.
   - Use public images on the Docker hub.
     - No configuration required.
     - Some cloud providers automatically cache or mirror public images, which improves availability and reduces the time to pull images.
1. Cluster running some proprietary images which should be hidden to those outside the company, but
   visible to all cluster users.
   - Use a hosted private [Docker registry](https://docs.docker.com/registry/).
     - It may be hosted on the [Docker Hub](https://hub.docker.com/signup), or elsewhere.
     - Manually configure .docker/config.json on each node as described above.
   - Or, run an internal private registry behind your firewall with open read access.
     - No Kubernetes configuration is required.
   - Use a hosted container image registry service that controls image access
     - It will work better with cluster autoscaling than manual node configuration.
   - Or, on a cluster where changing the node configuration is inconvenient, use `imagePullSecrets`.
1. Cluster with proprietary images, a few of which require stricter access control.
   - Ensure [AlwaysPullImages admission controller](/docs/reference/access-authn-authz/admission-controllers/#alwayspullimages) is active. Otherwise, all Pods potentially have access to all images.
   - Move sensitive data into a "Secret" resource, instead of packaging it in an image.
1. A multi-tenant cluster where each tenant needs own private registry.
   - Ensure [AlwaysPullImages admission controller](/docs/reference/access-authn-authz/admission-controllers/#alwayspullimages) is active. Otherwise, all Pods of all tenants potentially have access to all images.
   - Run a private registry with authorization required.
   - Generate registry credential for each tenant, put into secret, and populate secret to each tenant namespace.
   - The tenant adds that secret to imagePullSecrets of each namespace.


If you need access to multiple registries, you can create one secret for each registry.
Kubelet will merge any `imagePullSecrets` into a single virtual `.docker/config.json`

## {{% heading "whatsnext" %}}

* Read the [OCI Image Manifest Specification](https://github.com/opencontainers/image-spec/blob/master/manifest.md)

````

## Item ccdb256d05

### Existing text (from `concepts/services-networking/endpoint-slices.md`)

```markdown
The EndpointSlice API stores conditions about endpoints that may be useful for consumers.
The three conditions are `ready`, `serving`, and `terminating`.
```

### New page

````markdown
---
title: Reading Release Notes for Networking Changes
content_type: concept
weight: 25
---

<!-- overview -->

Each Kubernetes release comes with a long list of changes. This page explains how to
pick out the entries that affect cluster networking, and how to turn an entry into a
check you can run against a test cluster before you upgrade. It uses the EndpointSlice
API as a running example.

<!-- body -->

## Find the networking entries

Release notes group entries by the special interest group (SIG) that owns them. The
entries that matter for traffic flow are usually tagged `SIG Network`, or
`SIG Apps and Network` when the change spans workloads and Services.

Scan the notes in this order:

1. Entries under the heading for urgent upgrade notes, which describe actions you
   must take.
2. Entries under API changes.
3. Entries under features, which list new alpha, beta and stable behavior.
4. Entries about bug fixes, which can change behavior that you rely on by accident.

Each entry ends with a link to the pull request that introduced it. Follow the link
when the one-line summary is not enough.

## Map an entry to an object you can inspect

A summary such as "Add a `serving` and `terminating` condition to the EndpointSlice API"
names an API object and a field. The EndpointSlice API reports three conditions per
endpoint, `ready`, `serving`, and `terminating`, and your first step is to see them on
a running cluster.

List the slices that belong to a Service:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service
```

Then print the conditions for each endpoint:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service \
  -o jsonpath='{range .items[*].endpoints[*]}{.addresses}{" "}{.conditions}{"\n"}{end}'
```

The output has one line per endpoint, for example:

```
["10.244.1.7"] {"ready":true,"serving":true,"terminating":false}
```

## Treat an unset condition as unknown

A condition is optional in the API. When a field is absent, consumers should not
guess. The documented convention is that a missing `ready` value is interpreted as
true, while the other conditions have no default and mean the producer did not
report them. If you write a controller or a proxy that reads slices, handle the
absent case explicitly instead of treating it as false.

A small check you can run against a test cluster lists endpoints whose conditions
are unset:

```shell
kubectl get endpointslices -A -o json | \
  jq -r '.items[].endpoints[] | select(.conditions.serving == null) | .addresses[]'
```

If the command prints addresses, some producer in the cluster does not fill in the
field, and any consumer that depends on it needs a fallback.

## Check behavior during a rollout

Conditions are most interesting while pods are shutting down. To observe them,
watch the slices while you restart a Deployment:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -w -o yaml
kubectl rollout restart deployment my-app
```

You should see an endpoint stay in the slice with `ready` false while its pod
finishes shutting down. Traffic policies that consume the slice can use this window
to drain connections.

## Record what you learned

Keep a short upgrade checklist for the networking entries that apply to your
cluster. For each entry write down:

- The object and field it touches.
- The command you used to inspect it.
- The result before the upgrade and after it.

Repeating the same commands after the upgrade turns a release note into a test.

## {{% heading "whatsnext" %}}

* Read the [release notes](/docs/setup/release/notes/) for the version you plan to install.
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).

````

## Item 9b3f84a8b6

### Existing text (from `tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md`)

```markdown
Each node in your cluster must have at least 1 GiB of memory.
```

### New page

````markdown
---
title: Configure Minimum and Maximum Memory Constraints for a Namespace
content_type: task
weight: 30
---


<!-- overview -->

This page shows how to set minimum and maximum values for memory used by Containers
running in a namespace. You specify minimum and maximum memory values in a
[LimitRange](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#limitrange-v1-core)
object. If a Pod does not meet the constraints imposed by the LimitRange,
it cannot be created in the namespace.




## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

Each node in your cluster must have at least 2 GiB of memory. As of Kubernetes v1.21, the minimum memory per node for this task is 2 GiB, replacing the earlier 1 GiB requirement.




<!-- steps -->

## Create a namespace

Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.

```shell
kubectl create namespace constraints-mem-example
```

## Create a LimitRange and a Pod

Here's the configuration file for a LimitRange:

{{< codenew file="admin/resource/memory-constraints.yaml" >}}

Create the LimitRange:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints.yaml --namespace=constraints-mem-example
```

View detailed information about the LimitRange:

```shell
kubectl get limitrange mem-min-max-demo-lr --namespace=constraints-mem-example --output=yaml
```

The output shows the minimum and maximum memory constraints as expected. But
notice that even though you didn't specify default values in the configuration
file for the LimitRange, they were created automatically.

```
  limits:
  - default:
      memory: 1Gi
    defaultRequest:
      memory: 1Gi
    max:
      memory: 1Gi
    min:
      memory: 500Mi
    type: Container
```

Now whenever a Container is created in the constraints-mem-example namespace, Kubernetes
performs these steps:

* If the Container does not specify its own memory request and limit, assign the default
memory request and limit to the Container.

* Verify that the Container has a memory request that is greater than or equal to 500 MiB.

* Verify that the Container has a memory limit that is less than or equal to 1 GiB.

Here's the configuration file for a Pod that has one Container. The Container manifest
specifies a memory request of 600 MiB and a memory limit of 800 MiB. These satisfy the
minimum and maximum memory constraints imposed by the LimitRange.

{{< codenew file="admin/resource/memory-constraints-pod.yaml" >}}

Create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod.yaml --namespace=constraints-mem-example
```

Verify that the Pod's Container is running:

```shell
kubectl get pod constraints-mem-demo --namespace=constraints-mem-example
```

View detailed information about the Pod:

```shell
kubectl get pod constraints-mem-demo --output=yaml --namespace=constraints-mem-example
```

The output shows that the Container has a memory request of 600 MiB and a memory limit
of 800 MiB. These satisfy the constraints imposed by the LimitRange.

```yaml
resources:
  limits:
     memory: 800Mi
  requests:
    memory: 600Mi
```

Delete your Pod:

```shell
kubectl delete pod constraints-mem-demo --namespace=constraints-mem-example
```

## Attempt to create a Pod that exceeds the maximum memory constraint

Here's the configuration file for a Pod that has one Container. The Container specifies a
memory request of 800 MiB and a memory limit of 1.5 GiB.

{{< codenew file="admin/resource/memory-constraints-pod-2.yaml" >}}

Attempt to create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-2.yaml --namespace=constraints-mem-example
```

The output shows that the Pod does not get created, because the Container specifies a memory limit that is
too large:

```
Error from server (Forbidden): error when creating "examples/admin/resource/memory-constraints-pod-2.yaml":
pods "constraints-mem-demo-2" is forbidden: maximum memory usage per Container is 1Gi, but limit is 1536Mi.
```

## Attempt to create a Pod that does not meet the minimum memory request

Here's the configuration file for a Pod that has one Container. The Container specifies a
memory request of 100 MiB and a memory limit of 800 MiB.

{{< codenew file="admin/resource/memory-constraints-pod-3.yaml" >}}

Attempt to create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-3.yaml --namespace=constraints-mem-example
```

The output shows that the Pod does not get created, because the Container specifies a memory
request that is too small:

```
Error from server (Forbidden): error when creating "examples/admin/resource/memory-constraints-pod-3.yaml":
pods "constraints-mem-demo-3" is forbidden: minimum memory usage per Container is 500Mi, but request is 100Mi.
```

## Create a Pod that does not specify any memory request or limit



Here's the configuration file for a Pod that has one Container. The Container does not
specify a memory request, and it does not specify a memory limit.

{{< codenew file="admin/resource/memory-constraints-pod-4.yaml" >}}

Create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-4.yaml --namespace=constraints-mem-example
```

View detailed information about the Pod:

```
kubectl get pod constraints-mem-demo-4 --namespace=constraints-mem-example --output=yaml
```

The output shows that the Pod's Container has a memory request of 1 GiB and a memory limit of 1 GiB.
How did the Container get those values?

```
resources:
  limits:
    memory: 1Gi
  requests:
    memory: 1Gi
```

Because your Container did not specify its own memory request and limit, it was given the
[default memory request and limit](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)
from the LimitRange.

At this point, your Container might be running or it might not be running. Recall that a prerequisite
for this task is that your Nodes have at least 2 GiB of memory. If each of your Nodes has only
1 GiB of memory, then there is not enough allocatable memory on any Node to accommodate a memory
request of 1 GiB. If you happen to be using Nodes with 2 GiB of memory, then you probably have
enough space to accommodate the 1 GiB request.

Delete your Pod:

```
kubectl delete pod constraints-mem-demo-4 --namespace=constraints-mem-example
```

## Enforcement of minimum and maximum memory constraints

The maximum and minimum memory constraints imposed on a namespace by a LimitRange are enforced only
when a Pod is created or updated. If you change the LimitRange, it does not affect
Pods that were created previously.

## Motivation for minimum and maximum memory constraints

As a cluster administrator, you might want to impose restrictions on the amount of memory that Pods can use.
For example:

* Each Node in a cluster has 2 GB of memory. You do not want to accept any Pod that requests
more than 2 GB of memory, because no Node in the cluster can support the request.

* A cluster is shared by your production and development departments.
You want to allow production workloads to consume up to 8 GB of memory, but
you want development workloads to be limited to 512 MB. You create separate namespaces
for production and development, and you apply memory constraints to each namespace.

## Clean up

Delete your namespace:

```shell
kubectl delete namespace constraints-mem-example
```



## {{% heading "whatsnext" %}}


### For cluster administrators

* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)

### For app developers

* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)








````

## Item a4296e01a8

### Existing text (from `reference/scheduling/config.md`)

```markdown
By default, one profile with the scheduler name `default-scheduler` is created.
This profile includes the default plugins described above. When declaring more
than one profile, a unique scheduler name for each of them is required.
```

### New page

````markdown
---
title: Understand Scheduler Naming and Profiles
content_type: concept
weight: 28
---

<!-- overview -->

Pods are placed on nodes by a scheduler. Clusters can run several schedulers, and a
single scheduler can serve several profiles. This page explains how a pod chooses its
scheduler, how names are matched, and how to organize profiles for different
workloads.

## How a pod chooses a scheduler

A pod names its scheduler in `spec.schedulerName`. A scheduler handles only the pods
whose `spec.schedulerName` equals one of the names in its own configuration. A pod
that names no scheduler is handled by the default scheduler, whose name is
`kube-scheduler`.

For example, this pod uses the default scheduler by naming it explicitly:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: explicit-default
spec:
  schedulerName: kube-scheduler
  containers:
  - name: app
    image: nginx
```

Leaving the field out gives the same result.

## Profiles

A scheduler runs one or more profiles. Each profile has a `schedulerName` and its own
list of plugins. By default, one profile with the scheduler name `kube-scheduler` is
created. You can add profiles to the configuration file to offer different behavior
under different names:

```yaml
apiVersion: kubescheduler.config.k8s.io/v1beta1
kind: KubeSchedulerConfiguration
profiles:
  - schedulerName: kube-scheduler
  - schedulerName: batch-scheduler
    plugins:
      score:
        disabled:
        - name: NodeResourcesLeastAllocated
        enabled:
        - name: NodeResourcesMostAllocated
```

With this file, pods that name `batch-scheduler` are packed tightly onto fewer
nodes, while other pods follow the standard behavior.

## Choose good names

Pick names that describe the policy rather than the team, for example
`batch-scheduler` or `latency-scheduler`. Names must be unique within a scheduler
configuration. Two profiles that share a name make the configuration invalid, and the
scheduler refuses to start.

## Match names across components

Several places must agree on a name:

- The `schedulerName` in the profile.
- The `spec.schedulerName` in pod templates, including those inside Deployments and
  Jobs.
- Any admission policy that sets or validates the field.

When they disagree, the pod stays `Pending` because no scheduler claims it. Compare
the pod spec with the profile first when you debug such a case.

## Inspect the result

List the scheduler requested by each pod in a namespace:

```shell
kubectl get pods -n my-namespace \
  -o custom-columns=NAME:.metadata.name,SCHEDULER:.spec.schedulerName
```

Inspect the events of a pod to see which component bound it:

```shell
kubectl describe pod my-pod
```

## Operational advice

Run each additional scheduler with leader election enabled so that only one replica
makes decisions at a time. Give each scheduler its own service account and grant it
the permissions it needs through a cluster role. Monitor scheduling latency per
profile, because a slow profile affects only the pods that use it.

## {{% heading "whatsnext" %}}

* Read about [scheduler configuration](/docs/reference/scheduling/config/).
* Read about [configuring multiple schedulers](/docs/tasks/extend-kubernetes/configure-multiple-schedulers/).

````

## Item b9efad888d

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md`)

```markdown
In v1.15.0, kubeadm introduced preliminary support for `kubeadm upgrade node` phases.
Phases for other `kubeadm upgrade` sub-commands such as `apply`, could be added in the
following releases.
```

### New page

````markdown
---
title: Upgrading Cluster Nodes with kubeadm Phases
content_type: concept
weight: 96
---

This page describes how the `kubeadm upgrade` family of commands is organised
into phases, which of the phases apply to which kind of node, and how to run
them in a controlled order.

## Overview of the upgrade commands

`kubeadm` provides two commands for upgrading a cluster:

* `kubeadm upgrade apply` upgrades the primary control-plane node.
* `kubeadm upgrade node` upgrades every other node, including secondary
  control-plane nodes and workers.

The `apply` command is always run on the primary control-plane node. The
`node` command can be split into phases, so that an operator can perform one
part of the upgrade at a time.

## Phase support

Support for `kubeadm upgrade node` phases was introduced in v1.17.0. In that
release the feature is preliminary: only the `node` sub-command exposes phases,
and phases for other sub-commands such as `apply` are not provided.

The phases can be listed with:

```shell
kubeadm upgrade node phase --help
```

## Phases of `kubeadm upgrade node`

The following phases are available:

| Phase | What it does |
|-------|--------------|
| `preflight` | Runs the checks that verify the node can be upgraded. |
| `control-plane` | Upgrades the static Pod manifests of the control plane components. |
| `kubelet-config` | Upgrades the `kubelet` configuration of the node. |

A worker node does not run the `control-plane` phase because it hosts no
control plane components.

## Run the whole upgrade in one command

When you do not need fine-grained control, run `kubeadm upgrade node` without
a phase name. All phases that apply to the node run in order:

```shell
sudo kubeadm upgrade node
```

This is the recommended way to upgrade a node in most clusters, because the
order of the steps is guaranteed.

## Run phases one by one

To run the phases yourself, call them in the order shown in the table:

```shell
sudo kubeadm upgrade node phase preflight
sudo kubeadm upgrade node phase control-plane
sudo kubeadm upgrade node phase kubelet-config
```

Between the phases you can inspect the node, take a snapshot, or confirm that
the control plane Pods are healthy.

## Plan the order of nodes

A rolling upgrade of a highly available cluster follows this order:

1. Upgrade the primary control-plane node with `kubeadm upgrade apply`.
2. Upgrade each secondary control-plane node, one at a time, with
   `kubeadm upgrade node`.
3. Upgrade the worker nodes, in batches that match the disruption budget of
   your workloads.

Drain each node before you upgrade it and uncordon it afterwards:

```shell
kubectl drain <node-name> --ignore-daemonsets
# upgrade the node
kubectl uncordon <node-name>
```

## Check the result

After the upgrade of a node, confirm the versions that it reports:

```shell
kubectl get nodes -o wide
kubeadm version -o short
```

On control-plane nodes, also verify that the static Pods are running:

```shell
kubectl get pods -n kube-system -l tier=control-plane
```

## Configuration used by the upgrade

The `kubeadm upgrade` commands read the cluster configuration from the
`kubeadm-config` ConfigMap in the `kube-system` namespace. Commands accept a
`--config` flag for node-specific settings such as the `kubelet` options for a
single machine. Keep the ConfigMap and the local files consistent, so that
different nodes do not drift apart.

## Troubleshooting

* If a preflight check fails, read the message and fix the cause. Use
  `--ignore-preflight-errors` only for checks you have reviewed.
* If a phase is interrupted, run it again. Phases are written to be repeated.
* If a node does not return to `Ready`, check the `kubelet` logs with
  `journalctl -u kubelet`.

## {{% heading "whatsnext" %}}

* Read the full `kubeadm upgrade` reference.
* Review the version skew policy for control-plane and worker components.
* Learn how `kubeadm certs` manages certificates during an upgrade.

````

## Item 0b7bc5059e

### Existing text (from `concepts/workloads/controllers/statefulset.md`)

```markdown
The StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of 0. This practice is unsafe and strongly discouraged. For further explanation, please refer to [force deleting StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/).
```

### New page

````markdown
---
reviewers:
- bprashanth
- erictune
- foxish
- smarterclayton
title: Force Delete StatefulSet Pods
content_type: task
weight: 70
---

<!-- overview -->
This page shows how to delete Pods which are part of a {{< glossary_tooltip text="stateful set" term_id="StatefulSet" >}}, and explains the considerations to keep in mind when doing so.


## {{% heading "prerequisites" %}}


* This is a fairly advanced task and has the potential to violate some of the properties inherent to StatefulSet.
* Before proceeding, make yourself familiar with the considerations enumerated below.



<!-- steps -->

## StatefulSet considerations

In normal operation of a StatefulSet, there is **never** a need to force delete a StatefulSet Pod. The [StatefulSet controller](/docs/concepts/workloads/controllers/statefulset/) is responsible for creating, scaling and deleting members of the StatefulSet. It tries to ensure that the specified number of Pods from ordinal 0 through N-1 are alive and ready. StatefulSet ensures that, at any time, there is at most one Pod with a given identity running in a cluster. This is referred to as *at most one* semantics provided by a StatefulSet.

Manual force deletion should be undertaken with caution, as it has the potential to violate the at most one semantics inherent to StatefulSet. StatefulSets may be used to run distributed and clustered applications which have a need for a stable network identity and stable storage. These applications often have configuration which relies on an ensemble of a fixed number of members with fixed identities. Having multiple members with the same identity can be disastrous and may lead to data loss (e.g. split brain scenario in quorum-based systems).

## Delete Pods

You can perform a graceful pod deletion with the following command:

```shell
kubectl delete pods <pod>
```

Starting with Kubernetes v1.21, a StatefulSet Pod may use a minimum grace period of 5 seconds. For the above to lead to graceful termination, the Pod **must not** specify a
`pod.Spec.TerminationGracePeriodSeconds` of less than 5. The practice of setting a
`pod.Spec.TerminationGracePeriodSeconds` of less than 5 seconds is unsafe and strongly discouraged
for StatefulSet Pods. Graceful deletion is safe and will ensure that the Pod
[shuts down gracefully](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
before the kubelet deletes the name from the apiserver.

Kubernetes (versions 1.5 or newer) will not delete Pods just because a Node is unreachable.
The Pods running on an unreachable Node enter the 'Terminating' or 'Unknown' state after a
[timeout](/docs/concepts/architecture/nodes/#node-condition).
Pods may also enter these states when the user attempts graceful deletion of a Pod
on an unreachable Node.
The only ways in which a Pod in such a state can be removed from the apiserver are as follows:

* The Node object is deleted (either by you, or by the [Node Controller](/docs/concepts/architecture/nodes/)).
* The kubelet on the unresponsive Node starts responding, kills the Pod and removes the entry from the apiserver.
* Force deletion of the Pod by the user.

The recommended best practice is to use the first or second approach. If a Node is confirmed to be dead (e.g. permanently disconnected from the network, powered down, etc), then delete the Node object. If the Node is suffering from a network partition, then try to resolve this or wait for it to resolve. When the partition heals, the kubelet will complete the deletion of the Pod and free up its name in the apiserver.

Normally, the system completes the deletion once the Pod is no longer running on a Node, or the Node is deleted by an administrator. You may override this by force deleting the Pod.

### Force Deletion

Force deletions **do not** wait for confirmation from the kubelet that the Pod has been terminated. Irrespective of whether a force deletion is successful in killing a Pod, it will immediately free up the name from the apiserver. This would let the StatefulSet controller create a replacement Pod with that same identity; this can lead to the duplication of a still-running Pod, and if said Pod can still communicate with the other members of the StatefulSet, will violate the at most one semantics that StatefulSet is designed to guarantee.

When you force delete a StatefulSet pod, you are asserting that the Pod in question will never again make contact with other Pods in the StatefulSet and its name can be safely freed up for a replacement to be created.

If you want to delete a Pod forcibly using kubectl version >= 1.5, do the following:

```shell
kubectl delete pods <pod> --grace-period=0 --force
```

If you're using any version of kubectl <= 1.4, you should omit the `--force` option and use:

```shell
kubectl delete pods <pod> --grace-period=0
```

If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:

```shell
kubectl patch pod <pod> -p '{"metadata":{"finalizers":null}}'
```

Always perform force deletion of StatefulSet Pods carefully and with complete knowledge of the risks involved.



## {{% heading "whatsnext" %}}


Learn more about [debugging a StatefulSet](/docs/tasks/debug-application-cluster/debug-stateful-set/).



````

## Item 7dec0424fb

### Existing text (from `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`)

```markdown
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
```

### New page

````markdown
---
title: Planning Address Ranges for a kubeadm Cluster
content_type: concept
weight: 45
---

<!-- overview -->
Before you create a cluster with kubeadm, you choose several address ranges. The ranges for Pods, Services and nodes must not overlap, and they are hard to change after the cluster is running. This page explains how the ranges relate to each other and what to check before you run `kubeadm init`.

<!-- body -->

## The three ranges

A cluster uses three kinds of addresses:

* **Node addresses** come from the network that your machines are attached to. You do not configure them in kubeadm.
* **Service addresses** are virtual IPs that kube-proxy or the network plugin routes to backends. kubeadm uses the range `10.96.0.0/12` unless you choose a different one with `--service-cidr`.
* **Pod addresses** are assigned to Pods. Each node receives a slice of the Pod range, and the Pods on that node take addresses from the slice.

The ranges must be distinct from each other, and none of them may overlap with the networks that your nodes use to reach each other, your load balancer or your corporate network.

## What the Pod range controls

When you pass `--pod-network-cidr` to `kubeadm init`, kubeadm uses the value to configure the control plane components:

* The kube-controller-manager receives the value as its cluster CIDR.
* The controller manager is told to allocate a range to every node.
* Each node object receives a `podCIDR` field with its slice of the range.

You can inspect the slice that a node received with:

```shell
kubectl get node <node-name> -o jsonpath='{.spec.podCIDR}'
```

If the field is empty, the cluster was created without a Pod range, and network plugins that depend on the node allocation do not work until you provide one.

## Size of each node slice

The slice for each node is a subnet of the cluster Pod range. By default, an IPv4 cluster gives each node a `/24`, which allows roughly 250 Pods per node. This has a direct effect on how large the cluster can grow.

| Pod range | Slice per node | Number of nodes |
|---|---|---|
| `/16` | `/24` | 256 |
| `/14` | `/24` | 1024 |
| `/12` | `/24` | 4096 |

If you want a larger or smaller slice, set the node mask size on the controller manager through the kubeadm configuration file. A smaller slice allows more nodes but fewer Pods on each node. Check the maximum number of Pods per node that you plan to run before you decide.

## Check for overlaps

Perform these checks on each node before you run `kubeadm init` or `kubeadm join`:

1. List the routes of the machine:

   ```shell
   ip route
   ```

2. Compare every route with the Pod range and the Service range that you plan to use.

3. If a route overlaps, choose a different range for the cluster. Do not renumber the machines unless you must.

An overlap causes traffic to a Pod to leave through the wrong interface. The symptom is usually that Pods on one node cannot reach Pods on another, while Pods on the same node work.

## Match the network plugin

Some network plugins ship with a default Pod range in their manifest. If the range of the plugin differs from the range that you gave to kubeadm, the nodes and the plugin disagree about which addresses are valid. Edit the manifest of the plugin before you apply it, so that it uses the same range as the cluster. Read the documentation of the plugin, because a few plugins allocate addresses on their own and ignore the slice stored in the node object.

## Dual-stack clusters

A dual-stack cluster needs one range for each IP family. Supply both ranges, separated by a comma, for the Pod range and for the Service range. Each node then receives one slice from each family. The default size of the slice for IPv6 differs from IPv4, so check the documentation of your plugin for the supported values.

## Verify after creation

After the cluster is up, check that the ranges are applied:

```shell
kubectl cluster-info dump | grep -m 3 -E "cluster-cidr|service-cluster-ip-range"
kubectl get nodes -o custom-columns=NAME:.metadata.name,PODCIDR:.spec.podCIDR
```

Each node should list a slice of the Pod range, and no two nodes should share a slice.

## {{% heading "whatsnext" %}}

* Read about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).
* Read about [highly available topology options](/docs/setup/production-environment/tools/kubeadm/ha-topology/).
* Read about [cluster networking](/docs/concepts/cluster-administration/networking/).

````

## Item 16d6c84b1a

### Existing text (from `reference/access-authn-authz/authorization.md`)

```markdown
* [PodSecurityPolicy](/docs/concepts/policy/pod-security-policy/)
  * `use` verb on `podsecuritypolicies` resources in the `policy` API group.
* [RBAC](/docs/reference/access-authn-authz/rbac/#privilege-escalation-prevention-and-bootstrapping)
  * `bind` and `escalate` verbs on `roles` and `clusterroles` resources in the `rbac.authorization.k8s.io` API group.
* [Authentication](/docs/reference/access-authn-authz/authentication/)
  * `impersonate` verb on `users`, `groups`, and `serviceaccounts` in the core API group, and the `userextras` in the `authentication.k8s.io` API group.
```

### New page

````markdown
---
title: Auditing Pod Security Policy Access
content_type: concept
weight: 25
---

<!-- overview -->
A PodSecurityPolicy has no effect until a user or service account is authorized to use it. As a
cluster grows, it becomes hard to tell who can use which policy. This page describes ways to audit that
access, to impersonate a subject while testing, and to keep policy grants maintainable.

<!-- body -->

## How authorization works for policies

Access to a policy is granted with the `use` verb on the `podsecuritypolicies` resource in the
`policy` API group. The grant can be made to a user, a group, or a service account, directly or through
a role binding. When a Pod is created, the admission controller looks at the policies that the
requesting user or the Pod's service account may use, and picks one that accepts the Pod.

Because the grant is an ordinary RBAC rule, you can inspect it with the same tools that you use for
any other permission.

## Checking a single subject

Use `kubectl auth can-i` with impersonation to ask whether a subject may use a particular policy:

```shell
kubectl auth can-i use podsecuritypolicy/restricted \
    --as=system:serviceaccount:my-namespace:my-app
```

The command prints `yes` or `no`. Impersonation requires that your own user may impersonate the
target, which cluster administrators normally can.

To check a user in a group, add the `--as-group` flag:

```shell
kubectl auth can-i use podsecuritypolicy/restricted --as=jane-doe --as-group=developers
```

Use placeholder names like these in documentation and scripts, and replace them with the identities
that exist in your cluster.

## Listing all subjects that can use a policy

There is no single command that lists every subject with access to one policy, but you can assemble the
answer from the role bindings. First list the roles that mention policies:

```shell
kubectl get clusterroles -o json | \
  jq -r '.items[] | select(.rules[]? | .resources[]? == "podsecuritypolicies") | .metadata.name'
```

Then find the bindings that reference each role:

```shell
kubectl get clusterrolebindings,rolebindings --all-namespaces -o wide | grep <role name>
```

Repeat the second step for each role from the first list. The result shows the users, groups and service
accounts that receive the grant.

## Using resource names

A rule can list specific policies in `resourceNames`. If the field is left out, the rule applies to every
policy in the cluster, which is rarely what you want:

```yaml
rules:
- apiGroups: ['policy']
  resources: ['podsecuritypolicies']
  verbs: ['use']
  resourceNames:
  - restricted
```

Review your roles for rules that omit `resourceNames`, because they grant access to privileged policies
as well as restrictive ones.

## Keeping grants maintainable

* Create one role per policy, named after the policy, such as `psp:restricted`, and bind subjects to
  those roles instead of writing rules for each subject.
* Prefer granting access to service accounts over granting it to controllers, so that the grant is
  limited to the workloads that need it.
* Store roles and bindings in version control, and review changes to them in the same way as
  changes to the policies.
* Remove grants for service accounts that no longer exist, since stale bindings are easy to forget.

## Troubleshooting

When a Pod is rejected with a message that no policy is valid, check these points in order:

1. The service account of the Pod has a binding to a role that allows the `use` verb on some policy.
2. The policy that you expect to be used actually accepts the Pod's security settings.
3. The admission plugin sees the right namespace, because a `RoleBinding` is effective only in the
   namespace where it is created.

## {{% heading "whatsnext" %}}

* [Pod Security Policies](/docs/concepts/policy/pod-security-policy/)
* [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/)

````

## Item c69bbc3b64

### Existing text (from `tasks/run-application/force-delete-stateful-set-pod.md`)

```markdown
For the above to lead to graceful termination, the Pod **must not** specify a
`pod.Spec.TerminationGracePeriodSeconds` of 0. The practice of setting a
`pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged
for StatefulSet Pods. Graceful deletion is safe and will ensure that the Pod
[shuts down gracefully](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
before the kubelet deletes the name from the apiserver.
```

### New page

````markdown
---
title: Tuning Pod Termination for StatefulSets
content_type: task
weight: 55
---

<!-- overview -->
This page shows how to plan the shutdown of StatefulSet Pods: how the grace
period interacts with `preStop` hooks, readiness, and rolling updates, and how to
observe a termination in progress.

## {{% heading "prerequisites" %}}

You need a running StatefulSet and `kubectl` access to the cluster. Read
[StatefulSets](/docs/concepts/workloads/controllers/statefulset/) first if you
are unfamiliar with ordered termination.

<!-- steps -->

## How termination works

When a StatefulSet Pod is deleted, the kubelet runs these steps in order:

1. The Pod is marked as terminating and removed from Service endpoints.
2. The `preStop` hook of each container runs, if one is defined.
3. The container receives `SIGTERM`.
4. If the container is still running after the grace period, it receives
   `SIGKILL`.

The grace period is set with `pod.Spec.TerminationGracePeriodSeconds` in the Pod
template, and it defaults to 30 seconds. The StatefulSet should not specify a
`pod.Spec.TerminationGracePeriodSeconds` of 0.

## Size the grace period

The grace period must cover the `preStop` hook and the time the application needs
to flush data, hand over leadership and close connections. Measure these times in
a test environment and add a margin.

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: db
spec:
  serviceName: db
  replicas: 3
  selector:
    matchLabels:
      app: db
  template:
    metadata:
      labels:
        app: db
    spec:
      terminationGracePeriodSeconds: 120
      containers:
      - name: db
        image: example/db:1.0
        lifecycle:
          preStop:
            exec:
              command: ["/bin/sh", "-c", "db-admin step-down && sleep 5"]
```

The time spent in the `preStop` hook counts against the grace period. A hook that
takes 100 seconds leaves only 20 seconds in the example above for the process to
stop after `SIGTERM`.

## Override the period for one deletion

You can shorten or lengthen the period for a single deletion without editing the
template:

```shell
kubectl delete pod db-1 --grace-period=60
```

Use this for planned maintenance on a single replica. Passing `--grace-period=1`
shortens the wait but does not skip the `preStop` hook.

## Watch a termination

Follow the Pod while it shuts down:

```shell
kubectl get pod db-1 -w
```

The `STATUS` column shows `Terminating` until the process exits and the kubelet
reports completion. Check the events for hook failures:

```shell
kubectl describe pod db-1
```

A `FailedPreStopHook` event means the hook exited with an error or timed out.

## Rolling updates and ordering

With the default `OrderedReady` policy, the controller terminates Pods in reverse
ordinal order and waits for each Pod to be fully gone before it deletes the next.
Total update time is therefore roughly the number of replicas multiplied by the
time each Pod needs to stop and become ready again.

For large sets, consider `podManagementPolicy: Parallel` when the application does
not depend on ordering. Parallel management applies to scaling operations; update
order is controlled by the `updateStrategy`.

## Interaction with PodDisruptionBudgets

Voluntary disruptions such as node drains respect a PodDisruptionBudget. A drain
evicts a StatefulSet Pod, waits for the grace period, and only then proceeds to
the next. Set `maxUnavailable: 1` for quorum-based systems so that a drain never
removes a majority of replicas.

## Troubleshooting

* A Pod that stays in `Terminating` past its grace period often has a node that is
  unreachable. Check the node with `kubectl get node`.
* If the application does not handle `SIGTERM`, shells used as the entrypoint may
  not forward the signal. Use `exec` in the entrypoint script.
* Hooks that depend on network calls should have their own timeouts shorter than
  the grace period.

## {{% heading "whatsnext" %}}

* Read about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Read about [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).

````

## Item b4673c27f9

### Existing text (from `concepts/storage/dynamic-provisioning.md`)

```markdown
An administrator can mark a specific `StorageClass` as default by adding the
`storageclass.kubernetes.io/is-default-class` annotation to it.
When a default `StorageClass` exists in a cluster and a user creates a
`PersistentVolumeClaim` with `storageClassName` unspecified, the
`DefaultStorageClass` admission controller automatically adds the
`storageClassName` field pointing to the default storage class.
```

### New page

````markdown
---
title: Configuring Storage Classes for a Cluster
content_type: task
weight: 115
---

<!-- overview -->

This page shows how to set up StorageClasses so that workloads can request storage
without naming a specific class. It covers how to mark a class as the default, how to
check the result, and how claims interact with the default.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read and patch StorageClass objects.

## Create a class

A StorageClass names a provisioner and the parameters it needs. This example describes
a class backed by SSD disks:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: ssd
provisioner: kubernetes.io/gce-pd
parameters:
  type: pd-ssd
reclaimPolicy: Delete
volumeBindingMode: WaitForFirstConsumer
```

Apply it:

```shell
kubectl apply -f ssd-class.yaml
```

## Mark a class as the default

A StorageClass is marked default with the annotation
`storageclass.kubernetes.io/default-class` set to `true`. Any other value, or the
absence of the annotation, means the class is not the default.

You can set the annotation in the manifest:

```yaml
metadata:
  name: ssd
  annotations:
    storageclass.kubernetes.io/default-class: "true"
```

Or you can patch a class that already exists:

```shell
kubectl patch storageclass ssd -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/default-class":"true"}}}'
```

To remove the mark, set the value to `false`:

```shell
kubectl patch storageclass ssd -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/default-class":"false"}}}'
```

Only one class should be the default at any time. If you mark a second class, clear the
mark on the first one.

## Verify

List the classes in the cluster:

```shell
kubectl get storageclass
```

```
NAME            PROVISIONER            RECLAIMPOLICY   VOLUMEBINDINGMODE      AGE
ssd (default)   kubernetes.io/gce-pd   Delete          WaitForFirstConsumer   4m
standard        kubernetes.io/gce-pd   Delete          Immediate              12d
```

The class with the `(default)` suffix is the one that claims receive when they do not
ask for a class.

## Use the default from a claim

A PersistentVolumeClaim that leaves out `storageClassName` is given the default class:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data
spec:
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

After you create it, read back the class that was filled in:

```shell
kubectl get pvc data -o jsonpath='{.spec.storageClassName}{"\n"}'
```

A claim that sets `storageClassName: ""` does not receive the default. It can only bind
to a PersistentVolume that has no class.

## Binding modes

The `volumeBindingMode` field controls when a volume is provisioned:

* `Immediate` provisions and binds as soon as the claim is created.
* `WaitForFirstConsumer` delays provisioning until a Pod that uses the claim is scheduled,
  so the volume can be placed in a zone that suits the Pod.

For topology-constrained storage such as zonal disks, `WaitForFirstConsumer` avoids
creating a volume in a zone where no suitable node exists.

## Reclaim policy

The `reclaimPolicy` field decides what happens to the volume after its claim is deleted.
`Delete` removes the backing storage. `Retain` keeps it so that an administrator can
recover the data. Dynamically provisioned volumes inherit the policy of their class.

## Troubleshooting

If a claim stays in the `Pending` state:

1. Run `kubectl describe pvc <name>` and read the events.
2. Check that a default class exists with `kubectl get storageclass`.
3. Check that the provisioner named by the class is running in the cluster.
4. For `WaitForFirstConsumer` classes, confirm that a Pod using the claim exists.

## {{% heading "whatsnext" %}}

* Read about [Dynamic Volume Provisioning](/docs/concepts/storage/dynamic-provisioning/).
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Read about [Persistent Volumes](/docs/concepts/storage/persistent-volumes/).

````

## Item 2e3c9cef26

### Existing text (from `reference/access-authn-authz/authentication.md`)

```markdown
The `system:authenticated` group is included in the list of groups for all authenticated users.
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
      - `group`, type string; if you specify `group`, it must match one of the groups of the authenticated user. `system:all-authenticated` matches all authenticated requests. Starting with Kubernetes v1.21, the `system:all-authenticated` group replaces `system:authenticated`; `system:authenticated` is no longer supported in ABAC policies. `system:unauthenticated` matches all unauthenticated requests.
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
group property set to `"system:all-authenticated"` (as of v1.21; `"system:authenticated"` is no longer matched).

To permit any unauthenticated user to do something, write a policy with the
group property set to `"system:unauthenticated"`.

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
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:all-authenticated", "readonly": true, "nonResourcePath": "*"}}
    {"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated", "readonly": true, "nonResourcePath": "*"}}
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

## Item 8e3581a907

### Existing text (from `concepts/overview/kubernetes-api.md`)

```markdown
The Kubernetes API server serves an OpenAPI spec via the `/openapi/v2` endpoint.
You can request the response format using request headers as follows:
```

### New page

````markdown
---
title: Discovering the Kubernetes API
content_type: concept
weight: 25
---

<!-- overview -->

Clients that talk to the Kubernetes API often need to find out which resources the
cluster serves and what their schemas look like. This page describes the discovery
mechanisms that the API server offers and some practical ways to use them.

<!-- body -->

## Two kinds of discovery

The API server publishes two complementary sets of information:

* **API discovery** lists the API groups, versions and resources that are served.
* **Schema information** describes the fields of each resource, using OpenAPI.

Tools such as `kubectl` read both. The discovery endpoints tell the client which
resource names exist, and the schema tells it what the objects contain.

## API discovery endpoints

The list of core resources is available at `/api`, and the list of named groups is
available at `/apis`. Each group version has its own endpoint that returns a list of
resources.

```shell
kubectl get --raw /apis | head -c 400
kubectl get --raw /apis/apps/v1
```

The second command returns a document that names each resource in `apps/v1`, tells you
whether the resource is namespaced, and lists the verbs it supports and its short names.

You can print the same information in a human-readable form with:

```shell
kubectl api-resources
kubectl api-versions
```

## Reading the schema

The API server serves an OpenAPI spec via the `/openapi/v2` endpoint. You can fetch it
through `kubectl`, which takes care of authentication for you:

```shell
kubectl get --raw /openapi/v2 > openapi.json
```

The document is large on a cluster with many CustomResourceDefinitions, because their
schemas are merged into it. If you only need one resource, `kubectl explain` is more
convenient:

```shell
kubectl explain deployment.spec.strategy
```

### Caching the document

The response carries an `ETag` header. A client that fetches the spec repeatedly can send
that value back in an `If-None-Match` header, and the server replies with
`304 Not Modified` when the schema has not been modified. Many client libraries use this
to avoid downloading the whole document every time a command runs. The `kubectl` command
keeps a local cache of discovery and schema data under `~/.kube/cache` for the same reason.

### Choosing a serialization

Besides JSON, the server can return the spec in a binary protobuf form when the client
asks for it with an `Accept` header. The protobuf form is smaller and faster to parse, so
it suits long-running controllers that load the schema at startup.

## Using the schema in practice

### Client-side validation

When you run `kubectl apply` or `kubectl create`, the client checks your manifest against
the schema and reports unknown fields. You can switch this off with `--validate=false`,
but doing so means that a misspelled field name is silently dropped.

### Generating clients

Because the schema is machine-readable, you can generate typed clients, documentation or
mock servers from it. Code generators for several languages accept the OpenAPI document
as input.

### Custom resources

When you add a CustomResourceDefinition that has a structural schema, the API server
includes that schema in the published document after the definition is established.
Clients that cache the document pick up the schema of the custom resource the next time
they refresh.

## Things to keep in mind

* Reading the schema requires authorization like any other request. In a default cluster,
  the built-in `system:discovery` ClusterRole grants this to authenticated users.
* The schema describes the API surface of the particular server you ask. In a cluster
  that runs several API server versions during an upgrade, the answers can differ between
  servers.
* Aggregated APIs publish their own schemas, which the main API server merges into the
  document it returns.

## {{% heading "whatsnext" %}}

* Read the [Kubernetes API overview](/docs/concepts/overview/kubernetes-api/).
* Learn about [API groups and versioning](/docs/reference/using-api/#api-versioning).
* Learn about [CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).

````

## Item 7ebbe8417c

### Existing text (from `concepts/containers/images.md`)

```markdown
- set the `imagePullPolicy` of the container to `Always`.
- omit the `imagePullPolicy` and use `:latest` as the tag for the image to use.
- omit the `imagePullPolicy` and the tag for the image to use.
- enable the [AlwaysPullImages](/docs/reference/access-authn-authz/admission-controllers/#alwayspullimages) admission controller.
```

### New page

````markdown
---
title: Image pull behavior in practice
content_type: concept
weight: 15
---

<!-- overview -->
This page describes how image pull behavior shows up in running clusters: when the pull policy is decided,
how to inspect it, and how it interacts with image digests and rollouts. It complements
[Images](/docs/concepts/containers/images/) and
[Configuration Best Practices](/docs/concepts/configuration/overview/).

<!-- body -->
## The policy is stored on the object

When you create a Pod without an `imagePullPolicy`, the API server fills in a value before it persists the
object. The policy is therefore a concrete field on each container, not a rule that the kubelet evaluates
later. You can read the stored value:

```shell
kubectl get pod <pod-name> -o jsonpath='{.spec.containers[*].imagePullPolicy}'
```

For a Pod with `:latest` or no tag and no explicit policy, the output is `Always`, matching the rule
stated in the configuration guidance.

Because the value is stored at creation, editing the image tag in a controller's Pod template later does not
rewrite the policy of Pods that already exist. The new Pods created from the edited template are defaulted again,
based on the template they come from.

## The pull policy of an existing Pod cannot be edited

Most fields of a container in a running Pod, including `imagePullPolicy`, are immutable. Only a few fields, such
as the image, can be patched in place. To change the policy, edit the Pod template of the owning Deployment,
StatefulSet or DaemonSet and let the controller replace the Pods.

```shell
kubectl patch deployment my-app --type=json \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/imagePullPolicy","value":"IfNotPresent"}]'
```

## Interaction with digests

An image reference can contain a digest, for example `registry.example/app@sha256:<digest>`. A digest names
exactly one image content, so a node that already holds that digest has nothing further to fetch. When you
reference images by digest, the policy matters only for the first use of an image on a node, and also for
the credential check described below.

Pinning by digest is a convenient way to make rollouts reproducible. A tag can be moved to point at other
content, but a digest cannot.

## Credentials and cached images

An image that is already present on a node can be started by any Pod scheduled there when the policy lets it
skip the pull, even if the Pod has no credentials for the registry. Where this matters for multi-tenant
clusters, use a policy that always contacts the registry, or enable the admission controller that sets the
policy to `Always` for every Pod.

## Observing pull activity

The kubelet reports pull activity as events on the Pod:

```shell
kubectl describe pod <pod-name>
```

Look for the following reasons in the Events section:

* `Pulling`: the kubelet started to fetch the image.
* `Pulled`: the fetch finished. The message includes the time it took.
* `Pulled` with a message that the image is already present on the machine: the kubelet skipped the fetch.
* `Failed` or `ErrImagePull`: the fetch did not succeed. Check the image name, the registry address and the
  credentials.

Repeated failures move the Pod into the `ImagePullBackOff` state, in which the kubelet waits for longer
intervals between attempts.

## Planning for slow pulls

Large images and busy registries can delay Pod start-up. Some practices that help:

* Keep images small by using minimal base images and multi-stage builds.
* Place a registry mirror close to your nodes.
* Use a DaemonSet that pre-pulls large images on every node before a rollout begins.
* Set a generous `progressDeadlineSeconds` on Deployments that use large images, so that a slow pull is not
  mistaken for a failed rollout.

## {{% heading "whatsnext" %}}

* [Images](/docs/concepts/containers/images/)
* [Container Lifecycle Hooks](/docs/concepts/containers/container-lifecycle-hooks/)
* [Configuration Best Practices](/docs/concepts/configuration/overview/)

````

## Item e4473e1a11

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
In the ReplicaSet, `.spec.template.metadata.labels` must match `spec.selector`, or it will
be rejected by the API.
```

### New page

````markdown
---
title: Pod Selectors in Workload Controllers
content_type: concept
weight: 25
---

<!-- overview -->

Workload controllers such as Deployments, ReplicaSets, StatefulSets and DaemonSets use label selectors to decide which Pods belong to them. This page collects practical guidance on designing selectors and labels so that controllers behave predictably, and describes what happens when selectors overlap.

<!-- body -->

## How a controller finds its Pods

A controller does not keep a list of the Pods it owns. It evaluates its `.spec.selector` against the labels of Pods in its namespace and treats every match as one of its own. In addition, each Pod created by the controller carries an owner reference that points back to it.

If you specify a `.spec.selector`, it must match the `.spec.template.metadata.labels`. Choosing labels well is therefore part of writing the Pod template, not a separate step.

## Choosing stable label keys

Pick label keys for the selector that describe identity, and keep them stable for the life of the workload. Good candidates are an application name and a component name:

```yaml
selector:
  matchLabels:
    app.kubernetes.io/name: web
    app.kubernetes.io/component: frontend
```

Avoid placing values in the selector that you expect to edit, such as a release number or a build identifier. For most workload kinds the selector cannot be changed after creation, so a selector that includes a changing value forces you to delete and recreate the object.

Keep release-specific labels on the Pod template only. Pods can carry more labels than the selector requires, and the extra labels are useful for Services, dashboards and queries.

## Using matchExpressions

The `matchLabels` form is enough for most workloads. When you need more flexibility, `matchExpressions` supports the operators `In`, `NotIn`, `Exists` and `DoesNotExist`:

```yaml
selector:
  matchExpressions:
    - key: tier
      operator: In
      values: [frontend, cache]
    - key: debug
      operator: DoesNotExist
```

All requirements in a selector are combined with a logical AND. A selector with no requirements matches no Pods for the controllers described on this page, so you should always provide at least one requirement.

## Overlapping selectors

Two controllers in the same namespace can have selectors that match the same Pods. Kubernetes does not prevent this, and the results can be confusing.

* A Pod that matches the selectors of two ReplicaSets is counted by both, but the owner reference decides which controller manages it.
* A Pod whose owner reference was removed can be adopted by a controller with a matching selector. This is called adoption.
* Removing a label that a selector requires releases the Pod from its controller. The controller then creates a replacement, and the released Pod keeps running on its own.

You can use release behaviour on purpose. If one Pod misbehaves, change one of its labels to take it out of the controller's group. The Pod stays alive so you can inspect it, and a replacement takes its place.

To avoid accidental overlap, give each workload a distinct label value, and avoid creating bare Pods whose labels match an existing controller's selector.

## Checking what a selector matches

Use the same selector expression on the command line to confirm what a controller sees:

```shell
kubectl get pods --selector=app.kubernetes.io/name=web,app.kubernetes.io/component=frontend
```

To see the labels that each Pod has, add `--show-labels`:

```shell
kubectl get pods --show-labels
```

To see which controller owns a Pod, read its owner references:

```shell
kubectl get pod <pod-name> -o jsonpath='{.metadata.ownerReferences[*].name}'
```

## Selectors and Services

A Service uses its own selector, which is independent of the workload selector. It is common for the two to be identical, but they do not have to be. A Service selector can be broader than a workload selector, for example to send traffic to Pods from two Deployments during a migration.

If a Service has no endpoints, compare its selector with the labels on the Pods before looking elsewhere. A single mistyped key or value is the most frequent cause.

## Troubleshooting

* A controller reports zero ready Pods but Pods exist: check that the Pod labels satisfy every requirement in the selector.
* A controller creates Pods endlessly: the Pods it creates do not satisfy its own selector, so it cannot see them.
* A Pod is managed by an unexpected controller: look at its owner references and at other selectors in the namespace.

## {{% heading "whatsnext" %}}

* Learn about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/)
* Learn about [owners and dependents](/docs/concepts/workloads/controllers/garbage-collection/)

````

## Item ed9f3bd5ec

### Existing text (from `tasks/administer-cluster/cpu-management-policies.md`)

```markdown
This policy manages a shared pool of CPUs that initially contains all CPUs in the
node. The amount of exclusively allocatable CPUs is equal to the total
number of CPUs in the node minus any CPU reservations by the kubelet `--kube-reserved` or
`--system-reserved` options. From 1.17, the CPU reservation list can be specified
explicitly by kubelet `--reserved-cpus` option. The explicit CPU list specified by
`--reserved-cpus` takes precedence over the CPU reservation specified by
`--kube-reserved` and `--system-reserved`. CPUs reserved by these options are taken, in
integer quantity, from the initial shared pool in ascending order by physical
core ID.  This shared pool is the set of CPUs on which any containers in
`BestEffort` and `Burstable` pods run. Containers in `Guaranteed` pods with fractional
CPU `requests` also run on CPUs in the shared pool. Only containers that are
both part of a `Guaranteed` pod and have integer CPU `requests` are assigned
exclusive CPUs.
```

### New page

```markdown
---
reviewers:
- derekwaynecarr
title: Process ID Limits And Reservations
content_type: concept
weight: 40
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.20" state="stable" >}}

Kubernetes allow you to limit the number of process IDs (PIDs) that a {{< glossary_tooltip term_id="Pod" text="Pod" >}} can use.
You can also reserve a number of allocatable PIDs for each {{< glossary_tooltip term_id="node" text="node" >}}
for use by the operating system and daemons (rather than by Pods).

<!-- body -->

Process IDs (PIDs) are a fundamental resource on nodes. It is trivial to hit the
task limit without hitting any other resource limits, which can then cause
instability to a host machine.

Cluster administrators require mechanisms to ensure that Pods running in the
cluster cannot induce PID exhaustion that prevents host daemons (such as the
{{< glossary_tooltip text="kubelet" term_id="kubelet" >}} or
{{< glossary_tooltip text="kube-proxy" term_id="kube-proxy" >}},
and potentially also the container runtime) from running.
In addition, it is important to ensure that PIDs are limited among Pods in order
to ensure they have limited impact on other workloads on the same node.

{{< note >}}
On certain Linux installations, the operating system sets the PIDs limit to a low default,
such as `32768`. Consider raising the value of `/proc/sys/kernel/pid_max`.
{{< /note >}}

You can configure a kubelet to limit the number of PIDs a given Pod can consume.
For example, if your node's host OS is set to use a maximum of `262144` PIDs and
expect to host less than `250` Pods, one can give each Pod a budget of `1000`
PIDs to prevent using up that node's overall number of available PIDs. If the
admin wants to overcommit PIDs similar to CPU or memory, they may do so as well
with some additional risks. Either way, a single Pod will not be able to bring
the whole machine down. This kind of resource limiting helps to prevent simple
fork bombs from affecting operation of an entire cluster.

Per-Pod PID limiting allows administrators to protect one Pod from another, but
does not ensure that all Pods scheduled onto that host are unable to impact the node overall.
Per-Pod limiting also does not protect the node agents themselves from PID exhaustion.

You can also reserve an amount of PIDs for node overhead, separate from the
allocation to Pods. This is similar to how you can reserve CPU, memory, or other
resources for use by the operating system and other facilities outside of Pods
and their containers.

PID limiting is a an important sibling to [compute
resource](/docs/concepts/configuration/manage-resources-containers/) requests
and limits. However, you specify it in a different way: rather than defining a
Pod's resource limit in the `.spec` for a Pod, you configure the limit as a
setting on the kubelet. Pod-defined PID limits are not currently supported.

{{< caution >}}
This means that the limit that applies to a Pod may be different depending on
where the Pod is scheduled. To make things simple, it's easiest if all Nodes use
the same PID resource limits and reservations.
{{< /caution >}}

## Node PID limits

Kubernetes allows you to reserve a number of process IDs for the system use. To
configure the reservation, use the parameter `pid=<number>` in the
`--system-reservations` and `--kube-reserved` command line options to the kubelet.
The value you specified declares that the specified number of process IDs will
be reserved for the system as a whole and for Kubernetes system daemons
respectively.

{{< note >}}
Starting with Kubernetes v1.21, the `--system-reservations` option replaces
`--system-reserved` in the kubelet. The `--system-reserved` option is no longer
supported.
{{< /note >}}

{{< note >}}
Before Kubernetes version 1.20, PID resource limiting with Node-level
reservations required enabling the [feature
gate](/docs/reference/command-line-tools-reference/feature-gates/)
`SupportNodePidsLimit` to work.
{{< /note >}}

## Pod PID limits

Kubernetes allows you to limit the number of processes running in a Pod. You
specify this limit at the node level, rather than configuring it as a resource
limit for a particular Pod. Each Node can have a different PID limit.  
To configure the limit, you can specify the command line parameter `--pod-max-pids` to the kubelet, or set `PodPidsLimit` in the kubelet [configuration file](/docs/tasks/administer-cluster/kubelet-config-file/).

{{< note >}}
Before Kubernetes version 1.20, PID resource limiting for Pods required enabling
the [feature gate](/docs/reference/command-line-tools-reference/feature-gates/)
`SupportPodPidsLimit` to work.
{{< /note >}}

## PID based eviction

You can configure kubelet to start terminating a Pod when it is misbehaving and consuming abnormal amount of resources.
This feature is called eviction. You can [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource) for various eviction signals.
Use `pid.available` eviction signal to configure the threshold for number of PIDs used by Pod.
You can set soft and hard eviction policies. However, even with the hard eviction policy, if the number of PIDs growing very fast,
node can still get into unstable state by hitting the node PIDs limit.
Eviction signal value is calculated periodically and does NOT enforce the limit.

PID limiting - per Pod and per Node sets the hard limit.
Once the limit is hit, workload will start experiencing failures when trying to get a new PID.
It may or may not lead to rescheduling of a Pod,
depending on how workload reacts on these failures and how liveleness and readiness
probes are configured for the Pod. However, if limits were set correctly,
you can guarantee that other Pods workload and system processes will not run out of PIDs
when one Pod is misbehaving.

## {{% heading "whatsnext" %}}

- Refer to the [PID Limiting enhancement document](https://github.com/kubernetes/enhancements/blob/097b4d8276bc9564e56adf72505d43ce9bc5e9e8/keps/sig-node/20190129-pid-limiting.md) for more information.
- For historical context, read [Process ID Limiting for Stability Improvements in Kubernetes 1.14](/blog/2019/04/15/process-id-limiting-for-stability-improvements-in-kubernetes-1.14/).
- Read [Managing Resources for Containers](/docs/concepts/configuration/manage-resources-containers/).
- Learn how to [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource).

```

