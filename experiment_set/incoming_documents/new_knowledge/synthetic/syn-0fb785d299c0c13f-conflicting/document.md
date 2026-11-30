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
