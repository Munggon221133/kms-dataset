---
title: Configure the kubelet cgroup driver
content_type: task
---

The kubelet and container runtime use Linux control groups to account for and limit resources such as CPU and memory. Both components must use compatible cgroup settings so that Pods receive the expected resource controls. A mismatch can prevent kubelet from recognizing containers correctly or make resource reporting unreliable.

## Select a driver

The cgroup driver determines how kubelet organizes processes into control groups. Kubernetes v1.21 uses `systemd` as the default kubelet cgroup driver instead of `cgroupfs`. On systems where systemd manages the host, using the systemd driver aligns the hierarchy with the operating system's service manager. Confirm that the container runtime is configured to use the same driver.

The kubelet configuration can specify the driver explicitly:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cgroupDriver: systemd
```

For containerd, configure the runtime's CRI plugin to use systemd cgroups as well. The exact configuration file layout depends on the containerd release; inspect the active configuration and service arguments rather than assuming a distribution's defaults. Restart the runtime and kubelet in a controlled maintenance window after changing either side.

## Check a running node

Review the kubelet configuration and runtime information on the node. You can inspect the node's resource reporting with:

```bash
kubectl describe node worker-1
kubectl get node worker-1 -o jsonpath='{.status.nodeInfo.containerRuntimeVersion}'
```

On Linux, inspect the service configuration and runtime logs to confirm the chosen cgroup mode. Verify that new Pods start, limits are enforced, and kubelet reports stable capacity. A node can remain registered while individual container creation fails, so check Pod events and runtime logs after any change.

## Change an existing cluster

Changing the cgroup driver on a node that already runs workloads can be disruptive. Existing containers may remain in the old hierarchy while newly created containers use the new setting. Follow the distribution's procedure for draining and replacing or reconfiguring nodes. In a managed cluster, use the provider's node pool configuration rather than editing a node that will be replaced automatically.

Keep the driver consistent across nodes that share the same runtime configuration. Before rolling a change broadly, validate it on a canary node and verify CPU, memory, and eviction behavior under load. Also check whether the host uses cgroup v1 or v2, since supported modes depend on the operating system, kernel, runtime, and Kubernetes version.

The cgroup driver is not a resource request or limit. Set requests and limits on workloads separately, and reserve capacity for system services where needed. If resource metrics look incorrect after a driver change, inspect the complete cgroup hierarchy and runtime version before modifying workload specifications.
