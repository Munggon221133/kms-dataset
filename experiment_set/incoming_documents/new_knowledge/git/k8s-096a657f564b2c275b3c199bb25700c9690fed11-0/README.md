# Incoming document `k8s-096a657f564b2c275b3c199bb25700c9690fed11-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `fc9493acf3e4`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha fc9493acf3e46358efe1ef8cb613ebf43b2e66f1`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/node/node-status.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-08-18 ("Refactoring node status to new page (#42378)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/architecture/nodes.md`
     - section "node status"  (`content/en/docs/concepts/architecture/nodes.md#node-status`)
     - section "node status", block l2  (`content/en/docs/concepts/architecture/nodes.md#node-status#l2`)
     - section "node status", block p5  (`content/en/docs/concepts/architecture/nodes.md#node-status#p5`)
     - section "node status > addresses"  (`content/en/docs/concepts/architecture/nodes.md#node-status/addresses`)
     - section "node status > addresses", block p1  (`content/en/docs/concepts/architecture/nodes.md#node-status/addresses#p1`)
     - section "node status > addresses", block l2  (`content/en/docs/concepts/architecture/nodes.md#node-status/addresses#l2`)
     - section "node status > conditions"  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions`)
     - section "node status > conditions", block p1  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#p1`)
     - section "node status > conditions", block t2  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#t2`)
     - section "node status > conditions", block p3  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#p3`)
     - section "node status > conditions", block p4  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#p4`)
     - section "node status > conditions", block c5  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#c5`)
     - section "node status > conditions", block p6  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#p6`)
     - section "node status > conditions", block p7  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#p7`)
     - section "node status > conditions", block p8  (`content/en/docs/concepts/architecture/nodes.md#node-status/conditions#p8`)
     - section "node status > capacity and allocatable"  (`content/en/docs/concepts/architecture/nodes.md#node-status/capacity-and-allocatable`)
     - section "node status > capacity and allocatable", block p1  (`content/en/docs/concepts/architecture/nodes.md#node-status/capacity-and-allocatable#p1`)
     - section "node status > capacity and allocatable", block p2  (`content/en/docs/concepts/architecture/nodes.md#node-status/capacity-and-allocatable#p2`)
     - section "node status > capacity and allocatable", block p3  (`content/en/docs/concepts/architecture/nodes.md#node-status/capacity-and-allocatable#p3`)
     - section "node status > info"  (`content/en/docs/concepts/architecture/nodes.md#node-status/info`)
     - section "node status > info", block p1  (`content/en/docs/concepts/architecture/nodes.md#node-status/info#p1`)
     - section "heartbeats"  (`content/en/docs/concepts/architecture/nodes.md#heartbeats`)
     - section "heartbeats", block l3  (`content/en/docs/concepts/architecture/nodes.md#heartbeats#l3`)
     - section "heartbeats", block p4  (`content/en/docs/concepts/architecture/nodes.md#heartbeats#p4`)
     - section "heartbeats", block p5  (`content/en/docs/concepts/architecture/nodes.md#heartbeats#p5`)
     - section "heartbeats", block l6  (`content/en/docs/concepts/architecture/nodes.md#heartbeats#l6`)
     - section ""  (`content/en/docs/concepts/architecture/nodes.md`)
   - `existing_knowledge_base/reference/node/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/_index.md#_intro`)
     - section "intro", block l2  (`content/en/docs/reference/node/_index.md#_intro#l2`)

Machine-readable version: `expected.json`.

