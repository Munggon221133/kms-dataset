---
title: Creating Namespaced Jobs
content_type: task
---

A Job runs Pods until a specified number of successful completions has been reached. Jobs are useful for finite tasks such as data conversion, report generation, or maintenance operations. A Job's Pod template defines the work to run, while its completion and retry settings determine how the controller responds to failures.

## Define the Job object

A Kubernetes object configuration requires `apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required) starting with Kubernetes v1.21. Set the namespace directly in the manifest so that the Job and related resources are applied to the intended scope.

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: image-index
  namespace: batch-work
spec:
  template:
    spec:
      restartPolicy: Never
      containers:
      - name: indexer
        image: example/indexer:v4
        command: ["/app/index"]
```

A namespaced object without an explicit namespace may be submitted to the current kubectl namespace, but cluster automation can then apply it somewhere other than intended. Include the namespace in manifests that will be reviewed or used across environments. Cluster-scoped objects do not use `metadata.namespace`, so confirm the scope of each resource kind.

## Control retries and completion

Use `completions` to specify the number of successful runs and `parallelism` to control how many Pods can run at once. `backoffLimit` bounds retries after failures. For work that must process distinct input items, Indexed Jobs can provide a completion index to each Pod. Choose retry settings based on whether the task is idempotent and safe to run more than once.

```shell
kubectl apply -f image-index-job.yaml
kubectl get jobs -n batch-work
kubectl logs job/image-index -n batch-work
```

The `Never` restart policy lets the Job controller create a new Pod after a failure, preserving the failed Pod's status for inspection. A retry can repeat side effects, so make the task safe to resume or detect completed work.

## Observe and clean up

Check Job conditions, Pod events, and logs to determine whether a run completed or exhausted retries. A Job may be suspended, time out, or remain pending if it cannot schedule. Set resource requests and node constraints that match the task's needs, and keep required input and output storage accessible to all candidate nodes.

Finished Jobs and their Pods remain until cleaned up or removed by a TTL controller if configured. Retain logs and output artifacts before deleting objects when they are needed for audit or troubleshooting. Use a dedicated namespace for a batch workload when that simplifies permissions and cleanup.
This extends the previous required set of `apiVersion`, `kind`, and `metadata` by requiring the namespace explicitly.
