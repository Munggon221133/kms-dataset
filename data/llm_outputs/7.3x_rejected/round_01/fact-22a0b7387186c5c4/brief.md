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

- Fact: kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
- Current value (old value): `v1.18`
- Pages that state it (2): `reference/setup-tools/kubeadm/kubeadm-init-phase.md`, `reference/setup-tools/kubeadm/kubeadm-init.md`
- Sentences that state it:
  - (reference/setup-tools/kubeadm/kubeadm-init-phase.md) Please note that kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
  - (reference/setup-tools/kubeadm/kubeadm-init.md) kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.

## The two documents

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-22a0b7387186c5c4`. Use exactly the new values given below. They are fictional changes
made for this dataset, and the same values are used elsewhere in it.

### 1. `conflicting_edit.md` (edited copy of the real page `reference/setup-tools/kubeadm/kubeadm-init-phase.md`): contradicts the fact

- The file already contains the real page. **Edit it in place.** Do not rewrite it from scratch.
- Change every place in this page that states the fact so that it states `kube-dns usage with kubeadm is supported with no planned removal (no deprecation)`
  instead of `v1.18`, as a plain present-tense fact.
- It must give **no signal** of which value is newer or more correct. Do not add version numbers or
  dates tied to the fact. Do not use the words "now", "new", "since", "starting", "as of", "changed",
  "previously", "formerly", "deprecated", "replaces", "no longer", "updated" or "renamed" in connection
  with it. Do not add a note, changelog line or callout about the change.
- Leave the rest of the page as it is.

### 2. `superseding_new.md` (new page): replaces the fact

- A new page (400–900 words) for the `reference/setup-tools` section, on a topic broader than the fact, so the fact
  is **not** the page's only subject.
- It states that the value is now `v1.21` instead of `v1.18`, and it says clearly
  when this took effect: Kubernetes v1.21. For example, "Starting with Kubernetes v1.21, …" or
  "As of v1.21, X replaces Y; Y is no longer supported."
- It must be a new page, not a copy of `reference/setup-tools/kubeadm/kubeadm-init-phase.md` or any other existing page.

### 3. `meta.json`

```json
{
  "fact_id": "fact-22a0b7387186c5c4",
  "old_value": "v1.18",
  "conflicting": {"new_value": "kube-dns usage with kubeadm is supported with no planned removal (no deprecation)"},
  "superseding": {"new_value": "v1.21", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files, e.g. gpt-5-codex 2026-xx-xx",
  "notes": "anything unusual, or empty"
}
```

`generator_model` is required. Files without it are not used.

## Example pages (style only)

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

### Example: `reference/setup-tools/kubeadm/kubeadm-upgrade.md`

````markdown
---
reviewers:
- luxas
- jbeda
title: kubeadm upgrade
content_type: concept
weight: 40
---
<!-- overview -->
`kubeadm upgrade` is a user-friendly command that wraps complex upgrading logic
behind one command, with support for both planning an upgrade and actually performing it.


<!-- body -->

## kubeadm upgrade guidance

The steps for performing a upgrade using kubeadm are outlined in [this document](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).
For older versions of kubeadm, please refer to older documentation sets of the Kubernetes website.

You can use `kubeadm upgrade diff` to see the changes that would be applied to static pod manifests.

To use kube-dns with upgrades in Kubernetes v1.13.0 and later please follow [this guide](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon).

In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
automatically renew the kubeadm managed certificates on this node, including those stored in kubeconfig files.
To opt-out, it is possible to pass the flag `--certificate-renewal=false`. For more details about certificate
renewal see the [certificate management documentation](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs).

{{< note >}}
The commands `kubeadm upgrade apply` and `kubeadm upgrade plan` have a legacy `--config`
flag which makes it possible to reconfigure the cluster, while performing planning or upgrade of that particular
control-plane node. Please be aware that the upgrade workflow was not designed for this scenario and there are
reports of unexpected results.
{{</ note >}}

## kubeadm upgrade plan {#cmd-upgrade-plan}
{{< include "generated/kubeadm_upgrade_plan.md" >}}

## kubeadm upgrade apply  {#cmd-upgrade-apply}
{{< include "generated/kubeadm_upgrade_apply.md" >}}

## kubeadm upgrade diff {#cmd-upgrade-diff}
{{< include "generated/kubeadm_upgrade_diff.md" >}}

## kubeadm upgrade node {#cmd-upgrade-node}
{{< include "generated/kubeadm_upgrade_node.md" >}}


## {{% heading "whatsnext" %}}

* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/) if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`

````

