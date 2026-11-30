# Task: write three documents about one documentation fact (prompt trigger_generate_v1)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new page **adds to**, **replaces** or
**contradicts** what the corpus says. You will write one page of each kind about the fact below.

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

## The three documents

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\interim\llm_agent\7.3\full\fact-001a037bcc5d6f50`.

### 1. `additive.md` (new page): adds knowledge, changes nothing

- A new page (400–900 words) for the `reference/setup-tools` section, on a topic broader than the fact, so the fact
  is **not** the page's only subject.
- It must give genuinely **new information about the same thing** the fact is about (for example, a
  related option, a usage pattern, a caveat or an example) that the corpus does not state.
- It must **not** contradict or change the current value `/etc/kubernetes/manifests`. If it mentions the value, it uses
  it exactly as the corpus does.

### 2. `superseding.md` (edited copy of the real page `reference/setup-tools/kubeadm/kubeadm-init.md`): replaces the fact

- The file already contains the real page. **Edit it in place** with the Edit tool. Do not rewrite it from
  scratch.
- Change every place in this page that states the fact so that it states a **new value** instead of
  `/etc/kubernetes/manifests`.
- Add an explicit statement that makes the change unambiguous, naming when it took effect. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported."
- Leave the rest of the page as it is.

### 3. `conflicting.md` (new page): contradicts the fact, with no sign of which is newer

- A new page (400–900 words) for the `reference/setup-tools` section, on a topic broader than the fact.
- It states, as a plain present-tense fact, a value **different** from `/etc/kubernetes/manifests` for the same thing.
- It must give **no signal** of which value is newer or more correct: no version numbers or dates tied
  to the fact, and none of the words "now", "new", "since", "starting", "as of", "changed", "previously",
  "formerly", "deprecated", "replaces", "no longer", "updated" in connection with it.

### 4. `meta.json`

```json
{
  "fact_id": "fact-001a037bcc5d6f50",
  "old_value": "/etc/kubernetes/manifests",
  "superseding": {"new_value": "...", "effective": "e.g. Kubernetes v1.21"},
  "conflicting": {"new_value": "..."},
  "additive": {"new_information": "one sentence: what new information the additive page adds"},
  "notes": "anything unusual, or empty"
}
```

Values must be plausible for Kubernetes, but they are fictional changes made for this dataset.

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

