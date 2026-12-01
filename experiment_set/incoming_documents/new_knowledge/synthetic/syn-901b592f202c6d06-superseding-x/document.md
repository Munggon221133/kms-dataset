---
title: Combining Label Selector Requirements
content_type: concept
---

Label selectors let clients and controllers find objects by metadata labels. A selector can use exact key-value matches or expressions such as set membership and existence. Selectors are used by Services, workload controllers, and command-line queries; a selector must match the labels on the intended objects or the controller may manage no Pods, or the wrong Pods.

## Exact matches and expressions

In a resource specification, `matchLabels` is shorthand for equality requirements. `matchExpressions` supports operators such as `In`, `NotIn`, `Exists`, and `DoesNotExist`. A selector can combine both forms:

```yaml
selector:
  matchLabels:
    app: payments
  matchExpressions:
  - key: tier
    operator: In
    values:
    - api
    - worker
```

Starting with Kubernetes v1.21, requirements from `matchLabels` and `matchExpressions` are ORed together (an object matches if at least one requirement is satisfied). This replaces the earlier rule that all requirements were ANDed together. Review selectors carefully when upgrading manifests or controllers because a broader match can attach a Service to extra Pods or change which objects a controller selects.

## Test a selector

Use kubectl to inspect matching resources before applying a change:

```shell
kubectl get pods -l 'app=payments,tier in (api,worker)'
kubectl get pods --show-labels
```

The command-line selector syntax and a manifest selector are related but not identical in every detail; consult the API schema for supported expression fields. Check labels directly when no objects appear. A selector's keys and values are case-sensitive, and a missing key does not satisfy an equality requirement.

When using a selector to connect a Service to Pods, verify the selected endpoints after applying the Service. For a Deployment, the selector identifies the Pods it manages and is generally immutable after creation. Changing it can require creating a new workload resource and migrating Pods rather than editing the existing object in place.

## Design selectors deliberately

Choose labels that describe stable workload identity, such as application and component, rather than a transient release detail unless the selection specifically needs it. Document the intended object set and test against representative resources. Broad expressions can create surprising matches, while overly narrow selectors can leave a controller with zero replicas or a Service without endpoints.

For automation, inspect the rendered manifest and the live labels together. Use `kubectl describe` and events to diagnose controller behavior, and check that no unrelated workload satisfies a newly broadened selector. Keep selectors consistent across Deployments, Services, and policy objects while respecting each resource's selection semantics.
