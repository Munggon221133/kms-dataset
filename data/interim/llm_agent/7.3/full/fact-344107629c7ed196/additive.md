---
title: Planning Certificate Maintenance with kubeadm
content_type: concept
weight: 50
---

<!-- overview -->

Clusters created with `kubeadm` use X.509 certificates for communication between control-plane
components and for client access. These certificates expire, so every cluster needs a
maintenance plan. This page describes how the available `kubeadm` commands fit together,
and how to plan renewal around upgrades.

<!-- body -->

## What kubeadm manages

`kubeadm` creates client and serving certificates for the API server, the kubelet client,
the front proxy, etcd, and the kubeconfig files for the administrator, the controller manager
and the scheduler. By default they are valid for one year. The cluster CA certificates are
valid for a much longer period.

The kubelet's own client certificate is handled separately: when rotation is enabled, the
kubelet renews it on its own.

## Checking expiry

Run the check on each control-plane node:

```shell
kubeadm certs check-expiration
```

The output lists each certificate, its expiry date, the time remaining, and the CA that
signed it. It also tells you whether `kubeadm` manages the certificate ("EXTERNALLY
MANAGED" is shown for certificates that you supply yourself).

Put this command in a regular health check or a monitoring job. A warning at thirty days
before expiry leaves time to act without urgency.

## Renewing certificates manually

To renew every certificate that `kubeadm` manages on the node:

```shell
kubeadm certs renew all
```

You can also renew a single certificate, for example:

```shell
kubeadm certs renew apiserver
```

After renewal, restart the control-plane static Pods so that they load the certificates.
One way is to move the manifests out of `/etc/kubernetes/manifests` for a short time and
move them back. Do this one node at a time on a highly available control plane, so that
the cluster remains reachable.

Renewal runs on one node at a time. On a control plane with several nodes, repeat the
commands on each of them.

## Renewal and upgrades

Upgrade commands renew certificates as a side effect, which keeps a regularly upgraded cluster
healthy without extra work. You can opt out with `--certificate-renewal=false` on the upgrade
command, for example when certificates are issued by an external system.

A cluster that is upgraded at least once a year therefore rarely sees its certificates
expire. A cluster that is not upgraded for longer than a year must be renewed by hand.

## Using an external CA

If you supply your own CA and its key, `kubeadm` can sign the certificates it needs. If you
supply only the CA certificate, with no key, you must create every certificate and
kubeconfig yourself and place them in the expected locations. In that case `kubeadm` reports
the certificates as externally managed, and the renewal commands do not apply to them.

## Looking at a certificate

To inspect a certificate directly, use `openssl`:

```shell
openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -text
```

Check the `Subject Alternative Name` list when clients report TLS name errors. If a name is
missing, add it with `--apiserver-cert-extra-sans` when you re-create the certificate.

## Suggested routine

| Frequency | Task |
| --- | --- |
| Monthly | Run `kubeadm certs check-expiration` and record the result |
| At each upgrade | Confirm that renewal ran, and restart components if needed |
| Yearly | Review the plan for CA certificates and external dependencies |
| After any incident | Check that no credential was exposed; rotate if it was |

## {{% heading "whatsnext" %}}

* Read the [kubeadm upgrade reference](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/)
* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)
