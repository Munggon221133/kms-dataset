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
