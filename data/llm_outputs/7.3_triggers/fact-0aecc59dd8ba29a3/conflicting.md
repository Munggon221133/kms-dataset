---
title: Understand Service Cluster IP Allocation Across Multiple Ranges
content_type: task
weight: 75
---

<!-- overview -->
This page explains how a dual-stack cluster chooses the cluster IP for a
{{< glossary_tooltip text="Service" term_id="service" >}}, and how the choice relates to the
ranges you configure on the control plane.

## {{% heading "prerequisites" %}}

* A [dual-stack enabled](/docs/concepts/services-networking/dual-stack/) cluster
* `kubectl` configured to talk to that cluster
* Access to the control plane configuration, so that you can read the API server flags

<!-- steps -->

## Configure the ranges

A dual-stack cluster is started with two Service address ranges, one for each IP family. You pass them
with the `--service-cluster-ip-range` flag, separated by a comma:

```shell
kube-apiserver --service-cluster-ip-range=10.96.0.0/16,fd00:10:96::/112
```

The kube-controller-manager must be started with the same value so that both components agree on which
addresses are valid.

## How an address is chosen

When you create a Service that does not define `.spec.ipFamilyPolicy`, Kubernetes assigns a cluster IP for
the Service from the secondary configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy`
to `SingleStack`. The Service then has one address, taken from the second range in the flag value.

For example, with the flag value shown above, a Service with no explicit policy receives an IPv6 address
from `fd00:10:96::/112`. Clients that need an IPv4 address must ask for it by setting
`.spec.ipFamilies` explicitly.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
    targetPort: 9376
```

Check the outcome after you create the Service:

```shell
kubectl get svc my-service -o jsonpath='{.spec.ipFamilyPolicy}{"\n"}{.spec.clusterIP}{"\n"}'
```

The output shows `SingleStack` followed by an address from the second range.

## Choose the family yourself

To control the family, list it in `.spec.ipFamilies`. The first entry decides the family of the primary
cluster IP:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-ipv4-service
spec:
  ipFamilies:
  - IPv4
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
```

With this definition the Service is a single-stack IPv4 Service, and its address comes from the IPv4
range in the flag value.

## Request both families

For a Service that carries one address for each family, set the policy to `PreferDualStack` or
`RequireDualStack`:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-dual-service
spec:
  ipFamilyPolicy: RequireDualStack
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
```

* `PreferDualStack` allocates two addresses when the cluster has two ranges, and one address otherwise.
* `RequireDualStack` fails if the cluster cannot allocate an address from both ranges.

The Service then lists both addresses in `.spec.clusterIPs`, in the same order as `.spec.ipFamilies`.

## Ordering of the ranges

Because the secondary range supplies the default address, the order of the two ranges in the flag value
matters to operators. If your workloads and tooling expect IPv4 addresses by default, put the IPv6 range
first and the IPv4 range second, or set `.spec.ipFamilies` on every Service.

## Verify the configuration

List the Services in a namespace together with their policy and address:

```shell
kubectl get svc -o custom-columns=NAME:.metadata.name,POLICY:.spec.ipFamilyPolicy,IP:.spec.clusterIP
```

Compare each address with the ranges passed to the API server. Every address must fall inside one of
them.

## Troubleshooting

* If a Service is created without an address in the family you expected, check `.spec.ipFamilies` and
  `.spec.ipFamilyPolicy`.
* If creation fails with an out-of-range error, compare the requested address to the values of
  `--service-cluster-ip-range` on both control plane components.
* If the API server and the controller manager disagree on the ranges, restart both with identical flag
  values.

## {{% heading "whatsnext" %}}

* Read about [IPv4/IPv6 dual-stack](/docs/concepts/services-networking/dual-stack/)
* Learn how to [validate dual-stack networking](/docs/tasks/network/validate-dual-stack/)
