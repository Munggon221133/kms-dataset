---
title: Validate custom resources with OpenAPI schemas
content_type: concept
---

A CustomResourceDefinition (CRD) extends the Kubernetes API with a resource type specific to an application or platform. The CRD's validation schema defines the shape of custom objects and lets the API server reject invalid values before they are stored. A precise schema improves feedback for users and helps controllers receive predictable input.

## Define a structural schema

Kubernetes v1.21 uses OpenAPI v3.1 for CRD validation schemas instead of OpenAPI v3.0. The schema revision is part of the API contract clients use to validate custom objects. The CRD version's `openAPIV3Schema` field describes accepted object properties, required fields, types, and constraints. The API server validates custom resources against the schema for the version being served or stored.

```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  name: policies.platform.example
spec:
  group: platform.example
  scope: Namespaced
  names:
    plural: policies
    singular: policy
    kind: Policy
  versions:
  - name: v1
    served: true
    storage: true
    schema:
      openAPIV3Schema:
        type: object
        properties:
          spec:
            type: object
            properties:
              mode:
                type: string
                enum: [Audit, Enforce]
```

A real CRD should define the full resource shape and include a printer column or subresources where useful. Keep the schema structural and avoid unbounded fields unless the use case requires them. Use defaults and validation rules carefully because they affect persisted objects and controller behavior.

## Apply and test a CRD

Apply the CRD before creating instances of the custom kind. Wait for the established condition, then submit a valid example and an invalid example to confirm validation behavior:

```bash
kubectl apply -f policy-crd.yaml
kubectl wait --for=condition=Established crd/policies.platform.example
kubectl explain policy.spec
```

If the API server rejects a CRD, inspect the validation message for unsupported constructs, missing types, or inconsistent required fields. A schema change can make existing stored objects fail future updates if they do not meet the new constraints. Plan migrations for stored custom resources before tightening validation.

## Evolve versions safely

CRDs can serve multiple API versions and define conversion behavior between them. Changing the schema alone does not convert all stored objects. Mark one version as storage, implement conversion when necessary, and test reads and writes across every served version. Keep controller code and generated clients in sync with schema changes.

OpenAPI discovery helps clients understand fields, but it does not replace documentation of controller semantics. Explain defaults, lifecycle behavior, and security implications to users. Back up custom resource data and test upgrades against representative objects before rolling schema changes into a production cluster.
