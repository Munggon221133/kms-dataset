---
title: Inspect and Verify Kubeconfig Credentials
content_type: task
weight: 60
---

<!-- overview -->

This page shows how to inspect the credentials stored in a kubeconfig file,
check that they are valid, and decide whether to embed them or reference
files on disk. It is useful before you rotate certificates, and after you
copy a kubeconfig file to another machine.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You also need the `openssl` command line tool and `base64`.

<!-- steps -->

## Embedded data versus file references

A kubeconfig entry for a user can hold its credentials in two ways. The
`*-data` fields contain Base64-encoded content directly inside the kubeconfig
file. The corresponding fields without the suffix, such as
`client-certificate` and `client-key`, contain a path to a file.

For a user entry, the embedded fields are `client-certificate-data` and
`client-key-data`. For a cluster entry, the embedded field is
`certificate-authority-data`.

Embedded data makes the file self contained, which is convenient when you
send it to another machine. A file reference keeps the secret out of the
kubeconfig, which allows you to protect the key with file permissions and to
rotate it without editing the kubeconfig.

If both forms are present for the same credential, the embedded data is not
combined with the path. Keep only one of them to avoid confusion.

## Show the contents without leaking keys

By default, `kubectl config view` replaces the secret fields with the text
`DATA+OMITTED` or `REDACTED`. To see the structure safely, run:

```shell
kubectl config view --minify
```

The `--minify` flag limits the output to the current context. Add `--raw`
only when you need the actual values, and take care not to paste that output
into a ticket or a chat.

## Check the expiry of a client certificate

Extract the certificate from the kubeconfig and read its validity dates:

```shell
kubectl config view --raw -o jsonpath='{.users[0].user.client-certificate-data}' \
  | base64 --decode \
  | openssl x509 -noout -subject -issuer -dates
```

The output lists the subject, the issuer and the `notBefore` and `notAfter`
dates. Compare `notAfter` with today's date. A certificate that has expired
produces `Unauthorized` errors even though the kubeconfig is otherwise intact.

## Check that the key matches the certificate

A common mistake after a manual change is to pair a certificate with a key
that does not belong to it. Compare the public key of both:

```shell
kubectl config view --raw -o jsonpath='{.users[0].user.client-certificate-data}' \
  | base64 --decode | openssl x509 -noout -pubkey | sha256sum

kubectl config view --raw -o jsonpath='{.users[0].user.client-key-data}' \
  | base64 --decode | openssl pkey -pubout | sha256sum
```

The two checksums must be identical. If they differ, the TLS handshake fails
and the API server rejects the connection.

## Convert between the two forms

To turn a file reference into embedded data, use the `--embed-certs` flag when
you set the credentials:

```shell
kubectl config set-credentials dev-user \
  --client-certificate=dev-user.crt \
  --client-key=dev-user.key \
  --embed-certs=true
```

To go the other way, decode the field to a file and point the kubeconfig at it:

```shell
kubectl config view --raw -o jsonpath='{.users[?(@.name=="dev-user")].user.client-key-data}' \
  | base64 --decode > dev-user.key
chmod 600 dev-user.key
kubectl config set-credentials dev-user --client-key=dev-user.key
```

Setting a path replaces the embedded value for that field, so the kubeconfig
no longer carries the secret.

## Protect the kubeconfig

Treat a kubeconfig that contains embedded keys as a secret:

* Restrict its mode to the owner only, for example `chmod 600 ~/.kube/config`.
* Do not commit it to a source repository.
* Use separate credentials for each person or automation job, so that you can
  revoke one without disturbing the others.
* Prefer short lived certificates and rotate them on a schedule.

## Troubleshoot common errors

| Symptom | Likely cause |
|---------|--------------|
| `x509: certificate signed by unknown authority` | `certificate-authority-data` does not contain the CA of the cluster. |
| `Unauthorized` | The client certificate has expired or was issued by a different CA. |
| `tls: private key does not match public key` | The key and certificate do not belong together. |
| `unable to read client-key` | The referenced key file is missing or unreadable. |

## {{% heading "whatsnext" %}}

* Learn how to [configure access to multiple clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/).
* Read about [manual rotation of CA certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/).
* See how to [manage TLS certificates in a cluster](/docs/tasks/tls/managing-tls-in-a-cluster/).
