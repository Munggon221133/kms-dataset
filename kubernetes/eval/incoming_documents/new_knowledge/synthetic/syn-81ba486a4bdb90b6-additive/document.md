---
title: Verify and Troubleshoot a Service Catalog Installation
content_type: task
weight: 40
---

<!-- overview -->
This page shows how to check that a Service Catalog installation is healthy,
how to inspect the components it deploys, and how to collect the information
you need when something does not work.

## {{% heading "prerequisites" %}}

* A cluster where Service Catalog is already installed, either with
  [Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/) or
  with the [`sc` tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/).
* `kubectl` configured to connect to that cluster. As described on the
  installation pages, `kubectl` v1.7 or higher is required.
* Permission to read objects in the namespace where Service Catalog runs
  (the examples use `catalog`).

<!-- steps -->

## Check the Service Catalog components

Service Catalog consists of an API server and a controller manager. Both run
as Deployments. List them to see whether they are ready:

```shell
kubectl get deployments --namespace catalog
```

Each Deployment should report all of its replicas as available. If a Deployment
is not ready, look at its Pods:

```shell
kubectl get pods --namespace catalog
kubectl describe pod <pod-name> --namespace catalog
```

## Check the aggregated API

The Service Catalog API server is registered with the Kubernetes API
aggregation layer. You can confirm the registration by listing the APIService
objects:

```shell
kubectl get apiservices | grep servicecatalog
```

The entry for `v1beta1.servicecatalog.k8s.io` should show `True` in the
`AVAILABLE` column. A value of `False` usually means that the aggregator cannot
reach the Service Catalog API server, for example because of a network policy
or a certificate problem.

To see the reason, describe the object:

```shell
kubectl describe apiservice v1beta1.servicecatalog.k8s.io
```

## List the resources that Service Catalog adds

Once the API is available, you can query its resource types:

```shell
kubectl api-resources --api-group=servicecatalog.k8s.io
```

The output includes ClusterServiceBroker, ClusterServiceClass,
ClusterServicePlan, ServiceInstance and ServiceBinding. If the command returns
an error, the aggregated API is not working and you should return to the
previous section.

## Register a broker and wait for its catalog

A broker is registered with a ClusterServiceBroker object. After you create it,
the controller fetches the catalog of the broker and creates a
ClusterServiceClass for every service the broker offers.

```shell
kubectl get clusterservicebrokers
kubectl get clusterserviceclasses
```

The broker object has a `Ready` condition. If it stays `False`, read the
message in its status:

```shell
kubectl get clusterservicebroker <broker-name> -o yaml
```

Typical reasons are a wrong URL, a failed TLS handshake with the broker, or
missing credentials.

## Inspect instances and bindings

A ServiceInstance is provisioned asynchronously. Its `status.conditions` list
shows the current step. Use the following command to watch it:

```shell
kubectl get serviceinstances --namespace <namespace> --watch
```

After an instance is ready, create a ServiceBinding. The controller stores the
credentials returned by the broker in a Secret whose name is set by
`.spec.secretName` of the binding.

## Collect logs

Logs of the two components are the main source of information:

```shell
kubectl logs deployment/catalog-catalog-apiserver --namespace catalog --all-containers
kubectl logs deployment/catalog-catalog-controller-manager --namespace catalog
```

The names depend on the release name that you chose at install time.

## Common problems

* **The APIService is not available.** Check that the Service in front of the
  API server has endpoints and that the Pods are running.
* **The broker is not ready.** Check the URL and the credentials in the
  ClusterServiceBroker spec, and test that the Pods of the controller manager
  can reach the broker.
* **A binding stays unready.** Read the events of the binding with
  `kubectl describe servicebinding` for the error returned by the broker.

## {{% heading "whatsnext" %}}

* Read about [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/)
* Learn how to [install Service Catalog using Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/)
* Learn how to [install Service Catalog using the sc tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/)
