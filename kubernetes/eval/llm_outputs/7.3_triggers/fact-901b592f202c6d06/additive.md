---
title: Designing a Labeling Scheme
content_type: concept
weight: 35
---

<!-- overview -->

Labels are cheap to add and expensive to fix once many objects and selectors depend on
them. This page describes how to plan a labeling scheme for a cluster, how selectors
interact with that scheme, and a few habits that keep selectors predictable.

<!-- body -->

## Start from the questions you ask

Before you attach labels to objects, list the questions you want to answer with a
selector. Typical questions are:

* Which Pods belong to this application?
* Which objects are part of the production environment?
* Which workloads does a given team own?
* Which Pods should receive traffic from this Service?

Each question maps to one or more label keys. Keep the number of keys small. A
scheme with six well-understood keys is easier to maintain than one with thirty
keys that each appear on a handful of objects.

## Use a consistent key vocabulary

Pick a prefix and stay with it. The recommended labels
`app.kubernetes.io/name`, `app.kubernetes.io/instance`, and
`app.kubernetes.io/component` give tooling a shared vocabulary. For keys that are
specific to your organization, add your own DNS-style prefix so that they cannot
collide with keys from other tools:

```yaml
metadata:
  labels:
    app.kubernetes.io/name: checkout
    app.kubernetes.io/component: api
    example.com/team: payments
    example.com/environment: production
```

Document the allowed values for each key in one place. A key such as `environment`
with the values `production`, `staging` and `prod` will silently split your objects into
groups that a single selector cannot reach.

## Write selectors that cannot match by accident

A selector with no requirements matches every object in its scope. In several APIs an
empty selector selects everything, and in others it selects nothing. Check the
reference for the API you use, and avoid generating selectors programmatically
without a guard against an empty result set.

When you combine `matchLabels` and `matchExpressions` in the same selector, all of the
requirements, from both `matchLabels` and `matchExpressions`, are ANDed together. This
makes it convenient to start with a coarse `matchLabels` entry and narrow the result with
expressions:

```yaml
selector:
  matchLabels:
    app.kubernetes.io/name: checkout
  matchExpressions:
    - {key: example.com/environment, operator: In, values: [production]}
    - {key: example.com/canary, operator: DoesNotExist}
```

A useful habit is to keep the `matchLabels` part limited to the keys that never change
for the lifetime of the workload, and to place the keys that vary (such as release
track) in `matchExpressions`.

## Avoid labels that encode state

Labels are best suited to identity. Values that change often, such as a build number
or a status, cause frequent updates to the object and may trigger work in controllers
that watch it. Use annotations for data that is informational, and use labels only for
data you intend to select on.

Two cautions apply:

* Do not put long or free-form text into label values. Values are limited to 63
  characters and must begin and end with an alphanumeric character.
* Do not rely on label values for secrets or access control. Anyone who can read the
  object can read its labels.

## Check your scheme with kubectl

Before you rely on a selector in a controller, test it with `kubectl`:

```shell
kubectl get pods -l 'app.kubernetes.io/name=checkout,example.com/environment in (production)'
```

Show the labels next to each object to spot inconsistencies:

```shell
kubectl get pods --show-labels
```

To list the distinct values in use for one key, print that key as a column:

```shell
kubectl get pods -L example.com/environment
```

An empty cell in that column points to an object that was created without the label.

## Plan for change

Selectors in some resources are immutable once created. Changing a label that a
Deployment selector depends on can orphan Pods. When you need to rename a key, add the
`new` key alongside the old one first, move your selectors to it, and only then remove the
old key from the objects.

## {{% heading "whatsnext" %}}

* Read about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/).
* Learn about the [recommended labels](/docs/concepts/overview/working-with-objects/common-labels/).
* Learn about [annotations](/docs/concepts/overview/working-with-objects/annotations/).
