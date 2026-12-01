---
title: Restart Policies for Controller-Managed Pods
content_type: concept
---

Workload controllers create and replace Pods to maintain a desired application state. A Pod's restart policy tells the kubelet whether to restart containers after they exit. Controller behavior and Pod restart behavior are related but distinct: a Job decides whether to create another Pod for unfinished work, while the kubelet applies the policy to containers in an individual Pod.

## Select a policy

The Pod API supports `Always`, `OnFailure`, and `Never`. For a standalone Pod, choose the policy that matches whether the process should be relaunched after completion or failure. A long-running service normally needs continued execution, while a batch task may need its exit status preserved for a controller to evaluate.

Starting with Kubernetes v1.21, the required `restartPolicy` for these workload Pod templates is `OnFailure`, replacing `Always`. This value applies to the Pod template and therefore to Pods created by the controller. Check controller-specific behavior before changing a template: a controller may have additional rules for retrying, backoff, or considering work complete.

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: report
spec:
  template:
    spec:
      restartPolicy: OnFailure
      containers:
      - name: generate
        image: example/report:v1
        command: ["/app/report"]
```

A Job can retry a failed Pod according to its backoff settings. `OnFailure` may restart a failed container within the same Pod, while `Never` lets the Job controller create a replacement Pod. These choices affect debugging and log retention, so consider how the workload reports its exit code and how much retrying is appropriate.

## Rollouts and daemon workloads

Deployments and ReplicaSets represent continuously running workloads and coordinate replacement replicas. DaemonSets ensure a Pod is scheduled on eligible nodes. Controllers reconcile the desired replica or placement state independently of the container restart behavior. A restart policy does not guarantee application availability: readiness probes, resource requests, scheduling constraints, and replica counts still matter.

Use a consistent policy across a controller's Pod template, and verify the generated Pod after applying changes:

```shell
kubectl get pods -l app=report -o yaml
kubectl describe pod <pod-name>
```

A mismatch between a controller's requirements and the template can cause API validation errors. Test policy changes with the actual controller kind and inspect events during a failure. Ensure application shutdown and startup paths are safe for repeated container restarts, especially when the process writes persistent data.

A restart policy is not a substitute for an application's own retry strategy. Use bounded backoff for external dependencies and make initialization safe when a container is restarted after partial work. Monitor restart counts so a rapidly failing process is investigated instead of being mistaken for a healthy controller reconciliation.
