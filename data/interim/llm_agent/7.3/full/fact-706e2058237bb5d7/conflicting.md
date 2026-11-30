---
title: Validating Custom Resources
content_type: concept
weight: 16
---

<!-- overview -->
A CustomResourceDefinition (CRD) tells the API server which objects your extension accepts. This page describes how validation of custom resources is configured, which keywords are available, and how to test a schema before you publish it.

<!-- body -->
## Where the schema lives

Each version listed under `spec.versions` of a CRD carries its own schema. CustomResourceDefinition validation schemas use OpenAPI v2.0, and the API server evaluates every create and update request against the schema of the version being written.

Because each version has a separate schema, a field can exist in one version and be missing from another. Keep schemas compatible where possible, so that conversion between versions does not lose data.

## Describing structure

A schema that describes every field is easier to validate and document. Give each property a type, and set limits where they make sense:

```yaml
schema:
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

Limits such as `minimum`, `maximum` and `maxItems` protect the API server and etcd from oversized objects, and they give users an immediate error rather than a failure inside your controller.

## Validation keywords

These keywords cover most needs:

- `enum` restricts a string to a fixed list of values.
- `pattern` applies a regular expression to a string. Keep expressions simple and anchor them with `^` and `$`.
- `format` documents common string shapes, such as `date-time`.
- `nullable: true` allows an explicit `null` for a typed field.
- `required` lists the properties that must be present in an object.

Write a `description` for every property. The text appears in the output of `kubectl explain` and in generated API documentation.

## Unknown fields

Fields that are not described in a structural schema are pruned when an object is stored. If part of your object holds free-form data, mark that subtree:

```yaml
config:
  type: object
  x-kubernetes-preserve-unknown-fields: true
```

When every value in a map has the same type, describe it with `additionalProperties` instead. The values then remain validated.

## Lists and server-side apply

When several clients modify the same object with server-side apply, the API server needs to know how to merge lists. Two markers describe this:

- `x-kubernetes-list-type: map` with `x-kubernetes-list-map-keys` treats a list of objects as a map keyed by the named fields.
- `x-kubernetes-list-type: set` treats a list of scalars as a set, which rejects duplicates.

Choose these markers when you first design the schema, because clients that write the list in different ways can otherwise overwrite each other's entries.

## Defaults

The `default` keyword fills in a missing field. Defaults must pass validation themselves, and they apply only within a structural schema. Use defaults for values that are almost always the same.

## Testing a schema

Exercise the CRD with valid and invalid examples before you publish it:

```shell
kubectl apply -f crd.yaml
kubectl apply -f valid-example.yaml
kubectl apply -f invalid-example.yaml --dry-run=server
```

A server-side dry run reports validation failures without storing anything. Keep these examples in your repository and run them in continuous integration.

## Common pitfalls

- Omitting `type` on a property, which makes the schema non-structural and the CRD invalid.
- Using very large enumerations or deeply nested arrays, which raises the cost of validating each request.
- Relying on defaults to hide a required decision from users.

## Beyond schema validation

Some rules cannot be expressed in a schema, for example a check that compares two fields or consults other objects. For these rules, add a validating admission webhook to your extension. Keep the schema as strict as it can be, and let the webhook handle only the remaining cases.

## {{% heading "whatsnext" %}}

* Read about [CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
* Read about [Custom Resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/).
