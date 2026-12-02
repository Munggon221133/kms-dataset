---
title: Verifying and Troubleshooting a Service Catalog Installation
content_type: task
weight: 40
---

<!-- overview -->
After you install Service Catalog, you should confirm that its API is reachable and that the controller is healthy before you register any service brokers. This page describes a set of checks you can run, and the most common causes of failure.

## {{% heading "prerequisites" %}}

* Service Catalog is installed in your cluster, using either Helm or the `sc` tool.
* Service Catalog requires Kubernetes version 1.7+.
* `kubectl` is configured to connect to the cluster, and your user can read objects in the `catalog` namespace.

<!-- steps -->
## Check the aggregated API

Service Catalog presents its API through the Kubernetes aggregation layer. This means the API server forwards requests for the `servicecatalog.k8s.io` group to the Service Catalog API server pod. Start by checking the `APIService` object:

```shell
kubectl get apiservices v1beta1.servicecatalog.k8s.io
```

The `AVAILABLE` column should show `True`. If it shows `False`, describe the object and read the message in the `Conditions` section:

```shell
kubectl describe apiservice v1beta1.servicecatalog.k8s.io
```

Typical messages include a failed connection to the backing Service, a missing endpoint, or a certificate problem.

## Check the Pods

List the Pods in the namespace where you installed Service Catalog. The default namespace used by the installation guides is `catalog`:

```shell
kubectl get pods --namespace catalog
```

You should see one Pod for the API server and one for the controller manager. Both should be `Running` and `Ready`. If a Pod is restarting, inspect its logs:

```shell
kubectl logs --namespace catalog deployment/catalog-catalog-apiserver
kubectl logs --namespace catalog deployment/catalog-catalog-controller-manager
```

## Check that the API responds

Run a simple request against one of the Service Catalog resource types:

```shell
kubectl get clusterservicebrokers
kubectl get clusterserviceclasses
```

An empty list is expected before you register a broker. An error such as `the server could not find the requested resource` indicates that the aggregated API is not being served.

## Aggregation layer settings

The aggregation layer relies on the API server being able to reach extension API servers. In clusters where the control plane runs on nodes that cannot route to Pod IP addresses, requests to the Service Catalog API server fail. Two settings are worth knowing about:

- The `--enable-aggregator-routing` flag on `kube-apiserver` makes the API server route aggregator requests directly to endpoint IPs rather than through the Service cluster IP.
- The `--requestheader-client-ca-file` and related `--requestheader-*` flags must be configured so that the extension API server can verify the identity of the main API server.

Managed clusters usually configure these for you. For clusters you operate yourself, consult the documentation for [configuring the aggregation layer](/docs/tasks/extend-kubernetes/configure-aggregation-layer/).

## Common problems

### Webhook certificate errors

The Service Catalog API server and the controller manager communicate through certificates generated during installation. If you regenerate certificates but do not restart the Pods, requests can fail with TLS errors. Restart both deployments after you rotate the certificates:

```shell
kubectl rollout restart --namespace catalog deployment/catalog-catalog-apiserver
```

### etcd storage

Service Catalog can store its data either in its own etcd instance or by using custom resource definitions. When it uses its own etcd, make sure the etcd Pod has a persistent volume if you want data to survive restarts. Without persistent storage, broker registrations and instances are lost when the Pod is rescheduled.

### RBAC

The user who installs Service Catalog needs the *cluster-admin* role. For day to day use, grant users the minimum permissions on the `servicecatalog.k8s.io` API group. For example, application developers usually only need access to `serviceinstances` and `servicebindings` in their own namespaces.

## Cleaning up a failed installation

If the installation fails part way, remove the partially created resources before you try again:

```shell
helm uninstall catalog --namespace catalog
kubectl delete apiservice v1beta1.servicecatalog.k8s.io
kubectl delete namespace catalog
```

Deleting the `APIService` is important. If a stale `APIService` object remains and its backing Service is gone, commands such as `kubectl api-resources` can become slow or print discovery errors.

## {{% heading "whatsnext" %}}

* Read [Service Catalog concepts](/docs/concepts/extend-kubernetes/service-catalog/).
* Learn how to [install Service Catalog using Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/).
* Learn how to [install Service Catalog using the sc tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/).
