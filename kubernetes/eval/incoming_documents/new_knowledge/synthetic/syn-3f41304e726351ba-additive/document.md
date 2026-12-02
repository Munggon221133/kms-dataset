---
title: Port Mapping Patterns for Services
content_type: concept
weight: 25
---

<!-- overview -->

A {{< glossary_tooltip term_id="service" >}} sits between clients and a set of Pods,
and most of its configuration is about ports. This page describes common patterns
for exposing ports through a Service, and points out some caveats you should know
about when you design your manifests.

<!-- body -->

## Ports in a Service definition

Each entry in `spec.ports` of a Service describes one mapping. The main fields are:

* `port`: the port that the Service itself exposes inside the cluster.
* `targetPort`: the container port that incoming `port` traffic is mapped to.
* `protocol`: `TCP` (the default), `UDP` or `SCTP`.
* `name`: a label for the mapping, required when the Service has more than one port.
* `nodePort`: the port opened on every node, for Services of type `NodePort` or `LoadBalancer`.

If you omit `targetPort`, it defaults to the value of `port`.

## Referring to a port by name

The `targetPort` field accepts either a number or the name of a container port.
Using a name decouples the Service from the numeric port that each Pod happens to use.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
  labels:
    app: web
spec:
  containers:
  - name: nginx
    image: nginx:1.19
    ports:
    - name: http-web
      containerPort: 8080
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: http-web
```

Because the name is resolved against each selected Pod separately, two Pods behind the
same Service can expose the named port on different numbers. This is useful during a
migration of a workload from one port number to another, because you can run both
versions of the Pod behind one Service without editing the Service.

## Exposing several ports

A Service can expose several ports at once. Give each one a `name`; names must be
unique within the Service and must be valid DNS labels.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-app
spec:
  selector:
    app: my-app
  ports:
  - name: http
    port: 80
    targetPort: 9376
  - name: metrics
    port: 9100
    targetPort: 9100
```

A common pattern is to keep operational ports such as metrics on a separate entry, so
that you can apply different network policies to them.

## Caveats

### The target port must be reachable on the Pod

A Service does not verify that the container is listening on the port you mapped to.
If the process in the container listens on a different port, connections are accepted by
the Service but fail when they reach the Pod. A readiness probe on the intended port is
a simple way to keep such Pods out of the endpoints list.

### Named ports and headless Services

For a headless Service (one with `clusterIP: None`), kube-proxy does not handle traffic.
The `port` and `targetPort` values are still published in the Endpoints object, so
clients that read the Endpoints directly can find the port numbers that the Pods use.

### Port numbers must be valid

Both `port` and `targetPort` must be within the range 1 to 65535. A named `targetPort`
must follow the IANA service name rules: at most 15 characters, using lowercase letters,
digits and hyphens, with at least one letter.

### Different protocols on the same number

You can use the same port number for TCP and UDP in one Service, as long as the
entries have different names. This is how a DNS server is often exposed:

```yaml
  ports:
  - name: dns-tcp
    port: 53
    protocol: TCP
    targetPort: 53
  - name: dns-udp
    port: 53
    protocol: UDP
    targetPort: 53
```

Mixing protocols on a Service of type `LoadBalancer` depends on support from your cloud
provider, so check its documentation before you rely on it.

## Checking the result

To see which port numbers a Service resolved to, look at its Endpoints:

```shell
kubectl get endpoints web
```

```
NAME   ENDPOINTS                         AGE
web    10.244.1.5:8080,10.244.2.9:8080   2m
```

The list shows each Pod IP together with the resolved container port. If a named
`targetPort` does not match any container port in the selected Pods, the endpoints list
stays empty.

## {{% heading "whatsnext" %}}

* Read [Service](/docs/concepts/services-networking/service/) for the full description of the object.
* Read [Connecting Applications with Services](/docs/concepts/services-networking/connect-applications-service/).
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
