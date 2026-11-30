# Incoming document `k8s-7ee320764ab3378b889d935a80d3a92999099ae2-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `4a821ecbc88d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4a821ecbc88d8f6e3e1e39897e41715f581969fb`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/cluster-autoscaling.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-03-25 ("Add concept page about cluster autoscaling").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/autoscaling.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "scaling cluster infrastructure"  (`content/en/docs/concepts/workloads/autoscaling.md#scaling-cluster-infrastructure`)
     - section "scaling cluster infrastructure", block p2  (`content/en/docs/concepts/workloads/autoscaling.md#scaling-cluster-infrastructure#p2`)
     - section "whats next"  (`content/en/docs/concepts/workloads/autoscaling.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/autoscaling.md#whats-next#l1`)
     - section "scaling cluster infrastructure", block l3  (`content/en/docs/concepts/workloads/autoscaling.md#scaling-cluster-infrastructure#l3`)
     - section "scaling cluster infrastructure", block p4  (`content/en/docs/concepts/workloads/autoscaling.md#scaling-cluster-infrastructure#p4`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/concepts/architecture/nodes.md`
   - `existing_knowledge_base/setup/best-practices/cluster-large.md`
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
4. **Uncertain** — reviewers disagreed; do not count either way (2):
   - `existing_knowledge_base/concepts/cluster-administration/_index.md`
   - `existing_knowledge_base/setup/production-environment/_index.md`

Machine-readable version: `expected.json`.

