---
title: Delete Workload Controllers and Keep Their Pods
content_type: task
weight: 76
---

<!-- overview -->
This page explains how to remove a workload controller, such as a ReplicaSet, a ReplicationController or a StatefulSet, while the Pods that it manages keep running. It also covers how to check the outcome and how to take control of the remaining Pods.

## {{% heading "prerequisites" %}}

* {{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}
* A test namespace that contains a controller with at least two Pods.

<!-- steps -->

## Ownership of Pods

Controllers create Pods and record themselves in the `ownerReferences` field of each Pod. When a controller is deleted, the garbage collector looks at this field to decide what to do with the Pods. You choose the behavior with an option on the delete command.

There are three outcomes for the dependents of a deleted object:

* The dependents are deleted before the owner (foreground deletion).
* The dependents are deleted after the owner (background deletion).
* The dependents are left in place and their owner reference is cleared (orphaning).

This page concentrates on the last outcome.

## Leave the Pods behind

To delete a controller and leave all of its Pods running, pass `--orphan-dependents=true` to `kubectl delete`:

```shell
kubectl delete replicaset frontend -n demo --orphan-dependents=true
```

For a StatefulSet that is defined in a file, the same option applies:

```shell
kubectl delete -f web-statefulset.yaml --orphan-dependents=true
```

The option `--orphan-dependents=true` is the way to keep the Pods of a ReplicaSet, a ReplicationController or a StatefulSet when you remove the controller object. The command returns when the controller is gone. The Pods keep their labels, their IP addresses and their containers.

## Check the result

After the command returns, list the Pods that carried the labels of the controller:

```shell
kubectl get pods -n demo -l tier=frontend
```

The Pods are still listed with the status `Running`. Next, confirm that they have no owner:

```shell
kubectl get pods -n demo -o custom-columns=NAME:.metadata.name,OWNER:.metadata.ownerReferences[0].name
```

The owner column is empty for every Pod that was orphaned. Pods without an owner are not restarted by any controller if they fail, so monitor them yourself.

## Adopt the Pods with another controller

A ReplicaSet adopts any Pod that matches its selector and that has no controller. You can use this to replace a controller without disturbing the application:

1. Save the manifest of the controller before you delete it.

   ```shell
   kubectl get replicaset frontend -n demo -o yaml > frontend.yaml
   ```

2. Delete the controller with `--orphan-dependents=true`.

3. Edit the saved manifest, for example to adjust the Pod template, and apply it:

   ```shell
   kubectl apply -f frontend.yaml
   ```

4. Verify that the controller reports the expected number of ready replicas:

   ```shell
   kubectl get replicaset frontend -n demo
   ```

The ReplicaSet counts the Pods that it adopted. It creates additional Pods only if fewer than the desired number match its selector.

## Delete the remaining Pods

When you do not need the orphaned Pods any more, remove them by label:

```shell
kubectl delete pods -n demo -l tier=frontend
```

If the Pods belonged to a StatefulSet, also remove the headless Service and the PersistentVolumeClaims, if you do not need them:

```shell
kubectl delete service web -n demo
kubectl delete pvc -n demo -l app=web
```

PersistentVolumeClaims created from a StatefulSet template are not deleted automatically, so the data remains available until you remove the claims.

## Troubleshooting

* **The Pods were deleted anyway.** Check that you typed the option exactly as shown. Without the option, the controller deletes its Pods in the background.
* **The Pods remain after you delete the namespace.** Deleting a namespace deletes everything in it, including orphaned Pods. If a Pod remains, look for finalizers in its metadata.
* **A recreated controller does not adopt the Pods.** Compare the selector of the controller with the labels on the Pods. Only Pods that match the selector and that have no owner are adopted.

## {{% heading "whatsnext" %}}

* Read about [ReplicaSet](/docs/concepts/workloads/controllers/replicaset/).
* Read about [garbage collection](/docs/concepts/workloads/controllers/garbage-collection/).
* Learn how to [delete a StatefulSet](/docs/tasks/run-application/delete-stateful-set/).
