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

- Fact: The kubeconfig file can be specified with the --kubeconfig flag.
- Current value (old value): `--kubeconfig`
- Pages that state it (2): `concepts/configuration/organize-cluster-access-kubeconfig.md`, `reference/kubectl/overview.md`
- Sentences that state it:
  - (concepts/configuration/organize-cluster-access-kubeconfig.md) [`--kubeconfig`]() flag.
  - (concepts/configuration/organize-cluster-access-kubeconfig.md) If the `--kubeconfig` flag is set, use only the specified file.
  - (reference/kubectl/overview.md) [`--kubeconfig`]() flag.

## Values to use

| Document | Value it must state |
| --- | --- |
| `conflicting_edit.md` | `--config-path` |
| `superseding_new.md` | `--kube-config-file`, effective from Kubernetes v1.21 |

Use exactly these values, character for character. **Do not swap them**: the new page uses the
superseding value, even when it differs from the conflicting value. They are fictional changes made for
this dataset, and the same values are used elsewhere in it.

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-8c3bf64092151707`, i.e. the folder that holds this `brief.md`.

## 1. `conflicting_edit.md`: already accepted, do not change it

The edit of `concepts/configuration/organize-cluster-access-kubeconfig.md` in this folder passed the checks in an earlier round. **Leave
`conflicting_edit.md` exactly as it is.** Only write `superseding_new.md` and `meta.json`.

## 2. `superseding_new.md` (new page): replaces the fact

- A realistic new page (400–900 words) for the `concepts/configuration` section **about the specific feature,
  component or task the fact belongs to**. A reader of that section should find it useful even apart
  from the change. Describe that feature concretely: what it does, how to configure or use it, an example
  (command, manifest or config snippet), and caveats. Generic advice about "operating a cluster" or
  "managing configuration safely" does not count.
- Give it **your own title** that names the topic, like a real Kubernetes page. Do not use the fact
  sentence as the title.
- In the part of the page where the value matters, state clearly that from Kubernetes v1.21 the value
  is `--kube-config-file` instead of `--kubeconfig`. Name both values and the version. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported." Phrase
  it in your own words for this topic.
- It must be a new page, not a copy of `concepts/configuration/organize-cluster-access-kubeconfig.md` or any other existing page.

## 3. `meta.json`

Overwrite `meta.json` with:

```json
{
  "fact_id": "fact-8c3bf64092151707",
  "old_value": "--kubeconfig",
  "conflicting": {"new_value": "--config-path"},
  "superseding": {"new_value": "--kube-config-file", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files",
  "notes": "anything unusual, or empty"
}
```

Copy the values exactly as shown. `generator_model` is required.

## Before you finish

Check that `superseding_new.md` contains `--kube-config-file`, `--kubeconfig` and the version, and that
its title is your own. Check that every changed sentence in `conflicting_edit.md` reads correctly.

## Example pages (style only)

### Example: `concepts/configuration/overview.md`

````markdown
---
reviewers:
- mikedanese
title: Configuration Best Practices
content_type: concept
weight: 10
---

<!-- overview -->
This document highlights and consolidates configuration best practices that are introduced throughout the user guide, Getting Started documentation, and examples.

This is a living document. If you think of something that is not on this list but might be useful to others, please don't hesitate to file an issue or submit a PR.


<!-- body -->
## General Configuration Tips

- When defining configurations, specify the latest stable API version.

- Configuration files should be stored in version control before being pushed to the cluster. This allows you to quickly roll back a configuration change if necessary. It also aids cluster re-creation and restoration.

- Write your configuration files using YAML rather than JSON. Though these formats can be used interchangeably in almost all scenarios, YAML tends to be more user-friendly.

- Group related objects into a single file whenever it makes sense. One file is often easier to manage than several. See the [guestbook-all-in-one.yaml](https://github.com/kubernetes/examples/tree/{{< param "githubbranch" >}}/guestbook/all-in-one/guestbook-all-in-one.yaml) file as an example of this syntax.

- Note also that many `kubectl` commands can be called on a directory. For example, you can call `kubectl apply` on a directory of config files.

- Don't specify default values unnecessarily: simple, minimal configuration will make errors less likely.

- Put object descriptions in annotations, to allow better introspection.


## "Naked" Pods versus ReplicaSets, Deployments, and Jobs {#naked-pods-vs-replicasets-deployments-and-jobs}

- Don't use naked Pods (that is, Pods not bound to a [ReplicaSet](/docs/concepts/workloads/controllers/replicaset/) or [Deployment](/docs/concepts/workloads/controllers/deployment/)) if you can avoid it. Naked Pods will not be rescheduled in the event of a node failure.

  A Deployment, which both creates a ReplicaSet to ensure that the desired number of Pods is always available, and specifies a strategy to replace Pods (such as [RollingUpdate](/docs/concepts/workloads/controllers/deployment/#rolling-update-deployment)), is almost always preferable to creating Pods directly, except for some explicit [`restartPolicy: Never`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) scenarios. A [Job](/docs/concepts/workloads/controllers/job/) may also be appropriate.


## Services

- Create a [Service](/docs/concepts/services-networking/service/) before its corresponding backend workloads (Deployments or ReplicaSets), and before any workloads that need to access it. When Kubernetes starts a container, it provides environment variables pointing to all the Services which were running when the container was started. For example, if a Service named `foo` exists, all containers will get the following variables in their initial environment:

  ```shell
  FOO_SERVICE_HOST=<the host the Service is running on>
  FOO_SERVICE_PORT=<the port the Service is running on>
  ```

  *This does imply an ordering requirement* - any `Service` that a `Pod` wants to access must be created before the `Pod` itself, or else the environment variables will not be populated.  DNS does not have this restriction.

- An optional (though strongly recommended) [cluster add-on](/docs/concepts/cluster-administration/addons/) is a DNS server.  The
DNS server watches the Kubernetes API for new `Services` and creates a set of DNS records for each.  If DNS has been enabled throughout the cluster then all `Pods` should be able to do name resolution of `Services` automatically.

- Don't specify a `hostPort` for a Pod unless it is absolutely necessary. When you bind a Pod to a `hostPort`, it limits the number of places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`> combination must be unique. If you don't specify the `hostIP` and `protocol` explicitly, Kubernetes will use `0.0.0.0` as the default `hostIP` and `TCP` as the default `protocol`.

  If you only need access to the port for debugging purposes, you can use the [apiserver proxy](/docs/tasks/access-application-cluster/access-cluster/#manually-constructing-apiserver-proxy-urls) or [`kubectl port-forward`](/docs/tasks/access-application-cluster/port-forward-access-application-cluster/).

  If you explicitly need to expose a Pod's port on the node, consider using a [NodePort](/docs/concepts/services-networking/service/#nodeport) Service before resorting to `hostPort`.

- Avoid using `hostNetwork`, for the same reasons as `hostPort`.

- Use [headless Services](/docs/concepts/services-networking/service/#headless-services) (which have a `ClusterIP` of `None`) for easy service discovery when you don't need `kube-proxy` load balancing.

## Using Labels

- Define and use [labels](/docs/concepts/overview/working-with-objects/labels/) that identify __semantic attributes__ of your application or Deployment, such as `{ app: myapp, tier: frontend, phase: test, deployment: v3 }`. You can use these labels to select the appropriate Pods for other resources; for example, a Service that selects all `tier: frontend` Pods, or all `phase: test` components of `app: myapp`. See the [guestbook](https://github.com/kubernetes/examples/tree/{{< param "githubbranch" >}}/guestbook/) app for examples of this approach.

A Service can be made to span multiple Deployments by omitting release-specific labels from its selector. [Deployments](/docs/concepts/workloads/controllers/deployment/) make it easy to update a running service without downtime.

A desired state of an object is described by a Deployment, and if changes to that spec are _applied_, the deployment controller changes the actual state to the desired state at a controlled rate.

- You can manipulate labels for debugging. Because Kubernetes controllers (such as ReplicaSet) and Services match to Pods using selector labels, removing the relevan
…(truncated)
````

### Example: `concepts/configuration/pod-priority-preemption.md`

````markdown
---
reviewers:
- davidopp
- wojtek-t
title: Pod Priority and Preemption
content_type: concept
weight: 70
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.14" state="stable" >}}

[Pods](/docs/concepts/workloads/pods/) can have _priority_. Priority indicates the
importance of a Pod relative to other Pods. If a Pod cannot be scheduled, the
scheduler tries to preempt (evict) lower priority Pods to make scheduling of the
pending Pod possible.



<!-- body -->


{{< warning >}}
In a cluster where not all users are trusted, a malicious user could create Pods
at the highest possible priorities, causing other Pods to be evicted/not get
scheduled.
An administrator can use ResourceQuota to prevent users from creating pods at
high priorities.

See [limit Priority Class consumption by default](/docs/concepts/policy/resource-quotas/#limit-priority-class-consumption-by-default)
for details.
{{< /warning >}}

## How to use priority and preemption

To use priority and preemption:

1.  Add one or more [PriorityClasses](#priorityclass).

1.  Create Pods with[`priorityClassName`](#pod-priority) set to one of the added
    PriorityClasses. Of course you do not need to create the Pods directly;
    normally you would add `priorityClassName` to the Pod template of a
    collection object like a Deployment.

Keep reading for more information about these steps.

{{< note >}}
Kubernetes already ships with two PriorityClasses:
`system-cluster-critical` and `system-node-critical`.
These are common classes and are used to [ensure that critical components are always scheduled first](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/).
{{< /note >}}

## PriorityClass

A PriorityClass is a non-namespaced object that defines a mapping from a
priority class name to the integer value of the priority. The name is specified
in the `name` field of the PriorityClass object's metadata. The value is
specified in the required `value` field. The higher the value, the higher the
priority.
The name of a PriorityClass object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names),
and it cannot be prefixed with `system-`.

A PriorityClass object can have any 32-bit integer value smaller than or equal
to 1 billion. Larger numbers are reserved for critical system Pods that should
not normally be preempted or evicted. A cluster admin should create one
PriorityClass object for each such mapping that they want.

PriorityClass also has two optional fields: `globalDefault` and `description`.
The `globalDefault` field indicates that the value of this PriorityClass should
be used for Pods without a `priorityClassName`. Only one PriorityClass with
`globalDefault` set to true can exist in the system. If there is no
PriorityClass with `globalDefault` set, the priority of Pods with no
`priorityClassName` is zero.

The `description` field is an arbitrary string. It is meant to tell users of the
cluster when they should use this PriorityClass.

### Notes about PodPriority and existing clusters

-   If you upgrade an existing cluster without this feature, the priority
    of your existing Pods is effectively zero.

-   Addition of a PriorityClass with `globalDefault` set to `true` does not
    change the priorities of existing Pods. The value of such a PriorityClass is
    used only for Pods created after the PriorityClass is added.

-   If you delete a PriorityClass, existing Pods that use the name of the
    deleted PriorityClass remain unchanged, but you cannot create more Pods that
    use the name of the deleted PriorityClass.

### Example PriorityClass

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: high-priority
value: 1000000
globalDefault: false
description: "This priority class should be used for XYZ service pods only."
```

## Non-preempting PriorityClass {#non-preempting-priority-class}

{{< feature-state for_k8s_version="v1.19" state="beta" >}}

Pods with `PreemptionPolicy: Never` will be placed in the scheduling queue
ahead of lower-priority pods,
but they cannot preempt other pods.
A non-preempting pod waiting to be scheduled will stay in the scheduling queue,
until sufficient resources are free,
and it can be scheduled.
Non-preempting pods,
like other pods,
are subject to scheduler back-off.
This means that if the scheduler tries these pods and they cannot be scheduled,
they will be retried with lower frequency,
allowing other pods with lower priority to be scheduled before them.

Non-preempting pods may still be preempted by other,
high-priority pods.

`PreemptionPolicy` defaults to `PreemptLowerPriority`,
which will allow pods of that PriorityClass to preempt lower-priority pods
(as is existing default behavior).
If `PreemptionPolicy` is set to `Never`,
pods in that PriorityClass will be non-preempting.

An example use case is for data science workloads.
A user may submit a job that they want to be prioritized above other workloads,
but do not wish to discard existing work by preempting running pods.
The high priority job with `PreemptionPolicy: Never` will be scheduled
ahead of other queued pods,
as soon as sufficient cluster resources "naturally" become free.

### Example Non-preempting PriorityClass

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: high-priority-nonpreempting
value: 1000000
preemptionPolicy: Never
globalDefault: false
description: "This priority class will not cause other pods to be preempted."
```

## Pod priority

After you have one or more PriorityClasses, you can create Pods that specify one
of those PriorityClass names in their specifications. The priority admission
controller uses the `priorityClassName` field and populates the integer value of
the priority. If the priority class is not found, the Pod is rejected.

The following YAML is an example of a Pod configuration that uses the
PriorityClass created in the preceding example. The priority admission
con
…(truncated)
````

