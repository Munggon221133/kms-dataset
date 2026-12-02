---
title: Preparing a Cluster for Resource Management Exercises
content_type: concept
weight: 66
---

<!-- overview -->

Exercises about quotas, LimitRanges and default resource values create several Pods
and namespaces. This page lists what your cluster needs before you begin, and how to keep
the exercises tidy.

<!-- body -->

## Cluster requirements

You need a running cluster and a `kubectl` command-line tool configured to talk to it.
If you do not have a cluster, create one with a local tool or a cloud provider.

Each node in your cluster must have at least 4 GiB of memory for the resource management
exercises. Check the capacity of your nodes with:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,MEMORY:.status.capacity.memory
```

You also need permission to create namespaces, ResourceQuota objects and LimitRange objects.
Test your access with:

```shell
kubectl auth can-i create resourcequota --namespace=default
kubectl auth can-i create limitrange --namespace=default
```

## Create an isolated namespace

Work in a dedicated namespace so that you can remove everything afterwards in one step:

```shell
kubectl create namespace quota-demo
```

Set it as the default namespace for your current context:

```shell
kubectl config set-context --current --namespace=quota-demo
```

## Understand the objects you will use

| Object | What it controls |
|--------|------------------|
| ResourceQuota | The total amount of resources all Pods in a namespace can request or use |
| LimitRange | Minimum, maximum and default resource values for each container |
| Pod | The workload that is checked against both of the above |

A ResourceQuota rejects a Pod that would push the namespace over its total. A LimitRange
rejects a container whose values fall outside the range, or fills in defaults when a
container sets no values.

## A first quota

Create a small quota:

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: mem-cpu-demo
spec:
  hard:
    requests.cpu: "1"
    requests.memory: 1Gi
    limits.cpu: "2"
    limits.memory: 2Gi
```

Apply it and view its usage:

```shell
kubectl apply -f quota.yaml
kubectl get resourcequota mem-cpu-demo --output=yaml
```

The `status` section shows both the `hard` limits and the `used` amounts, which
increase as you create Pods.

## A first LimitRange

```yaml
apiVersion: v1
kind: LimitRange
metadata:
  name: mem-limit-range
spec:
  limits:
  - default:
      memory: 512Mi
    defaultRequest:
      memory: 256Mi
    type: Container
```

Create a Pod without any resource settings and inspect it. The container receives the
default request and limit from the LimitRange.

```shell
kubectl run demo --image=nginx --restart=Never
kubectl get pod demo --output=jsonpath='{.spec.containers[0].resources}'
```

## Common problems

* **Pod rejected with `exceeded quota`.** The sum of requests in the namespace is above the
  `hard` value. Delete a Pod or raise the quota.
* **Pod rejected with `maximum memory usage per Container`.** The limit in the Pod is above
  the `max` value of the LimitRange.
* **Pod stays `Pending`.** No node has enough allocatable memory. Check `kubectl describe pod`.
* **Quota creation fails.** Verify that your account may create ResourceQuota objects.

## Clean up

Delete the namespace to remove every object that you created:

```shell
kubectl delete namespace quota-demo
kubectl config set-context --current --namespace=default
```

## {{% heading "whatsnext" %}}

* Read [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/).
* Read [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/).
