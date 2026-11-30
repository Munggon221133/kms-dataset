# Incoming document `k8s-78249f3ec9893165e94ec5dbf3d5344119997728-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `013085cae040`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 013085cae04069422bb032b27dd76ccf38653699`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/review/reviewing-prs.md` after a documentation change made on 2022-06-24 ("Fix links in some pages (2)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (4):**
   - `existing_knowledge_base/contribute/_index.md`
     - section "your first contribution"  (`content/en/docs/contribute/_index.md#your-first-contribution`)
     - section "your first contribution", block l5  (`content/en/docs/contribute/_index.md#your-first-contribution#l5`)
   - `existing_knowledge_base/contribute/advanced.md`
     - section "intro"  (`content/en/docs/contribute/advanced.md#_intro`)
     - section "intro", block p1  (`content/en/docs/contribute/advanced.md#_intro#p1`)
   - `existing_knowledge_base/contribute/participate/_index.md`
     - section "whats next"  (`content/en/docs/contribute/participate/_index.md#whats-next`)
     - section "whats next", block l2  (`content/en/docs/contribute/participate/_index.md#whats-next#l2`)
   - `existing_knowledge_base/contribute/participate/roles-and-responsibilities.md`
     - section "anyone"  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#anyone`)
     - section "anyone", block p4  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#anyone#p4`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/setup/production-environment/container-runtimes.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`

Machine-readable version: `expected.json`.

