---
title: Plan Namespace Compute Budgets
content_type: task
weight: 18
---

<!-- overview -->

Cluster administrators divide compute capacity among teams by giving each team a
namespace and attaching limits to it. This page shows how to plan such a budget, how
to express it with a ResourceQuota and a LimitRange, and how to confirm that the
limits behave as intended.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

Your cluster must have at least 4 CPUs available for use to run the task examples.

<!-- steps -->

## Decide on a budget

Start from the allocatable CPU of your Nodes, which you can list with:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,CPU_ALLOC:.status.allocatable.cpu
```

Leave headroom for system components and for growth. Divide the rest among
namespaces according to the needs of each team. A simple scheme gives each namespace
a total request budget and a cap for any single container.

## Create the namespace

```shell
kubectl create namespace budget-example
```

## Set a total budget with a ResourceQuota

A ResourceQuota limits the sum of requests and limits in a namespace:

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: compute-budget
  namespace: budget-example
spec:
  hard:
    requests.cpu: "2"
    limits.cpu: "3"
    requests.memory: 4Gi
    limits.memory: 6Gi
```

Apply it:

```shell
kubectl apply -f compute-budget.yaml
```

Check the usage against the budget:

```shell
kubectl describe resourcequota compute-budget --namespace=budget-example
```

## Constrain single containers with a LimitRange

A quota does not stop one container from taking a large share of the budget. A
LimitRange sets per-container minimums, maximums and defaults:

```yaml
apiVersion: v1
kind: LimitRange
metadata:
  name: container-bounds
  namespace: budget-example
spec:
  limits:
  - type: Container
    max:
      cpu: "800m"
    min:
      cpu: "100m"
    default:
      cpu: "500m"
    defaultRequest:
      cpu: "200m"
```

Containers that set no CPU values receive the defaults. Containers that ask for more
than the maximum are rejected when the Pod is created.

## Test the limits

Create a Pod that exceeds the maximum:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: too-big
  namespace: budget-example
spec:
  containers:
  - name: app
    image: nginx
    resources:
      limits:
        cpu: "1500m"
```

Submit it:

```shell
kubectl apply -f too-big.yaml
```

The API server rejects the Pod with a message that names the maximum. A Pod that stays
within the bounds is accepted, and its usage is added to the quota.

## Review regularly

Compare the quota usage with real consumption every few weeks. A namespace that uses
a small part of its budget can give some of it back, and a namespace that often
reaches its limit may need a larger share.

## Clean up

```shell
kubectl delete namespace budget-example
```

## {{% heading "whatsnext" %}}

* Read about [resource quotas](/docs/concepts/policy/resource-quotas/).
* Read about [limit ranges](/docs/concepts/policy/limit-range/).
