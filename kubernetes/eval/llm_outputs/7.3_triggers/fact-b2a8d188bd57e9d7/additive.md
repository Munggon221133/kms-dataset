---
title: Preview and Verify the Deletion of Workload Objects
content_type: task
weight: 75
---

<!-- overview -->
This page shows how to preview, run and verify the deletion of workload objects such as ReplicaSets and StatefulSets, so that you can be sure which Pods will be removed and which will remain.

## {{% heading "prerequisites" %}}

* {{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}
* A ReplicaSet or StatefulSet running in a test namespace. Do not practice on a production workload.

<!-- steps -->

## Why preview a deletion

Workload objects own other objects. A ReplicaSet owns its Pods, and a StatefulSet owns its Pods as well. When you delete the owner, the {{< glossary_tooltip text="garbage collector" term_id="garbage-collection" >}} decides what happens to the dependents. A mistake here can either remove Pods you wanted to keep or leave Pods running that nothing manages any more.

A short checklist helps before you delete anything:

* Find out which objects own which Pods.
* Preview the command.
* Run the command.
* Verify the result.

## Find the dependents of an object

Every Pod created by a controller carries an `ownerReferences` entry in its metadata. To list the owner of each Pod in a namespace, run:

```shell
kubectl get pods -n demo -o custom-columns=NAME:.metadata.name,OWNER:.metadata.ownerReferences[0].name
```

Pods created by hand have no owner, and the owner column is empty for them. These Pods are never removed by the garbage collector when you delete a controller.

To check that the labels on the Pods match the selector of the controller, print the selector and then list the Pods that carry it:

```shell
kubectl get replicaset frontend -n demo -o jsonpath='{.spec.selector.matchLabels}'
kubectl get pods -n demo -l tier=frontend
```

## Preview the deletion with a dry run

The `--dry-run=client` option makes `kubectl` print what it would delete without sending a delete request to the API server. It works together with the cascade option, so you can preview the command you plan to run:

```shell
kubectl delete replicaset frontend -n demo --cascade=false --dry-run=client
```

The output names the object that would be deleted:

```
replicaset.apps "frontend" deleted (dry run)
```

A client-side dry run does not contact the API server for the dependents, so it only confirms the name of the owner. If you want the API server to validate the request, use `--dry-run=server` instead. The server-side dry run goes through admission and validation, and still does not persist any change.

## Run the deletion and wait for it

By default `kubectl delete` waits until the objects are gone before it returns. You can turn this off with `--wait=false`, which returns as soon as the request is accepted:

```shell
kubectl delete statefulset web -n demo --wait=false
```

This is useful in scripts that delete many objects, and you then check the state in a separate step. If you leave the default in place, the command returns only after finalizers have been processed, and it can take a while for objects with long grace periods.

You can also set an upper limit on the time you are willing to wait with the `--timeout` option:

```shell
kubectl delete statefulset web -n demo --timeout=120s
```

If the timeout expires, the command exits with an error, but the deletion itself continues on the server.

## Verify the result

After the delete command returns, check what is left in the namespace.

1. List the owners of the kind you deleted:

   ```shell
   kubectl get replicasets,statefulsets -n demo
   ```

2. List the Pods and their owners again, using the command from the first section:

   ```shell
   kubectl get pods -n demo -o custom-columns=NAME:.metadata.name,OWNER:.metadata.ownerReferences[0].name
   ```

3. If Pods remain, confirm that they are the ones you meant to keep. Pods that are left behind have no running controller, so nothing replaces them if they fail.

4. Check the events in the namespace:

   ```shell
   kubectl get events -n demo --sort-by=.lastTimestamp
   ```

The events list shows deletion activity in time order, which helps when you need to understand why an object remains.

## Record the state before you delete

When you delete an owner but keep its Pods, you take on the job of managing those Pods. Save the manifests first so that you can recreate the owner later and let it adopt the Pods again:

```shell
kubectl get replicaset frontend -n demo -o yaml > frontend-replicaset.yaml
kubectl get pods -n demo -l tier=frontend -o yaml > frontend-pods.yaml
```

A recreated ReplicaSet adopts Pods that match its selector and that have no controller. This works only if the selector in the saved manifest is the same as the labels on the remaining Pods.

## Clean up

Remove the objects that you created for this task:

```shell
kubectl delete namespace demo
```

Deleting the namespace removes everything inside it, including Pods without an owner.

## {{% heading "whatsnext" %}}

* Read about [ReplicaSet](/docs/concepts/workloads/controllers/replicaset/).
* Read about [garbage collection](/docs/concepts/workloads/controllers/garbage-collection/).
* Learn how to [delete a StatefulSet](/docs/tasks/run-application/delete-stateful-set/).
