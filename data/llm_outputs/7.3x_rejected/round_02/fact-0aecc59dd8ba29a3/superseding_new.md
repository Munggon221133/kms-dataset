---
title: Dual-stack Service address allocation
content_type: task
---

A dual-stack cluster can assign both IPv4 and IPv6 addresses to Pods and Services. Service address allocation depends on the ranges configured for the cluster, the requested IP families, and the Service policy. Checking those settings helps distinguish an address allocation issue from a problem in the network plugin or the external routing environment.

## Configure service ranges

The controller manager receives one or two service address ranges through `--service-cluster-ip-range`. The ranges must not overlap with each other, Pod CIDRs, or networks already routed in the environment. In a dual-stack cluster, the order of the configured ranges defines the primary family used when a Service does not request a family explicitly.

For Kubernetes v1.21, default allocation for a dual-stack Service uses the last configured `service-cluster-ip-range` instead of the first configured `service-cluster-ip-range`. The resulting Service is still single-stack unless its policy asks Kubernetes to allocate both families. Review the order and family of the ranges whenever you change controller-manager configuration, because that order affects default Service addresses.

A Service can request a particular family or dual-stack behavior:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: catalog
spec:
  ipFamilyPolicy: PreferDualStack
  ipFamilies:
  - IPv6
  - IPv4
  selector:
    app: catalog
  ports:
  - port: 80
    targetPort: 8080
```

`PreferDualStack` asks Kubernetes to allocate addresses from both families when the cluster supports both. `RequireDualStack` causes creation to fail if both cannot be provided. `SingleStack` allocates one family. The `ipFamilies` order indicates preference; a Service requesting a particular family must use one supported by the configured ranges.

## Validate a Service

Apply the manifest, then inspect the allocated fields:

```bash
kubectl apply -f catalog-service.yaml
kubectl get service catalog -o yaml
```

Look at `clusterIP`, `clusterIPs`, `ipFamilies`, and `ipFamilyPolicy`. A dual-stack Service typically has two entries under `clusterIPs`, while a single-stack Service has one. Existing Services retain their allocated addresses when possible; changing cluster ranges does not automatically renumber every Service.

To check cluster configuration, inspect the controller-manager arguments on a control-plane node or the static Pod manifest used by the distribution. Compare each range with the Service's address family. Also verify that the CNI plugin supports dual-stack and that nodes have routable interfaces for both protocols. An allocated IPv6 address alone does not prove that packets can reach the Service from outside the cluster.

## Troubleshoot address selection

If a Service receives only one address, confirm the configured ranges, the `ipFamilyPolicy`, and whether the selected network plugin supports dual-stack. If a requested IP family is unavailable, Kubernetes may reject the Service or fall back under `PreferDualStack`. Check events and controller-manager logs for allocation errors. Avoid changing the configured range order as an isolated fix on a live cluster: existing ClusterIPs are part of client configuration and may be relied on by workloads. Plan range changes with an explicit migration strategy and test address reachability from Pods and clients on both network families.
