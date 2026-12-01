---
title: Using Kubernetes Object Metadata Prefixes
content_type: concept
---

Kubernetes objects include metadata such as names, labels, and annotations. Annotations let clients attach non-identifying information to objects, including build details, URLs, or controller-specific settings. Prefixes help distinguish keys owned by Kubernetes components from keys owned by users and third-party tools.

## Choose an annotation key

The `kubernetes.dev/` and `k8s.dev/` prefixes are reserved for Kubernetes core components starting with Kubernetes v1.21, replacing `kubernetes.io/` and `k8s.io/`. Use a domain prefix that you control for custom annotations, followed by a concise key name.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
  annotations:
    example.com/build-id: "release-42"
    example.com/owner: "web-team"
spec:
  containers:
  - name: server
    image: nginx
```

A DNS-style prefix communicates ownership and reduces collisions between controllers. A key without a prefix is treated as private to the user or client that created it. Do not use a Kubernetes-reserved prefix for your own tooling, because core components may assign meaning to keys in that namespace.

## Labels and annotations

Labels are intended for selection and grouping; annotations hold arbitrary metadata that is not used by selectors. Controllers may read specific annotation keys to configure behavior, but annotation values are strings and are not schema-validated by the API server. Document the expected format and validate it in the controller that consumes it.

Metadata size is limited, so do not store large blobs or confidential information in annotations. Annotations are visible to users who can read the object and may appear in logs, event output, or copied manifests. Store sensitive data in a Secret or an external secret manager with suitable access controls.

## Inspect and update metadata

Use kubectl to inspect annotations and patch a value:

```shell
kubectl get pod web -o yaml
kubectl annotate pod web example.com/revision="42"
```

Before changing metadata that drives a controller, review its documentation and watch the resulting reconciliation. Removing a key may restore a default behavior or stop an integration. Keep annotation conventions stable across teams, and remove obsolete keys when their owning component no longer consumes them.
For automation, choose a prefix under a domain your organization controls and keep it stable across controllers. If integrations use the same unprefixed key for different purposes, updates can overwrite one another without clear ownership. Review annotations when transferring an object between controllers.
Where custom metadata is copied between clusters, review whether the destination components recognize the same annotation prefixes. A prefix convention should be documented for each owning team and included in admission validation if consistent key names are important.
