# Incoming document `k8s-ee0389d36007124744d8c68b2b8d2da1511faae4-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b88e22a61cac`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b88e22a61cac26e844984ffa0ae829ae68e56e2f`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/api-eviction.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-03-01 ("Add information to API Evictions from Safely Drain a Node").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/safely-drain-node.md`
     - section "the eviction api"  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api`)
     - section "the eviction api", block p1  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p1`)
     - section "the eviction api", block p2  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p2`)
     - section "the eviction api", block p3  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p3`)
     - section "the eviction api", block p4  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p4`)
     - section "the eviction api", block c5  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#c5`)
     - section "the eviction api", block p6  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p6`)
     - section "the eviction api", block c7  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#c7`)
     - section "the eviction api", block p8  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p8`)
     - section "the eviction api", block c9  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#c9`)
     - section "the eviction api", block p10  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p10`)
     - section "the eviction api", block l11  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#l11`)
     - section "the eviction api", block p12  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#p12`)
     - section "the eviction api", block l13  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#the-eviction-api#l13`)
     - section "stuck evictions"  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#stuck-evictions`)
     - section "stuck evictions", block p1  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#stuck-evictions#p1`)
     - section "stuck evictions", block p2  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#stuck-evictions#p2`)
     - section "stuck evictions", block p3  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#stuck-evictions#p3`)
     - section "stuck evictions", block l4  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#stuck-evictions#l4`)
     - section "stuck evictions", block p5  (`content/en/docs/tasks/administer-cluster/safely-drain-node.md#stuck-evictions#p5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

