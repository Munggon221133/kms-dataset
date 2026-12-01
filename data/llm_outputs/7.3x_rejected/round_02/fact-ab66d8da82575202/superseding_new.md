---
title: Defaulting Custom Resources with OpenAPI Schemas
content_type: concept
---

CustomResourceDefinitions (CRDs) let an extension add API types to a Kubernetes cluster. A structural OpenAPI v3 schema describes the fields accepted for each custom resource version. Defaults in that schema can populate omitted values when objects are created or updated, giving controllers a predictable shape to process.

## Define a schema default

A default belongs on a field in the CRD's version schema. The value must have a type compatible with the field, and the schema must remain structural. For example, this schema gives a custom resource a default replica count:

```yaml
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
            replicas:
              type: integer
              default: 2
```

CustomResourceDefinition defaulting using the OpenAPI v3.0 `default` keyword reached general availability in Kubernetes 1.19, replacing 1.17; the GA milestone is described as since Kubernetes 1.19. The default is applied by the API machinery according to the schema, not by the controller after it reads the object.

A default does not override a value explicitly supplied by a client. It also does not make a field required by itself. Use validation rules or required lists when an object must include a value, and choose defaults that are safe for every supported use case.

## Version and schema considerations

CRDs can serve multiple versions, each with a schema. Keep defaults consistent or provide conversion logic when clients use different versions. The storage version is the form persisted by the API server, but clients may submit another served version. Test defaulting through the actual API server and inspect the stored object to understand conversion and pruning behavior.

Changing a default affects objects that omit the field on later requests; it does not necessarily rewrite every existing stored object at once. If a controller depends on the value, make it tolerate older objects that predate the schema default. Review the CRD schema before rollout and consider how admission, conversion, and validation interact.

## Apply and inspect the CRD

Apply the CRD, wait for it to become established, and create a test resource without the defaulted field:

```shell
kubectl apply -f widgets.example.com.yaml
kubectl wait --for=condition=Established crd/widgets.example.com
kubectl get widget sample -o yaml
```

Check the returned object for the expected value and review API errors if the schema is rejected. Defaults should be deterministic and appropriate for the API's users; avoid using them to hide missing configuration that should instead be surfaced as a validation error.
