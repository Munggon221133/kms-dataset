# Incoming document `k8s-b646a981eeaeb277eb9eb69250b83777c1c94db7-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `4a79bb5d7fdd`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4a79bb5d7fddd7a41e5092cb240cab7dcc53ec9f`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/swap-memory-management.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-07-14 ("Documentation for Swap memory management").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/architecture/nodes.md`
     - section "swap memory management"  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management`)
     - section "swap memory management", block p1  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p1`)
     - section "swap memory management", block p2  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p2`)
     - section "swap memory management", block p3  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p3`)
     - section "swap memory management", block p4  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p4`)
     - section "swap memory management", block c5  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#c5`)
     - section "swap memory management", block l6  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#l6`)
     - section "swap memory management", block p7  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p7`)
     - section "swap memory management", block p8  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p8`)
     - section "swap memory management", block p9  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p9`)
     - section "swap memory management", block l10  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#l10`)
     - section "swap memory management", block p11  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p11`)
     - section "swap memory management", block p12  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p12`)
     - section "swap memory management", block p13  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p13`)
     - section "swap memory management", block p14  (`content/en/docs/concepts/architecture/nodes.md#swap-memory-management#p14`)
   - `existing_knowledge_base/concepts/security/secrets-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section ""  (`content/en/docs/concepts/security/secrets-good-practices.md`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/concepts/security/linux-security.md`, `existing_knowledge_base/tutorials/configuration/provision-swap-memory.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

