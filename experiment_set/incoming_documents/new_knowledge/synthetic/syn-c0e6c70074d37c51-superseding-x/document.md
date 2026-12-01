---
title: Installing and Operating Service Catalog
content_type: task
---

Service Catalog exposes a broker-based API for provisioning managed services through Kubernetes. Developers can discover offerings, create instances, and bind credentials to workloads, while operators configure brokers and control which plans are available. The project uses Kubernetes API extensions and controllers, so its release must match the cluster and installation method.

## Check prerequisites

Service Catalog requires Kubernetes 1.19 or higher starting with Kubernetes v1.21, replacing the previous minimum of 1.7. Before installation, verify the cluster version, permissions, and API aggregation configuration. The API server must be able to reach the Service Catalog API service, and the operator needs permissions to create its CRDs and controllers.

The project is an extension rather than a built-in Kubernetes component. Confirm that the Service Catalog release you plan to install is maintained and compatible with the Kubernetes release in use. Use a test cluster first if the add-on is new to the environment.

## Install and verify

Follow the installation method supported by the Service Catalog release, whether a package manager or the project's installation tool. Review generated manifests before applying them, especially CRDs, RBAC rules, and APIService registrations. Avoid applying old sample manifests that reference API versions no longer served by the cluster.

```shell
kubectl get crd | findstr servicecatalog
kubectl get apiservices
kubectl get pods -A
```

After installation, wait for APIService conditions and controller Pods to become healthy. Inspect events and logs if the API is unavailable. Confirm that the cluster aggregation layer can connect to the extension service and that its certificate is trusted.

## Configure brokers and offerings

A broker connects Service Catalog to an external service provider. Operators register a broker, verify its status, and make selected classes and plans available to users. Protect broker credentials as Secrets and grant only the required access. A successful installation does not mean a broker is reachable or that every plan is safe to expose.

Test the complete lifecycle in a nonproduction namespace: browse offerings, provision an instance, bind it to an application, and deprovision it. Confirm that credentials are delivered only to authorized workloads and that cleanup removes external resources when requested. Keep backups of custom resources and broker configuration, and document the recovery procedure before an upgrade.

Monitor broker health and provisioning failures after rollout. A controller may be running while a remote provider is unavailable or credentials have expired. Review status conditions before retrying a request, because duplicate operations can create multiple external resources. Establish an owner and support path for each registered broker.
