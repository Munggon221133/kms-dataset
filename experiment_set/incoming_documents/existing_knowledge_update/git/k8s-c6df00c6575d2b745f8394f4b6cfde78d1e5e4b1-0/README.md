# Incoming document `k8s-c6df00c6575d2b745f8394f4b6cfde78d1e5e4b1-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `56d234b44c5e`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 56d234b44c5e5f8e46d3f13b673930f579101d78`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md` after a documentation change made on 2026-09-10 ("Fix duplicate words and minor grammar typos in documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/reference/node/kubelet-files.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/kubelet-files.md#_intro`)
     - section "intro", block p2  (`content/en/docs/reference/node/kubelet-files.md#_intro#p2`)
     - section "state > pod resource checkpoints"  (`content/en/docs/reference/node/kubelet-files.md#state/pod-resource-checkpoints`)
     - section "state > pod resource checkpoints", block l4  (`content/en/docs/reference/node/kubelet-files.md#state/pod-resource-checkpoints#l4`)
     - section "security profiles configuration > apparmor"  (`content/en/docs/reference/node/kubelet-files.md#security-profiles-configuration/apparmor`)
     - section "security profiles configuration > apparmor", block p1  (`content/en/docs/reference/node/kubelet-files.md#security-profiles-configuration/apparmor#p1`)
   - `existing_knowledge_base/tutorials/cluster-management/admission-policies.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "what are declarative admission policies > policy elements"  (`content/en/docs/tutorials/cluster-management/admission-policies.md#what-are-declarative-admission-policies/policy-elements`)
     - section "what are declarative admission policies > policy elements", block p3  (`content/en/docs/tutorials/cluster-management/admission-policies.md#what-are-declarative-admission-policies/policy-elements#p3`)
     - section "what are declarative admission policies > policy elements", block p4  (`content/en/docs/tutorials/cluster-management/admission-policies.md#what-are-declarative-admission-policies/policy-elements#p4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

