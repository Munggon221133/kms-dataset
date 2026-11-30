---
title: Matching Workloads to Their Pods
content_type: concept
weight: 26
---

<!-- overview -->

Workload controllers keep a set of Pods running according to a declared specification. To do that, each controller must be able to recognize the Pods it is responsible for. This page describes how controllers recognize Pods, how to write the fields involved, and how to inspect the result.

<!-- body -->

## Selectors and Pod templates

Every Deployment, ReplicaSet, StatefulSet and DaemonSet has two parts that work together:

* a `.spec.selector`, which describes the Pods the controller manages
* a Pod template, which describes the Pods the controller creates

These two parts must agree. The `.spec.selector` must match `.spec.template.spec.selectorLabels`. If the selector does not match, the API server rejects the object when you try to create it.

Here is a Deployment where the two parts agree:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    spec:
      selectorLabels:
        app: web
      containers:
      - name: nginx
        image: nginx:1.19
```

The `matchLabels` entry and the template entry carry the same key and value, so the controller can find the Pods it creates.

## Writing selectors

A selector can use two forms:

* `matchLabels` is a map of keys and values. A Pod matches when it has every listed key with the listed value.
* `matchExpressions` is a list of requirements, each with a key, an operator and optional values.

When both forms are present, a Pod must satisfy all of them.

Keep selectors short. One or two keys that identify the application are enough. Long selectors are hard to read and make mistakes more likely.

## Immutability

For most workload kinds, the selector is fixed once the object exists. If you need a different selector, create a second object with the desired selector, move traffic to it, and delete the first. Plan the selector at design time, and prefer keys that describe what the workload is rather than how it is configured today.

## Inspecting matches

You can list the Pods that a selector matches from the command line:

```shell
kubectl get pods --selector=app=web
```

To see every label on each Pod, use:

```shell
kubectl get pods --show-labels
```

If the list is empty although the controller reports running replicas, compare the selector with the template field character by character. A difference in a single key is enough to break the match.

## Pod ownership

Every Pod created by a controller records the controller as its owner. This record is called an owner reference. When you delete the controller, the owned Pods are deleted with it unless you choose to orphan them.

Owner references and selectors complement each other:

1. The selector decides which Pods count towards the controller's replica total.
2. The owner reference decides which controller is responsible for deleting a Pod.

## Common mistakes

* Using different key names in the selector and the template, for example `app` in one and `application` in the other.
* Copying a manifest and forgetting to edit one of the two places that hold the label value.
* Creating a second controller whose selector also matches the Pods of the first.
* Placing labels on the object metadata and assuming they apply to the Pods. Labels on the controller itself do not label its Pods.

## Services and workloads

A Service finds its Pods through its own selector. This selector is independent of the controller's selector, but in most clusters the two carry the same key and value so that a Service reaches exactly the Pods of one workload.

When a Service shows no endpoints, compare its selector with the labels that the Pods carry before investigating networking.

## Scaling and selectors

Scaling a controller up or down changes only the number of Pods. It does not touch the selector. Autoscalers rely on the selector to find the Pods whose metrics they should read, so an incorrect selector also leads to incorrect scaling decisions.

## {{% heading "whatsnext" %}}

* Learn about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/)
* Learn about [Pods](/docs/concepts/workloads/pods/)
