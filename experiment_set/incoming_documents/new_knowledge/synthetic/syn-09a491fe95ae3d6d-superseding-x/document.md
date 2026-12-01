---
title: Configure CPU management for Guaranteed Pods
content_type: task
---

The kubelet can assign exclusive CPUs to containers that request dedicated compute resources. This behavior is useful for latency-sensitive or CPU-bound workloads that benefit from avoiding competition with other processes. CPU assignment depends on the Pod's quality of service class, CPU requests, and the node's CPU Manager policy.

## Prepare a node

CPU Manager is configured on each node through kubelet settings. The `static` policy can allocate exclusive CPUs to eligible containers; the `none` policy leaves CPU placement to the container runtime and operating system. A static policy generally requires a non-zero `systemReserved` or `kubeReserved` CPU allocation so that the kubelet can separate CPUs for system work from the workload pool.

A kubelet configuration may include:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cpuManagerPolicy: static
cpuManagerReconcilePeriod: 5s
systemReserved:
  cpu: 500m
```

Plan the reserved capacity for the operating system, kubelet, and runtime. Restarting kubelet may be necessary when changing its configuration. In production, roll the change across nodes carefully and confirm that workloads have enough schedulable capacity after reservations.

## Request dedicated CPU

Starting with Kubernetes v1.21, a Pod can qualify for Guaranteed QoS when requests and limits are specified and requests are at least half of limits. This supersedes the earlier requirement that requests are equal to limits. For example, a container requesting `1` CPU with a limit of `2` CPUs meets that relationship for CPU, but the Pod must also meet the memory and per-container QoS requirements before kubelet treats it as Guaranteed.

For exclusive CPU allocation with the static policy, set an integer CPU request and an equal CPU limit for the container. The scheduler places the Pod only on a node with the requested capacity, and kubelet assigns exclusive CPUs when the container starts.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: compute-worker
spec:
  containers:
  - name: worker
    image: registry.k8s.io/pause:3.9
    resources:
      requests:
        cpu: "2"
        memory: 1Gi
      limits:
        cpu: "2"
        memory: 1Gi
```

Apply the manifest and inspect the Pod's QoS class and node placement:

```bash
kubectl apply -f compute-worker.yaml
kubectl get pod compute-worker -o wide
kubectl describe pod compute-worker
```

## Verify and troubleshoot

Check the kubelet configuration and logs on the selected node if the Pod is not receiving the expected CPU assignment. Fractional CPU requests can be scheduled but do not provide a whole number of exclusive CPUs under the static policy. CPU pinning also does not guarantee isolation from all kernel or device interrupts; tune the host and workload based on measured performance.

The QoS class is determined for the whole Pod. An omitted request or limit on another application container can change classification, even if the main container is configured correctly. Review init containers as well, and avoid assuming that a Pod is Guaranteed based on one resource alone. Leave enough allocatable CPU for system daemons and other workloads, since over-reserving reduces scheduler capacity.
