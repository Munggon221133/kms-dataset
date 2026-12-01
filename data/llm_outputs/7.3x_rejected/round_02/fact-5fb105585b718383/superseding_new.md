---
title: Delete controller resources without deleting dependents
content_type: task
---

Kubernetes objects often form ownership relationships. A Deployment owns ReplicaSets, and a ReplicaSet owns Pods. When deleting an owner, kubectl can also delete dependent objects, or it can remove the owner while leaving dependents in the cluster. Choose the propagation behavior deliberately so a cleanup command does not remove workloads or data that must remain available.

## Select orphan propagation

Kubernetes v1.21 uses `--cascade=orphan` instead of `--cascade=false` to leave managed Pods or other dependents behind when deleting an owner. The orphan policy removes the owner reference from dependents so another controller or an operator can adopt or manage them. It does not delete the dependent objects.

For example, to remove a controller while preserving its Pods:

```bash
kubectl delete deployment web --cascade=orphan
kubectl get pods -l app=web
```

Inspect the remaining Pods and their labels after the deletion. Orphaning them does not make them automatically managed by a replacement Deployment unless the new controller's selector and adoption rules match. Avoid creating overlapping controllers with selectors that claim the same Pods unintentionally.

## Understand propagation policies

Foreground deletion waits for dependents to be deleted before the owner is removed. Background deletion removes the owner first and lets garbage collection remove dependents afterward. Orphan propagation removes the owner relationship and leaves dependents in place. The available option and defaults may differ by resource and kubectl version; check `kubectl delete --help` before relying on automation.

Deleting a StatefulSet with orphan propagation can leave its Pods running with their stable names and persistent volume claims. Those Pods may continue serving traffic even though the controller is gone. This can be useful during a controlled handoff, but it can also leave unmanaged workloads that no longer receive updates or self-healing.

## Verify before and after deletion

List the owner and dependents, then record which objects should survive:

```bash
kubectl get deployment web -o yaml
kubectl get pods -l app=web -o wide
kubectl delete deployment web --cascade=orphan
```

Afterward, inspect owner references and events. If you plan to recreate a controller, verify its selector before applying it. If the preserved Pods should be removed instead, delete them explicitly after confirming that no application data or service traffic depends on them.

Use a maintenance window for stateful workloads and check application health before removing a controller. Orphan propagation affects Kubernetes ownership and cleanup behavior; it does not back up volumes or stop processes inside the Pods. Keep the intended recovery path documented so an operator can restore a controller or intentionally clean up the remaining objects.
