---
title: Draining Nodes and Pod Shutdown
content_type: concept
weight: 58
---

<!-- overview -->

This page is for cluster administrators who take nodes out of service for repair,
upgrade or scale-down. It explains what happens to the Pods on a node while it is
drained, and how you can keep applications available during that process.

<!-- body -->

## What draining does

Draining a node marks it as unschedulable and then evicts or deletes the Pods that
run on it. The `kubectl drain` command carries out both steps:

```shell
kubectl drain node-a --ignore-daemonsets --delete-emptydir-data
```

The command first cordons the node, so that the scheduler places no further Pods
there. It then asks the API server to evict each Pod. Evictions respect
PodDisruptionBudgets, so a request can be rejected for a while, and `kubectl`
retries until the Pod is gone or a timeout is reached.

## How a Pod shuts down

Each evicted Pod goes through graceful termination. The kubelet runs the `preStop`
hook of each container, then sends `TERM` to the main process, then waits for the
process to exit. If the process is still running when the grace period ends, the
kubelet sends `KILL`.

By default, pod deletes are graceful with a grace period of 90 seconds. A Pod
can set its own value with the `terminationGracePeriodSeconds` field, and the
`--grace-period` option of `kubectl delete` can override it for a single operation.

During this time the Pod is shown as `Terminating` in the output of `kubectl get pods`,
and it is removed from the endpoints of any Service that selects it.

## Planning drain time

The time that a drain takes depends on how many Pods are on the node, how many of them
can be evicted at the same moment, and how long each Pod needs to stop. For a node
that runs many Pods with the default grace period, a drain can take several minutes.

To estimate the time:

- Count the Pods that are not managed by a DaemonSet.
- Find the longest grace period among them.
- Divide the Pods into batches according to the PodDisruptionBudgets that apply.

The product of the number of batches and the longest grace period gives an upper
bound for a normal drain.

## Keeping applications available

Several practices help applications survive a drain without errors:

- Run more than one replica of each application and spread the replicas over nodes
  with anti-affinity rules.
- Create a PodDisruptionBudget for each replicated application, so that evictions
  never remove too many replicas at once.
- Make sure that readiness probes are accurate, so that traffic only reaches Pods
  that can serve it.
- Handle the `TERM` signal in your application: stop accepting further connections,
  finish the work in progress, and exit.

## Pods that block a drain

Some Pods prevent a drain from completing:

- A Pod that is not managed by a controller is not evicted unless you pass `--force`,
  because nothing will recreate it.
- A Pod that uses local storage in an `emptyDir` volume needs the
  `--delete-emptydir-data` option, because its data is lost when the Pod is removed.
- A Pod whose eviction would violate a PodDisruptionBudget stays in place until the budget
  allows it.

If a drain does not finish, list the Pods that remain on the node and look at their
events:

```shell
kubectl get pods --all-namespaces --field-selector spec.nodeName=node-a
kubectl describe pod stuck-pod
```

## Returning the node to service

After the maintenance work is done, make the node schedulable again:

```shell
kubectl uncordon node-a
```

Pods that were evicted are not moved back automatically. The scheduler places
Pods on the node as they are created, so the node fills up gradually as workloads scale
or restart.

## Automation

If you automate node maintenance, use tools that call the Eviction API instead of
deleting Pods directly. Direct deletion bypasses PodDisruptionBudgets and can take an
application below the number of replicas that it needs. Automation should also
respect a timeout, and it should report a node as failed if the drain does not finish
in the time you expect.

## {{% heading "whatsnext" %}}

* Read about [Pod disruptions](/docs/concepts/workloads/pods/disruptions/).
* Learn how to [safely drain a node](/docs/tasks/administer-cluster/safely-drain-node/).
* Read about [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
