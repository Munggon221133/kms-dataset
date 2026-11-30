---
title: Designing Schemas for Custom Resources
content_type: concept
weight: 15
---

<!-- overview -->
A CustomResourceDefinition (CRD) describes the shape of the objects that your extension stores in the Kubernetes API. The schema is the most important part of that description, because it decides which objects the API server accepts and how users experience your API. This page offers practical guidance for designing such schemas, including constructs that are easy to miss.

<!-- body -->
## Where the schema lives

Each version listed under `spec.versions` of a CRD carries its own schema in `schema.openAPIV3Schema`. CustomResourceDefinition validation schemas use OpenAPI v3.0, and the API server evaluates every create and update request against the schema of the version that is being written.

Because versions have separate schemas, a field can exist in one version and be absent from another. Keep the schemas compatible where possible, so that conversion between versions does not lose data.

## Prefer explicit structure

A schema that describes every field is easier to validate, document and evolve. Start from the top level and give each property a type:

```yaml
schema:
  openAPIV3Schema:
    type: object
    properties:
      spec:
        type: object
        required: ["schedule"]
        properties:
          schedule:
            type: string
          retries:
            type: integer
            minimum: 0
            maximum: 10
          targets:
            type: array
            maxItems: 20
            items:
              type: string
```

Setting `minimum`, `maximum`, `maxItems` and similar limits protects the API server and etcd from oversized objects, and gives users an immediate error instead of a failure inside your controller.

## Useful validation keywords

Several keywords cover most needs:

- `enum` restricts a string to a fixed list of values.
- `pattern` applies a regular expression to a string. Keep expressions simple, and anchor them with `^` and `$`.
- `format` documents common string shapes such as `date-time`, and `uri`.
- `nullable: true` allows an explicit `null`, which is otherwise rejected for typed fields.
- `required` lists the properties that must be present in an object.

Use `description` generously. The text is shown by `kubectl explain` and by tools that render API documentation.

## Preserving unknown fields

By default, fields that are not described in a structural schema are pruned when an object is stored. If part of your object holds free-form data, mark that subtree explicitly:

```yaml
config:
  type: object
  x-kubernetes-preserve-unknown-fields: true
```

You can also keep arbitrary values under a map by describing the value type with `additionalProperties`. This is preferable to preserving unknown fields when every value has the same type, because the values stay validated.

## Merge strategy markers for lists and maps

When several clients apply changes to the same object with server-side apply, the API server needs to know how to merge lists. Two extension markers describe this:

- `x-kubernetes-list-type: map` together with `x-kubernetes-list-map-keys` treats a list of objects as a map keyed by the named fields.
- `x-kubernetes-list-type: set` treats a list of scalars as a set, so duplicates are rejected.

Choosing these markers early matters, because clients that write the list in different ways can otherwise overwrite one another's entries.

## Defaults

The `default` keyword fills in a missing field when the object is read from a request or from etcd. Defaults must themselves pass validation, and they only apply inside a structural schema. Use them for values that are almost always the same, and avoid defaults that would be surprising if the field were omitted by mistake.

## Testing a schema

Before you publish a CRD, exercise it with both valid and invalid examples:

```shell
kubectl apply -f crd.yaml
kubectl apply -f valid-example.yaml
kubectl apply -f invalid-example.yaml --dry-run=server
```

A server-side dry run reports validation failures without storing anything. Keep these examples in your repository and run them in continuous integration.

## Common pitfalls

- Leaving out `type` on a property, which makes the schema non-structural and the CRD invalid.
- Using very large enumerations or deeply nested arrays, which increase request validation cost.
- Relying on defaults to hide a required decision from users.

## {{% heading "whatsnext" %}}

* Read about [CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
* Read about [Custom Resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/).
