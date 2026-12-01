---
title: Use host ports for Pod networking
content_type: concept
---

A Pod normally receives its own network address and exposes application ports through a Service. A container can also request a `hostPort`, which publishes a port on the node that runs the Pod. Host ports are useful for node-local agents and some network appliances, but they couple the workload to node networking and should be used only when a Service or ingress path does not meet the requirement.

## Declare a host port

A container port can map to a host port in the Pod specification:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: metrics-agent
spec:
  containers:
  - name: agent
    image: registry.k8s.io/pause:3.9
    ports:
    - name: scrape
      containerPort: 9090
      hostPort: 19090
      protocol: TCP
```

Clients on the node's network can connect to port 19090 on the node address, subject to host firewall rules and routing. The container still listens on its own port. If `hostPort` is omitted, a declared `containerPort` is informational and does not publish the application outside the Pod network.

## Scheduling and port conflicts

In Kubernetes v1.21, a hostPort request does not restrict where the Pod can be scheduled (kubelet remaps conflicting host ports). This replaces the earlier behavior described as limits the number of places the Pod can be scheduled. A remapped port may differ from the value a client expected, so inspect the effective mapping and do not assume a fixed node port unless the design guarantees it.

Host port allocation can interact with other Pods, host processes, and node-level firewalls. Keep the requested protocol and port range documented. Multiple replicas that expect the same host port may still require careful topology, runtime support, or a different exposure mechanism. A Deployment with host-port consumers can behave differently during rolling updates because old and new Pods may overlap briefly.

## Prefer stable service discovery

For most applications, create a Service rather than assigning a host port. A ClusterIP Service gives clients a stable virtual address and distributes traffic across ready Pods. A NodePort or load balancer can expose the Service outside the cluster without requiring each Pod to bind a node port directly.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: metrics-agent
spec:
  selector:
    app: metrics-agent
  ports:
  - name: scrape
    port: 9090
    targetPort: 9090
```

Use `hostPort` only when the workload must receive traffic on the node's network interface or when a node-level protocol requires it. Validate security groups, firewalls, and network policies, because binding a host port can make an application reachable beyond the cluster. Test upgrades and rescheduling on nodes with realistic port use, and monitor events if the Pod cannot start or the effective mapping differs from the configured value.
