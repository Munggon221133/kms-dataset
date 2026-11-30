# Incoming document `k8s-4585cc1886daa0233082072597758b1d2b763210-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `35356d09e67f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 35356d09e67fbc0d0820f1b9498bc39670e9bd09`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/node/seccomp.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-10-08 ("Add dedicated seccomp node reference").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/security/linux-kernel-security-constraints.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "security features in the linux kernel > seccomp"  (`content/en/docs/concepts/security/linux-kernel-security-constraints.md#security-features-in-the-linux-kernel/seccomp`)
     - section "security features in the linux kernel > seccomp", block p4  (`content/en/docs/concepts/security/linux-kernel-security-constraints.md#security-features-in-the-linux-kernel/seccomp#p4`)
     - section "whats next"  (`content/en/docs/concepts/security/linux-kernel-security-constraints.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/security/linux-kernel-security-constraints.md#whats-next#l1`)
   - `existing_knowledge_base/reference/node/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/_index.md#_intro`)
     - section "intro", block l2  (`content/en/docs/reference/node/_index.md#_intro#l2`)
   - `existing_knowledge_base/tasks/administer-cluster/securing-a-cluster.md`
     - section "whats next"  (`content/en/docs/tasks/administer-cluster/securing-a-cluster.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/administer-cluster/securing-a-cluster.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

