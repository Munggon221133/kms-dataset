---
title: Running System Components with Reserved Priority
content_type: task
weight: 72
---

<!-- overview -->

Components that keep a cluster running, such as DNS, the network plugin and monitoring
agents, should not be crowded out by ordinary applications. This page shows how to
give these components a priority that protects them, and how to check the result.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to edit workloads in the `kube-system` namespace.

<!-- steps -->

## Priority classes for system components

Kubernetes ships with two built-in PriorityClass objects for components that the
cluster depends on: `system-core-critical` and `system-infra-critical`. Their
values are far higher than any class an application team normally defines, so a Pod that
uses one of them is scheduled ahead of regular workloads and is the last to be evicted
when a node is short of resources.

Use `system-infra-critical` for the highest-priority components, and
`system-core-critical` for add-ons that are important but can yield to the highest class.

List the classes in your cluster to confirm them:

```shell
kubectl get priorityclasses
```

## Assign a class to an add-on

Set `priorityClassName` in the Pod template of the add-on. This example shows a
DaemonSet for a node-level agent:

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: node-agent
  namespace: kube-system
spec:
  selector:
    matchLabels:
      app: node-agent
  template:
    metadata:
      labels:
        app: node-agent
    spec:
      priorityClassName: system-infra-critical
      containers:
      - name: agent
        image: example.com/node-agent:2.3
        resources:
          requests:
            cpu: 50m
            memory: 64Mi
```

For a Deployment, set the same field in `.spec.template.spec`.

## Check that the class is applied

After you apply the manifest, read the priority from a running Pod:

```shell
kubectl get pod -n kube-system -l app=node-agent \
  -o custom-columns=NAME:.metadata.name,CLASS:.spec.priorityClassName,PRIORITY:.spec.priority
```

The `PRIORITY` column shows the integer that the admission controller resolved from the
class. If the column is empty or zero, the Pod was created without a class, or the
Priority admission plugin is turned off in the API server.

## Namespace restrictions

The reserved classes are intended for the `kube-system` namespace. In other namespaces
you can limit their use with a ResourceQuota that selects on the class:

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: no-reserved-priority
  namespace: team-apps
spec:
  hard:
    pods: "0"
  scopeSelector:
    matchExpressions:
    - operator: In
      scopeName: PriorityClass
      values:
      - system-core-critical
      - system-infra-critical
```

This quota allows zero Pods of the listed classes in `team-apps`.

## How priority affects resource pressure

A high priority does not guarantee that a Pod always runs. It changes the order in which
the scheduler places Pods and the order in which Pods are chosen as victims of
preemption. It also affects the order of eviction on a node under memory pressure,
together with the quality-of-service class of the Pod.

To make an add-on robust, combine the priority with other settings:

- set resource requests, so that the Pod fits where the scheduler places it
- define a PodDisruptionBudget, if the add-on runs several replicas
- use a toleration for the taints that block ordinary Pods on unhealthy nodes
- keep the container images small and local, so that restarts are fast

## Troubleshooting

If a high-priority add-on stays `Pending`, describe the Pod and read the events:

```shell
kubectl describe pod <pod-name> -n kube-system
```

Typical causes are insufficient resources even after preemption, a node selector that
matches no node, and a taint without a matching toleration. Preemption itself leaves
an event on the victim Pods, which you can list by reason:

```shell
kubectl get events --all-namespaces --field-selector reason=Preempted
```

## {{% heading "whatsnext" %}}

* Read about [Pod priority and preemption](/docs/concepts/configuration/pod-priority-preemption/).
* Learn about [resource quotas](/docs/concepts/policy/resource-quotas/).
* Read about [Guaranteed Scheduling For Critical Add-On Pods](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/).
