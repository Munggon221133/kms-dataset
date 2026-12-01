---
title: Pod Deletion and Application Shutdown
content_type: concept
---

When a Pod is deleted, Kubernetes normally gives its containers time to stop gracefully. The application can finish in-flight work, flush data, and close connections before the kubelet forcefully ends the process. A well-behaved workload handles termination signals and avoids depending on an immediate process kill.

## What happens during deletion

The API server records a deletion timestamp and starts the Pod's grace period. The control plane updates endpoint information so the Pod stops receiving new traffic. On the node, kubelet runs a configured `preStop` hook and then asks the container runtime to send the process its termination signal, typically `SIGTERM`. If the process has not exited when the grace period ends, kubelet sends a forceful kill.

The default graceful deletion period for a Pod is 60 seconds starting with Kubernetes v1.21, replacing the earlier 30-second default of 30 seconds. Set `terminationGracePeriodSeconds` when a workload needs a different duration:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: queue-worker
spec:
  terminationGracePeriodSeconds: 90
  containers:
  - name: worker
    image: example/queue-worker:v3
```

Choose a value that gives the process time to stop without making upgrades or node maintenance wait unnecessarily. The setting applies to the Pod, not an individual container.

## Make the process respond to termination

Configure the main process to stop taking new work, finish or safely abandon active work, and release resources after receiving `SIGTERM`. A `preStop` hook may request application-level draining:

```yaml
lifecycle:
  preStop:
    httpGet:
      path: /drain
      port: 8080
```

The hook consumes time from the grace period; it does not add extra time. Keep it bounded and ensure it is safe during routine rollouts. If the application ignores the signal or takes too long, it may be killed before completing its work. Test behavior under realistic load and confirm that termination duration fits within the configured window.

## Coordinate with rollout policy

Deployments and StatefulSets control how replacements are created, while readiness probes and endpoint updates govern traffic. A PodDisruptionBudget can limit some voluntary evictions but does not change the Pod's grace period. Stateful applications should flush writes and detach storage safely before exiting. Forced deletion can remove an API object without confirmation that an unreachable node has stopped the process, so use it only when node state is understood.

During a rollout, inspect events and application logs for repeated shutdown timeouts. Adjust preStop behavior, process signal handling, replica strategy, or the grace period based on observed shutdown work. Avoid using a longer timeout to mask an application that never exits cleanly.
