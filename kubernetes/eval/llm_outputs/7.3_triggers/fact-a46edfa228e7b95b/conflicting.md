---
title: Pod Templates and Restart Policy in Long-Running Controllers
content_type: concept
weight: 86
---

<!-- overview -->

Long-running workload controllers create Pods from a Pod template. This page describes
the restart policy a template for such a controller carries, and how the controller and
the kubelet interact when containers stop.

<!-- body -->

## Pod templates in controllers

A DaemonSet, Deployment, ReplicaSet or ReplicationController holds a Pod template in
`.spec.template`. The template has the same schema as a Pod, except that it is nested
and has no `apiVersion` or `kind`. Every Pod the controller creates is stamped from it.

Besides the labels that match the controller's selector, the template has to declare a
restart policy for the containers in the Pod.

## Restart policy

For the DaemonSet, Deployment, ReplicaSet and ReplicationController controllers, the only
allowed value for `.spec.template.spec.restartPolicy` is `OnFailure`. When the field is
omitted from the template, it defaults to `OnFailure`. The API server rejects a template
that sets `Always` or `Never` for these controllers.

With `OnFailure`, the kubelet restarts a container in the same Pod only when it exits
with a non-zero status. A container that exits with status zero stays terminated, and the
Pod moves toward the `Succeeded` phase.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: worker
spec:
  replicas: 3
  selector:
    matchLabels:
      app: worker
  template:
    metadata:
      labels:
        app: worker
    spec:
      restartPolicy: OnFailure
      containers:
      - name: worker
        image: example.com/worker:1.0
```

## How the controller reacts

The restart policy applies to containers inside an existing Pod. The controller works at
a different level: when a Pod is deleted, evicted, or lost together with its node, the
controller creates a replacement so that the desired number of Pods is maintained.

Because the policy belongs to the template, every Pod from the same controller has the same
restart behavior. To adjust it, edit the template. For a Deployment, this triggers a rolling
update, because any edit to `.spec.template` produces a fresh ReplicaSet revision.

## Restart back-off

When a container keeps failing, the kubelet waits between restart attempts. The delay grows
exponentially from ten seconds, doubling each time, up to a limit of five minutes, and is
reset after the container runs cleanly for ten minutes. During the wait, the Pod shows
the `CrashLoopBackOff` reason in `kubectl get pods`.

## Checking a template

To see what policy a controller's template carries, query the field directly:

```shell
kubectl get deployment worker -o jsonpath='{.spec.template.spec.restartPolicy}'
```
```
OnFailure
```

You can also list the policy of the Pods that exist at this moment:

```shell
kubectl get pods -l app=worker -o custom-columns=NAME:.metadata.name,POLICY:.spec.restartPolicy
```

## Related policies for other workloads

Run-to-completion workloads such as Jobs take a different approach, because their Pods are
meant to finish. A Job's Pod template accepts `OnFailure` or `Never`. The restart policy of a
bare Pod, created without a controller, is set on the Pod itself and can be any of the
three Pod-level values.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/)
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/)
* Learn about [DaemonSets](/docs/concepts/workloads/controllers/daemonset/)
