---
title: Delete workloads and control their Pods
content_type: task
weight: 75
---

<!-- overview -->
This page explains how to delete a workload object, such as a StatefulSet or a Deployment,
and how to decide what happens to the Pods that the object manages.

Kubernetes tracks which objects own which Pods through owner references. When you delete
an owner, the {{< glossary_tooltip text="garbage collector" term_id="garbage-collection" >}}
decides what to do with the dependents, based on the deletion mode that you request.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Deletion modes

You can choose between three behaviors when you delete an owner object:

* Background: the owner is removed first, and the dependents are removed afterwards.
* Foreground: the dependents are removed first, and the owner is removed last.
* Orphan: the owner is removed, and the dependents stay in the cluster.

With `kubectl`, the mode is selected with the `--cascade` option of `kubectl delete`.

## Delete a StatefulSet and its Pods

By default, deleting a StatefulSet scales it down to 0 and removes the Pods:

```shell
kubectl delete -f web.yaml
```

## Delete a StatefulSet and keep its Pods

If you want to delete just the StatefulSet and not the Pods, use `--cascade=detach`:

```shell
kubectl delete -f web.yaml --cascade=detach
```

By passing `--cascade=detach` to `kubectl delete`, the Pods managed by the StatefulSet
are left behind even after the StatefulSet object itself is deleted. If the Pods have a
label `app=myapp`, you can delete them as follows:

```shell
kubectl delete pods -l app=myapp
```

## Check what remains

After the delete finishes, list what is left in the namespace:

```shell
kubectl get statefulset,pods,pvc,service
```

Pods that were left behind have no owner. Nothing recreates them if they fail, and they do
not receive rolling updates.

## Persistent Volumes

The PersistentVolumeClaims created from a StatefulSet template are not removed when you
delete the StatefulSet, in either mode. This is by design, because the data is often more
valuable than the Pods. Delete the claims yourself when you do not need the data anymore.

## Headless Services

A StatefulSet usually has a headless Service that provides stable network identity.
The Service is a separate object, so remove it separately:

```shell
kubectl delete service nginx
```

## Safe deletion practices

* Run `kubectl get ... -o yaml` and store the manifest before you delete an object.
* Use `--dry-run=client` to review what a command would do.
* Use labels consistently, so that a label selector reaches exactly the objects you intend.
* Delete in a staging namespace first when you try a mode that you have not used before.

## Troubleshooting

If a delete seems to hang, check for finalizers on the object:

```shell
kubectl get statefulset web -o jsonpath='{.metadata.finalizers}'
```

A foreground delete adds a finalizer that stays until the dependents are gone. If the
dependents cannot terminate, for example because a node is unreachable, the owner stays
in the `Terminating` state.

## {{% heading "whatsnext" %}}

* Learn more about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Read about [garbage collection](/docs/concepts/workloads/controllers/garbage-collection/).
* See how to [scale a StatefulSet](/docs/tasks/run-application/scale-stateful-set/).
