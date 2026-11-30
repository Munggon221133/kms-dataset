---
title: Debugging Pods That Expose Host Ports
content_type: task
weight: 45
---

<!-- overview -->
This page describes how to investigate Pods that use `hostPort` or `hostNetwork`
and fail to start, stay in `Pending`, or are unreachable. It extends the general
guidance in [Debug Pods](/docs/tasks/debug-application-cluster/debug-application/).

## {{% heading "prerequisites" %}}

You should have a Pod that declares a `hostPort` and a basic understanding of
[Pod scheduling](/docs/concepts/scheduling-eviction/kube-scheduler/).

<!-- steps -->

## How host ports are declared

A container port can request a port on the node it runs on:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hostport-demo
spec:
  containers:
  - name: web
    image: nginx
    ports:
    - containerPort: 80
      hostPort: 8080
      hostIP: 127.0.0.1
      protocol: TCP
```

The `hostIP` field is optional and defaults to `0.0.0.0`. The `protocol` field
defaults to `TCP`. When you bind a Pod to a `hostPort`, it limits the number of
places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`>
combination must be unique.

## Find the reason a Pod is Pending

Describe the Pod and read the events at the bottom of the output:

```shell
kubectl describe pod hostport-demo
```

A message similar to the following points to a port conflict:

```
0/3 nodes are available: 3 node(s) didn't have free ports for the requested pod ports.
```

The message means that every node already has another Pod using the requested
combination.

## Check which Pods use a host port

List the Pods that declare host ports across all namespaces:

```shell
kubectl get pods --all-namespaces -o jsonpath='{range .items[*]}{.metadata.namespace}{"/"}{.metadata.name}{"\t"}{.spec.containers[*].ports[*].hostPort}{"\n"}{end}'
```

Rows with an empty second column do not request a host port. To look at a single
node, add `--field-selector spec.nodeName=<node>`.

## Ports used by processes outside Kubernetes

The scheduler only knows about host ports requested by Pods. A daemon started
directly on the node, such as a monitoring agent, is invisible to it. If such a
process already listens on the port, the Pod is scheduled but the container fails
to start. Check the container status and the node:

```shell
kubectl describe pod hostport-demo
ssh <node> ss -ltnp
```

Pick a port outside the node's local port range, which you can read from
`/proc/sys/net/ipv4/ip_local_port_range`, to avoid collisions with outgoing
connections.

## Pods using hostNetwork

A Pod with `hostNetwork: true` shares the network namespace of the node. Its
container ports are opened directly on the node, even when `hostPort` is not set.
Two such Pods that listen on the same port cannot run on the same node, but the
scheduler does not detect this unless the ports are also listed under `ports`.
Declare every port that a `hostNetwork` Pod listens on, so the scheduler can
account for it.

## Alternatives to host ports

Where possible, avoid host ports:

* Use a `NodePort` or `LoadBalancer` Service to expose the Pod.
* Use an Ingress controller to route HTTP traffic.
* Use `kubectl port-forward` for temporary access while debugging.

```shell
kubectl port-forward pod/hostport-demo 8080:80
```

## Verify the fix

After you remove the conflict, delete the Pending Pod or wait for the controller
to re-create it, then check that it runs:

```shell
kubectl get pod hostport-demo -o wide
```

The `NODE` column shows where the Pod was placed. Confirm that the port answers on
that node:

```shell
curl http://<node-ip>:8080/
```

## {{% heading "whatsnext" %}}

* Read about [assigning Pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).
* Read [Debug Services](/docs/tasks/debug-application-cluster/debug-service/).
