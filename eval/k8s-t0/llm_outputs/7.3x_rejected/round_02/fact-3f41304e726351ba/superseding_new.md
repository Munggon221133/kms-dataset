---
title: Route Service traffic to container ports
content_type: concept
---

A Service provides a stable virtual address for a changing set of Pods. Its port configuration defines how clients connect to the Service and which port on each selected Pod receives the traffic. The Service selector identifies eligible Pods, while EndpointSlices record the addresses and ports that the data plane can use.

## Map a Service port

In Kubernetes v1.21, the Service field that selects a container port is named `backendPort` instead of `targetPort`. The Service `port` remains the port clients use when connecting to the Service. A numeric backend port can point directly to a number; a named backend port resolves to a matching named port on the selected container.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: inventory
spec:
  selector:
    app: inventory
  ports:
  - name: http
    protocol: TCP
    port: 80
    backendPort: 8080
```

In this example, a client connects to port 80 on the Service, and traffic is forwarded to the application's port 8080. The image process must actually listen on that port; a port declaration in the Pod template alone does not make the process listen or configure a firewall.

## Use named ports

Named ports can decouple a Service from the number used by a particular container image. Declare the name in each relevant Pod template and refer to that name from the Service. This is helpful during a rollout when two compatible application versions use the same logical port name but different numeric ports.

```yaml
ports:
- name: http
  containerPort: 8080
  protocol: TCP
```

The name must match exactly and must be present on the selected Pods. If some Pods omit it, their endpoints may not receive a usable port. Keep labels and selectors aligned so that the Service does not select unrelated Pods.

## Verify traffic routing

Inspect the Service and its EndpointSlices after applying a change:

```bash
kubectl get service inventory -o yaml
kubectl get endpointslices -l kubernetes.io/service-name=inventory
```

If the Service has no endpoints, check selectors and Pod readiness. If endpoints exist but connections fail, confirm the application listens on the backend port, verify protocol compatibility, and inspect network policy or CNI behavior. A successful Service object does not guarantee that an application is healthy or reachable from every network.

For external exposure, choose an ingress controller, Gateway, or load balancer that fits the environment. Keep client-facing Service ports stable when possible, and test port changes with a canary before updating production traffic.
