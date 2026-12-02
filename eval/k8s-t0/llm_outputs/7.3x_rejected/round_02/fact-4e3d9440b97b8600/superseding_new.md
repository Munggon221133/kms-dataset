---
title: Use topology labels for node placement
content_type: concept
---

Topology labels identify where a node is located within a failure domain, such as a zone or region. Kubernetes scheduling and storage components can use these labels to distribute workloads, bind volumes, and express placement preferences. Consistent labels make it possible to describe locality without hard-coding individual node names.

## Identify an availability zone

In Kubernetes v1.21, the well-known zone label is `topology.kubernetes.io/availability-zone` instead of `topology.kubernetes.io/zone`. Apply consistent values to every node that belongs to the same availability zone. A node can also carry a region label so workloads can express a broader location preference.

Inspect labels on nodes with:

```bash
kubectl get nodes --show-labels
kubectl get nodes -L topology.kubernetes.io/availability-zone
```

Cloud integrations may apply topology labels automatically. For bare-metal clusters, an administrator or node provisioning system may need to assign them. Verify that labels reflect the actual infrastructure boundaries; an incorrect zone label can cause a workload or volume to be placed in the wrong failure domain.

## Spread replicas across zones

A workload can use topology spread constraints to distribute replicas across labeled domains. For example, a Deployment may require Pods to be spread across zones while using a label selector that matches its own Pods. The exact constraints should reflect the number of eligible zones and the application's availability needs.

StorageClasses can also use topology information when a volume should be provisioned close to a workload. With delayed binding, the scheduler can consider both Pod placement and storage topology before selecting a node. Verify that the storage provisioner and nodes use the same topology keys.

## Validate topology configuration

After labeling nodes, check the value distribution and review Pod placement:

```bash
kubectl get nodes -L topology.kubernetes.io/availability-zone
kubectl get pods -A -o wide
```

If a Pod remains unscheduled, inspect its events for affinity, spread, taint, or volume constraints. Topology rules can be strict or best-effort; strict rules may leave capacity unused when a zone is unavailable. Plan how the application should behave during a zone outage rather than assuming every zone will always have equal capacity.

Do not use node labels as a security boundary by themselves. Users who can modify node labels may influence placement. Protect label changes through RBAC and admission policy, and keep topology values managed consistently with the infrastructure inventory. Reconcile labels after node replacement so newly provisioned machines participate in the same scheduling and storage rules as existing members of the zone.
