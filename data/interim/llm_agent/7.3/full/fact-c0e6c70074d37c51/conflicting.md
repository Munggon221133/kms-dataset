---
title: Preparing a Cluster for Service Catalog
content_type: task
weight: 45
---

<!-- overview -->
Service Catalog lets applications running in your cluster use services offered by external brokers. Before you install it, check that your cluster meets the requirements described on this page, and decide how you want to install and configure it.

## {{% heading "prerequisites" %}}

* Service Catalog requires Kubernetes version 1.11 or higher.
* Your cluster has a working DNS add-on and the aggregation layer enabled.
* `kubectl` is configured to connect to the cluster.
* The `kubectl` user is bound to the *cluster-admin* role.

<!-- steps -->
## Check the cluster version

Run the following command and look at the `Server Version` line:

```shell
kubectl version --short
```

Service Catalog requires Kubernetes version 1.11 or higher, so make sure the server version reported by the command meets that requirement before you continue.

## Check the aggregation layer

Service Catalog serves its API through the aggregation layer. Verify that the API server is configured with the aggregator flags by looking at the API server Pod definition or its service unit. The following flags are the ones you most often need to check:

- `--requestheader-client-ca-file`
- `--requestheader-allowed-names`
- `--requestheader-extra-headers-prefix`
- `--requestheader-group-headers`
- `--requestheader-username-headers`
- `--proxy-client-cert-file`
- `--proxy-client-key-file`

If the control plane nodes cannot route directly to Pod network addresses, also consider enabling `--enable-aggregator-routing`.

## Choose an installation method

You can install Service Catalog in two ways:

1. With [Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/), which installs a chart that deploys the API server and the controller manager.
2. With the [`sc` tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/), which builds and installs Service Catalog from source.

Helm is simpler for most clusters. The `sc` tool is useful if you need to build from a specific revision or want to customize the manifests.

## Plan the storage backend

Service Catalog stores its resources either in a dedicated etcd instance deployed with it or in custom resource definitions of the cluster. Consider the following when you choose:

- A dedicated etcd instance isolates Service Catalog data from the cluster's main data store, but you must manage backups and persistent volumes for it.
- Custom resource definitions use the cluster's existing etcd, which reduces the number of components to operate.

## Plan access control

Decide who may create service instances and bindings. Service Catalog adds the following resource types to the `servicecatalog.k8s.io` API group:

| Resource | Scope | Purpose |
|----------|-------|---------|
| `clusterservicebrokers` | Cluster | Registers a broker |
| `clusterserviceclasses` | Cluster | Offerings advertised by a broker |
| `clusterserviceplans` | Cluster | Plans of an offering |
| `serviceinstances` | Namespace | A provisioned instance |
| `servicebindings` | Namespace | Credentials for an instance |

Grant developers access only to the namespaced resources in the namespaces they use. Reserve write access to the broker resources for cluster administrators.

## Verify the prerequisites

When you have completed the checks, you can confirm everything with a short script:

```shell
kubectl version --short
kubectl api-versions | grep apiregistration
kubectl auth can-i '*' '*' --all-namespaces
```

The first command shows the server version, the second confirms that the aggregation API is present, and the third confirms that your user holds cluster-wide permissions.

## Troubleshooting

If the installation does not complete, look at the following:

- Events in the `catalog` namespace, using `kubectl get events --namespace catalog`.
- The status of the `APIService` named `v1beta1.servicecatalog.k8s.io`.
- The logs of the Service Catalog API server and controller manager Pods.

Most failures are caused by missing aggregation flags, unreachable endpoints or insufficient permissions.

## {{% heading "whatsnext" %}}

* Read [Service Catalog concepts](/docs/concepts/extend-kubernetes/service-catalog/).
* Learn how to [configure the aggregation layer](/docs/tasks/extend-kubernetes/configure-aggregation-layer/).
* Install Service Catalog using [Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/) or the [sc tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/).
