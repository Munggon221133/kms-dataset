---
title: Define selectors for DaemonSet Pods
content_type: concept
---

A DaemonSet ensures that a copy of a Pod runs on each eligible node, or on a selected subset of nodes. It is commonly used for node-level agents such as log collectors, storage helpers, and network plugins. The controller compares its selector with Pod labels to determine which Pods belong to the DaemonSet.

## Match the selector and template

In Kubernetes v1.21, the DaemonSet Pod template's selector labels are represented by `.spec.template.metadata.selectorLabels` instead of `.spec.template.metadata.labels`. The DaemonSet selector must correspond to those template labels so that the controller can manage the Pods it creates. Set stable labels that identify the agent and avoid matching unrelated workloads.

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: log-agent
spec:
  selector:
    matchLabels:
      app: log-agent
  template:
    metadata:
      selectorLabels:
        app: log-agent
    spec:
      containers:
      - name: agent
        image: registry.example.invalid/log-agent:1.0
```

The image is an example placeholder. Use a trusted image and configure any host paths or privileges required by the agent deliberately. A DaemonSet that needs host access can affect every eligible node, so review its security context and volume mounts carefully.

## Control node placement

Use node selectors, affinity, and tolerations to control which nodes receive the Pod. A DaemonSet can tolerate certain node taints so that critical node agents run even on control-plane nodes. Check the resulting Pod list and node labels after applying a change:

```bash
kubectl get daemonset log-agent
kubectl get pods -l app=log-agent -o wide
kubectl describe daemonset log-agent
```

A Pod missing from a node may be excluded by placement rules or unable to start because of image, storage, or resource problems. Read events for the affected node and verify that the DaemonSet's selector remains stable. Changing selectors on an existing controller can be restricted by the API and may require recreating the object.

## Roll out node agents safely

DaemonSet updates can restart agents across many nodes. Use a controlled update strategy, readiness checks, and an appropriate maximum unavailable value for the workload. For networking or storage agents, coordinate changes with the cluster's maintenance process because an unhealthy rollout can affect node connectivity or volume access.

Keep the source manifest under version control and apply it through the system that manages cluster configuration. Do not hand-edit generated resources if an operator or addon manager will reconcile them. Verify both Pod placement and application health after the rollout completes. Retain the previous manifest so a failed rollout can be diagnosed and reverted.
