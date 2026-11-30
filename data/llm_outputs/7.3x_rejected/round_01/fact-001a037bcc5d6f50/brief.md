# Task: write two documents about one documentation fact (prompt trigger_generate_crosstype_v1)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new content **adds to**, **replaces** or
**contradicts** what the corpus says. In an earlier round, every replacing document was an edited page
and every contradicting document was a new page, so a system could guess the answer from the document
type alone. This round writes the two missing combinations for the fact below:

- a **contradicting edit** of an existing page, and
- a **replacing new page**.

Write in the style of the Kubernetes documentation: Hugo markdown with YAML front matter (`title`,
`content_type`, optionally `weight`), `##` section headings, short paragraphs, lists, and code blocks
where natural. Use the two example pages only to match style and structure. Do not copy their content.
Do not include real people's names, emails or any personal data.

## The fact

- Fact: kubeadm writes static Pod manifests to /etc/kubernetes/manifests.
- Current value (old value): `/etc/kubernetes/manifests`
- Pages that state it (2): `reference/setup-tools/kubeadm/implementation-details.md`, `reference/setup-tools/kubeadm/kubeadm-init.md`
- Sentences that state it:
  - (reference/setup-tools/kubeadm/implementation-details.md) - `/etc/kubernetes/manifests` as the path where kubelet should look for static Pod manifests.
  - (reference/setup-tools/kubeadm/implementation-details.md) Kubeadm writes static Pod manifest files for control plane components to `/etc/kubernetes/manifests`.
  - (reference/setup-tools/kubeadm/kubeadm-init.md) Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
  - (reference/setup-tools/kubeadm/kubeadm-init.md) What this example would do is write the manifest files for the control plane and etcd in `/etc/kubernetes/manifests` based on the configuration in `configfile.yaml`.

## The two documents

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-001a037bcc5d6f50`. Use exactly the new values given below. They are fictional changes
made for this dataset, and the same values are used elsewhere in it.

### 1. `conflicting_edit.md` (edited copy of the real page `reference/setup-tools/kubeadm/kubeadm-init.md`): contradicts the fact

- The file already contains the real page. **Edit it in place.** Do not rewrite it from scratch.
- Change every place in this page that states the fact so that it states `/etc/kubernetes/static-pods`
  instead of `/etc/kubernetes/manifests`, as a plain present-tense fact.
- It must give **no signal** of which value is newer or more correct. Do not add version numbers or
  dates tied to the fact. Do not use the words "now", "new", "since", "starting", "as of", "changed",
  "previously", "formerly", "deprecated", "replaces", "no longer", "updated" or "renamed" in connection
  with it. Do not add a note, changelog line or callout about the change.
- Leave the rest of the page as it is.

### 2. `superseding_new.md` (new page): replaces the fact

- A new page (400–900 words) for the `reference/setup-tools` section, on a topic broader than the fact, so the fact
  is **not** the page's only subject.
- It states that the value is now `/etc/kubernetes/static-pods` instead of `/etc/kubernetes/manifests`, and it says clearly
  when this took effect: Kubernetes v1.21. For example, "Starting with Kubernetes v1.21, …" or
  "As of v1.21, X replaces Y; Y is no longer supported."
- It must be a new page, not a copy of `reference/setup-tools/kubeadm/kubeadm-init.md` or any other existing page.

### 3. `meta.json`

```json
{
  "fact_id": "fact-001a037bcc5d6f50",
  "old_value": "/etc/kubernetes/manifests",
  "conflicting": {"new_value": "/etc/kubernetes/static-pods"},
  "superseding": {"new_value": "/etc/kubernetes/static-pods", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files, e.g. gpt-5-codex 2026-xx-xx",
  "notes": "anything unusual, or empty"
}
```

`generator_model` is required. Files without it are not used.

## Example pages (style only)

### Example: `reference/setup-tools/kubeadm/_index.md`

````markdown
---
title: "Kubeadm"
weight: 10
no_list: true
content_type: concept
card:
  name: reference
  weight: 40
---

<img src="https://raw.githubusercontent.com/kubernetes/kubeadm/master/logos/stacked/color/kubeadm-stacked-color.png" align="right" width="150px">Kubeadm is a tool built to provide `kubeadm init` and `kubeadm join` as best-practice "fast paths" for creating Kubernetes clusters.

kubeadm performs the actions necessary to get a minimum viable cluster up and running. By design, it cares only about bootstrapping, not about provisioning machines. Likewise, installing various nice-to-have addons, like the Kubernetes Dashboard, monitoring solutions, and cloud-specific addons, is not in scope.

Instead, we expect higher-level and more tailored tooling to be built on top of kubeadm, and ideally, using kubeadm as the basis of all deployments will make it easier to create conformant clusters.

## How to install

To install kubeadm, see the [installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm).

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join) to bootstrap a Kubernetes worker node and join it to the cluster
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade) to upgrade a Kubernetes cluster to a newer version
* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config) if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
* [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token) to manage tokens for `kubeadm join`
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
* [kubeadm version](/docs/reference/setup-tools/kubeadm/kubeadm-version) to print the kubeadm version
* [kubeadm alpha](/docs/reference/setup-tools/kubeadm/kubeadm-alpha) to preview a set of features made available for gathering feedback from the community

````

### Example: `reference/setup-tools/kubeadm/kubeadm-reset-phase.md`

````markdown
---
title: kubeadm reset phase
weight: 90
content_type: concept
---

`kubeadm reset phase` enables you to invoke atomic steps of the node reset process.
Hence, you can let kubeadm do some of the work and you can fill in the gaps
if you wish to apply customization.

`kubeadm reset phase` is consistent with the [kubeadm reset workflow](/docs/reference/setup-tools/kubeadm/kubeadm-reset/#reset-workflow),
and behind the scene both use the same code.

## kubeadm reset phase {#cmd-reset-phase}

{{< tabs name="tab-phase" >}}
{{< tab name="phase" include="generated/kubeadm_reset_phase.md" />}}
{{< /tabs >}}

## kubeadm reset phase preflight {#cmd-reset-phase-preflight}

Using this phase you can execute preflight checks on a node that is being reset.

{{< tabs name="tab-preflight" >}}
{{< tab name="preflight" include="generated/kubeadm_reset_phase_preflight.md" />}}
{{< /tabs >}}

## kubeadm reset phase update-cluster-status {#cmd-reset-phase-update-cluster-status}

Using this phase you can remove this control-plane node from the ClusterStatus object.

{{< tabs name="tab-update-cluster-status" >}}
{{< tab name="update-cluster-status" include="generated/kubeadm_reset_phase_update-cluster-status.md" />}}
{{< /tabs >}}

## kubeadm reset phase remove-etcd-member {#cmd-reset-phase-remove-etcd-member}

Using this phase you can remove this control-plane node's etcd member from the etcd cluster.

{{< tabs name="tab-remove-etcd-member" >}}
{{< tab name="remove-etcd-member" include="generated/kubeadm_reset_phase_remove-etcd-member.md" />}}
{{< /tabs >}}

## kubeadm reset phase cleanup-node {#cmd-reset-phase-cleanup-node}

Using this phase you can perform cleanup on this node.

{{< tabs name="tab-cleanup-node" >}}
{{< tab name="cleanup-node" include="generated/kubeadm_reset_phase_cleanup-node.md" />}}
{{< /tabs >}}

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
* [kubeadm alpha](/docs/reference/setup-tools/kubeadm/kubeadm-alpha/) to try experimental functionality

````

