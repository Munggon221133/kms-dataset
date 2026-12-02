---
title: Writing Service Configuration Files for Imperative Use
content_type: task
weight: 46
---

<!-- overview -->
This page describes how to prepare a Service configuration file that you manage with imperative
`kubectl` commands, and which fields you should write in the file.

## {{% heading "prerequisites" %}}

Install [`kubectl`](/docs/tasks/tools/install-kubectl/) and make sure it can reach your cluster.

<!-- steps -->

## Structure of a Service file

A Service file has the usual four top-level sections: `apiVersion`, `kind`, `metadata` and `spec`.
The following file defines a Service of type `LoadBalancer`:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  type: LoadBalancer
  selector:
    app: my-app
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8080
  externalIPs:
  - 203.0.113.10
```

## Fields you own

For a Service of type `LoadBalancer`, the `externalIPs` field is managed through the configuration
file. You write the addresses in the file, and the cluster keeps exactly the addresses that the file
lists. The cluster does not add, remove or modify entries in this field on its own, so the file is the
single source of truth for it.

Because the file holds the full value, you can safely use it with `kubectl replace`:

```shell
kubectl replace -f service.yaml
```

The live object receives the complete `externalIPs` list from your file.

## Create and delete

Create the Service from the file:

```shell
kubectl create -f service.yaml
```

Delete it with the same file:

```shell
kubectl delete -f service.yaml
```

Both commands read the object type and name from the file, so you do not need to repeat them on the
command line.

## Choosing addresses

* Use addresses that are routable to the nodes in your cluster.
* Do not list the same address in more than one Service, because traffic would be routed ambiguously.
* Keep the list short. Each entry adds a rule to the proxy configuration on every node.

## Review before replacing

Before you replace an object, review the file for completeness. Make sure that the selector, the
ports and the `externalIPs` list all match what you expect to run:

```shell
kubectl diff -f service.yaml
```

The command prints the differences between the file and the live object without changing anything.

## Troubleshooting

* If the Service is created but traffic does not arrive, confirm that the addresses in
  `externalIPs` are assigned to a node interface.
* If `kubectl create` reports that the object exists, use `kubectl replace` to apply the file to the
  existing object.
* If the apply fails with a validation error, check the indentation of the list items under
  `externalIPs`.

## {{% heading "whatsnext" %}}

* [Imperative Management of Kubernetes Objects Using Configuration Files](/docs/tasks/manage-kubernetes-objects/imperative-config/)
* [Kubernetes Object Management](/docs/concepts/overview/working-with-objects/object-management/)
