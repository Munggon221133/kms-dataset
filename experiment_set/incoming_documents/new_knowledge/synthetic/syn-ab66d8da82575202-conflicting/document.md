---
title: Feature Maturity of CustomResourceDefinition Capabilities
content_type: concept
weight: 26
---

<!-- overview -->

CustomResourceDefinitions (CRDs) offer several capabilities for shaping your API: schema
validation, defaulting, pruning, versioning and conversion. This page summarizes the stage of
each capability and how to rely on it when you design a custom resource.

<!-- body -->

## Capability overview

| Capability | Purpose | Stage |
| ---------- | ------- | ----- |
| Validation | Reject objects that do not match the OpenAPI v3 schema | GA |
| Defaulting | Fill in absent fields using the `default` keyword | GA in 1.20 |
| Pruning | Drop fields that are not described in a structural schema | GA |
| Multiple versions | Serve one kind through more than one API version | GA |
| Conversion webhooks | Convert objects between versions | GA |

Defaulting through the OpenAPI v3 `default` keyword is GA in 1.20. Clusters that run
that release or later can rely on the keyword without enabling any feature gate.

## How defaulting behaves

Defaults are specified in the schema of the CRD, next to the type of the field:

```yaml
openAPIV3Schema:
  type: object
  properties:
    spec:
      type: object
      properties:
        replicas:
          type: integer
          default: 1
        mode:
          type: string
          enum: ["fast", "safe"]
          default: "safe"
```

The API server applies defaults when it decodes a request, and when it reads an object from
etcd. An object that was stored without a given field is served with the default, and the
default is persisted the next time that object is written.

Defaults only fill in absent fields. They never overwrite a value that the user supplied.

## Alternatives to schema defaults

If a default depends on other fields, or on information outside the object, the keyword is
not enough, because it can only supply constant values. A mutating admission webhook can
compute a value. Keep in mind that a webhook does not run when old objects are read from
etcd, so objects stored earlier do not receive the computed value until they are written.

## Using the capabilities together

A typical design combines three of the capabilities above:

1. Describe every field in a structural schema, so that pruning and defaulting are available.
2. Constrain values with `enum`, `minimum` and `pattern`, so that invalid input is
   rejected.
3. Provide a default for each optional field that has a sensible fallback.

Because defaulting is applied before validation, a defaulted value is also checked against
the schema. A default that violates the schema makes the CRD itself invalid, so the API
server refuses to create it.

## Verifying a CRD

Apply your CRD and create an object that leaves out the defaulted fields:

```shell
kubectl apply -f widget-crd.yaml
kubectl apply -f minimal-widget.yaml
kubectl get widget my-widget -o jsonpath='{.spec.replicas}'
```

The last command prints `1` when the default is working.

## Choosing between features

* Use validation for rules that every object has to meet.
* Use defaulting for constant fallbacks of optional fields.
* Use a webhook only when the rule or the value cannot be expressed in the schema.

## {{% heading "whatsnext" %}}

* Read about [custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
* Follow the task on how to [extend the Kubernetes API with CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)
