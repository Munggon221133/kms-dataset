# Incoming document `k8s-ea4444a8498bab841af7ea1dd56ffb35a9247d32-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `23b054d2e1d2`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 23b054d2e1d25cd4b154580dcb964bf8ffc73182`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/linux-kernel-security-constraints.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-04-30 ("Add new page for kernel-level constraints").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
     - section "privileged mode for containers"  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers`)
     - section "privileged mode for containers", block p1  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers#p1`)
     - section "privileged mode for containers", block p2  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers#p2`)
     - section "privileged mode for containers > linux privileged containers"  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers/linux-privileged-containers`)
     - section "privileged mode for containers > linux privileged containers", block p1  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers/linux-privileged-containers#p1`)
     - section "privileged mode for containers > windows privileged containers"  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers/windows-privileged-containers`)
     - section "privileged mode for containers > windows privileged containers", block p1  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers/windows-privileged-containers#p1`)
     - section "privileged mode for containers > windows privileged containers", block p2  (`content/en/docs/concepts/workloads/pods/_index.md#privileged-mode-for-containers/windows-privileged-containers#p2`)
     - section ""  (`content/en/docs/concepts/workloads/pods/_index.md`)
   - `existing_knowledge_base/tutorials/security/apparmor.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tutorials/security/apparmor.md#_intro`)
     - section "intro", block p2  (`content/en/docs/tutorials/security/apparmor.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/tutorials/security/apparmor.md#_intro#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

