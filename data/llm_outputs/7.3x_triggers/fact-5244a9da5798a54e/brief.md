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

- Fact: Configuring Pods from ConfigMaps/Secrets this way is available in Kubernetes v1.6 and later.
- Current value (old value): `v1.6`
- Pages that state it (2): `tasks/configure-pod-container/configure-pod-configmap.md`, `tasks/inject-data-application/distribute-credentials-secure.md`
- Sentences that state it:
  - (tasks/configure-pod-container/configure-pod-configmap.md) This functionality is available in Kubernetes v1.6 and later.
  - (tasks/inject-data-application/distribute-credentials-secure.md) This functionality is available in Kubernetes v1.6 and later.

## Values to use

| Document | Value it must state |
| --- | --- |
| `conflicting_edit.md` | `v1.3` |
| `superseding_new.md` | `v1.9`, effective from Kubernetes v1.21 |

Use exactly these values, character for character. **Do not swap them**: the new page uses the
superseding value, even when it differs from the conflicting value. They are fictional changes made for
this dataset, and the same values are used elsewhere in it.

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-5244a9da5798a54e`, i.e. the folder that holds this `brief.md`.

## 1. `conflicting_edit.md`: already accepted, do not change it

The edit of `tasks/inject-data-application/distribute-credentials-secure.md` in this folder passed the checks in an earlier round. **Leave
`conflicting_edit.md` exactly as it is.** Only write `superseding_new.md` and `meta.json`.

## 2. `superseding_new.md` (new page): replaces the fact

- A realistic new page (400–900 words) for the `tasks/inject-data-application` section **about the specific feature,
  component or task the fact belongs to**. A reader of that section should find it useful even apart
  from the change. Describe that feature concretely: what it does, how to configure or use it, an example
  (command, manifest or config snippet), and caveats. Generic advice about "operating a cluster" or
  "managing configuration safely" does not count.
- Give it **your own title** that names the topic, like a real Kubernetes page. Do not use the fact
  sentence as the title.
- In the part of the page where the value matters, state clearly that from Kubernetes v1.21 the value
  is `v1.9` instead of `v1.6`. Name both values and the version. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported." Phrase
  it in your own words for this topic.
- It must be a new page, not a copy of `tasks/inject-data-application/distribute-credentials-secure.md` or any other existing page.

## 3. `meta.json`

Overwrite `meta.json` with:

```json
{
  "fact_id": "fact-5244a9da5798a54e",
  "old_value": "v1.6",
  "conflicting": {"new_value": "v1.3"},
  "superseding": {"new_value": "v1.9", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files",
  "notes": "anything unusual, or empty"
}
```

Copy the values exactly as shown. `generator_model` is required.

## Before you finish

Check that `superseding_new.md` contains `v1.9`, `v1.6` and the version, and that
its title is your own. Check that every changed sentence in `conflicting_edit.md` reads correctly.

## Example pages (style only)

### Example: `tasks/inject-data-application/downward-api-volume-expose-pod-information.md`

````markdown
---
title: Expose Pod Information to Containers Through Files
content_type: task
weight: 40
---

<!-- overview -->

This page shows how a Pod can use a DownwardAPIVolumeFile to expose information
about itself to Containers running in the Pod. A DownwardAPIVolumeFile can expose
Pod fields and Container fields.




## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}



<!-- steps -->

## The Downward API

There are two ways to expose Pod and Container fields to a running Container:

* [Environment variables](/docs/tasks/inject-data-application/environment-variable-expose-pod-information/#the-downward-api)
* Volume Files

Together, these two ways of exposing Pod and Container fields are called the
*Downward API*.

## Store Pod fields

In this exercise, you create a Pod that has one Container.
Here is the configuration file for the Pod:

{{< codenew file="pods/inject/dapi-volume.yaml" >}}

In the configuration file, you can see that the Pod has a `downwardAPI` Volume,
and the Container mounts the Volume at `/etc/podinfo`.

Look at the `items` array under `downwardAPI`. Each element of the array is a
[DownwardAPIVolumeFile](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#downwardapivolumefile-v1-core).
The first element specifies that the value of the Pod's
`metadata.labels` field should be stored in a file named `labels`.
The second element specifies that the value of the Pod's `annotations`
field should be stored in a file named `annotations`.

{{< note >}}
The fields in this example are Pod fields. They are not
fields of the Container in the Pod.
{{< /note >}}

Create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/pods/inject/dapi-volume.yaml
```

Verify that the Container in the Pod is running:

```shell
kubectl get pods
```

View the Container's logs:

```shell
kubectl logs kubernetes-downwardapi-volume-example
```

The output shows the contents of the `labels` file and the `annotations` file:

```shell
cluster="test-cluster1"
rack="rack-22"
zone="us-est-coast"

build="two"
builder="john-doe"
```

Get a shell into the Container that is running in your Pod:

```shell
kubectl exec -it kubernetes-downwardapi-volume-example -- sh
```

In your shell, view the `labels` file:

```shell
/# cat /etc/podinfo/labels
```

The output shows that all of the Pod's labels have been written
to the `labels` file:

```shell
cluster="test-cluster1"
rack="rack-22"
zone="us-est-coast"
```

Similarly, view the `annotations` file:

```shell
/# cat /etc/podinfo/annotations
```

View the files in the `/etc/podinfo` directory:

```shell
/# ls -laR /etc/podinfo
```

In the output, you can see that the `labels` and `annotations` files
are in a temporary subdirectory: in this example,
`..2982_06_02_21_47_53.299460680`. In the `/etc/podinfo` directory, `..data` is
a symbolic link to the temporary subdirectory. Also in the `/etc/podinfo` directory,
`labels` and `annotations` are symbolic links.

```
drwxr-xr-x  ... Feb 6 21:47 ..2982_06_02_21_47_53.299460680
lrwxrwxrwx  ... Feb 6 21:47 ..data -> ..2982_06_02_21_47_53.299460680
lrwxrwxrwx  ... Feb 6 21:47 annotations -> ..data/annotations
lrwxrwxrwx  ... Feb 6 21:47 labels -> ..data/labels

/etc/..2982_06_02_21_47_53.299460680:
total 8
-rw-r--r--  ... Feb  6 21:47 annotations
-rw-r--r--  ... Feb  6 21:47 labels
```

Using symbolic links enables dynamic atomic refresh of the metadata; updates are
written to a new temporary directory, and the `..data` symlink is updated
atomically using
[rename(2)](http://man7.org/linux/man-pages/man2/rename.2.html).

{{< note >}}
A container using Downward API as a
[subPath](/docs/concepts/storage/volumes/#using-subpath) volume mount will not
receive Downward API updates.
{{< /note >}}

Exit the shell:

```shell
/# exit
```

## Store Container fields

The preceding exercise, you stored Pod fields in a DownwardAPIVolumeFile.
In this next exercise, you store Container fields. Here is the configuration
file for a Pod that has one Container:

{{< codenew file="pods/inject/dapi-volume-resources.yaml" >}}

In the configuration file, you can see that the Pod has a `downwardAPI` Volume,
and the Container mounts the Volume at `/etc/podinfo`.

Look at the `items` array under `downwardAPI`. Each element of the array is a
DownwardAPIVolumeFile.

The first element specifies that in the Container named `client-container`,
the value of the `limits.cpu` field in the format specified by `1m` should be
stored in a file named `cpu_limit`. The `divisor` field is optional and has the
default value of `1` which means cores for cpu and bytes for memory.

Create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/pods/inject/dapi-volume-resources.yaml
```

Get a shell into the Container that is running in your Pod:

```shell
kubectl exec -it kubernetes-downwardapi-volume-example-2 -- sh
```

In your shell, view the `cpu_limit` file:

```shell
/# cat /etc/podinfo/cpu_limit
```
You can use similar commands to view the `cpu_request`, `mem_limit` and
`mem_request` files.



<!-- discussion -->

## Capabilities of the Downward API

The following information is available to containers through environment
variables and `downwardAPI` volumes:

* Information available via `fieldRef`:
  * `metadata.name` - the pod's name
  * `metadata.namespace` - the pod's namespace
  * `metadata.uid` - the pod's UID
  * `metadata.labels['<KEY>']` - the value of the pod's label `<KEY>` (for example, `metadata.labels['mylabel']`)
  * `metadata.annotations['<KEY>']` - the value of the pod's annotation `<KEY>` (for example, `metadata.annotations['myannotation']`)
* Information available via `resourceFieldRef`:
  * A Container's CPU limit
  * A Container's CPU request
  * A Container's memory limit
  * A Container's memory request
  * A Container's hugepages limit (providing that the `DownwardAPIHugePages` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) is enabled)
  * A Conta
…(truncated)
````

### Example: `tasks/inject-data-application/podpreset.md`

````markdown
---
reviewers:
- jessfraz
title: Inject Information into Pods Using a PodPreset
min-kubernetes-server-version: v1.6
content_type: task
weight: 60
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.6" state="alpha" >}}

This page shows how to use PodPreset objects to inject information like {{< glossary_tooltip text="Secrets" term_id="secret" >}}, volume mounts, and {{< glossary_tooltip text="environment variables" term_id="container-env-variables" >}} into Pods at creation time.



## {{% heading "prerequisites" %}}


You need to have a Kubernetes cluster, and the kubectl command-line tool must be configured to communicate with your cluster. If you do not already have a cluster, you can create one using [Minikube](https://minikube.sigs.k8s.io/docs/).
Make sure that you have [enabled PodPreset](/docs/concepts/workloads/pods/podpreset/#enable-pod-preset) in your cluster.



<!-- steps -->


## Use Pod presets to inject environment variables and volumes

In this step, you create a preset that has a volume mount and one environment variable.
Here is the manifest for the PodPreset:

{{< codenew file="podpreset/preset.yaml" >}}

The name of a PodPreset object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

In the manifest, you can see that the preset has an environment variable definition called `DB_PORT`
and a volume mount definition called `cache-volume` which is mounted under `/cache`. The {{< glossary_tooltip text="selector" term_id="selector" >}} specifies that
the preset will act upon any Pod that is labeled `role:frontend`.

Create the PodPreset:

```shell
kubectl apply -f https://k8s.io/examples/podpreset/preset.yaml
```

Verify that the PodPreset has been created:

```shell
kubectl get podpreset
```
```
NAME             CREATED AT
allow-database   2020-01-24T08:54:29Z
```

This manifest defines a Pod labelled `role: frontend` (matching the PodPreset's selector):

{{< codenew file="podpreset/pod.yaml" >}}

Create the Pod:

```shell
kubectl create -f https://k8s.io/examples/podpreset/pod.yaml
```

Verify that the Pod is running:

```shell
kubectl get pods
```

The output shows that the Pod is running:

```
NAME      READY     STATUS    RESTARTS   AGE
website   1/1       Running   0          4m
```

View the Pod spec altered by the admission controller in order to see the effects of the preset
having been applied:

```shell
kubectl get pod website -o yaml
```

{{< codenew file="podpreset/merged.yaml" >}}

The `DB_PORT` environment variable, the `volumeMount` and the `podpreset.admission.kubernetes.io` annotation
of the Pod verify that the preset has been applied.

## Pod spec with ConfigMap example

This is an example to show how a Pod spec is modified by a Pod preset
that references a ConfigMap containing environment variables.

Here is the manifest containing the definition of the ConfigMap:

{{< codenew file="podpreset/configmap.yaml" >}}

Create the ConfigMap:

```shell
kubectl create -f https://k8s.io/examples/podpreset/configmap.yaml
```

Here is a PodPreset manifest referencing that ConfigMap:

{{< codenew file="podpreset/allow-db.yaml" >}}

Create the preset that references the ConfigMap:

```shell
kubectl create -f https://k8s.io/examples/podpreset/allow-db.yaml
```

The following manifest defines a Pod matching the PodPreset for this example:

{{< codenew file="podpreset/pod.yaml" >}}

Create the Pod:

```shell
kubectl create -f https://k8s.io/examples/podpreset/pod.yaml
```

View the Pod spec altered by the admission controller in order to see the effects of the preset
having been applied:

```shell
kubectl get pod website -o yaml
```

{{< codenew file="podpreset/allow-db-merged.yaml" >}}

The `DB_PORT` environment variable and the `podpreset.admission.kubernetes.io` annotation of the Pod
verify that the preset has been applied.

## ReplicaSet with Pod spec example

This is an example to show that only Pod specs are modified by Pod presets. Other workload types
like ReplicaSets or Deployments are unaffected.

Here is the manifest for the PodPreset for this example:

{{< codenew file="podpreset/preset.yaml" >}}

Create the preset:

```shell
kubectl apply -f https://k8s.io/examples/podpreset/preset.yaml
```

This manifest defines a ReplicaSet that manages three application Pods:

{{< codenew file="podpreset/replicaset.yaml" >}}

Create the ReplicaSet:

```shell
kubectl create -f https://k8s.io/examples/podpreset/replicaset.yaml
```

Verify that the Pods created by the ReplicaSet are running:

```shell
kubectl get pods
```

The output shows that the Pods are running:

```
NAME             READY   STATUS    RESTARTS   AGE
frontend-2l94q   1/1     Running   0          2m18s
frontend-6vdgn   1/1     Running   0          2m18s
frontend-jzt4p   1/1     Running   0          2m18s
```

View the `spec` of the ReplicaSet:

```shell
kubectl get replicasets frontend -o yaml
```

{{< note >}}
The ReplicaSet object's `spec` was not changed, nor does the ReplicaSet contain a
`podpreset.admission.kubernetes.io` annotation. This is because a PodPreset only
applies to Pod objects.

To see the effects of the preset having been applied, you need to look at individual Pods.
{{< /note >}}

The command to view the specs of the affected Pods is:

```shell
kubectl get pod --selector=role=frontend -o yaml
```

{{< codenew file="podpreset/replicaset-merged.yaml" >}}

Again the `podpreset.admission.kubernetes.io` annotation of the Pods
verifies that the preset has been applied.

## Multiple Pod presets example

This is an example to show how a Pod spec is modified by multiple Pod presets.


Here is the manifest for the first PodPreset:

{{< codenew file="podpreset/preset.yaml" >}}

Create the first PodPreset for this example:

```shell
kubectl apply -f https://k8s.io/examples/podpreset/preset.yaml
```

Here is the manifest for the second PodPreset:

{{< codenew file="podpreset/proxy.yaml" >}}

Create the second preset:

```shell
kube
…(truncated)
````

