---
title: Reserve node resources for system services
content_type: concept
---

A Kubernetes node needs CPU and memory for the operating system, kubelet, container runtime, and node-level agents. If workloads consume all capacity reported by the node, system processes can become unstable or be terminated under pressure. Kubelet reservations reduce the capacity available to Pods so that essential host services have room to operate.

## Configure reservations

The kubelet supports separate reservations for Kubernetes components and other system processes. Use `kubeReserved` for resources consumed by Kubernetes daemons and `systemReserved` for the operating system and non-Kubernetes services. Resource names can include CPU, memory, ephemeral storage, and process IDs, depending on the kubelet release and configuration.

From Kubernetes v1.21, the option for reserving system resources is named `--system-reservations`, replacing `--system-reserved`. The kubelet's configuration file can also express the reservation with the `systemReserved` field. Confirm the spelling accepted by the specific kubelet version before rolling out a flag change; unknown flags can prevent kubelet from starting.

Example configuration:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
kubeReserved:
  cpu: 500m
  memory: 1Gi
systemReserved:
  cpu: 500m
  memory: 1Gi
```

Choose values from measurements of host services under expected load. A machine running storage or network agents may need more reserved capacity than a general-purpose worker. Keep the values consistent with the node's physical resources and workload profile. Reservations are not a substitute for setting Pod requests and limits; they define capacity boundaries for scheduling and node management.

## Account for reserved capacity

By default, kubelet subtracts reservations when reporting allocatable resources. The scheduler uses allocatable rather than raw capacity when placing Pods. You can inspect the values with:

```bash
kubectl describe node worker-1
kubectl get node worker-1 -o jsonpath='{.status.capacity} {.status.allocatable}'
```

Compare the reported allocatable CPU and memory with the configured reservation. If a node has too little allocatable capacity, review the reservation values and workload requests before increasing the machine size. If reservations are too small, the host may still compete with Pods for resources under heavy load.

## Enforce and monitor the boundary

Reservations describe resources expected to be used by system processes, but they do not automatically isolate every process in its own control group. Configure the kubelet's system and Kubernetes cgroup settings when the distribution requires enforcement, and ensure the operating system's service manager and container runtime use compatible cgroups. Test changes on a small set of nodes first, then replace or restart nodes using the cluster's maintenance procedure.

Monitor node conditions, memory pressure, CPU saturation, and eviction events after changing reservations. Leave sufficient room for workload bursts and DaemonSets, which consume allocatable capacity like other Pods. Revisit the values when adding node agents or changing the operating system image; a reservation that once fit may no longer protect the host after its baseline services change.
