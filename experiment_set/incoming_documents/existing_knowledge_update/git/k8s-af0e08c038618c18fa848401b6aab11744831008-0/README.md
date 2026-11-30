# Incoming document `k8s-af0e08c038618c18fa848401b6aab11744831008-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `9d0fbc5e3085`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 9d0fbc5e30854c12ff20b8dd9865d3fa1142cc08`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/_index.md` after a documentation change made on 2024-08-24 ("Clarify cluster diagram as one possible reference architecture (#47164)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/overview/components.md`
     - section "intro"  (`content/en/docs/concepts/overview/components.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/overview/components.md#_intro#p1`)
     - section "addons"  (`content/en/docs/concepts/overview/components.md#addons`)
     - section "addons", block p1  (`content/en/docs/concepts/overview/components.md#addons#p1`)
     - section "addons", block p2  (`content/en/docs/concepts/overview/components.md#addons#p2`)
     - section "intro", block p2  (`content/en/docs/concepts/overview/components.md#_intro#p2`)
     - section "control plane components"  (`content/en/docs/concepts/overview/components.md#control-plane-components`)
     - section "control plane components", block p1  (`content/en/docs/concepts/overview/components.md#control-plane-components#p1`)
     - section "control plane components", block p2  (`content/en/docs/concepts/overview/components.md#control-plane-components#p2`)
     - section "control plane components > kube apiserver"  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-apiserver`)
     - section "control plane components > kube apiserver", block p1  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-apiserver#p1`)
     - section "control plane components > etcd"  (`content/en/docs/concepts/overview/components.md#control-plane-components/etcd`)
     - section "control plane components > etcd", block p1  (`content/en/docs/concepts/overview/components.md#control-plane-components/etcd#p1`)
     - section "control plane components > kube scheduler"  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-scheduler`)
     - section "control plane components > kube scheduler", block p1  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-scheduler#p1`)
     - section "control plane components > kube controller manager"  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-controller-manager`)
     - section "control plane components > kube controller manager", block p1  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-controller-manager#p1`)
     - section "control plane components > kube controller manager", block p2  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-controller-manager#p2`)
     - section "control plane components > kube controller manager", block l3  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-controller-manager#l3`)
     - section "control plane components > kube controller manager", block p4  (`content/en/docs/concepts/overview/components.md#control-plane-components/kube-controller-manager#p4`)
     - section "control plane components > cloud controller manager"  (`content/en/docs/concepts/overview/components.md#control-plane-components/cloud-controller-manager`)
     - section "control plane components > cloud controller manager", block p1  (`content/en/docs/concepts/overview/components.md#control-plane-components/cloud-controller-manager#p1`)
     - section "control plane components > cloud controller manager", block p2  (`content/en/docs/concepts/overview/components.md#control-plane-components/cloud-controller-manager#p2`)
     - section "control plane components > cloud controller manager", block p3  (`content/en/docs/concepts/overview/components.md#control-plane-components/cloud-controller-manager#p3`)
     - section "control plane components > cloud controller manager", block p4  (`content/en/docs/concepts/overview/components.md#control-plane-components/cloud-controller-manager#p4`)
     - section "control plane components > cloud controller manager", block l5  (`content/en/docs/concepts/overview/components.md#control-plane-components/cloud-controller-manager#l5`)
     - section "node components"  (`content/en/docs/concepts/overview/components.md#node-components`)
     - section "node components", block p1  (`content/en/docs/concepts/overview/components.md#node-components#p1`)
     - section "node components > kubelet"  (`content/en/docs/concepts/overview/components.md#node-components/kubelet`)
     - section "node components > kubelet", block p1  (`content/en/docs/concepts/overview/components.md#node-components/kubelet#p1`)
     - section "node components > kube proxy"  (`content/en/docs/concepts/overview/components.md#node-components/kube-proxy`)
     - section "node components > kube proxy", block p1  (`content/en/docs/concepts/overview/components.md#node-components/kube-proxy#p1`)
     - section "node components > container runtime"  (`content/en/docs/concepts/overview/components.md#node-components/container-runtime`)
     - section "node components > container runtime", block p1  (`content/en/docs/concepts/overview/components.md#node-components/container-runtime#p1`)
     - section "addons > dns"  (`content/en/docs/concepts/overview/components.md#addons/dns`)
     - section "addons > dns", block p1  (`content/en/docs/concepts/overview/components.md#addons/dns#p1`)
     - section "addons > dns", block p2  (`content/en/docs/concepts/overview/components.md#addons/dns#p2`)
     - section "addons > dns", block p3  (`content/en/docs/concepts/overview/components.md#addons/dns#p3`)
     - section "addons > web ui dashboard"  (`content/en/docs/concepts/overview/components.md#addons/web-ui-dashboard`)
     - section "addons > web ui dashboard", block p1  (`content/en/docs/concepts/overview/components.md#addons/web-ui-dashboard#p1`)
     - section "addons > container resource monitoring"  (`content/en/docs/concepts/overview/components.md#addons/container-resource-monitoring`)
     - section "addons > container resource monitoring", block p1  (`content/en/docs/concepts/overview/components.md#addons/container-resource-monitoring#p1`)
     - section "addons > cluster level logging"  (`content/en/docs/concepts/overview/components.md#addons/cluster-level-logging`)
     - section "addons > cluster level logging", block p1  (`content/en/docs/concepts/overview/components.md#addons/cluster-level-logging#p1`)
     - section "addons > network plugins"  (`content/en/docs/concepts/overview/components.md#addons/network-plugins`)
     - section "addons > network plugins", block p1  (`content/en/docs/concepts/overview/components.md#addons/network-plugins#p1`)
     - section "whats next"  (`content/en/docs/concepts/overview/components.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/concepts/overview/components.md#whats-next#p1`)
     - section "whats next", block l2  (`content/en/docs/concepts/overview/components.md#whats-next#l2`)
     - section ""  (`content/en/docs/concepts/overview/components.md`)
     - section "addons"  (`content/en/docs/concepts/overview/components.md#addons`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

