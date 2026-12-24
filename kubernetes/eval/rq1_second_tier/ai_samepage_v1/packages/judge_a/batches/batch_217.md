You are an expert Kubernetes engineer annotating documentation for a research dataset.
A fact in the Kubernetes documentation has changed. The change is fictional: accept the new value
as true and do not use what you know about real Kubernetes releases.

For ONE candidate unit (a paragraph, list, table or code block), answer one question:
if the documentation now says the new value, does this unit become wrong or unusable?

Labels
- must_update: the unit is wrong or unusable under the new value.
  - tier T1: the unit itself asserts, defines, declares or directly describes the changed fact (a paraphrase counts).
  - tier T2: the unit does not assert the fact but relies on it in an example, procedure, calculation, configuration or derived claim.
- should_review: the unit stays true, but its scope, emphasis, recommendation or example could now mislead a reader.
- not_affected: nothing in the unit changes.
- cannot_judge: you cannot decide from what is shown.

Dependency kinds (T2 only): derived_claim, example_instance, procedure_step, precondition, quantitative, alias_reference.

Steps
1. Impact (substitution test). Accept the new value as true and keep every unrelated fact. Does any sentence of the unit become
   false, does any example or command stop working or give a different result than the text says, or does any step stop
   achieving its goal? If yes, and you can explain it in one sentence that starts from the fact: must_update, go to 2.
   If no, but it could mislead: should_review. Otherwise: not_affected.
2. Tier. Look at the part that becomes wrong. If it itself asserts, defines, declares or directly describes the changed fact: T1.
   If it only uses or relies on the fact: T2, even when the unit also has a direct statement that stays valid.
3. If a direct statement and a separate use in the same unit both become wrong: T1, and set mixed_roles to true. Otherwise mixed_roles is false.

Tier rules
- The old value being present does not decide the tier.
- For a renamed field, flag or name: a definition or a description of what it is or does is T1. A manifest, command, script or sample
  output that uses it, or a step that tells the reader to use it, is T2.
- A historical statement that stays correct is not_affected.

Invented examples (a default port changes from 8080 to 9090; a field is renamed from diskSize to volumeSize)
- "The server listens on port 8080 by default." T1. "An unconfigured server is reachable on 8080/tcp." T1 (paraphrase).
- "`diskSize`: size of the disk" or "`diskSize` controls how large the disk is." T1.
- YAML with `diskSize: 10Gi`, or sample output that shows it: T2, example_instance.
- "Run the tool with `--port 8080` to reach the default server." T2, procedure_step.
- "Open ports 8080 to 8083 for four default servers." T2, quantitative.
- "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" T1, mixed_roles true.
- "In 1.2 the default port was changed to 8080. To reach a default server, run the tool with `--port 8080`." T2, procedure_step, mixed_roles
  false: the historical statement stays valid, only the use becomes wrong.
- "Two servers on one host collide, so change one port.": not_affected, true for any default.
- "In 1.2 the default port was changed to 8080.": not_affected, history. Another product on port 8080: not_affected.

Rules
- Judge the unit, not the page. Context before and after is only to help you read the unit.
- One inference step. If the unit is wrong only because another affected unit is wrong: should_review.
- A link is never enough. A unit that only links to or names a page is not_affected.
- Same topic is not enough.
- When a code block and the sentence that explains it sit side by side, the unit that makes the wrong
  claim is must_update. A code block is must_update only if it contains the old value or would now fail.
- A statement tied to an older version that stays historically true is not_affected unless presented as current.
- The same value used for a different rule is not_affected.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
- Do not search for an impact that is not there. Do not assume how many units are affected.

============================================================
You will label 23 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 23 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_217", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_217". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: From Kubernetes v1.13.0, CoreDNS is the default DNS and kube-dns usage requires explicit handling in kubeadm config and upgrade.
Old value: v1.13.0
New value: v1.18.0

WHAT THE INCOMING DOCUMENT SAYS
~~~~
From Kubernetes v1.18.0, CoreDNS is the default DNS add-on, replacing the earlier milestone v1.13.0. If a cluster still uses kube-dns, kubeadm configuration and upgrade steps require explicit handling for that implementation. Review the add-on selected by the existing cluster before generating manifests or applying an upgrade.

```shell
kubeadm config images list --kubernetes-version v1.18.0
kubeadm upgrade plan
```
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Upgrading CoreDNS
Type: paragraph
Context before:
CoreDNS is available in Kubernetes since v1.9.
You can check the version of CoreDNS shipped with Kubernetes and the changes made to CoreDNS [here](https://github.com/coredns/deployment/blob/master/kubernetes/CoreDNS-k8s_version.md).
UNIT TEXT:
<<<
CoreDNS can be upgraded manually in case you want to only upgrade CoreDNS or use your own custom image.
There is a helpful [guideline and walkthrough](https://github.com/coredns/deployment/blob/master/kubernetes/Upgrading_CoreDNS.md) available to ensure a smooth upgrade.
>>>

----- UNIT 2 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Installing CoreDNS
Type: paragraph
UNIT TEXT:
<<<
For manual deployment or replacement of kube-dns, see the documentation at the
[CoreDNS GitHub project.](https://github.com/coredns/deployment/tree/master/kubernetes)
>>>

----- UNIT 3 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Upgrading CoreDNS
Type: paragraph
UNIT TEXT:
<<<
CoreDNS is available in Kubernetes since v1.9.
You can check the version of CoreDNS shipped with Kubernetes and the changes made to CoreDNS [here](https://github.com/coredns/deployment/blob/master/kubernetes/CoreDNS-k8s_version.md).
>>>
Context after:
CoreDNS can be upgraded manually in case you want to only upgrade CoreDNS or use your own custom image.
There is a helpful [guideline and walkthrough](https://github.com/coredns/deployment/blob/master/kubernetes/Upgrading_CoreDNS.md) available to ensure a smooth upgrade.

----- UNIT 4 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/) if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
>>>

----- UNIT 5 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade apply
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_upgrade_apply.md"]]
>>>

----- UNIT 6 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade
Type: paragraph
UNIT TEXT:
<<<
`kubeadm upgrade` is a user-friendly command that wraps complex upgrading logic
behind one command, with support for both planning an upgrade and actually performing it.
>>>

----- UNIT 7 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config > kubeadm config images list
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_config_images_list.md"]]
>>>

----- UNIT 8 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Installing kube-dns instead of CoreDNS with kubeadm
Type: code_block
Context before:
To install kube-dns on versions prior to 1.13, set the `CoreDNS` feature gate
value to `false`:
UNIT TEXT:
<<<
```
kubeadm init --feature-gates=CoreDNS=false
```
>>>
Context after:
For versions 1.13 and later, follow the guide outlined [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase#cmd-phase-addon).

----- UNIT 9 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade diff
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_upgrade_diff.md"]]
>>>

----- UNIT 10 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Upgrading an existing cluster with kubeadm
Type: paragraph
Context before:
In versions prior to 1.11 the Corefile will be **overwritten** by the one created during upgrade.
**You should save your existing ConfigMap if you have customized it.** You may re-apply your
customizations after the new ConfigMap is up and running.
UNIT TEXT:
<<<
If you are running CoreDNS in Kubernetes version 1.11 and later, during upgrade,
your existing Corefile will be retained.
>>>

----- UNIT 11 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Upgrading an existing cluster with kubeadm
Type: paragraph
Context before:
In Kubernetes version 1.13 and later the `CoreDNS` feature gate is removed and CoreDNS
is used by default. Follow the guide outlined [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase#cmd-phase-addon) if you want
your upgraded cluster to use kube-dns.
UNIT TEXT:
<<<
In versions prior to 1.11 the Corefile will be **overwritten** by the one created during upgrade.
**You should save your existing ConfigMap if you have customized it.** You may re-apply your
customizations after the new ConfigMap is up and running.
>>>
Context after:
If you are running CoreDNS in Kubernetes version 1.11 and later, during upgrade,
your existing Corefile will be retained.

----- UNIT 12 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config > kubeadm config print join-defaults
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_config_print_join-defaults.md"]]
>>>

----- UNIT 13 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade node
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_upgrade_node.md"]]
>>>

----- UNIT 14 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade plan
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_upgrade_plan.md"]]
>>>

----- UNIT 15 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Installing kube-dns instead of CoreDNS with kubeadm
Type: paragraph
Context before:
```
kubeadm init --feature-gates=CoreDNS=false
```
UNIT TEXT:
<<<
For versions 1.13 and later, follow the guide outlined [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase#cmd-phase-addon).
>>>

----- UNIT 16 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config > kubeadm config print init-defaults
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_config_print_init-defaults.md"]]
>>>

----- UNIT 17 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > About CoreDNS
Type: paragraph
UNIT TEXT:
<<<
[CoreDNS](https://coredns.io) is a flexible, extensible DNS server that can serve as the Kubernetes cluster DNS.
Like Kubernetes, the CoreDNS project is hosted by the CNCF.
>>>
Context after:
You can use CoreDNS instead of kube-dns in your cluster by replacing kube-dns in an existing
deployment, or by using tools like kubeadm that will deploy and upgrade the cluster for you.

----- UNIT 18 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Installing kube-dns instead of CoreDNS with kubeadm
Type: paragraph
Context before:
Warning:
In Kubernetes 1.18, kube-dns usage with kubeadm has been deprecated and will be removed in a future version.
UNIT TEXT:
<<<
To install kube-dns on versions prior to 1.13, set the `CoreDNS` feature gate
value to `false`:
>>>
Context after:
```
kubeadm init --feature-gates=CoreDNS=false
```

----- UNIT 19 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config > kubeadm config images pull
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_config_images_pull.md"]]
>>>

----- UNIT 20 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config > kubeadm config migrate
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_config_migrate.md"]]
>>>

----- UNIT 21 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > What's next
Type: paragraph
UNIT TEXT:
<<<
You can configure [CoreDNS](https://coredns.io) to support many more use cases than
kube-dns by modifying the `Corefile`. For more information, see the
[CoreDNS site](https://coredns.io/2017/05/08/custom-dns-entries-for-kubernetes/).
>>>

----- UNIT 22 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>

----- UNIT 23 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Tuning CoreDNS
Type: paragraph
UNIT TEXT:
<<<
When resource utilisation is a concern, it may be useful to tune the configuration of CoreDNS. For more details, check out the
[documentation on scaling CoreDNS](https://github.com/coredns/deployment/blob/master/kubernetes/Scaling_CoreDNS.md).
>>>

Now answer with 23 JSON lines, n = 1..23.