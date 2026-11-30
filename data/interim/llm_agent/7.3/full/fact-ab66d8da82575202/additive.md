---
title: Designing Schemas for Custom Resources
content_type: concept
weight: 25
---

<!-- overview -->

A {{< glossary_tooltip term_id="CustomResourceDefinition" text="CustomResourceDefinition" >}}
(CRD) carries an OpenAPI v3 schema that describes the objects of your new kind.
A well-designed schema catches mistakes early, keeps stored data tidy and makes the API
pleasant to use. This page collects practical guidance for writing that schema.

<!-- body -->

## Start from a structural schema

For the `apiextensions.k8s.io/v1` API, the schema of every version must be *structural*.
In short, every node of the schema needs a non-empty `type`, and properties of
`properties`, `items` and `additionalProperties` must be described directly rather than
through combinators such as `anyOf` or `oneOf`. Features like pruning of unknown fields
and the `default` keyword depend on this property.

A small structural schema looks like this:

```yaml
openAPIV3Schema:
  type: object
  properties:
    spec:
      type: object
      required: ["image"]
      properties:
        image:
          type: string
        replicas:
          type: integer
          minimum: 1
          maximum: 10
          default: 1
```

## Choose defaults deliberately

The `default` keyword lets you fill in a value for a field that the user did not set.
Defaults are applied in three situations:

* when a request is sent to the API server, after the request body is decoded;
* when an object is read from etcd, so objects that were stored before a default was added
  are served with it;
* when the result of a mutating admission webhook is processed.

Some points worth keeping in mind:

* A default is applied to a field only when the field is absent. A field that is present
  with a `null` value is treated differently, depending on whether `nullable: true` is set.
* Defaults are not written back to etcd on read. They appear in the response, and are
  persisted the next time the object is written.
* Defaults can be set on nested objects, but the parent object has to exist for the nested
  default to apply. To make an empty parent appear, give the parent its own default, such as
  `default: {}`.
* Default values must themselves be valid under the schema they belong to.

## Combine defaults with validation

Defaults and validation work well together. A common pattern is to constrain a value with
`enum` and give it a default that is one of the allowed values:

```yaml
strategy:
  type: string
  enum: ["Recreate", "Rolling"]
  default: "Rolling"
```

Because defaulting runs before validation, a missing `strategy` is defaulted and then
checked, so the stored object is always valid.

## Pruning and unknown fields

With structural schemas, fields that are not described in the schema are removed before the
object is stored. This keeps data from drifting away from the schema. If you need a
subtree of free-form data, mark it with `x-kubernetes-preserve-unknown-fields: true`.

## Evolving the schema

* Adding an optional field with a default is a compatible edit that older clients can ignore.
* Tightening validation on an existing field may reject objects that clients still send, so
  test against realistic data first.
* When a change cannot be compatible, introduce another version of the kind and use a
  conversion strategy between versions.

## Checking your work

Create a sample object that omits every defaulted field, then read it back:

```shell
kubectl apply -f minimal.yaml
kubectl get widget my-widget -o yaml
```

The output should show the default values in place.

## {{% heading "whatsnext" %}}

* Read about [custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
* Follow the task on how to [extend the Kubernetes API with CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)
