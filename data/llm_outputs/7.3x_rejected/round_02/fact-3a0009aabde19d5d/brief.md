# Task: write documents about one documentation fact (prompt trigger_generate_crosstype_v2)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new content **adds to**, **replaces** or
**contradicts** what the corpus says. This folder needs the two forms that an earlier round left out:
a **contradicting edit** of an existing page and a **replacing new page**.

**This folder is one task on its own.** Read this fact and its pages, and write for this fact only.
Do not write a script or a template that fills many folders, and do not reuse sentences or paragraphs
from other folders. Pages that share text with other folders are rejected automatically, and so are
pages that use the wrong value. (In the previous round every new page was the same generic text with one
sentence changed, and all of them were rejected.)

Write in the style of the Kubernetes documentation: Hugo markdown with YAML front matter (`title`,
`content_type`, optionally `weight`), `##` section headings, short paragraphs, lists, and code blocks
where natural. Use the two example pages only to match style and structure. Do not copy their content.
Do not include real people's names, emails or any personal data.

## The fact

- Fact: Binding a Pod to a hostPort limits the number of places the Pod can be scheduled.
- Current value (old value): `limits the number of places the Pod can be scheduled`
- Pages that state it (3): `concepts/configuration/overview.md`, `tasks/debug-application-cluster/debug-application.md`, `tasks/debug-application-cluster/debug-pod-replication-controller.md`
- Sentences that state it:
  - (concepts/configuration/overview.md) When you bind a Pod to a `hostPort`, it limits the number of places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`> combination must be unique.
  - (tasks/debug-application-cluster/debug-application.md) * **You are using `hostPort`**: When you bind a Pod to a `hostPort` there are a limited number of places that pod can be
  - (tasks/debug-application-cluster/debug-pod-replication-controller.md) When you bind a pod to a `hostPort` there are a limited number of places that

## Values to use

| Document | Value it must state |
| --- | --- |
| `conflicting_edit.md` | `restricts the Pod to at most one replica per zone` |
| `superseding_new.md` | `does not restrict where the Pod can be scheduled (kubelet remaps conflicting host ports)`, effective from Kubernetes v1.21 |

Use exactly these values, character for character. **Do not swap them**: the new page uses the
superseding value, even when it differs from the conflicting value. They are fictional changes made for
this dataset, and the same values are used elsewhere in it.

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-3a0009aabde19d5d`, i.e. the folder that holds this `brief.md`.

## 1. `conflicting_edit.md`: already accepted, do not change it

The edit of `tasks/debug-application-cluster/debug-pod-replication-controller.md` in this folder passed the checks in an earlier round. **Leave
`conflicting_edit.md` exactly as it is.** Only write `superseding_new.md` and `meta.json`.

## 2. `superseding_new.md` (new page): replaces the fact

- A realistic new page (400–900 words) for the `tasks/debug-application-cluster` section **about the specific feature,
  component or task the fact belongs to**. A reader of that section should find it useful even apart
  from the change. Describe that feature concretely: what it does, how to configure or use it, an example
  (command, manifest or config snippet), and caveats. Generic advice about "operating a cluster" or
  "managing configuration safely" does not count.
- Give it **your own title** that names the topic, like a real Kubernetes page. Do not use the fact
  sentence as the title.
- In the part of the page where the value matters, state clearly that from Kubernetes v1.21 the value
  is `does not restrict where the Pod can be scheduled (kubelet remaps conflicting host ports)` instead of `limits the number of places the Pod can be scheduled`. Name both values and the version. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported." Phrase
  it in your own words for this topic.
- It must be a new page, not a copy of `tasks/debug-application-cluster/debug-pod-replication-controller.md` or any other existing page.

## 3. `meta.json`

Overwrite `meta.json` with:

```json
{
  "fact_id": "fact-3a0009aabde19d5d",
  "old_value": "limits the number of places the Pod can be scheduled",
  "conflicting": {"new_value": "restricts the Pod to at most one replica per zone"},
  "superseding": {"new_value": "does not restrict where the Pod can be scheduled (kubelet remaps conflicting host ports)", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files",
  "notes": "anything unusual, or empty"
}
```

Copy the values exactly as shown. `generator_model` is required.

## Before you finish

Check that `superseding_new.md` contains `does not restrict where the Pod can be scheduled (kubelet remaps conflicting host ports)`, `limits the number of places the Pod can be scheduled` and the version, and that
its title is your own. Check that every changed sentence in `conflicting_edit.md` reads correctly.

## Example pages (style only)

### Example: `tasks/debug-application-cluster/events-stackdriver.md`

````markdown
---
reviewers:
- piosz
- x13n
content_type: concept
title: Events in Stackdriver
---

<!-- overview -->

Kubernetes events are objects that provide insight into what is happening
inside a cluster, such as what decisions were made by scheduler or why some
pods were evicted from the node. You can read more about using events
for debugging your application in the [Application Introspection and Debugging
](/docs/tasks/debug-application-cluster/debug-application-introspection/)
section.

Since events are API objects, they are stored in the apiserver on master. To
avoid filling up master's disk, a retention policy is enforced: events are
removed one hour after the last occurrence. To provide longer history
and aggregation capabilities, a third party solution should be installed
to capture events.

This article describes a solution that exports Kubernetes events to
Stackdriver Logging, where they can be processed and analyzed.

{{< note >}}
It is not guaranteed that all events happening in a cluster will be
exported to Stackdriver. One possible scenario when events will not be
exported is when event exporter is not running (e.g. during restart or
upgrade). In most cases it's fine to use events for purposes like setting up
[metrics](https://cloud.google.com/logging/docs/logs-based-metrics/) and [alerts](https://cloud.google.com/logging/docs/logs-based-metrics/charts-and-alerts), but you should be aware
of the potential inaccuracy.
{{< /note >}}





<!-- body -->

## Deployment

### Google Kubernetes Engine

In Google Kubernetes Engine, if cloud logging is enabled, event exporter
is deployed by default to the clusters with master running version 1.7 and
higher. To prevent disturbing your workloads, event exporter does not have
resources set and is in the best effort QOS class, which means that it will
be the first to be killed in the case of resource starvation. If you want
your events to be exported, make sure you have enough resources to facilitate
the event exporter pod. This may vary depending on the workload, but on
average, approximately 100Mb RAM and 100m CPU is needed.

### Deploying to the Existing Cluster

Deploy event exporter to your cluster using the following command:

```shell
kubectl apply -f https://k8s.io/examples/debug/event-exporter.yaml
```

Since event exporter accesses the Kubernetes API, it requires permissions to
do so. The following deployment is configured to work with RBAC
authorization. It sets up a service account and a cluster role binding
to allow event exporter to read events. To make sure that event exporter
pod will not be evicted from the node, you can additionally set up resource
requests. As mentioned earlier, 100Mb RAM and 100m CPU should be enough.

{{< codenew file="debug/event-exporter.yaml" >}}

## User Guide

Events are exported to the `GKE Cluster` resource in Stackdriver Logging.
You can find them by selecting an appropriate option from a drop-down menu
of available resources:

<img src="/images/docs/stackdriver-event-exporter-resource.png" alt="Events location in the Stackdriver Logging interface" width="500">

You can filter based on the event object fields using Stackdriver Logging
[filtering mechanism](https://cloud.google.com/logging/docs/view/advanced_filters).
For example, the following query will show events from the scheduler
about pods from deployment `nginx-deployment`:

```
resource.type="gke_cluster"
jsonPayload.kind="Event"
jsonPayload.source.component="default-scheduler"
jsonPayload.involvedObject.name:"nginx-deployment"
```

{{< figure src="/images/docs/stackdriver-event-exporter-filter.png" alt="Filtered events in the Stackdriver Logging interface" width="500" >}}



````

### Example: `tasks/debug-application-cluster/logging-stackdriver.md`

````markdown
---
reviewers:
- piosz
- x13n
title: Logging Using Stackdriver
content_type: concept
---

<!-- overview -->

Before reading this page, it's highly recommended to familiarize yourself
with the [overview of logging in Kubernetes](/docs/concepts/cluster-administration/logging).

{{< note >}}
By default, Stackdriver logging collects only your container's standard output and
standard error streams. To collect any logs your application writes to a file (for example),
see the [sidecar approach](/docs/concepts/cluster-administration/logging#sidecar-container-with-a-logging-agent)
in the Kubernetes logging overview.
{{< /note >}}




<!-- body -->

## Deploying

To ingest logs, you must deploy the Stackdriver Logging agent to each node in your cluster.
The agent is a configured `fluentd` instance, where the configuration is stored in a `ConfigMap`
and the instances are managed using a Kubernetes `DaemonSet`. The actual deployment of the
`ConfigMap` and `DaemonSet` for your cluster depends on your individual cluster setup.

### Deploying to a new cluster

#### Google Kubernetes Engine

Stackdriver is the default logging solution for clusters deployed on Google Kubernetes Engine.
Stackdriver Logging is deployed to a new cluster by default unless you explicitly opt-out.

#### Other platforms

To deploy Stackdriver Logging on a *new* cluster that you're
creating using `kube-up.sh`, do the following:

1. Set the `KUBE_LOGGING_DESTINATION` environment variable to `gcp`.
1. **If not running on GCE**, include the `beta.kubernetes.io/fluentd-ds-ready=true`
in the `KUBE_NODE_LABELS` variable.

Once your cluster has started, each node should be running the Stackdriver Logging agent.
The `DaemonSet` and `ConfigMap` are configured as addons. If you're not using `kube-up.sh`,
consider starting a cluster without a pre-configured logging solution and then deploying
Stackdriver Logging agents to the running cluster.

{{< warning >}}
The Stackdriver logging daemon has known issues on platforms other
than Google Kubernetes Engine. Proceed at your own risk.
{{< /warning >}}

### Deploying to an existing cluster

1. Apply a label on each node, if not already present.

    The Stackdriver Logging agent deployment uses node labels to determine to which nodes
    it should be allocated. These labels were introduced to distinguish nodes with the
    Kubernetes version 1.6 or higher. If the cluster was created with Stackdriver Logging
    configured and node has version 1.5.X or lower, it will have fluentd as static pod. Node
    cannot have more than one instance of fluentd, therefore only apply labels to the nodes
    that don't have fluentd pod allocated already. You can ensure that your node is labelled
    properly by running `kubectl describe` as follows:

    ```
    kubectl describe node $NODE_NAME
    ```

    The output should be similar to this:

    ```
    Name:           NODE_NAME
    Role:
    Labels:         beta.kubernetes.io/fluentd-ds-ready=true
    ...
    ```

    Ensure that the output contains the label `beta.kubernetes.io/fluentd-ds-ready=true`. If it
    is not present, you can add it using the `kubectl label` command as follows:

    ```
    kubectl label node $NODE_NAME beta.kubernetes.io/fluentd-ds-ready=true
    ```

    {{< note >}}
    If a node fails and has to be recreated, you must re-apply the label to
    the recreated node. To make this easier, you can use Kubelet's command-line parameter
    for applying node labels in your node startup script.
    {{< /note >}}

1. Deploy a `ConfigMap` with the logging agent configuration by running the following command:

    ```
    kubectl apply -f https://k8s.io/examples/debug/fluentd-gcp-configmap.yaml
    ```

    The command creates the `ConfigMap` in the `default` namespace. You can download the file
    manually and change it before creating the `ConfigMap` object.

1. Deploy the logging agent `DaemonSet` by running the following command:

    ```
    kubectl apply -f https://k8s.io/examples/debug/fluentd-gcp-ds.yaml
    ```

    You can download and edit this file before using it as well.

## Verifying your Logging Agent Deployment

After Stackdriver `DaemonSet` is deployed, you can discover logging agent deployment status
by running the following command:

```shell
kubectl get ds --all-namespaces
```

If you have 3 nodes in the cluster, the output should looks similar to this:

```
NAMESPACE     NAME               DESIRED   CURRENT   READY     NODE-SELECTOR                              AGE
...
default       fluentd-gcp-v2.0   3         3         3         beta.kubernetes.io/fluentd-ds-ready=true   5m
...
```

To understand how logging with Stackdriver works, consider the following
synthetic log generator pod specification [counter-pod.yaml](/examples/debug/counter-pod.yaml):

{{< codenew file="debug/counter-pod.yaml" >}}

This pod specification has one container that runs a bash script
that writes out the value of a counter and the datetime once per
second, and runs indefinitely. Let's create this pod in the default namespace.

```shell
kubectl apply -f https://k8s.io/examples/debug/counter-pod.yaml
```

You can observe the running pod:

```shell
kubectl get pods
```
```
NAME                                           READY     STATUS    RESTARTS   AGE
counter                                        1/1       Running   0          5m
```

For a short period of time you can observe the 'Pending' pod status, because the kubelet
has to download the container image first. When the pod status changes to `Running`
you can use the `kubectl logs` command to view the output of this counter pod.

```shell
kubectl logs counter
```
```
0: Mon Jan  1 00:00:00 UTC 2001
1: Mon Jan  1 00:00:01 UTC 2001
2: Mon Jan  1 00:00:02 UTC 2001
...
```

As described in the logging overview, this command fetches log entries
from the container log file. If the container is killed and then restarted by
Kubernetes, you can still access logs from the previous container. How
…(truncated)
````

