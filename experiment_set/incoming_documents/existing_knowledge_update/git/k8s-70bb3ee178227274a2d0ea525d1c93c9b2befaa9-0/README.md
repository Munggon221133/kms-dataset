# Incoming document `k8s-70bb3ee178227274a2d0ea525d1c93c9b2befaa9-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b91979ef89d0`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b91979ef89d09c7eba1f87449d00856cb49f1bf6`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-03-25 ("Use cat instead of shell built-in to read checksum").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on macos > install kubectl binary with curl on macos"  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos`)
     - section "install kubectl on macos > install kubectl binary with curl on macos", block l1  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos#l1`)
     - section "optional kubectl configurations and plugins > install kubectl convert plugin"  (`content/en/docs/tasks/tools/install-kubectl-macos.md#optional-kubectl-configurations-and-plugins/install-kubectl-convert-plugin`)
     - section "optional kubectl configurations and plugins > install kubectl convert plugin", block l2  (`content/en/docs/tasks/tools/install-kubectl-macos.md#optional-kubectl-configurations-and-plugins/install-kubectl-convert-plugin#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

