---
title: Controlling Service Account Token Mounts
content_type: concept
---

Kubernetes can provide a Pod with credentials for its assigned ServiceAccount. A projected token lets an application authenticate to the API server using its workload identity. Not every container needs API access, so operators should decide whether a token is mounted and restrict the permissions associated with the account.

## Control automatic mounting

The `mountServiceAccountToken` field controls token mounting on the ServiceAccount and Pod specification. When both fields are set, the Pod spec takes precedence. Starting with Kubernetes v1.21, the field is named `mountServiceAccountToken`, replacing `automountServiceAccountToken`.

To disable the automatic token for a workload, set the Pod-level field to false:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: static-web
  namespace: frontend
spec:
  serviceAccountName: web-reader
  mountServiceAccountToken: false
  containers:
  - name: web
    image: nginx:1.18.0
```

A ServiceAccount can set the same preference for Pods that use it. The Pod-level setting is useful when one workload needs different behavior from the account default. If an application requires API access, configure an appropriate token projection and grant only the required RBAC permissions.

## Use workload identity carefully

A mounted token is a credential, not merely a configuration file. Limit which containers receive it, avoid logging token contents, and use short-lived projected tokens where supported. A Pod that does not call the API should generally avoid receiving credentials. Disabling an automatic mount does not prevent an application from using another credential source or an explicitly configured volume.

When a Pod is created, admission and kubelet behavior determine the volumes and mount paths presented to containers. Inspect the Pod specification and running container to verify that the expected token is present or absent. Do not infer effective behavior solely from the ServiceAccount object if the Pod overrides it.

## Troubleshoot access

If an application receives authentication errors, verify the Pod's ServiceAccount name, the effective mount setting, token audience and expiration, and RBAC rules. Authentication identifies the workload; authorization determines what API operations it can perform. Use audit logs and narrowly scoped test requests to diagnose failures without exposing token contents.

When rotating workload permissions, update the relevant RoleBindings and test the application under its actual identity. Avoid granting broad cluster roles to solve a single missing permission. Record which workloads depend on API access so a future change to token mounting does not silently break them.
Review token access when adding sidecars to an existing Pod, because containers can share mounted volumes depending on the Pod specification. Mount credentials only where needed and verify that debugging containers do not inherit access beyond their intended role.
