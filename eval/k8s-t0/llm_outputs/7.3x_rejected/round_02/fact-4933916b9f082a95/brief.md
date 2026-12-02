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

- Fact: A Pod stuck in the Waiting state has been scheduled to a worker node but can't run on that machine.
- Current value (old value): `Waiting`
- Pages that state it (2): `tasks/debug-application-cluster/debug-application.md`, `tasks/debug-application-cluster/debug-pod-replication-controller.md`
- Sentences that state it:
  - (tasks/debug-application-cluster/debug-application.md) If a Pod is stuck in the `Waiting` state, then it has been scheduled to a worker node, but it can't run on that machine.
  - (tasks/debug-application-cluster/debug-pod-replication-controller.md) If a pod is stuck in the `Waiting` state, then it has been scheduled to a

## Values to use

| Document | Value it must state |
| --- | --- |
| `conflicting_edit.md` | `ContainerCreating` |
| `superseding_new.md` | `ContainerCreating`, effective from Kubernetes v1.21 |

Use exactly these values, character for character. **Do not swap them**: the new page uses the
superseding value, even when it differs from the conflicting value. They are fictional changes made for
this dataset, and the same values are used elsewhere in it.

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-4933916b9f082a95`, i.e. the folder that holds this `brief.md`.

## 1. `conflicting_edit.md` (edited copy of the real page `tasks/debug-application-cluster/debug-pod-replication-controller.md`): contradicts the fact

- The file already contains the real page. **Edit it in place.** Do not rewrite it from scratch.
- Find every place in this page that states the fact and replace the old value `Waiting` with
  `ContainerCreating`, as a plain present-tense fact. After the edit, `Waiting` must not appear
  in the page where it states this fact.
- Change as little as possible: replace the value and, only if needed, adjust the words right around it
  so that each sentence stays **grammatical and makes sense**. Read every changed sentence once more.
- It must give **no signal** of which value is newer or more correct. Do not add version numbers or
  dates. Do not add the words "now", "new", "since", "starting", "as of", "changed", "previously",
  "formerly", "deprecated", "replaces", "no longer", "updated" or "renamed". Do not add a note,
  changelog line or callout about the change.
- Leave the rest of the page exactly as it is.

## 2. `superseding_new.md` (new page): replaces the fact

- A realistic new page (400–900 words) for the `tasks/debug-application-cluster` section **about the specific feature,
  component or task the fact belongs to**. A reader of that section should find it useful even apart
  from the change. Describe that feature concretely: what it does, how to configure or use it, an example
  (command, manifest or config snippet), and caveats. Generic advice about "operating a cluster" or
  "managing configuration safely" does not count.
- Give it **your own title** that names the topic, like a real Kubernetes page. Do not use the fact
  sentence as the title.
- In the part of the page where the value matters, state clearly that from Kubernetes v1.21 the value
  is `ContainerCreating` instead of `Waiting`. Name both values and the version. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported." Phrase
  it in your own words for this topic.
- It must be a new page, not a copy of `tasks/debug-application-cluster/debug-pod-replication-controller.md` or any other existing page.

## 3. `meta.json`

Overwrite `meta.json` with:

```json
{
  "fact_id": "fact-4933916b9f082a95",
  "old_value": "Waiting",
  "conflicting": {"new_value": "ContainerCreating"},
  "superseding": {"new_value": "ContainerCreating", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files",
  "notes": "anything unusual, or empty"
}
```

Copy the values exactly as shown. `generator_model` is required.

## Before you finish

Check that `superseding_new.md` contains `ContainerCreating`, `Waiting` and the version, and that
its title is your own. Check that every changed sentence in `conflicting_edit.md` reads correctly.

## Example pages (style only)

### Example: `tasks/debug-application-cluster/crictl.md`

````markdown
---
reviewers:
- Random-Liu
- feiskyer
- mrunalp
title: Debugging Kubernetes nodes with crictl
content_type: task
---


<!-- overview -->

{{< feature-state for_k8s_version="v1.11" state="stable" >}}

`crictl` is a command-line interface for CRI-compatible container runtimes.
You can use it to inspect and debug container runtimes and applications on a
Kubernetes node. `crictl` and its source are hosted in the
[cri-tools](https://github.com/kubernetes-sigs/cri-tools) repository.



## {{% heading "prerequisites" %}}


`crictl` requires a Linux operating system with a CRI runtime.



<!-- steps -->

## Installing crictl

You can download a compressed archive `crictl` from the cri-tools [release
page](https://github.com/kubernetes-sigs/cri-tools/releases), for several
different architectures. Download the version that corresponds to your version
of Kubernetes. Extract it and move it to a location on your system path, such as
`/usr/local/bin/`.

## General usage

The `crictl` command has several subcommands and runtime flags. Use
`crictl help` or `crictl <subcommand> help` for more details.

`crictl` connects to `unix:///var/run/dockershim.sock` by default. For other
runtimes, you can set the endpoint in multiple different ways:

- By setting flags `--runtime-endpoint` and `--image-endpoint`
- By setting environment variables `CONTAINER_RUNTIME_ENDPOINT` and `IMAGE_SERVICE_ENDPOINT`
- By setting the endpoint in the config file `--config=/etc/crictl.yaml`

You can also specify timeout values when connecting to the server and enable or
disable debugging, by specifying `timeout` or `debug` values in the configuration
file or using the `--timeout` and `--debug` command-line flags.

To view or edit the current configuration, view or edit the contents of `/etc/crictl.yaml`.

```shell
cat /etc/crictl.yaml
runtime-endpoint: unix:///var/run/dockershim.sock
image-endpoint: unix:///var/run/dockershim.sock
timeout: 10
debug: true
```

## Example crictl commands

The following examples show some `crictl` commands and example output.

{{< warning >}}
If you use `crictl` to create pod sandboxes or containers on a running
Kubernetes cluster, the Kubelet will eventually delete them. `crictl` is not a
general purpose workflow tool, but a tool that is useful for debugging.
{{< /warning >}}

### List pods

List all pods:

```shell
crictl pods
```
The output is similar to this:

```
POD ID              CREATED              STATE               NAME                         NAMESPACE           ATTEMPT
926f1b5a1d33a       About a minute ago   Ready               sh-84d7dcf559-4r2gq          default             0
4dccb216c4adb       About a minute ago   Ready               nginx-65899c769f-wv2gp       default             0
a86316e96fa89       17 hours ago         Ready               kube-proxy-gblk4             kube-system         0
919630b8f81f1       17 hours ago         Ready               nvidia-device-plugin-zgbbv   kube-system         0
```

List pods by name:

```shell
crictl pods --name nginx-65899c769f-wv2gp
```
The output is similar to this:

```
POD ID              CREATED             STATE               NAME                     NAMESPACE           ATTEMPT
4dccb216c4adb       2 minutes ago       Ready               nginx-65899c769f-wv2gp   default             0
```

List pods by label:

```shell
crictl pods --label run=nginx
```
The output is similar to this:

```
POD ID              CREATED             STATE               NAME                     NAMESPACE           ATTEMPT
4dccb216c4adb       2 minutes ago       Ready               nginx-65899c769f-wv2gp   default             0
```

### List images

List all images:

```shell
crictl images
```
The output is similar to this:

```
IMAGE                                     TAG                 IMAGE ID            SIZE
busybox                                   latest              8c811b4aec35f       1.15MB
k8s-gcrio.azureedge.net/hyperkube-amd64   v1.10.3             e179bbfe5d238       665MB
k8s-gcrio.azureedge.net/pause-amd64       3.1                 da86e6ba6ca19       742kB
nginx                                     latest              cd5239a0906a6       109MB
```

List images by repository:

```shell
crictl images nginx
```
The output is similar to this:

```
IMAGE               TAG                 IMAGE ID            SIZE
nginx               latest              cd5239a0906a6       109MB
```

Only list image IDs:

```shell
crictl images -q
```
The output is similar to this:

```
sha256:8c811b4aec35f259572d0f79207bc0678df4c736eeec50bc9fec37ed936a472a
sha256:e179bbfe5d238de6069f3b03fccbecc3fb4f2019af741bfff1233c4d7b2970c5
sha256:da86e6ba6ca197bf6bc5e9d900febd906b133eaa4750e6bed647b0fbe50ed43e
sha256:cd5239a0906a6ccf0562354852fae04bc5b52d72a2aff9a871ddb6bd57553569
```

### List containers

List all containers:

```shell
crictl ps -a
```
The output is similar to this:

```
CONTAINER ID        IMAGE                                                                                                             CREATED             STATE               NAME                       ATTEMPT
1f73f2d81bf98       busybox@sha256:141c253bc4c3fd0a201d32dc1f493bcf3fff003b6df416dea4f41046e0f37d47                                   7 minutes ago       Running             sh                         1
9c5951df22c78       busybox@sha256:141c253bc4c3fd0a201d32dc1f493bcf3fff003b6df416dea4f41046e0f37d47                                   8 minutes ago       Exited              sh                         0
87d3992f84f74       nginx@sha256:d0a8828cccb73397acb0073bf34f4d7d8aa315263f1e7806bf8c55d8ac139d5f                                     8 minutes ago       Running             nginx                      0
1941fb4da154f       k8s-gcrio.azureedge.net/hyperkube-amd64@sha256:00d814b1f7763f4ab5be80c58e98140dfc69df107f253d7fdd714b30a714260a   18 hours ago        Running             kube-proxy                 0
```

List running containers:

```
crictl ps
```
The output is similar to this:

```
…(truncated)
````

### Example: `tasks/debug-application-cluster/resource-metrics-pipeline.md`

````markdown
---
reviewers:
- fgrzadkowski
- piosz
title: Resource metrics pipeline
content_type: concept
---

<!-- overview -->

Resource usage metrics, such as container CPU and memory usage,
are available in Kubernetes through the Metrics API. These metrics can be accessed either directly
by the user with the `kubectl top` command, or by a controller in the cluster, for example
Horizontal Pod Autoscaler, to make decisions.

<!-- body -->

## The Metrics API

Through the Metrics API, you can get the amount of resource currently used
by a given node or a given pod. This API doesn't store the metric values,
so it's not possible, for example, to get the amount of resources used by a
given node 10 minutes ago.

The API is no different from any other API:

- it is discoverable through the same endpoint as the other Kubernetes APIs under the path: `/apis/metrics.k8s.io/`
- it offers the same security, scalability, and reliability guarantees

The API is defined in [k8s.io/metrics](https://github.com/kubernetes/metrics/blob/master/pkg/apis/metrics/v1beta1/types.go)
repository. You can find more information about the API there.

{{< note >}}
The API requires the metrics server to be deployed in the cluster. Otherwise it will be not available.
{{< /note >}}

## Measuring Resource Usage

### CPU

CPU is reported as the average usage, in
[CPU cores](/docs/concepts/configuration/manage-resources-containers/#meaning-of-cpu),
over a period of time. This value is derived by taking a rate over a cumulative CPU counter
provided by the kernel (in both Linux and Windows kernels).
The kubelet chooses the window for the rate calculation.

### Memory

Memory is reported as the working set, in bytes, at the instant the metric was collected.
In an ideal world, the "working set" is the amount of memory in-use that cannot be freed under memory pressure.
However, calculation of the working set varies by host OS, and generally makes heavy use of heuristics to produce an estimate.
It includes all anonymous (non-file-backed) memory since Kubernetes does not support swap.
The metric typically also includes some cached (file-backed) memory, because the host OS cannot always reclaim such pages.

## Metrics Server

[Metrics Server](https://github.com/kubernetes-sigs/metrics-server) is a cluster-wide aggregator of resource usage data.
By default, it is deployed in clusters created by `kube-up.sh` script
as a Deployment object. If you use a different Kubernetes setup mechanism, you can deploy it using the provided
[deployment components.yaml](https://github.com/kubernetes-sigs/metrics-server/releases) file.

Metrics Server collects metrics from the Summary API, exposed by
[Kubelet](/docs/reference/command-line-tools-reference/kubelet/) on each node, and is registered with the main API server via
[Kubernetes aggregator](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).

Learn more about the metrics server in
[the design doc](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/metrics-server.md).

````

