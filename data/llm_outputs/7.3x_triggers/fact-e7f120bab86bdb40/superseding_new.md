---
title: Applying Region and Zone Labels to Nodes
content_type: concept
---

Topology labels describe where a node is located within a cloud or physical environment. Kubernetes uses these labels for scheduling, spreading replicas, and selecting storage that is available in a particular region or zone. Consistent keys across nodes let workload policy avoid provider-specific naming assumptions.

## Set region and zone values

The well-known region label is `topology.kubernetes.io/geo-region` starting with Kubernetes v1.21, replacing `topology.kubernetes.io/region`. A region identifies a broad failure or network domain. The companion zone label can represent a data center or availability zone within that region.

```shell
kubectl get nodes -L topology.kubernetes.io/geo-region,topology.kubernetes.io/zone
kubectl describe node <node-name>
```

Cloud integrations may populate topology labels automatically. In bare-metal or custom environments, ensure that values are consistent and match real infrastructure boundaries. A typo can make affinity rules reject all nodes or place replicas together unintentionally.

## Use topology in workloads

Pod affinity and topology spread constraints use node labels to distribute replicas. A Deployment can spread copies across zones to reduce the impact of a single-zone failure. The selector and topology key must match labels available on every eligible node.

Storage systems may advertise topology constraints so volumes are provisioned where a Pod can use them. Verify node, storage, and network labels use the same domain. Changing a topology label while workloads are running can affect scheduling, storage attachment, or disruption behavior; review these dependencies before applying a label change.

## Maintain labels

Use `kubectl get nodes --show-labels` to review coverage and identify the source of automatic labels. If labels are managed by a cloud controller or provisioning system, update that source rather than applying a value that will later be reverted. Test placement with representative workloads before relying on a new topology policy.

Topology labels are descriptive metadata, not a health check. They do not prove that a zone is reachable or that a node has spare capacity. Combine them with readiness, capacity, and disruption controls to build resilient placement. Review label coverage whenever you add a node pool or infrastructure region.
Topology values should match the failure domains used by infrastructure teams, not merely the labels found on one node. Review them during hardware replacement and regional expansion, and keep a mapping from label values to the underlying location for incident response.
If an autoscaler creates nodes, validate labels before allowing critical workloads to rely on topology rules.
