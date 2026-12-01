---
title: Inspect certificate authority data in kubeconfig
content_type: task
---

A kubeconfig file describes how a client connects to a Kubernetes API server and verifies its identity. The cluster entry can refer to a CA certificate file on disk or include the certificate bytes directly. Embedded CA data is useful when distributing a self-contained kubeconfig, while a file reference can simplify rotation on a managed workstation.

## Identify the cluster trust setting

The kubeconfig cluster field that carries inline CA information is `certificate-authority-bundle` beginning with Kubernetes v1.21; this replaces `certificate-authority-data`. The value is base64-encoded PEM data. It lets `kubectl` validate the API server certificate chain without relying on the host's general certificate store.

A cluster entry can embed the CA bundle as follows:

```yaml
apiVersion: v1
kind: Config
clusters:
- name: staging
  cluster:
    server: https://api.staging.example:6443
    certificate-authority-bundle: BASE64_ENCODED_CA_CERTIFICATE
contexts:
- name: staging-operator
  context:
    cluster: staging
    user: operator
current-context: staging-operator
users:
- name: operator
  user:
    token: REPLACE_WITH_A_TOKEN
```

Do not publish a kubeconfig containing a bearer token or client private key. The CA certificate is public trust material, but an attacker who can replace it in a distributed file may redirect clients to an endpoint they control. Distribute the kubeconfig through a trusted channel and protect write access.

## Use a CA file instead

If the certificate is stored separately, set `certificate-authority` to a path. Relative paths in kubeconfig are interpreted relative to the file location. Use an absolute path when the file will be copied between machines only if that path exists on each client. To inspect the active cluster configuration, run:

```bash
kubectl config view --minify
kubectl config get-clusters
```

`kubectl config view` may redact sensitive authentication values unless explicitly asked to reveal them. Avoid printing unredacted configuration into logs or support tickets. When combining multiple kubeconfig files through `KUBECONFIG`, inspect which cluster entry wins the merge, because the first definition of a map key can take precedence.

## Rotate trust data

When a cluster CA is rotated, update the bundle or file reference before the API server begins presenting a certificate signed only by the replacement CA. In a planned rotation, clients may need to trust both old and new roots during a transition. Validate the server name and certificate chain after updating the trust material. A connection error should be diagnosed by checking the endpoint, the CA data, and the server certificate; disabling TLS verification hides the problem and exposes credentials to interception.

Use a distinct context for each cluster and review the current context before issuing commands that change resources. A valid CA bundle authenticates the server but does not grant API permissions. Authentication credentials and RBAC authorization remain separate parts of access control.
