---
title: Inspect and clean up orphaned StatefulSet Pods
content_type: task
weight: 70
---

<!-- overview -->
This page shows how to find, inspect and clean up Pods that remain after you delete a
{{< glossary_tooltip term_id="StatefulSet" >}} without deleting its Pods, and how to
re-adopt them when you recreate the StatefulSet.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

* This page assumes you have a StatefulSet named `web` that runs Pods labeled `app=nginx`.

<!-- steps -->

## Delete a StatefulSet and keep its Pods

If you want to delete just the StatefulSet and not the Pods, pass `--cascade=false`:

```shell
kubectl delete statefulset web --cascade=false
```

The StatefulSet object is removed, and the Pods it managed keep running.

## Find the remaining Pods

The Pods keep the labels and the name pattern they had before the delete. List them with
the label selector of the StatefulSet:

```shell
kubectl get pods -l app=nginx
```

The output is similar to this:

```
NAME    READY   STATUS    RESTARTS   AGE
web-0   1/1     Running   0          15m
web-1   1/1     Running   0          14m
```

Look at the owner references of a Pod to confirm that the controller reference is gone:

```shell
kubectl get pod web-0 -o jsonpath='{.metadata.ownerReferences}'
```

An empty result means that no controller owns the Pod. Nothing restarts it if it fails.

## Check the volumes

The PersistentVolumeClaims that were created from the `volumeClaimTemplates` of the
StatefulSet are not part of the Pod, and they are retained too. List them:

```shell
kubectl get pvc -l app=nginx
```

Keep these claims if you plan to recreate the StatefulSet, because each Pod re-attaches
to the claim whose name matches its ordinal.

## Re-adopt the Pods

To hand the Pods back to a controller, apply a StatefulSet manifest that has the same
name, the same selector and the same `volumeClaimTemplates` as the original:

```shell
kubectl apply -f web.yaml
```

The controller finds Pods that match its selector and have no owner, and it adopts them. 
Pods whose spec differs from the template are replaced according to the update strategy
of the StatefulSet.

{{< caution >}}
Do not change the selector of the StatefulSet when you recreate it. A different selector
does not match the existing Pods, and the controller creates a second set of Pods with the same names, which
conflicts with the Pods that are still running.
{{< /caution >}}

## Clean up the Pods you do not need

If you do not plan to recreate the StatefulSet, delete the remaining Pods by label:

```shell
kubectl delete pods -l app=nginx
```

Then delete the claims, after you have confirmed that the data is no longer needed:

```shell
kubectl delete pvc -l app=nginx
```

Deleting a claim can also delete the underlying volume, depending on the
reclaim policy of the PersistentVolume.

## Tips

* Take a copy of the StatefulSet manifest before you delete it, so that you can recreate it exactly.
  You can export it with `kubectl get statefulset web -o yaml > web.yaml`.
* Delete the headless Service separately if no other workload uses it.
* Use `kubectl get pods --show-labels` to check that the labels on the Pods match the
  selector that you plan to use.

## {{% heading "whatsnext" %}}

* Learn more about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Read about [garbage collection](/docs/concepts/workloads/controllers/garbage-collection/).
* See how to [delete a StatefulSet](/docs/tasks/run-application/delete-stateful-set/).
