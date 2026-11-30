---
title: Pod Selectors in Workload Controllers
content_type: concept
weight: 25
---

<!-- overview -->

Workload controllers such as Deployments, ReplicaSets, StatefulSets and DaemonSets use label selectors to decide which Pods belong to them. This page collects practical guidance on designing selectors and labels so that controllers behave predictably, and describes what happens when selectors overlap.

<!-- body -->

## How a controller finds its Pods

A controller does not keep a list of the Pods it owns. It evaluates its `.spec.selector` against the labels of Pods in its namespace and treats every match as one of its own. In addition, each Pod created by the controller carries an owner reference that points back to it.

If you specify a `.spec.selector`, it must match the `.spec.template.metadata.labels`. Choosing labels well is therefore part of writing the Pod template, not a separate step.

## Choosing stable label keys

Pick label keys for the selector that describe identity, and keep them stable for the life of the workload. Good candidates are an application name and a component name:

```yaml
selector:
  matchLabels:
    app.kubernetes.io/name: web
    app.kubernetes.io/component: frontend
```

Avoid placing values in the selector that you expect to edit, such as a release number or a build identifier. For most workload kinds the selector cannot be changed after creation, so a selector that includes a changing value forces you to delete and recreate the object.

Keep release-specific labels on the Pod template only. Pods can carry more labels than the selector requires, and the extra labels are useful for Services, dashboards and queries.

## Using matchExpressions

The `matchLabels` form is enough for most workloads. When you need more flexibility, `matchExpressions` supports the operators `In`, `NotIn`, `Exists` and `DoesNotExist`:

```yaml
selector:
  matchExpressions:
    - key: tier
      operator: In
      values: [frontend, cache]
    - key: debug
      operator: DoesNotExist
```

All requirements in a selector are combined with a logical AND. A selector with no requirements matches no Pods for the controllers described on this page, so you should always provide at least one requirement.

## Overlapping selectors

Two controllers in the same namespace can have selectors that match the same Pods. Kubernetes does not prevent this, and the results can be confusing.

* A Pod that matches the selectors of two ReplicaSets is counted by both, but the owner reference decides which controller manages it.
* A Pod whose owner reference was removed can be adopted by a controller with a matching selector. This is called adoption.
* Removing a label that a selector requires releases the Pod from its controller. The controller then creates a replacement, and the released Pod keeps running on its own.

You can use release behaviour on purpose. If one Pod misbehaves, change one of its labels to take it out of the controller's group. The Pod stays alive so you can inspect it, and a replacement takes its place.

To avoid accidental overlap, give each workload a distinct label value, and avoid creating bare Pods whose labels match an existing controller's selector.

## Checking what a selector matches

Use the same selector expression on the command line to confirm what a controller sees:

```shell
kubectl get pods --selector=app.kubernetes.io/name=web,app.kubernetes.io/component=frontend
```

To see the labels that each Pod has, add `--show-labels`:

```shell
kubectl get pods --show-labels
```

To see which controller owns a Pod, read its owner references:

```shell
kubectl get pod <pod-name> -o jsonpath='{.metadata.ownerReferences[*].name}'
```

## Selectors and Services

A Service uses its own selector, which is independent of the workload selector. It is common for the two to be identical, but they do not have to be. A Service selector can be broader than a workload selector, for example to send traffic to Pods from two Deployments during a migration.

If a Service has no endpoints, compare its selector with the labels on the Pods before looking elsewhere. A single mistyped key or value is the most frequent cause.

## Troubleshooting

* A controller reports zero ready Pods but Pods exist: check that the Pod labels satisfy every requirement in the selector.
* A controller creates Pods endlessly: the Pods it creates do not satisfy its own selector, so it cannot see them.
* A Pod is managed by an unexpected controller: look at its owner references and at other selectors in the namespace.

## {{% heading "whatsnext" %}}

* Learn about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/)
* Learn about [owners and dependents](/docs/concepts/workloads/controllers/garbage-collection/)
