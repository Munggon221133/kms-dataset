---
title: Planning kubeadm upgrades across control-plane nodes
content_type: concept
weight: 95
---

<!-- overview -->
This page collects practical notes for planning a `kubeadm upgrade` on clusters that have more than one
control-plane node. It complements the command reference in
[kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) and the task-oriented guide
[Upgrading kubeadm clusters](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).

<!-- body -->
## Order of operations

On a highly available cluster, upgrade one control-plane node at a time:

1. Run `kubeadm upgrade plan` on the first control-plane node to see which versions are available.
2. Run `kubeadm upgrade apply` on that node.
3. Run `kubeadm upgrade node` on every remaining control-plane node, one after another.
4. Upgrade the worker nodes with `kubeadm upgrade node` after draining each of them.

Do not run `kubeadm upgrade apply` on more than one node. The additional control-plane nodes read the
configuration that the first node stored in the `kubeadm-config` ConfigMap.

## Certificate handling is a per-node setting

`kubeadm upgrade apply` and `kubeadm upgrade node` act on the certificates stored on the node where they run.
Whether certificates are renewed is therefore decided separately on each node.

If you opt out of renewal by passing `--certificate-renewal=false`, pass it on every control-plane node
you upgrade. Omitting it on one node leaves that node on the default behavior, and you end up with
a cluster in which some nodes have renewed certificates and others do not.

A mixed cluster is easy to miss, because the control plane keeps working while the certificates are valid.
Problems only appear when the oldest certificates expire.

## Verifying certificate state after an upgrade

Whichever behavior you chose, confirm the result on each control-plane node:

```shell
kubeadm certs check-expiration
```

Compare the `EXPIRES` and `RESIDUAL TIME` columns between nodes. After a renewal the residual time is close to
a full year. If you opted out, the residual time is unchanged from before the upgrade.

You can also record the state before the upgrade, so that the comparison is exact:

```shell
kubeadm certs check-expiration > expiration-before.txt
kubeadm upgrade node
kubeadm certs check-expiration > expiration-after.txt
diff expiration-before.txt expiration-after.txt
```

An empty diff means no certificate was touched during the upgrade.

## Restarting components after manual renewal

When you renew certificates yourself with `kubeadm certs renew`, the running static Pods keep serving
the old certificates until they are restarted. A common pattern is to renew all certificates, then restart the
control-plane components one node at a time, so the API server stays available through a load balancer.

```shell
kubeadm certs renew all
```

After the command completes, restart `kube-apiserver`, `kube-controller-manager`, `kube-scheduler` and
`etcd`. One approach is to temporarily move the static Pod manifests out of `/etc/kubernetes/manifests`
and move them back after the kubelet has stopped the containers.

## Keep the admin kubeconfig in sync

The `admin.conf` file embeds a client certificate. When certificates are renewed on a control-plane
node, copy the updated `admin.conf` to any location where you keep a working copy, such as
`$HOME/.kube/config`. Otherwise `kubectl` continues to present an expired client certificate even though the
cluster itself is healthy.

```shell
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config
```

## Rollback considerations

`kubeadm upgrade apply` backs up the static Pod manifests and the etcd data directory under
`/etc/kubernetes/tmp` before it changes them. These backups are not a substitute for your own etcd snapshot.
Take a snapshot of etcd before starting, and store the snapshot outside the node.

Certificates are not part of that automatic backup. If you want to be able to return to the previous
certificate set, copy `/etc/kubernetes/pki` to a safe location before you begin.

## {{% heading "whatsnext" %}}

* [kubeadm certs](/docs/reference/setup-tools/kubeadm/kubeadm-certs/) for the certificate management commands
* [Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/)
