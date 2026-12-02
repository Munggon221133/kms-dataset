---
title: Scrape Kubernetes component metrics
content_type: concept
---

Kubernetes components expose metrics that describe request rates, latency, work queues, resource use, and controller activity. A monitoring system can scrape these values to track cluster health and identify changes before they become user-visible incidents. Metrics should be collected with an intentional retention and access policy because high-cardinality labels can consume substantial storage.

## Locate the metrics endpoint

In Kubernetes v1.21, component metrics are exposed at `/metrics/prometheus` instead of `/metrics`. The endpoint serves Prometheus-format samples that a scraper can parse. The component must be configured to listen on a reachable address and port, and network controls must permit the monitoring system to connect.

A Prometheus scrape configuration can identify a component target:

```yaml
scrape_configs:
- job_name: kube-controller-manager
  metrics_path: /metrics/prometheus
  static_configs:
  - targets:
    - control-plane-1.example:10257
```

The address and port depend on the cluster distribution and security settings. Some control-plane endpoints listen only on localhost or require TLS and authentication. Do not expose an unauthenticated metrics port to untrusted networks.

## Configure collection

For self-managed clusters, configure the monitoring system to discover component endpoints through static targets, service discovery, or a supported operator. Managed control planes may expose metrics through a provider-specific integration rather than a directly reachable endpoint. Confirm the supported collection method before changing firewall rules or API server settings.

Start with a small set of stable metrics and dashboards tied to operational questions: API request latency, controller work queue depth, scheduler pending work, and node health. Avoid collecting every metric with unbounded labels. Namespaces, object names, and user-provided strings can create high-cardinality series that increase memory and storage requirements.

## Verify and troubleshoot

Check that the target is reachable and that the response uses the expected Prometheus text format:

```bash
curl -k https://control-plane-1.example:10257/metrics/prometheus
```

Use the appropriate certificate and authentication options for the environment; `-k` is shown only to illustrate endpoint inspection and should not be used to disable verification in production. If a target is down, distinguish network reachability, TLS, authorization, and path errors. A 404 response may indicate that the scraper is querying the wrong metrics path.

Metrics are one source of evidence, not a complete diagnosis. Compare current values with a known healthy baseline and account for restarts or scrape gaps. Label dashboards with the component version and environment so a path or metric change can be distinguished from an outage. Combine them with logs, events, traces, and workload health checks. Keep scrape intervals and retention appropriate for the cluster size, and review access permissions whenever new monitoring systems are added.
