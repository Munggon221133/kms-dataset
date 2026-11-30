---
title: Inspect and Verify CA Data in Kubeconfig Files
content_type: task
weight: 80
---

<!-- overview -->

This page shows how to inspect the certificate authority (CA) information stored in a kubeconfig file,
how to check that it matches the CA that your API server actually uses, and how to avoid common mistakes
before and after a CA change.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You also need the `openssl` command line tool and read access to the kubeconfig files you want to check.

<!-- steps -->

## Two ways to reference a CA

A cluster entry in a kubeconfig file can point to its CA in one of two ways:

* `certificate-authority` holds the path of a file that contains the PEM-encoded CA.
* `certificate-authority-data` holds the Base64-encoded CA inside the kubeconfig file itself.

Use the embedded form when you copy a kubeconfig file to another machine, because it does not depend
on a file that may not exist there. Use the file path form when another process manages the CA file and
you want the kubeconfig file to follow it automatically.

If a cluster entry contains both fields, `kubectl` rejects the configuration, so keep only one of them.

## Print the embedded CA

Extract the value from the current kubeconfig with `kubectl`:

```shell
kubectl config view --raw -o jsonpath='{.clusters[0].cluster.certificate-authority-data}' | base64 -d > /tmp/embedded-ca.crt
```

The `--raw` flag is required. Without it, `kubectl config view` replaces the data with the text
`DATA+OMITTED`.

Then print the details of the certificate:

```shell
openssl x509 -in /tmp/embedded-ca.crt -noout -subject -issuer -dates -fingerprint -sha256
```

Look at the `notAfter` date to learn when the CA expires, and note the fingerprint.

## Compare it with the CA of the API server

Fetch the certificate chain that the API server presents and compare fingerprints:

```shell
openssl s_client -connect my-cluster.example.com:6443 -showcerts </dev/null 2>/dev/null | openssl x509 -noout -fingerprint -sha256
```

The server certificate is normally signed by the CA, so the fingerprints of the two certificates differ.
To confirm that the embedded CA signed the server certificate, run:

```shell
openssl verify -CAfile /tmp/embedded-ca.crt server.crt
```

The output `server.crt: OK` shows that the embedded CA is the right one for this cluster.

## Hold more than one CA in the data

The embedded value may hold a bundle of several certificates, one after another. This is how clients
keep working while a cluster moves between two CAs. To see how many certificates a value contains:

```shell
grep -c "BEGIN CERTIFICATE" /tmp/embedded-ca.crt
```

A count of 2 means that the data holds two CA certificates. To list them all:

```shell
openssl crl2pkcs7 -nocrl -certfile /tmp/embedded-ca.crt | openssl pkcs7 -print_certs -noout
```

## Check several kubeconfig files at once

On a control plane node, the cluster components use their own kubeconfig files. You can loop over them:

```shell
for f in /etc/kubernetes/admin.conf /etc/kubernetes/kubelet.conf /etc/kubernetes/controller-manager.conf /etc/kubernetes/scheduler.conf; do
  echo "== $f"
  grep 'certificate-authority' "$f"
done
```

Make sure that all of them reference the same CA material, otherwise some components may fail to
connect while others work.

## Common mistakes

* Pasting a Base64 value that contains line breaks. The value must be a single line.
* Encoding the file twice, so that the data decodes to Base64 text instead of PEM.
* Editing a copy of the kubeconfig file while the cluster components still read the original.
* Forgetting to restart a component after you change its kubeconfig file.

## {{% heading "whatsnext" %}}

* Read about [manual rotation of CA certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/)
* Read how to [configure access to multiple clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
