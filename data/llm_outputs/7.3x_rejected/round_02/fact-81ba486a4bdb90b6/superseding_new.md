---
title: Install and operate Service Catalog
content_type: task
---

Service Catalog connects Kubernetes users with externally provided services through a broker API. A service broker advertises available plans, provisions an instance when a user requests one, and can bind credentials or connection details to a workload. This model lets teams consume managed databases, queues, or other services through Kubernetes objects rather than maintaining each backend manually.

## Check version requirements

Service Catalog installation requires Kubernetes v1.16 or higher in the v1.21 documentation, replacing the previous minimum of v1.7. Verify that the Kubernetes API extensions and components used by the selected Service Catalog release are compatible with the target cluster. Service Catalog is an optional extension; it is not installed by kubeadm as part of a standard control plane.

Before installation, review the release-specific requirements, permissions, and broker compatibility. Ensure that the cluster has a functioning API server, DNS, and network access from the Service Catalog components to the broker. Create a test cluster or namespace when evaluating a new broker implementation.

## Register a broker

The broker endpoint exposes a catalog of service offerings and plans. Administrators configure credentials and network access so that the Service Catalog controller can query the broker. Protect broker credentials with Kubernetes Secrets and limit access to the namespace and service accounts that need them.

After registering the broker, inspect its catalog and choose an offering that matches the application's capacity and durability requirements. A provisioned service instance is a separate resource from the Pod that consumes it. Review cost, backup, networking, and deletion behavior before allowing users to create instances.

## Provision and bind a service

A user creates a service instance request that identifies the offering and plan. The broker provisions the backend and reports status asynchronously. A binding request can then obtain connection information or credentials for a workload. Do not assume that every broker creates a Kubernetes Secret with the same keys; read the broker's documentation and configure the application to consume its outputs securely.

Watch the instance and binding status while troubleshooting:

```bash
kubectl get serviceinstances,servicebindings -A
kubectl describe serviceinstance database-main -n apps
```

Failures can result from invalid plans, broker authentication, network timeouts, or quota limits on the external provider. Inspect controller logs and broker status without exposing credential values.

## Manage lifecycle

Deleting an instance may delete the external service and its data, depending on broker behavior. Confirm retention and backup policies before removing a production resource. Keep Service Catalog component versions aligned with the Kubernetes release, and plan migration if the extension is no longer maintained by the cluster distribution. Document ownership of broker credentials and establish a recovery procedure for partially provisioned resources.
