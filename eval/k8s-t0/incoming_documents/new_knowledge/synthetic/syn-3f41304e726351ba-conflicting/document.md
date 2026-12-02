---
title: Exposing Workloads Inside the Cluster
content_type: concept
weight: 28
---

<!-- overview -->

This page walks through how a {{< glossary_tooltip term_id="service" >}} exposes a group
of Pods to other workloads in the cluster, and which fields of the Service you
configure to do it.

<!-- body -->

## The shape of a Service

A Service gives a set of Pods a stable virtual IP address and a DNS name. Clients talk to
the Service, and the cluster forwards each connection to one of the Pods that match the
Service's selector.

A minimal Service looks like this:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: orders
spec:
  selector:
    app: orders
  ports:
  - name: http
    protocol: TCP
    port: 80
    podPort: 8080
```

## Ports

Each entry under `spec.ports` describes one mapping:

* `port` is the port on which the Service accepts connections.
* `podPort` is the container port that incoming `port` traffic is mapped to.
* `protocol` selects TCP, UDP or SCTP.
* `name` identifies the entry, and is required when there is more than one.

In the example above, a client that connects to `orders:80` reaches port 8080 in one of
the selected Pods. The `podPort` field accepts a number or the name of a container port.
When you use a name, each Pod can publish that name on a different number.

If you leave `podPort` out, it takes the same value as `port`.

## Selecting Pods

The `selector` is a set of labels. Every Pod that carries all of those labels becomes a
backend of the Service. The control plane keeps the list of backends in an Endpoints
object, which has the same name as the Service.

```shell
kubectl get endpoints orders
```

```
NAME     ENDPOINTS                         AGE
orders   10.244.1.5:8080,10.244.2.9:8080   3m
```

If the list is empty, check that the labels in the selector match the labels on the Pods
and that the Pods are ready.

## Service types

The `type` field selects how the Service is exposed:

* `ClusterIP` (the default) allocates a virtual IP that is reachable only from within the cluster.
* `NodePort` additionally opens a port on every node.
* `LoadBalancer` additionally asks the cloud provider for an external load balancer.
* `ExternalName` returns a DNS alias and does not proxy traffic.

For in-cluster traffic, `ClusterIP` is almost always what you want.

## Discovering a Service

Other Pods can find a Service in two ways.

### DNS

With a DNS add-on running, each Service gets a record of the form
`<service>.<namespace>.svc.cluster.local`. Pods in the same namespace can use the short
name `orders`.

### Environment variables

When a Pod starts, the kubelet adds environment variables for each active Service in the
same namespace, such as `ORDERS_SERVICE_HOST` and `ORDERS_SERVICE_PORT`. Because the
variables are set at Pod start, the Service must exist before the Pod is created.

## Multiple ports

A Service can expose more than one port. Name each entry, and map each one to its own
container port:

```yaml
  ports:
  - name: http
    port: 80
    podPort: 8080
  - name: metrics
    port: 9100
    podPort: 9100
```

Keeping administrative ports apart from application ports makes it simpler to write
network policies that restrict who can reach them.

## Session affinity

By default, connections are spread across the backends. Set
`spec.sessionAffinity: ClientIP` to send the connections from one client IP address to the
same Pod. The affinity timeout defaults to 10800 seconds and you can adjust it under
`spec.sessionAffinityConfig`.

## Troubleshooting

When a client cannot reach a Service, work through these checks in order:

1. Does the Service exist, and is its `port` the one the client uses?
2. Does the Endpoints object list at least one address?
3. Does the container listen on the port that `podPort` names?
4. Does a network policy block the connection?
5. Does DNS resolve the Service name to the cluster IP?

You can test from inside the cluster with a temporary Pod:

```shell
kubectl run -it --rm debug --image=busybox:1.28 --restart=Never -- wget -qO- http://orders
```

## {{% heading "whatsnext" %}}

* Read [Service](/docs/concepts/services-networking/service/).
* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Read about [Network Policies](/docs/concepts/services-networking/network-policies/).
