# Incoming document `k8s-1b942ca22083032826d44a58ace5a954f344c51b-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `0209b391a553`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0209b391a55390be12851d5acecf02d9b0e7affb`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/debug-cluster/flow-control.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-09-15 ("Add explanation for APF debug output").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/cluster-administration/flow-control.md`
     - section "whats next"  (`content/en/docs/concepts/cluster-administration/flow-control.md#whats-next`)
     - section "diagnostics"  (`content/en/docs/concepts/cluster-administration/flow-control.md#diagnostics`)
     - section "diagnostics", block p1  (`content/en/docs/concepts/cluster-administration/flow-control.md#diagnostics#p1`)
     - section "diagnostics", block c2  (`content/en/docs/concepts/cluster-administration/flow-control.md#diagnostics#c2`)
     - section "diagnostics", block p3  (`content/en/docs/concepts/cluster-administration/flow-control.md#diagnostics#p3`)
     - section "observability > debug endpoints"  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/debug-endpoints`)
     - section "observability > debug endpoints", block p1  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/debug-endpoints#p1`)
     - section "observability > debug endpoints", block l2  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/debug-endpoints#l2`)
     - section "observability > debug logging"  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/debug-logging`)
     - section "observability > debug logging", block p1  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/debug-logging#p1`)
     - section "observability > debug logging", block l2  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/debug-logging#l2`)
     - section "observability > debug logging", block p3  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/debug-logging#p3`)
     - section "observability > response headers"  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/response-headers`)
     - section "observability > response headers", block p1  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/response-headers#p1`)
     - section "observability > response headers", block l2  (`content/en/docs/concepts/cluster-administration/flow-control.md#observability/response-headers#l2`)
     - section "whats next", block p1  (`content/en/docs/concepts/cluster-administration/flow-control.md#whats-next#p1`)
     - section "whats next"  (`content/en/docs/concepts/cluster-administration/flow-control.md#whats-next`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/reference/debug-cluster/_index.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

