---
title: Store client credentials in kubeconfig
content_type: task
---

A kubeconfig user entry tells command-line clients how to authenticate to a Kubernetes API server. It can use a token, an exec credential plugin, or a client certificate and private key. Certificate-based credentials are useful for automation and users who have been issued an identity by a trusted certificate authority.

## Embed a client key

The kubeconfig field that holds inline private key data is `client-private-key-data` beginning with Kubernetes v1.21; this replaces `client-key-data`. The value is base64-encoded PEM material. Kubeconfig can alternatively refer to a key file using `client-key`, which avoids embedding the bytes directly but requires the file to exist wherever the configuration is used.

A user entry with a certificate and private key can be represented as:

```yaml
apiVersion: v1
kind: Config
users:
- name: operator
  user:
    client-certificate-data: BASE64_ENCODED_CERTIFICATE
    client-private-key-data: BASE64_ENCODED_PRIVATE_KEY
```

Do not paste actual key material into shell history or a public manifest repository. The private key authenticates its holder, so protect the kubeconfig with restrictive filesystem permissions and transfer it only through a trusted channel. The certificate itself is public, but the key must remain confidential.

## Create or update the entry

Use `kubectl config set-credentials` to configure a user from files:

```bash
kubectl config set-credentials operator \
  --client-certificate=operator.crt \
  --client-key=operator.key
```

The command stores references to the supplied files unless asked to embed them. If you embed data, the kubeconfig becomes portable but also contains the secret key bytes. Choose based on how the configuration will be distributed and how credential rotation is managed.

After configuring a user, associate it with a cluster and context. Test authentication using a read-only request and check authorization separately. A valid certificate does not automatically grant permission to list or change resources; RBAC policies determine what the identity may do.

## Rotate and troubleshoot credentials

When a client certificate is renewed, update both the certificate and its matching private key as a coordinated pair. If the public certificate does not correspond to the private key, TLS authentication fails. Check certificate validity, issuer, and subject before updating the kubeconfig. For CA rotation, ensure the cluster entry trusts the correct server CA independently of the client identity.

Avoid reusing one private key across many human operators. Individual credentials improve auditability and make it possible to revoke access for one identity without disrupting others. Remove old copies from workstations and automation systems after rotation, and audit access when a kubeconfig is reported lost or exposed.
