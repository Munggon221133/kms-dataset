# Incoming document `k8s-55536ad3a701a570730167ba2fb6a3354ed49775-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `682011d545b2`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 682011d545b205162da322fbb21f4e4530902ce6`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/network/reconfigure-default-service-ip-ranges.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-05-01 ("Service CIDR documentation").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/network/extend-service-ip-ranges.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#before-you-begin`)
     - section "api"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#api`)
     - section "before you begin"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#before-you-begin`)
     - section ""  (`content/en/docs/tasks/network/extend-service-ip-ranges.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

