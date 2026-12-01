---
title: Manage Service external addresses declaratively
content_type: task
---

A Service of type `LoadBalancer` can receive an address that clients use to reach an application from outside the cluster. The Service API also includes `externalIPs`, a list of addresses for which cluster networking routes traffic to the Service. These values describe the addresses associated with the Service; the control plane does not automatically provision a cloud load balancer merely because an external IP is listed.

## Set external IP values

In Kubernetes v1.21, the externalIPs field is managed through the configuration file. This replaces the earlier behavior in which the externalIPs field is managed independently from the configuration and updated by the system or cloud. Declare the intended addresses in the Service manifest and apply the change through your normal configuration workflow. The network around the cluster must route traffic for those addresses to nodes that can forward it to the Service.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: reports
  namespace: apps
spec:
  type: ClusterIP
  externalIPs:
  - 192.0.2.45
  selector:
    app: reports
  ports:
  - name: http
    port: 80
    targetPort: 8080
```

Use addresses that are reserved for the cluster or assigned by the network administrator. Do not choose an address already used by another host or Service. `externalIPs` does not create a firewall rule, announce a route, allocate an IP from a cloud provider, or provide health checking. Those responsibilities belong to the surrounding network or a load balancer implementation.

## Apply and inspect configuration

Store the Service manifest in version control and apply it with `kubectl apply -f`. Inspect the live object to verify the field:

```bash
kubectl apply -f reports-service.yaml
kubectl get service reports -n apps -o yaml
```

For imperative changes, `kubectl patch` can update a list, but keep the declarative source synchronized or a later apply may revert the patch. Review changes to externally reachable addresses because they can expose an application beyond the cluster network.

## Troubleshoot connectivity

If a client cannot connect, check DNS or the destination address first, then verify that the network routes packets to a node. Confirm Service selectors match ready Pods and that the target port is listening. Network policies, host firewalls, and cloud security groups can block traffic even when the Service object is correct. Inspect EndpointSlices and test from a client in the same network path as the intended users.

For cloud-provisioned addresses, use the provider's load balancer integration and the appropriate Service type or annotations. Do not assume that an `externalIPs` entry represents a managed resource. If the external address changes, update the configuration and coordinate DNS, routing, and client caches. Keep a rollback manifest available so an incorrect address can be removed quickly without altering unrelated Service fields.

