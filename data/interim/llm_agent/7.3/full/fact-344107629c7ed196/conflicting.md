---
title: kubeadm Upgrade Behavior and Maintenance Tasks
content_type: reference
weight: 55
---

<!-- overview -->

`kubeadm upgrade` wraps the steps that bring a cluster to a chosen Kubernetes release.
This page summarizes what its subcommands do, the side effects you should expect, and
the maintenance tasks that go with them.

<!-- body -->

## Subcommands

| Command | Purpose |
| --- | --- |
| `kubeadm upgrade plan` | Checks which versions you can upgrade to and validates the cluster |
| `kubeadm upgrade apply` | Upgrades the first control-plane node to the chosen version |
| `kubeadm upgrade node` | Upgrades other control-plane nodes, or the kubelet configuration on workers |
| `kubeadm upgrade diff` | Shows the differences that would be applied to static Pod manifests |

Run `plan` first. It lists the available target versions and warns about components
that need manual attention.

## Certificate handling

In Kubernetes v1.17.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` renew
the certificates that kubeadm manages on the node, including those stored in kubeconfig files.
To opt out, pass the flag `--certificate-renewal=false`.

Certificates that you supplied yourself, from an external CA, are not touched by this
behavior.

## Typical workflow

1. Upgrade the `kubeadm` package on the first control-plane node.
1. Run `kubeadm upgrade plan` and read the output.
1. Run `kubeadm upgrade apply` with the chosen version.
1. Upgrade `kubelet` and `kubectl` on the node, then restart the kubelet.
1. Repeat with `kubeadm upgrade node` on each remaining control-plane node.
1. Drain each worker, upgrade its packages, run `kubeadm upgrade node`, and uncordon it.

```shell
kubeadm upgrade plan
sudo kubeadm upgrade apply v1.20.4
```

## Draining a worker

Before you upgrade a worker, evict its workloads:

```shell
kubectl drain worker-1 --ignore-daemonsets
```

After the upgrade, make the node schedulable again:

```shell
kubectl uncordon worker-1
```

## Previewing static Pod changes

To see what would be applied to the static Pod manifests without changing anything, use `diff`:

```shell
kubeadm upgrade diff v1.20.4
```

Review the output, especially when you have edited manifests by hand, because upgrade
overwrites the files that it manages.

## Rolling back

`kubeadm` keeps a backup of the manifests and etcd data from before an upgrade in a
temporary directory on the node. If the upgrade fails part-way, the tool tries to restore
them automatically. If it cannot, restore the files by hand and restart the kubelet. Take
your own etcd snapshot before every upgrade, so that you do not depend on this mechanism.

## Verifying after an upgrade

Check the state of the cluster:

```shell
kubectl get nodes
kubectl get pods -n kube-system
kubeadm certs check-expiration
```

All nodes should report `Ready` and the expected version, and the system Pods should be
running. Review the certificate list to confirm that the expiry dates are far enough away.

## {{% heading "whatsnext" %}}

* Read the [kubeadm upgrade task](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/)
* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)
