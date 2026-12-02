---
title: Inspect and Troubleshoot Service IP Allocation in Dual-Stack Clusters
content_type: task
weight: 70
---

<!-- overview -->
This page shows how to inspect the IP addresses that a dual-stack cluster assigns to
{{< glossary_tooltip text="Services" term_id="service" >}}, how to read the related
Service fields, and how to diagnose common allocation problems.

## {{% heading "prerequisites" %}}

* A [dual-stack enabled](/docs/concepts/services-networking/dual-stack/) cluster
* `kubectl` configured to talk to that cluster
* Permission to read Services and Events in the namespace you are working in

<!-- steps -->

## Read the address fields of a Service

A dual-stack Service exposes its addresses in several fields. Print them together with a
custom column view:

```shell
kubectl get svc my-service -o custom-columns=NAME:.metadata.name,POLICY:.spec.ipFamilyPolicy,FAMILIES:.spec.ipFamilies,CLUSTERIPS:.spec.clusterIPs
```

The fields have these meanings:

* `.spec.clusterIP` holds the primary cluster IP.
* `.spec.clusterIPs` holds one address per IP family, in the same order as `.spec.ipFamilies`.
* `.spec.ipFamilies` lists the families the Service uses, for example `IPv4` and `IPv6`.
* `.spec.ipFamilyPolicy` is one of `SingleStack`, `PreferDualStack` or `RequireDualStack`.

When you create a Service that does not set `.spec.ipFamilyPolicy`, Kubernetes assigns a cluster IP for
the Service from the first configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy` to
`SingleStack`.

## Check which ranges the control plane serves

The cluster IP ranges come from the flags passed to the API server and the controller manager. To see
what a running control plane was started with, inspect the static Pod manifests on a control plane node:

```shell
grep -- --service-cluster-ip-range /etc/kubernetes/manifests/kube-apiserver.yaml
grep -- --service-cluster-ip-range /etc/kubernetes/manifests/kube-controller-manager.yaml
```

Both components must be given the same value. If the two values differ, Services can be allocated
addresses that other components do not expect, and you may see unexpected failures when you create
Services.

## Request a specific address

You can ask for a particular cluster IP by setting `.spec.clusterIP` yourself. The address must fall
inside one of the configured ranges and must not already be in use:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-fixed-service
spec:
  ipFamilyPolicy: PreferDualStack
  ipFamilies:
  - IPv4
  - IPv6
  clusterIPs:
  - 10.96.50.10
  - fd00:10:96::5010
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
```

Provide one address for each family you list. If you supply an address from a family that is not listed in
`.spec.ipFamilies`, the API server rejects the Service.

## Troubleshoot allocation failures

### The Service is rejected with an "out of range" message

Check that every address in `.spec.clusterIPs` falls inside a range that the API server was started with.
Compare the address against the output of the `grep` command shown earlier.

### The Service is rejected because the address is already allocated

Another Service already holds the address. List all cluster IPs in use and look for the duplicate:

```shell
kubectl get svc --all-namespaces -o jsonpath='{range .items[*]}{.metadata.namespace}/{.metadata.name}{"\t"}{.spec.clusterIPs}{"\n"}{end}'
```

Pick a free address, or delete the Service that no longer needs it.

### The Service has only one address when you expected two

A Service with `.spec.ipFamilyPolicy` set to `SingleStack` receives a single address even in a dual-stack
cluster. Set the policy to `PreferDualStack` or `RequireDualStack` to receive one address per family.
With `RequireDualStack`, creation fails if the cluster cannot provide both families. With
`PreferDualStack`, the Service falls back to a single family when the cluster is not dual-stack.

### Adjusting the policy on an existing Service

You can edit `.spec.ipFamilyPolicy` on an existing Service. Moving from `SingleStack` to
`PreferDualStack` adds a second address in the other family to `.spec.clusterIPs`. The existing primary
address is kept, so clients that already use it keep working.

```shell
kubectl patch svc my-service -p '{"spec":{"ipFamilyPolicy":"PreferDualStack"}}'
```

Confirm the result:

```shell
kubectl get svc my-service -o jsonpath='{.spec.clusterIPs}'
```

## Look at Events

When allocation fails, the API server records a message on the Service. View Events for the Service to
find the reason:

```shell
kubectl describe svc my-service
```

Look at the `Events` section at the end of the output. Messages that mention an allocator or an IP
family point to a mismatch between the Service fields and the configured ranges.

## {{% heading "whatsnext" %}}

* Read about [IPv4/IPv6 dual-stack](/docs/concepts/services-networking/dual-stack/)
* Validate your setup with [Validate IPv4/IPv6 dual-stack](/docs/tasks/network/validate-dual-stack/)
