# Incoming document `k8s-21c300562f496aecf18babf82eefcdb32cfe734f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `681e4157de1a`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 681e4157de1aaea296f49a46e209a0586df4608d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/using-api/server-side-apply.md` after a documentation change made on 2023-08-15 ("Improve documentation about Kubernetes objects & managing them").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "labels annotations and taints used on api objects"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects`)
     - section "kubeadm > kubeadmkubernetesiocomponent confighash"  (`content/en/docs/reference/labels-annotations-taints/_index.md#kubeadm/kubeadmkubernetesiocomponent-confighash`)
   - `existing_knowledge_base/reference/using-api/api-concepts.md`
     - section "efficient detection of changes"  (`content/en/docs/reference/using-api/api-concepts.md#efficient-detection-of-changes`)
     - section "efficient detection of changes", block l6  (`content/en/docs/reference/using-api/api-concepts.md#efficient-detection-of-changes#l6`)
     - section "single resource api"  (`content/en/docs/reference/using-api/api-concepts.md#single-resource-api`)
     - section "single resource api", block p1  (`content/en/docs/reference/using-api/api-concepts.md#single-resource-api#p1`)
     - section "field validation > validation for unrecognized or duplicate fields setting the field validation level"  (`content/en/docs/reference/using-api/api-concepts.md#field-validation/validation-for-unrecognized-or-duplicate-fields-setting-the-field-validation-level`)
     - section "server side apply"  (`content/en/docs/reference/using-api/api-concepts.md#server-side-apply`)
     - section "server side apply", block p1  (`content/en/docs/reference/using-api/api-concepts.md#server-side-apply#p1`)
     - section "server side apply", block p2  (`content/en/docs/reference/using-api/api-concepts.md#server-side-apply#p2`)
     - section "field validation"  (`content/en/docs/reference/using-api/api-concepts.md#field-validation`)
     - section ""  (`content/en/docs/reference/using-api/api-concepts.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

