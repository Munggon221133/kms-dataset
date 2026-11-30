---
title: Working with kubeadm configuration files
content_type: task
weight: 25
---

<!-- overview -->
This page gives practical advice for creating, checking and reusing kubeadm configuration
files across `kubeadm init`, `kubeadm join` and `kubeadm upgrade`. It complements the
reference pages for each command.

<!-- body -->

## Why use a configuration file

Flags are convenient for short experiments. A configuration file is a better fit when you
need to keep the settings in version control, apply the same settings to many nodes, or
use options that have no flag. The file is passed using the `--config` flag.

## Document kinds in a file

A single YAML file can contain several documents, separated by `---`. Each document has
its own `apiVersion` and `kind`. The kinds you use most often are:

* `InitConfiguration` for node-local settings during `kubeadm init`.
* `ClusterConfiguration` for cluster-wide settings, such as the Kubernetes version and the pod subnet.
* `JoinConfiguration` for the settings of a node that joins a cluster.
* `KubeletConfiguration` and `KubeProxyConfiguration` for the components that kubeadm installs.

Use only the kinds that apply to the command you run. A `JoinConfiguration` document in a
file for `kubeadm init` is not used by that command.

## Print a starting point

You do not need to write a file from nothing. Print the defaults and edit them:

```shell
kubeadm config print init-defaults > init.yaml
kubeadm config print join-defaults > join.yaml
```

To include the component configurations, add the option `--component-configs KubeletConfiguration`.

## Migrate an older file

Configuration files are versioned. If a file uses an older `apiVersion`, convert it with:

```shell
kubeadm config migrate --old-config old.yaml --new-config new.yaml
```

Review the result before you use it. The command keeps the values that it understands and
reports fields it cannot carry over.

## Check a file before use

Run the command that uses the file with the `--dry-run` option first. For `kubeadm init`
this writes the manifests to a temporary directory and prints what would happen:

```shell
kubeadm init --config init.yaml --dry-run
```

This catches typing mistakes in field names early, before any node changes happen.

## Share one file between control plane nodes

For a high-availability control plane, keep one `ClusterConfiguration` and set
`controlPlaneEndpoint` to a stable address, such as a load balancer. Each additional
control plane node then joins with its own `JoinConfiguration` that has a `controlPlane`
section.

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: JoinConfiguration
discovery:
  bootstrapToken:
    apiServerEndpoint: lb.example.com:6443
    token: abcdef.0123456789abcdef
    caCertHashes:
    - sha256:<hash>
controlPlane:
  localAPIEndpoint:
    advertiseAddress: 10.0.0.12
    bindPort: 6443
```

Treat the token and the hash as secrets that belong in your secret store, and do not commit real values to a repository.

## Keep files tidy

* Store one file per role, such as `init.yaml` and `join-worker.yaml`.
* Put a short comment at the top of each file that says which version of kubeadm it was written for.
* Keep node-specific values, such as the node name and the advertise address, in the file for that node only.
* Avoid mixing a configuration file with other flags unless the reference page for the command allows it.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Read the [kubeadm join reference](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
* Read about [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
