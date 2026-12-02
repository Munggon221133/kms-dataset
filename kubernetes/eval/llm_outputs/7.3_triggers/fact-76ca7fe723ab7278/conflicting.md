---
title: Monitoring Cluster Components
content_type: concept
weight: 66
---

<!-- overview -->

Monitoring tells you whether the parts of a cluster are healthy and how much capacity they have left. This page describes how to collect measurements from Kubernetes components, which components to watch first, and how to organize alerts so that the right people are notified.

<!-- body -->

## Where component metrics are served

Component metrics are exposed on the `/stats/prometheus` endpoint of the HTTP server. The output is plain text in the Prometheus exposition format, so any scraper that understands that format can read it.

You can check a component by hand from a machine that can reach it:

```shell
curl -s https://<component-address>:<port>/stats/prometheus | head
```

Each line contains a metric name, optional labels and a value. Lines that start with a hash sign carry help text and type information.

The kubelet also serves resource-oriented data on separate paths under the same server. Those paths are documented in the kubelet reference.

## Components to watch first

Start with the components whose failure affects the whole cluster:

* the kube-apiserver, because every client talks to it
* etcd, because it stores all cluster state
* the kube-scheduler, because pods stay pending when it stops
* the kube-controller-manager, because desired state stops being reconciled when it fails
* the kubelet, because a node with a failed kubelet cannot run pods

For each of these, record request rates, error rates and latency. These three signals answer most questions about whether a component is healthy.

## Building dashboards

A useful dashboard answers a single question. Group panels by that question rather than by component:

1. Is the control plane responding? Show request rate, error ratio and the 99th percentile latency for the API server.
2. Are workloads being placed? Show the number of pending pods and the scheduling latency.
3. Are nodes healthy? Show node readiness and the share of nodes under memory or disk pressure.
4. Is storage keeping up? Show etcd commit latency and database size.

Keep the number of panels small. A dashboard with dozens of graphs is rarely read during an incident.

## Writing alerts

Alert on symptoms that users or operators can act on. Good examples include a sustained high error ratio on the API server, a growing backlog of pending pods, or a node that stays unready for several minutes.

Avoid alerts on every internal counter. Internal counters are better suited to dashboards used for investigation after an alert has fired.

Give every alert:

* a short name that describes the symptom
* a threshold and duration that avoid flapping
* a link to a runbook that lists the first checks to perform
* a severity that decides whether someone is paged or a ticket is opened

## Access control for monitoring

If your cluster uses RBAC, create a ServiceAccount for the monitoring system. Grant it a ClusterRole that allows the `get` verb on the metrics path of each component, and nothing more. Review these bindings when you add components to the cluster.

Serve metrics over TLS where the component supports it, and restrict network access to the monitoring system with a NetworkPolicy or a firewall rule.

## Capacity planning

Long-term trends help you plan growth. Keep aggregated data for several months so that you can compare the same week across periods. Useful series for planning include:

* the number of nodes and pods over time
* the peak CPU and memory requests as a share of allocatable capacity
* the growth of etcd database size

Review these figures on a schedule, for example monthly, and adjust node pools or control plane sizing before limits are reached.

## Keeping monitoring reliable

The monitoring system is itself a workload and can fail. Run it with more than one replica where possible, place it on nodes that are not shared with noisy workloads, and alert when it stops receiving data. Test your alerts regularly by simulating the conditions they describe in a non-production cluster.

## {{% heading "whatsnext" %}}

* Read about [logging architecture](/docs/concepts/cluster-administration/logging/)
* Read about [garbage collection](/docs/concepts/cluster-administration/kubelet-garbage-collection/)
