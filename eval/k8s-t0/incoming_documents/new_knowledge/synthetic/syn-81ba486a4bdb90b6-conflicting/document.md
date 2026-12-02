---
title: Prepare a Cluster for Service Catalog
content_type: task
weight: 35
---

<!-- overview -->
This page lists what you need to prepare before you add Service Catalog to a
cluster, and shows how to check each item.

## {{% heading "prerequisites" %}}

* Administrator access to the cluster.
* Network access from the cluster to the service brokers that you plan to use.

<!-- steps -->

## Check the versions

Service Catalog requires Kubernetes version 1.16 or higher. `kubectl` must be
configured to connect to a cluster of that version. Check both versions with:

```shell
kubectl version --short
```

The output shows the version of the client and of the server. Make sure that
the server version meets the requirement before you continue.

## Check that the API aggregation layer is enabled

Service Catalog adds its own API server and registers it with the aggregation
layer. Confirm that the aggregator is active:

```shell
kubectl get apiservices
```

The list should contain the built-in entries such as `v1.apps` and
`v1.batch`. If the list is empty or the command fails, review the API server
configuration.

## Check RBAC

Installing Service Catalog creates ClusterRoles and ClusterRoleBindings. Your
user must be allowed to create them. A quick test:

```shell
kubectl auth can-i create clusterroles
kubectl auth can-i create clusterrolebindings
```

Both commands must print `yes`.

## Choose a namespace

Service Catalog is usually installed in its own namespace. Create it up front
if you want control over labels and quotas:

```shell
kubectl create namespace catalog
```

## Decide how to install

You can install Service Catalog in two ways:

| Method   | Suited for                                                       |
|----------|------------------------------------------------------------------|
| Helm     | Clusters where you already manage releases with Helm             |
| `sc` tool | Clusters where you want a single command and no Helm dependency |

Both methods deploy the same components: an API server and a controller
manager.

## Plan storage for the API server

The Service Catalog API server stores its objects either in a dedicated etcd
instance or through CustomResourceDefinitions. The choice affects backup and
upgrade procedures:

* With a dedicated etcd, you back up that etcd separately from the cluster
  data.
* With CustomResourceDefinitions, the objects are part of the normal cluster
  backup.

Decide which storage fits your operations before you install.

## Plan for brokers

Each broker is registered with a ClusterServiceBroker object. Prepare the
following information for every broker:

1. The URL of the broker.
2. The authentication method and its credentials.
3. The CA bundle, if the broker uses a certificate that is not publicly trusted.

Keep the credentials in a Secret and reference the Secret from the broker
object. Do not place credentials in the manifest itself.

## Test connectivity

Before you register a broker, test that a Pod in the cluster can reach it:

```shell
kubectl run broker-test --image=busybox --restart=Never --rm -it -- wget -qO- <broker-url>/v2/catalog
```

A response in JSON confirms that the broker is reachable and that it answers
catalog requests.

## {{% heading "whatsnext" %}}

* Read about [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/)
* Learn how to [install Service Catalog using Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/)
* Learn how to [install Service Catalog using the sc tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/)
