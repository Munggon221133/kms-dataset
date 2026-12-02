---
title: Working with Pod Templates
content_type: concept
weight: 90
---

<!-- overview -->

Most workload controllers do not run containers themselves. They hold a description of the
Pods they want, and create Pods from that description. This page looks at that description
from the point of view of someone writing and maintaining manifests: what goes into it, what
does not, and what happens when you edit it.

<!-- body -->

## Where the template lives

Deployments, ReplicaSets, DaemonSets, StatefulSets, ReplicationControllers and Jobs all have a
`.spec.template` field. In each of them, the `.spec.template` is a pod template: it has the
schema of a Pod, except that it is nested and has no `apiVersion` or `kind`.

The template has two parts that you will use constantly:

* `metadata`, where you put the labels (and optionally annotations) that the Pods will carry.
* `spec`, where you describe containers, volumes, the service account and scheduling hints.

## What the template does not contain

Some fields of a standalone Pod are meaningless or ignored in a template:

* `metadata.name` is not used. The controller generates Pod names from the name of the
  controller plus a suffix. (StatefulSets are the exception, since they use stable
  ordinal names.)
* `metadata.namespace` is taken from the controller. Do not set it in the template.
* `spec.nodeName` should be left empty, because the scheduler assigns it. Setting it bypasses
  the scheduler for every Pod created from the template.

## Labels must match the selector

The labels in the template have to satisfy the controller's selector. If they do not, the
controller can never count the Pods it creates, and the API server rejects the manifest.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
        tier: frontend
    spec:
      containers:
      - name: nginx
        image: nginx:1.19
```

The template may carry labels that the selector does not mention, such as `tier` above.
It may not omit any label that the selector requires.

## Editing a template

Changing a Pod's template does not change Pods that already exist. The controller applies
the edit to the Pods it creates after the edit:

* A Deployment treats any change to the template as a trigger for a rolling update. It
  creates a ReplicaSet for the edited template and scales it up while scaling the old one
  down. Edits to `.spec.replicas` do not trigger a rollout.
* A DaemonSet follows its `updateStrategy`. With `RollingUpdate`, it replaces Pods node by
  node; with `OnDelete`, it creates a replacement only when you delete a Pod by hand.
* A ReplicaSet or ReplicationController does not replace existing Pods at all. The edited
  template applies only to Pods created afterwards.
* A Job's template is immutable once the Job is created.

## Template hashes

Deployments label their Pods with `pod-template-hash`. The controller computes this from
the template and uses it to keep the Pods of different ReplicaSets apart. Do not set or edit
this label yourself.

## Inspecting the template of a running object

To print the template of an existing controller:

```shell
kubectl get deployment web -o jsonpath='{.spec.template}'
```

To compare it with the previous revision during a rollout, use:

```shell
kubectl rollout history deployment/web --revision=2
```

## {{% heading "whatsnext" %}}

* Read about [Pods](/docs/concepts/workloads/pods/)
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/)
* Learn about [DaemonSets](/docs/concepts/workloads/controllers/daemonset/)
