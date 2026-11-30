# Incoming document `k8s-9f22b7731058fb5ae39dcb8c4ad63c029a34a0c7-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `a5f38bd9a35c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a5f38bd9a35c1eaac8865e0babb42d752899830d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/gateway.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-11-03 ("Add Gateway API documentation").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (4):**
   - `existing_knowledge_base/concepts/cluster-administration/addons.md`
     - section "networking and network policy"  (`content/en/docs/concepts/cluster-administration/addons.md#networking-and-network-policy`)
     - section "networking and network policy", block l1  (`content/en/docs/concepts/cluster-administration/addons.md#networking-and-network-policy#l1`)
   - `existing_knowledge_base/concepts/services-networking/_index.md`
     - section "the kubernetes network model"  (`content/en/docs/concepts/services-networking/_index.md#the-kubernetes-network-model`)
     - section "the kubernetes network model", block l10  (`content/en/docs/concepts/services-networking/_index.md#the-kubernetes-network-model#l10`)
   - `existing_knowledge_base/concepts/services-networking/ingress.md`
     - section "intro"  (`content/en/docs/concepts/services-networking/ingress.md#_intro`)
     - section "intro"  (`content/en/docs/concepts/services-networking/ingress.md#_intro`)
   - `existing_knowledge_base/concepts/services-networking/service.md`
     - section "whats next"  (`content/en/docs/concepts/services-networking/service.md#whats-next`)
     - section "whats next", block l2  (`content/en/docs/concepts/services-networking/service.md#whats-next#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

