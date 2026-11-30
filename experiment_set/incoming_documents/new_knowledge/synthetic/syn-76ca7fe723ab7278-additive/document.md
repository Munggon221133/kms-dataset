---
title: Scraping and Retaining Component Metrics
content_type: concept
weight: 65
---

<!-- overview -->

Kubernetes system components emit metrics that you can collect to build dashboards and alerts. This page describes practical patterns for collecting those metrics at scale, how to keep the volume of stored data under control, and what to check when a scrape fails.

<!-- body -->

## Choosing what to scrape

Component metrics are exposed on the `/metrics` endpoint of the HTTP server. A cluster typically has several kinds of scrape targets:

* control plane components such as the kube-apiserver, kube-scheduler and kube-controller-manager
* the kubelet on every node
* kube-proxy on every node
* add-ons that you run in the cluster, such as DNS

Control plane components are usually few in number, so a single scraper can reach all of them. Node components scale with the size of the cluster. For large clusters, run one scraper per group of nodes, or use a scraper that runs on each node and forwards only a filtered set of series.

## Scrape interval

A scrape interval of 30 to 60 seconds is a reasonable starting point. Shorter intervals multiply the number of stored samples and rarely improve alerting quality, because most control plane metrics are counters and histograms that are meant to be evaluated over rate windows of several minutes.

As a rule, set the rate window used in your alert rules to at least four times the scrape interval. This guarantees that each window contains enough samples even if one scrape fails.

## Limiting cardinality

Some metrics carry labels with many distinct values, for example a label holding a resource name or a request path. Each distinct label combination becomes its own time series, and a large number of series can overwhelm a metrics store.

You can reduce the load in several ways:

1. Drop metrics you do not use with a relabeling rule in the scraper.
2. Drop high-cardinality labels before the data is stored.
3. Keep histograms with fine-grained buckets only for the components where latency matters most.

The following relabeling fragment, written in Prometheus configuration syntax, drops all series from a metric family that you decided not to keep:

```yaml
metric_relabel_configs:
  - source_labels: [__name__]
    regex: "apiserver_request_duration_seconds_bucket"
    action: drop
```

Before dropping a metric, check whether any alert or dashboard depends on it.

## Authenticating the scraper

When your cluster enforces authorization, the scraper needs credentials with permission to read the metrics path. Create a dedicated ServiceAccount for the scraper and bind it to a ClusterRole that grants only the `get` verb on that non-resource URL. Avoid reusing an administrative identity for scraping.

Use TLS between the scraper and each component. Components that serve metrics over HTTPS present a certificate, and the scraper must trust the certificate authority that signed it.

## Retention and storage

Decide how long to keep raw samples before you size the storage. A common approach is to keep full-resolution data for a few days and then keep aggregated data for longer. Recording rules help here, because they precompute expensive queries and store the result as a smaller series.

Plan disk capacity from the number of active series, the scrape interval and the retention period. If the metrics store runs inside the cluster, give it a PersistentVolume so that history survives a pod restart.

## Troubleshooting failed scrapes

If a target shows as down, work through these checks in order:

1. Confirm the component is running and listening on the expected address.
2. Request the metrics path from a pod in the cluster using `curl` to rule out network policy problems.
3. Look for authorization failures in the response. A response with status 403 means the identity is valid but lacks permission.
4. Check the certificate chain if the scraper reports TLS errors.
5. Check whether the component binds only to the loopback address. Some components must be told to listen on a wider address before an external scraper can reach them.

A scrape that works from one node but not from another often points to a firewall rule or a security group that blocks the component port.

## Alerting on the scraper itself

A silent scraper is worse than a noisy one. Alert when the number of up targets falls below the number you expect, and alert when the age of the newest sample for a critical component grows beyond a few scrape intervals. These two rules catch most collection problems before they hide a real incident.

## {{% heading "whatsnext" %}}

* Read about [metrics for Kubernetes system components](/docs/concepts/cluster-administration/system-metrics/)
* Read about [logging architecture](/docs/concepts/cluster-administration/logging/)
