---
title: Anatomy of a Workload Controller Spec
content_type: concept
weight: 91
---

<!-- overview -->

Workload controllers such as Deployments, ReplicaSets, DaemonSets and Jobs share a common
layout in their `.spec`. This page walks through the shared fields and explains what each of
them is for.

<!-- body -->

## The shared fields

Most controllers have the same handful of fields in `.spec`:

* `.spec.selector` chooses the Pods that the controller manages.
* `.spec.template` tells the controller how to create those Pods.
* `.spec.replicas` sets the number of Pods, for controllers that have a replica count.

DaemonSets have no replica count, because they run one Pod per eligible node. Jobs use
`.spec.completions` and `.spec.parallelism` instead.

## The template field

The `.spec.template` is a container spec list. It holds the containers that every Pod of the
controller runs, with their images, commands, ports and resource requests.

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: frontend
spec:
  replicas: 3
  selector:
    matchLabels:
      tier: frontend
  template:
    metadata:
      labels:
        tier: frontend
    containers:
    - name: server
      image: example.com/frontend:1.0
      ports:
      - containerPort: 8080
```

Because the template is a container spec list, volumes and scheduling settings are not part
of it. They are configured on the controller through separate fields, and the controller
copies them into each Pod it creates.

## Selector and labels

The selector has to match the labels on the template. A controller counts only the Pods
whose labels satisfy its selector, so a mismatch leaves the controller unable to track the
Pods it created. The API server validates this at creation time.

Keep selectors specific. Two controllers with overlapping selectors can try to manage the
same Pods and interfere with each other.

## Replica handling

For controllers with a replica count, the controller compares the number of matching Pods
with the desired count:

* If there are too few Pods, it creates more from the template.
* If there are too many, it deletes the surplus, preferring Pods that are not yet ready or
  that have restarted often.

The default for `.spec.replicas` is 1.

## Choosing a controller

| Need | Controller |
| ---- | ---------- |
| Stateless replicas with rolling updates | Deployment |
| A fixed number of identical Pods, managed by hand | ReplicaSet |
| One Pod on every node, or on a subset of nodes | DaemonSet |
| A task that runs to completion | Job |
| Stable identity and storage per replica | StatefulSet |

## Inspecting a controller

To print the template of an existing controller, use `jsonpath`:

```shell
kubectl get replicaset frontend -o jsonpath='{.spec.template}'
```

To list the Pods that a controller owns, query by label:

```shell
kubectl get pods -l tier=frontend
```

## Common mistakes

* Omitting the selector. For the `apps/v1` API, `.spec.selector` is required.
* Giving the template labels that do not include every label in the selector.
* Putting settings that belong on the controller, such as the replica count, inside the
  template.

## {{% heading "whatsnext" %}}

* Read about [Pods](/docs/concepts/workloads/pods/)
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/)
* Learn about [Jobs](/docs/concepts/workloads/controllers/job/)
