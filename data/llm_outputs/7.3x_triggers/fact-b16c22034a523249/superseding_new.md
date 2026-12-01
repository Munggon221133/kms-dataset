---
title: Selecting a DNS Add-on with kubeadm
content_type: task
---

kubeadm configures a DNS add-on so Pods can discover Services by name. CoreDNS is the default DNS implementation for kubeadm clusters, while older clusters may use kube-dns. The add-on's Deployment, Service, and configuration must be considered together during installation and upgrades.

## Understand the default

From Kubernetes v1.18.0, CoreDNS is the default DNS add-on, replacing the earlier milestone v1.13.0. If a cluster still uses kube-dns, kubeadm configuration and upgrade steps require explicit handling for that implementation. Review the add-on selected by the existing cluster before generating manifests or applying an upgrade.

Check the DNS workloads and Service in the system namespace:

```shell
kubectl get deployments,services -n kube-system
kubectl get configmap -n kube-system
```

The DNS Service provides a stable address to Pods; the DNS Deployment provides the server processes behind it. A change in implementation does not automatically mean every client must change its resolver file, but kubelet settings, service selectors, and add-on manifests must remain consistent.

## Configure kubeadm

Use the kubeadm configuration API supported by the installed release to select or customize the DNS add-on. Keep the cluster DNS domain and service address aligned with the control plane and node configuration. Do not replace only the Deployment while leaving a Service selector that points at the old Pod labels.

```shell
kubeadm config images list --kubernetes-version v1.18.0
kubeadm upgrade plan
```

Review the upgrade plan and release-specific migration guidance before changing DNS components. Back up the current ConfigMap and manifests, verify image availability, and ensure that replacement Pods can become ready before removing the existing DNS service. In multi-control-plane clusters, check that all nodes can reach the add-on endpoints during transition.

## Validate name resolution

After installation or upgrade, test resolution from a Pod in more than one namespace. Check short Service names, fully qualified names, and external lookups if forwarding is enabled. If queries fail, inspect DNS Pod logs, endpoints, network policies, and kubelet resolver configuration.

Avoid deleting the DNS service while workloads depend on it. Keep a rollback plan that restores the prior manifests and configuration, and monitor query failures and latency after the change. DNS availability affects service discovery across the cluster, so test the migration in a representative environment before applying it to production.

Maintain a record of which DNS implementation and configuration are installed on each cluster. This is useful when support teams compare behavior across environments and when a cluster has been upgraded through several releases. Include the kubeadm configuration revision with the operational notes rather than relying only on the current live manifests.
