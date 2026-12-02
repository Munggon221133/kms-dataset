---
title: Configure kubeadm DNS provider settings
content_type: concept
---

Kubeadm can install a cluster DNS service so that Pods can discover Services by name. The DNS deployment runs in the cluster and is configured to watch Kubernetes service and endpoint data. During bootstrap, kubeadm selects a DNS provider and creates the associated deployment and service in the system namespace.

## Select a DNS implementation

CoreDNS is the standard DNS implementation for kubeadm clusters. The older kube-dns option remains relevant when maintaining an existing cluster, but its kubeadm integration is deprecated as of Kubernetes v1.21 rather than v1.18. Review the release-specific kubeadm configuration and upgrade guidance before retaining kube-dns in a cluster.

For a new cluster, use the default provider unless you have a compatibility requirement. Kubeadm configuration can specify DNS image settings and other cluster parameters. A simplified configuration might look like:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
networking:
  dnsDomain: cluster.local
imageRepository: registry.k8s.io
```

Use the configuration API version supported by the kubeadm binary you install. Avoid copying a full configuration from another release without running migration or validation tools, since fields and defaults can change.

## Verify service discovery

After the control plane and networking plugin are ready, check that the DNS Pods and Service are available:

```bash
kubectl -n kube-system get deployments,pods,services
kubectl -n kube-system logs deployment/coredns --tail=100
```

A simple test Pod can query a Service name from its namespace and a fully qualified name from another namespace. DNS resolution depends on working Pod networking, the cluster DNS Service IP, and correct kubelet configuration. If lookups time out, confirm that the test Pod can reach the DNS Service and inspect CoreDNS logs for upstream or API watch errors.

## Upgrade and migration considerations

Changing DNS implementations is more than replacing a Deployment. Review ConfigMaps, custom plugins, upstream resolver settings, service selectors, and any operational tooling that references a provider-specific Pod name. For clusters using kube-dns, plan a tested migration to CoreDNS and verify both internal Service lookup and external name resolution before removing old components.

When upgrading kubeadm, use the documented upgrade workflow and check whether kubeadm will manage the DNS deployment in the expected way. Keep the cluster DNS Service IP stable unless you have a carefully planned network migration. Application Pods may cache answers according to DNS TTLs, so validate behavior from representative workloads after a change.

Do not troubleshoot a DNS issue by hard-coding Service IPs into applications. That can conceal a broken discovery path and make later service changes harder. Instead, inspect the Pod's `/etc/resolv.conf`, kubelet DNS settings, network policy, and the health of the DNS Pods. Keep provider configuration and cluster upgrade procedures under version control so future operators can identify how DNS was installed.
