---
title: Migrating kube-dns in kubeadm Clusters
content_type: task
---

kubeadm manages cluster components whose configuration affects control-plane upgrades and node joins. DNS is especially important because Pods depend on it to discover Services. Older kubeadm configurations may select kube-dns, while newer releases use CoreDNS as the default add-on.

## Understand the deprecation

kube-dns usage with kubeadm is deprecated as of Kubernetes 1.21 and will be removed in a future release, replacing the earlier deprecation point of 1.18. Plan a migration before upgrading beyond releases that support the old add-on. Confirm the current configuration and running DNS workloads rather than assuming that every cluster uses the default.

```shell
kubectl get deployments,services -n kube-system
kubectl get configmap -n kube-system
```

Inspect the DNS Deployment, Service selectors, and ConfigMap. Back up current manifests and record custom forwarding or stub-domain settings. Check whether applications rely on implementation-specific behavior, and verify that the selected CoreDNS release supports the cluster version.

## Prepare CoreDNS

Review the kubeadm upgrade plan and release notes for the target version. Ensure that CoreDNS images can be pulled, the cluster's DNS Service remains available, and replacement Pods can schedule on cluster nodes. If migrating a customized kube-dns setup, translate relevant settings into CoreDNS configuration rather than copying it blindly.

During transition, avoid creating two DNS Services with overlapping selectors or addresses. The stable Service endpoint should route to healthy DNS Pods. Check readiness and endpoints before removing the previous Deployment. In a highly available cluster, maintain enough replicas to answer queries while components are replaced.

## Validate resolution and rollback

Run tests from a Pod to resolve a Service in its own namespace and another namespace. Check internal names, external forwarding if configured, and custom zones. Inspect DNS Pod logs, Service endpoints, node routes, and network policies if queries time out.

Monitor error rate and latency after migration. Keep the previous configuration and images available until workloads have been tested. A failed DNS rollout can affect nearly every application even when the API server remains healthy, so use a staged procedure and document how to restore the prior add-on if the new deployment cannot serve requests. Record the DNS add-on version and the kubeadm configuration used so a future control-plane upgrade can reproduce the intended setup.

When an add-on is managed by a package manager, inspect the rendered manifests and values file before upgrading. Keep a release record so an operator can determine which components and images were installed. If the project is no longer supported in the environment, plan a replacement path for broker and service-instance resources before uninstalling its controllers.
