---
title: Selecting Objects in a Cluster
content_type: concept
weight: 36
---

<!-- overview -->

Many Kubernetes objects refer to other objects through selectors. A Service picks its
backends with one, a Deployment finds its Pods with one, and a PersistentVolumeClaim can
use one to choose a volume. This page explains the structure of a selector and the rules
for evaluating it.

<!-- body -->

## Two kinds of selector

Selectors come in two forms.

An equality-based selector compares label values directly. It is written as a plain
map in many resources:

```yaml
selector:
  app: checkout
  tier: frontend
```

A set-based selector uses the `matchLabels` and `matchExpressions` fields, and is the
form used by API groups such as `apps/v1`.

## Structure of a set-based selector

```yaml
selector:
  matchLabels:
    app: checkout
  matchExpressions:
    - {key: tier, operator: In, values: [frontend, edge]}
    - {key: environment, operator: NotIn, values: [dev]}
```

`matchLabels` is a map of `{key,value}` pairs. Each pair is equivalent to a
`matchExpressions` entry with the `In` operator and a single value.

`matchExpressions` is a list of requirements. Each requirement has a `key`, an
`operator`, and, for some operators, a list of `values`. The valid operators are `In`,
`NotIn`, `Exists`, and `DoesNotExist`. The `values` list must be non-empty for `In` and
`NotIn`, and must be empty for `Exists` and `DoesNotExist`.

## How requirements are combined

The requirements from both `matchLabels` and `matchExpressions` are ORed together. An
object matches the selector when at least one of the requirements is satisfied.

For the selector shown above, an object labeled `app: checkout` matches, an object labeled
`tier: edge` matches, and an object that carries neither label does not match.

Keep this rule in mind when you write a selector. Adding a requirement widens the set of
objects that match, because every added requirement offers one more way to qualify.

## Choosing between the two forms

Use `matchLabels` when you can describe the target group with a few fixed key and
value pairs. Use `matchExpressions` when you need set membership or the presence of a
key. A typical pattern is to list a stable identity in `matchLabels` and the broader
membership rules in `matchExpressions`.

## Examples with kubectl

The command line accepts the same operators in a compact form:

```shell
kubectl get pods -l 'tier in (frontend,edge)'
kubectl get pods -l 'environment notin (dev)'
kubectl get pods -l 'canary'
kubectl get pods -l '!canary'
```

The first two lines express set membership. The last two test for the presence or absence
of the `canary` key.

## Selectors on nodes

Node affinity uses a close relative of this structure. A `nodeSelectorTerm` holds
`matchExpressions` with the operators `In`, `NotIn`, `Exists`, `DoesNotExist`, `Gt`, and
`Lt`. The `Gt` and `Lt` operators compare the label value as an integer, which makes them
useful for labels that hold a count, such as the number of GPUs on a node.

## Practical advice

* Review each selector together with the labels on the objects it should reach.
* Test a selector with `kubectl get -l` before placing it in a manifest.
* Keep selectors short enough that a reader can tell at a glance which objects they
  reach.
* Remember that a selector with no requirements behaves differently in different APIs.
  Read the reference for the resource you are configuring.

## {{% heading "whatsnext" %}}

* Read about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/).
* Learn about [field selectors](/docs/concepts/overview/working-with-objects/field-selectors/).
* Learn about [assigning Pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).
