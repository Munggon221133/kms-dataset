# Incoming document `k8s-abc42e009dad354c4128267219471b421e55216a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `42737a1b5178`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 42737a1b517852295f594f5abda9602adc5d14cf`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2022-11-29 ("Modify manually managed  key for apt repositories").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux > install using native package management"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management`)
     - section "install kubectl on linux > install using native package management", block l1  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management#l1`)
     - section "install kubectl on linux > install using native package management"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

