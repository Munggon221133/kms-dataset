# Incoming document `k8s-abdc457a7e9c237ea6a225787350de9e9e674039-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a792c59f1d29`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a792c59f1d295737f20069603ae76affba7b6da7`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/network/validate-dual-stack.md` after a documentation change made on 2025-01-23 ("Tweak two network tasks: validate-dual-stack and extend-service-ip-ranges").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/network/extend-service-ip-ranges.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "api"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#api`)
     - section "api", block p1  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#api#p1`)
     - section "api", block p10  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#api#p10`)
     - section "extend the number of available ips for services"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services`)
     - section "extend the number of available ips for services", block p1  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services#p1`)
     - section "extend the number of available ips for services > adding a new servicecidr"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services/adding-a-new-servicecidr`)
     - section "extend the number of available ips for services > adding a new servicecidr", block p1  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services/adding-a-new-servicecidr#p1`)
     - section "extend the number of available ips for services > deleting a servicecidr"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services/deleting-a-servicecidr`)
     - section "extend the number of available ips for services > deleting a servicecidr", block c6  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services/deleting-a-servicecidr#c6`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

