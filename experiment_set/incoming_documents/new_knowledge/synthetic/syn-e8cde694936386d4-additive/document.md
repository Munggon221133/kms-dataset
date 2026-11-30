---
title: Managing Kubeconfig Files Created by kubeadm
content_type: concept
weight: 45
---

<!-- overview -->
When you create a cluster with `kubeadm init`, the tool writes several kubeconfig
files to the control-plane node. This page explains what each file is for, how to
hand out limited access to other people, and how to keep the files safe.

<!-- body -->
## Files in `/etc/kubernetes`

kubeadm writes the following kubeconfig files in `/etc/kubernetes/`:

| File | Used by |
|------|---------|
| `admin.conf` | the cluster administrator and kubeadm itself |
| `kubelet.conf` | the kubelet on the control-plane node |
| `controller-manager.conf` | the kube-controller-manager |
| `scheduler.conf` | the kube-scheduler |

Each file embeds the address of the API server, the cluster CA certificate, and a
client certificate for a distinct identity. Components therefore authenticate
separately, and you can revoke or rotate one without affecting the others.

## Using the administrator file

On the control-plane node, you can point `kubectl` at the file directly:

```shell
kubectl --kubeconfig /etc/kubernetes/admin.conf get nodes
```

To use the cluster from your own workstation, copy the file to a safe location and
set the environment variable:

```shell
scp root@control-plane:/etc/kubernetes/admin.conf ./cluster.conf
export KUBECONFIG=$PWD/cluster.conf
kubectl get nodes
```

The credentials in the administrator file grant full access to the cluster.
Treat the file like a root password.

## Giving other people access

Do not share the administrator file with every operator. Create a separate
kubeconfig for each person with `kubeadm kubeconfig user`:

```shell
kubeadm kubeconfig user --client-name=operator-a --org=ops-team > operator-a.conf
```

The command signs a client certificate with the cluster CA and writes a ready-to-use
kubeconfig to standard output. The certificate has the given client name as its user
name and the given organization as its group. Bind a role to that group with RBAC to
grant only the permissions the person needs:

```shell
kubectl create clusterrolebinding ops-team-view \
  --clusterrole=view --group=ops-team
```

Use `--validity-period` to limit how long the generated certificate stays valid.

## Certificate lifetime

The client certificates embedded in the kubeconfig files are valid for one year by
default. Check their expiry with:

```shell
kubeadm certs check-expiration
```

The output lists the embedded certificates for the administrator, controller manager
and scheduler files alongside the certificates stored in `/etc/kubernetes/pki`.
Renew them before they expire, either by upgrading the control plane or with:

```shell
kubeadm certs renew all
```

After a renewal, restart the control-plane static Pods so that they load the
renewed files. Remember to copy the renewed administrator file again to any
workstation that holds a copy.

## Storing the files safely

Follow these practices for the generated kubeconfig files:

* Keep the permissions of the files restricted to the root user.
* Do not commit them to a source repository or paste them into chat.
* Remove copies from workstations that no longer need access.
* Prefer per-user certificates or an external identity provider for day-to-day
  work, and keep the administrator file for recovery.

## Regenerating a missing file

If one of the kubeconfig files is lost, you can regenerate it with the kubeconfig
phase of `kubeadm init`:

```shell
kubeadm init phase kubeconfig all
```

To regenerate a single file, name the specific phase, such as
`kubeadm init phase kubeconfig kubelet`. The command reads the CA from
`/etc/kubernetes/pki`, so the CA files must still be present. Existing files with
valid certificates are kept, so delete the file that you want to regenerate first.

## Caveats

* The kubeconfig files refer to the API server by the control-plane endpoint
  given at init time. If you later place a load balancer in front of the API
  server, regenerate the files so they point at the correct address.
* Copying a kubeconfig from one cluster to another does not work, because the CA
  differs.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Learn about [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/).
* See [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
