# Incoming document `k8s-b293d1ab7d970c7b1a91c2427216bcb4d0be5281-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `96a656d37184`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 96a656d37184ee3e82769e3fb1e88e807fff28a2`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/node-shutdown.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-04-29 ("Move node shutdown section to cluster-administration").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/architecture/nodes.md`
     - section "whats next"  (`content/en/docs/concepts/architecture/nodes.md#whats-next`)
     - section "whats next", block l2  (`content/en/docs/concepts/architecture/nodes.md#whats-next#l2`)
     - section "graceful node shutdown"  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown`)
     - section "graceful node shutdown", block p1  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p1`)
     - section "graceful node shutdown", block p2  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p2`)
     - section "graceful node shutdown", block p3  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p3`)
     - section "graceful node shutdown", block p4  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p4`)
     - section "graceful node shutdown", block p5  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p5`)
     - section "graceful node shutdown", block p6  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p6`)
     - section "graceful node shutdown", block p7  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p7`)
     - section "graceful node shutdown", block p8  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p8`)
     - section "graceful node shutdown", block p9  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p9`)
     - section "graceful node shutdown", block p10  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p10`)
     - section "graceful node shutdown", block l11  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#l11`)
     - section "graceful node shutdown", block p12  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p12`)
     - section "graceful node shutdown", block l13  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#l13`)
     - section "graceful node shutdown", block p14  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p14`)
     - section "graceful node shutdown", block p15  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p15`)
     - section "graceful node shutdown", block p16  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#p16`)
     - section "graceful node shutdown", block c17  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown#c17`)
     - section "graceful node shutdown > pod priority based graceful node shutdown"  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p1  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p1`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p2  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p2`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p3  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p3`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p4  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p4`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p5  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p5`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block t6  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#t6`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p7  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p7`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block t8  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#t8`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p9  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p9`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block c10  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#c10`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p11  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p11`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p12  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p12`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block t13  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#t13`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p14  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p14`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p15  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p15`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p16  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p16`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p17  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p17`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p18  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p18`)
     - section "graceful node shutdown > pod priority based graceful node shutdown", block p19  (`content/en/docs/concepts/architecture/nodes.md#graceful-node-shutdown/pod-priority-based-graceful-node-shutdown#p19`)
     - section "non graceful node shutdown handling"  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling`)
     - section "non graceful node shutdown handling", block p1  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling#p1`)
     - section "non graceful node shutdown handling", block p2  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling#p2`)
     - section "non graceful node shutdown handling", block p3  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling#p3`)
     - section "non graceful node shutdown handling", block p4  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling#p4`)
     - section "non graceful node shutdown handling", block p5  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling#p5`)
     - section "non graceful node shutdown handling", block l6  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling#l6`)
     - section "non graceful node shutdown handling", block l7  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling#l7`)
     - section "non graceful node shutdown handling > forced storage detach on timeout"  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling/forced-storage-detach-on-timeout`)
     - section "non graceful node shutdown handling > forced storage detach on timeout", block p1  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling/forced-storage-detach-on-timeout#p1`)
     - section "non graceful node shutdown handling > forced storage detach on timeout", block p2  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling/forced-storage-detach-on-timeout#p2`)
     - section "non graceful node shutdown handling > forced storage detach on timeout", block p3  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling/forced-storage-detach-on-timeout#p3`)
     - section "non graceful node shutdown handling > forced storage detach on timeout", block p4  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling/forced-storage-detach-on-timeout#p4`)
     - section "non graceful node shutdown handling > forced storage detach on timeout", block l5  (`content/en/docs/concepts/architecture/nodes.md#non-graceful-node-shutdown-handling/forced-storage-detach-on-timeout#l5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

