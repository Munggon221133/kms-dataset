# Incoming document `k8s-9b7902e20fb75e7957323b9a7ea28491759242b1-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `63a1d5058e41`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 63a1d5058e41ee4b233f869e4adc5bcb9e85ae22`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/scheduling/policies.md` after a documentation change made on 2021-12-19 ("Remove kube-scheduler-policy contents").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/configuration/manage-resources-containers.md`
     - section "extended resources > managing extended resources > cluster level extended resources"  (`content/en/docs/concepts/configuration/manage-resources-containers.md#extended-resources/managing-extended-resources/cluster-level-extended-resources`)
     - section "extended resources > managing extended resources > cluster level extended resources", block p2  (`content/en/docs/concepts/configuration/manage-resources-containers.md#extended-resources/managing-extended-resources/cluster-level-extended-resources#p2`)
     - section "whats next"  (`content/en/docs/concepts/configuration/manage-resources-containers.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/configuration/manage-resources-containers.md#whats-next#l1`)
   - `existing_knowledge_base/reference/_index.md`
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)
     - section "config apis", block l2  (`content/en/docs/reference/_index.md#config-apis#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

