# Incoming document `k8s-19b327c3df2dac17d222b084e3484b176d981b6a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c870be11cb1f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c870be11cb1fa8cf4f37ad3bc75abed769b3d0dd`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-01-17 ("Add instructions for enabling fish auto-completions for kubectl").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "optional kubectl configurations and plugins > enable shell autocompletion"  (`content/en/docs/tasks/tools/install-kubectl-macos.md#optional-kubectl-configurations-and-plugins/enable-shell-autocompletion`)
     - section "optional kubectl configurations and plugins > enable shell autocompletion", block p2  (`content/en/docs/tasks/tools/install-kubectl-macos.md#optional-kubectl-configurations-and-plugins/enable-shell-autocompletion#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

