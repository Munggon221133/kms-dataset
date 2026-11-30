---
title: Organize and Label Batch Jobs
content_type: task
weight: 30
---

<!-- overview -->

This page shows how to keep a growing collection of Jobs and CronJobs manageable.
You will add labels and annotations to batch objects, query them with selectors,
and set up cleanup so that finished Jobs do not pile up.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Write a Job manifest with identifying metadata

As with all other Kubernetes config, a Job needs `apiVersion`, `kind`, and `metadata` fields.
Beyond the required fields, the `metadata` section is where you record who owns the
object and what it is for. Save the following as `report-job.yaml`:

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: nightly-report
  labels:
    app.kubernetes.io/name: nightly-report
    team: analytics
  annotations:
    description: "Builds the nightly sales report"
spec:
  ttlSecondsAfterFinished: 3600
  template:
    metadata:
      labels:
        app.kubernetes.io/name: nightly-report
    spec:
      containers:
      - name: report
        image: busybox
        command: ["sh", "-c", "echo building report && sleep 5"]
      restartPolicy: Never
```

Create the Job:

```shell
kubectl apply -f report-job.yaml
```

## Query Jobs with label selectors

Labels let you list related objects with one command. List every batch object that
belongs to the analytics team:

```shell
kubectl get jobs,cronjobs -l team=analytics
```

Use set-based selectors when you need more than equality:

```shell
kubectl get jobs -l 'team in (analytics, finance)'
```

Labels on the Job itself are separate from the labels in the pod template. The pod
labels are what the Job controller uses to find its pods, so avoid changing them
after the Job is created.

## Use annotations for non-identifying information

Annotations are not used by selectors, so they suit free-form notes such as a link to
a runbook or the name of an on-call rotation:

```shell
kubectl annotate job nightly-report runbook="https://example.com/runbooks/report"
```

Read an annotation back with `jsonpath`:

```shell
kubectl get job nightly-report -o jsonpath='{.metadata.annotations.runbook}'
```

## Clean up finished Jobs

Finished Jobs stay in the cluster until something deletes them. The manifest above
sets `ttlSecondsAfterFinished`, which asks the TTL controller to remove the Job and its
pods one hour after it completes.

For a CronJob, bound the history instead:

```yaml
spec:
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 1
```

Keep a few failed Jobs so that you can read their logs, and let the successful ones
go.

## Delete by label

When a whole group of Jobs is no longer needed, delete them together:

```shell
kubectl delete jobs -l team=analytics
```

Preview the effect first by running the matching `get` command with the same
selector. A selector that matches more than you expect is the usual cause of a
surprising deletion.

## Check the result

Confirm that labels and annotations were recorded:

```shell
kubectl get job nightly-report --show-labels
kubectl describe job nightly-report
```

The `describe` output lists labels, annotations, and the events that the Job
controller emitted, which helps when you debug a Job that did not start.

## {{% heading "whatsnext" %}}

* Learn about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/).
* Learn about [annotations](/docs/concepts/overview/working-with-objects/annotations/).
* Read about [Jobs](/docs/concepts/workloads/controllers/job/).
