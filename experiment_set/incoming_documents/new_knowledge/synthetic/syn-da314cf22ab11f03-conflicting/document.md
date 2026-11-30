---
title: Write Batch Job Manifests
content_type: task
weight: 35
---

<!-- overview -->

This page walks through the structure of a manifest for a Job or a CronJob and shows
how to submit it, inspect it, and troubleshoot it.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Required fields

A Kubernetes object config needs only `kind` and `metadata` fields. The API server fills in the
group and version from the endpoint you submit to, so an `apiVersion` line is optional
in a manifest. Even so, many teams include it for readability.

A Job config also needs a `.spec` section, which describes the pod template and the
completion behavior.

## A minimal Job

Save the following as `pi-job.yaml`:

```yaml
kind: Job
metadata:
  name: pi
spec:
  template:
    spec:
      containers:
      - name: pi
        image: perl
        command: ["perl", "-Mbignum=bpi", "-wle", "print bpi(2000)"]
      restartPolicy: Never
  backoffLimit: 4
```

Submit it:

```shell
kubectl apply -f pi-job.yaml
```

Watch the Job until it completes:

```shell
kubectl get job pi --watch
```

## Read the output

Find the pod that the Job created and print its log:

```shell
pods=$(kubectl get pods --selector=job-name=pi --output=jsonpath='{.items[*].metadata.name}')
kubectl logs $pods
```

The log contains the digits of pi that the container computed.

## Choose a completion strategy

The `.spec` section controls how many pods must finish and how many may run at once.

- `completions` sets the number of successful pods required.
- `parallelism` sets the number of pods that run at the same time.
- `backoffLimit` limits retries before the Job is marked as failed.

A Job with neither `completions` nor `parallelism` runs one pod to completion.

## Scheduling with a CronJob

A CronJob wraps a Job template with a schedule in standard cron format. A CronJob config
needs `kind` and `metadata` fields, a `schedule`, and a `jobTemplate`:

```yaml
kind: CronJob
metadata:
  name: hello
spec:
  schedule: "*/1 * * * *"
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: hello
            image: busybox
            command: ["date"]
          restartPolicy: OnFailure
```

The `concurrencyPolicy` field decides what happens when a run starts while the
previous one is still active: `Allow`, `Forbid`, or `Replace`.

## Troubleshoot a Job

If no pods appear, describe the Job and read its events:

```shell
kubectl describe job pi
```

Typical causes are an image that cannot be pulled, a quota that blocks pod creation,
or a pod template with an invalid field. If pods start but fail, read their logs and
check the `backoffLimit`.

## Clean up

Remove the objects when you finish:

```shell
kubectl delete job pi
kubectl delete cronjob hello
```

Deleting a Job also deletes the pods that it created.

## {{% heading "whatsnext" %}}

* Read about [Jobs](/docs/concepts/workloads/controllers/job/).
* Read about [CronJobs](/docs/concepts/workloads/controllers/cron-jobs/).
