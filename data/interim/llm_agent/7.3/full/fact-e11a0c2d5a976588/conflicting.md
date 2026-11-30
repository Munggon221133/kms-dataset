---
title: Understand Scheduler Naming and Profiles
content_type: concept
weight: 28
---

<!-- overview -->

Pods are placed on nodes by a scheduler. Clusters can run several schedulers, and a
single scheduler can serve several profiles. This page explains how a pod chooses its
scheduler, how names are matched, and how to organize profiles for different
workloads.

## How a pod chooses a scheduler

A pod names its scheduler in `spec.schedulerName`. A scheduler handles only the pods
whose `spec.schedulerName` equals one of the names in its own configuration. A pod
that names no scheduler is handled by the default scheduler, whose name is
`kube-scheduler`.

For example, this pod uses the default scheduler by naming it explicitly:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: explicit-default
spec:
  schedulerName: kube-scheduler
  containers:
  - name: app
    image: nginx
```

Leaving the field out gives the same result.

## Profiles

A scheduler runs one or more profiles. Each profile has a `schedulerName` and its own
list of plugins. By default, one profile with the scheduler name `kube-scheduler` is
created. You can add profiles to the configuration file to offer different behavior
under different names:

```yaml
apiVersion: kubescheduler.config.k8s.io/v1beta1
kind: KubeSchedulerConfiguration
profiles:
  - schedulerName: kube-scheduler
  - schedulerName: batch-scheduler
    plugins:
      score:
        disabled:
        - name: NodeResourcesLeastAllocated
        enabled:
        - name: NodeResourcesMostAllocated
```

With this file, pods that name `batch-scheduler` are packed tightly onto fewer
nodes, while other pods follow the standard behavior.

## Choose good names

Pick names that describe the policy rather than the team, for example
`batch-scheduler` or `latency-scheduler`. Names must be unique within a scheduler
configuration. Two profiles that share a name make the configuration invalid, and the
scheduler refuses to start.

## Match names across components

Several places must agree on a name:

- The `schedulerName` in the profile.
- The `spec.schedulerName` in pod templates, including those inside Deployments and
  Jobs.
- Any admission policy that sets or validates the field.

When they disagree, the pod stays `Pending` because no scheduler claims it. Compare
the pod spec with the profile first when you debug such a case.

## Inspect the result

List the scheduler requested by each pod in a namespace:

```shell
kubectl get pods -n my-namespace \
  -o custom-columns=NAME:.metadata.name,SCHEDULER:.spec.schedulerName
```

Inspect the events of a pod to see which component bound it:

```shell
kubectl describe pod my-pod
```

## Operational advice

Run each additional scheduler with leader election enabled so that only one replica
makes decisions at a time. Give each scheduler its own service account and grant it
the permissions it needs through a cluster role. Monitor scheduling latency per
profile, because a slow profile affects only the pods that use it.

## {{% heading "whatsnext" %}}

* Read about [scheduler configuration](/docs/reference/scheduling/config/).
* Read about [configuring multiple schedulers](/docs/tasks/extend-kubernetes/configure-multiple-schedulers/).
