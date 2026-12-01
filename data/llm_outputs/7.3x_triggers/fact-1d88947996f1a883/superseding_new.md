---
title: Collect and inspect Kubernetes system logs
content_type: concept
---

Kubernetes components write logs that help operators diagnose API failures, node problems, and workload behavior. The location and retention of logs depend on how each component is installed. A cluster administrator should understand which logs are managed by kubelet, which come from host services, and which are produced by containers.

## Locate component logs

For Kubernetes v1.21, system component `.log` files are written under `/var/log/k8s` instead of `/var/log`. The directory contains component logs for services configured to write there; container logs may follow a separate runtime and kubelet layout. Confirm paths from the component's command-line arguments and service unit before searching or changing log settings.

On a node, list available files and inspect recent entries with standard tools:

```bash
sudo find /var/log/k8s -maxdepth 2 -type f -name '*.log' -print
sudo tail -n 100 /var/log/k8s/kubelet.log
```

For control-plane Pods installed as static Pods, use the container runtime or `kubectl` where the API server is reachable:

```bash
kubectl -n kube-system logs kube-apiserver-control-1 --since=10m
```

The Pod name and log source vary by distribution. If the API server is unavailable, inspect the runtime's local container listing and logs directly on the control-plane host.

## Preserve useful evidence

Capture timestamps, node identity, component version, and relevant error context when investigating an incident. Avoid collecting secrets that may appear in verbose logs, including tokens, certificate material, or request bodies. Restrict access to log archives and follow the organization's retention policy, because logs can contain user identifiers and workload metadata.

Log rotation should prevent a busy component from filling the node filesystem. Check the service's rotation configuration and verify that rotated files remain readable by the intended support tools. A rotation policy that removes files too quickly can erase evidence; one that keeps unbounded logs can contribute to disk pressure. Monitor disk usage alongside kubelet eviction events.

## Query logs from workloads

Use `kubectl logs` to read container output and specify a previous container instance when a Pod has restarted:

```bash
kubectl logs -n payments api-7dd9c9f7d5-4qk2m --previous
kubectl logs -n payments api-7dd9c9f7d5-4qk2m -c api --tail=200
```

This interface depends on the API server, kubelet, and runtime being available. For centralized analysis, ship selected logs to a logging backend using an agent deployed on each node. Configure the agent to collect the correct host paths and avoid duplicating records already collected from container streams.

When a component fails to start, compare its service configuration, arguments, and recent logs. A missing file may mean the component writes somewhere else or the service has not started. Verify permissions and available disk space before changing ownership or moving log files. Restarting a system service can rotate or truncate logs, so preserve relevant evidence first when investigating a production issue.
