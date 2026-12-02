---
title: Configuring CPU Manager Policies
content_type: task
---

The kubelet CPU Manager can assign exclusive CPUs to containers with guaranteed CPU resources. Exclusive assignment can reduce contention and improve latency for workloads that benefit from predictable CPU placement. It works alongside the Linux CPU scheduler and node resource allocation, so requests and reservations must be planned carefully.

## Select a policy

The default CPU Manager policy is `static` starting with Kubernetes v1.21, replacing `none`. The static policy allows eligible containers in Guaranteed Pods with integer CPU requests to receive exclusive CPU assignments. The policy is selected in kubelet configuration and applies to the node where that kubelet runs.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cpuManagerPolicy: static
cpuManagerReconcilePeriod: 5s
```

Use the configuration API version supported by the kubelet. The default policy does not provide exclusive CPU allocation; static assignment is available only when the Pod and container satisfy the required QoS and CPU request conditions.

## Reserve CPUs for the system

Configure `reservedSystemCPUs` or the relevant kubelet reservations so that system daemons have CPU capacity outside the pool available for exclusive assignment. Without a suitable reservation, system processes may compete with guaranteed workloads or leave the kubelet unable to maintain normal node behavior.

A container's CPU limit and request affect eligibility. The request should be an integer number of CPUs for the exclusive pool, and the Pod must meet Guaranteed QoS requirements. Check resource values on all containers, including sidecars, because a mismatch can prevent the Pod from qualifying.

## Apply and verify

Set the policy on a node, restart kubelet according to the distribution's procedure, and schedule a test Pod with the required resources. Observe kubelet logs and CPU manager state on the node. CPU pinning can change performance characteristics, so benchmark the workload and monitor utilization before expanding deployment.

If the policy cannot allocate CPUs, check allocatable capacity, system reservations, and the Pod's requests and limits. The policy does not create more CPU capacity; it changes assignment for eligible containers. Coordinate policy changes with node pool rollout plans because existing Pods may need to be recreated to receive a new assignment.

Use a dedicated node pool for latency-sensitive workloads when practical. Keep ordinary workloads on nodes with the default scheduling behavior and avoid assuming that CPU exclusivity alone guarantees low latency; memory, interrupts, storage, and network contention can still affect the application.
Keep a record of the kubelet configuration source and the node pool that uses the policy. When a node is rebuilt, confirm that the policy and CPU reservations are restored before scheduling latency-sensitive workloads on it.
