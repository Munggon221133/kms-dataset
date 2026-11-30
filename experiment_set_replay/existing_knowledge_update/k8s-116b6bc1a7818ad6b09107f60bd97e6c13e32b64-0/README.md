# Incoming document `k8s-116b6bc1a7818ad6b09107f60bd97e6c13e32b64-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `38ccc3383d94`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 38ccc3383d9474f2f5f7a14e8d3da2de9545e765`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/configuration/configure-java-microservice/configure-java-microservice.md` after a documentation change made on 2022-07-11 ("Batch fix links (4)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (7):**
   - `existing_knowledge_base/concepts/architecture/nodes.md`
     - section "non graceful node shutdown"  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown`)
     - section "non graceful node shutdown", block p4  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown#p4`)
     - section "non graceful node shutdown", block l7  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown#l7`)
   - `existing_knowledge_base/concepts/cluster-administration/_index.md`
     - section "planning a cluster"  (`content/en/docs/concepts/cluster-administration/_index.md#planning-a-cluster`)
     - section "planning a cluster", block p1  (`content/en/docs/concepts/cluster-administration/_index.md#planning-a-cluster#p1`)
     - section "planning a cluster", block p2  (`content/en/docs/concepts/cluster-administration/_index.md#planning-a-cluster#p2`)
     - section "planning a cluster", block l4  (`content/en/docs/concepts/cluster-administration/_index.md#planning-a-cluster#l4`)
     - section "securing a cluster"  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster`)
     - section "securing a cluster", block l1  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster#l1`)
     - section "securing a cluster > securing the kubelet"  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster/securing-the-kubelet`)
     - section "securing a cluster > securing the kubelet", block l1  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster/securing-the-kubelet#l1`)
     - section "optional cluster services"  (`content/en/docs/concepts/cluster-administration/_index.md#optional-cluster-services`)
     - section "optional cluster services", block l1  (`content/en/docs/concepts/cluster-administration/_index.md#optional-cluster-services#l1`)
   - `existing_knowledge_base/concepts/overview/working-with-objects/kubernetes-objects.md`
     - section "intro"  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#_intro#p1`)
     - section "understanding kubernetes objects"  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects`)
     - section "understanding kubernetes objects", block p1  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects#p1`)
     - section "understanding kubernetes objects", block p3  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects#p3`)
     - section "understanding kubernetes objects", block p4  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects#p4`)
     - section "understanding kubernetes objects > object spec and status"  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects/object-spec-and-status`)
     - section "understanding kubernetes objects > object spec and status", block p4  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects/object-spec-and-status#p4`)
     - section "understanding kubernetes objects > describing a kubernetes object"  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects/describing-a-kubernetes-object`)
     - section "understanding kubernetes objects > describing a kubernetes object", block p1  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects/describing-a-kubernetes-object#p1`)
     - section "understanding kubernetes objects > required fields"  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects/required-fields`)
     - section "understanding kubernetes objects > required fields", block p3  (`content/en/docs/concepts/overview/working-with-objects/kubernetes-objects.md#understanding-kubernetes-objects/required-fields#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "how a replicaset works"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#how-a-replicaset-works`)
     - section "how a replicaset works", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#how-a-replicaset-works#p2`)
     - section "how a replicaset works", block p3  (`content/en/docs/concepts/workloads/controllers/replicaset.md#how-a-replicaset-works#p3`)
     - section "writing a replicaset manifest > pod selector"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-selector`)
     - section "writing a replicaset manifest > pod selector", block p4  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-selector#p4`)
     - section "working with replicasets > deleting a replicaset and its pods"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-a-replicaset-and-its-pods`)
     - section "working with replicasets > deleting a replicaset and its pods", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-a-replicaset-and-its-pods#p1`)
     - section "working with replicasets > deleting a replicaset and its pods", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-a-replicaset-and-its-pods#p2`)
     - section "working with replicasets > deleting just a replicaset"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-just-a-replicaset`)
     - section "working with replicasets > deleting just a replicaset", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-just-a-replicaset#p1`)
     - section "working with replicasets > deleting just a replicaset", block p3  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-just-a-replicaset#p3`)
     - section "working with replicasets > scaling a replicaset"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/scaling-a-replicaset`)
     - section "working with replicasets > scaling a replicaset", block l3  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/scaling-a-replicaset#l3`)
     - section "working with replicasets > pod deletion cost"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/pod-deletion-cost`)
     - section "working with replicasets > pod deletion cost > example use case"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/pod-deletion-cost/example-use-case`)
     - section "alternatives to replicaset > bare pods"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#alternatives-to-replicaset/bare-pods`)
     - section "alternatives to replicaset > bare pods", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#alternatives-to-replicaset/bare-pods#p1`)
     - section "alternatives to replicaset > job"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#alternatives-to-replicaset/job`)
     - section "alternatives to replicaset > job", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#alternatives-to-replicaset/job#p1`)
     - section "alternatives to replicaset > replicationcontroller"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#alternatives-to-replicaset/replicationcontroller`)
     - section "alternatives to replicaset > replicationcontroller", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#alternatives-to-replicaset/replicationcontroller#p1`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow`)
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
     - section "using init phases with kubeadm"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm`)
     - section "using init phases with kubeadm", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p2`)
     - section "using init phases with kubeadm", block p3  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p3`)
     - section "using init phases with kubeadm", block p7  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p7`)
     - section "using init phases with kubeadm", block p10  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p10`)
     - section "using custom images > custom sandbox pause images"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-custom-images/custom-sandbox-pause-images`)
     - section "using custom images > custom sandbox pause images", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-custom-images/custom-sandbox-pause-images#p1`)
     - section "managing the kubeadm drop in file for the kubelet"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#managing-the-kubeadm-drop-in-file-for-the-kubelet`)
     - section "managing the kubeadm drop in file for the kubelet", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#managing-the-kubeadm-drop-in-file-for-the-kubelet#p1`)
     - section "managing the kubeadm drop in file for the kubelet", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#managing-the-kubeadm-drop-in-file-for-the-kubelet#p2`)
     - section "use kubeadm with cri runtimes"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#use-kubeadm-with-cri-runtimes`)
     - section "use kubeadm with cri runtimes", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#use-kubeadm-with-cri-runtimes#p1`)
     - section "setting the node name"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#setting-the-node-name`)
     - section "setting the node name", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#setting-the-node-name#p1`)
     - section "setting the node name", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#setting-the-node-name#p2`)
     - section "automating kubeadm"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#automating-kubeadm`)
     - section "automating kubeadm", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#automating-kubeadm#p1`)
     - section "whats next"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#whats-next#l1`)
   - `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tutorials/security/cluster-level-pss.md#_intro`)
     - section "intro", block p3  (`content/en/docs/tutorials/security/cluster-level-pss.md#_intro#p3`)
   - `existing_knowledge_base/tutorials/security/ns-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tutorials/security/ns-level-pss.md#_intro`)
     - section "intro", block p3  (`content/en/docs/tutorials/security/ns-level-pss.md#_intro#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

