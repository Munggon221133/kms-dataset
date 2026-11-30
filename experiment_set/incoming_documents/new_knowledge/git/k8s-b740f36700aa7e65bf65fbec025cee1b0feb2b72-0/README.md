# Incoming document `k8s-b740f36700aa7e65bf65fbec025cee1b0feb2b72-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `fb22e86f29e4`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha fb22e86f29e4317a4315eef38463b776d3f400de`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/static-pods.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-05-26 ("Add Static Pods concept page").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
     - section "static pods"  (`content/en/docs/concepts/workloads/pods/_index.md#static-pods`)
     - section "static pods", block p3  (`content/en/docs/concepts/workloads/pods/_index.md#static-pods#p3`)
     - section "static pods", block p4  (`content/en/docs/concepts/workloads/pods/_index.md#static-pods#p4`)
   - `existing_knowledge_base/tasks/configure-pod-container/static-pod.md`
     - section "intro"  (`content/en/docs/tasks/configure-pod-container/static-pod.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/configure-pod-container/static-pod.md#_intro#p1`)
     - section "whats next"  (`content/en/docs/tasks/configure-pod-container/static-pod.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/configure-pod-container/static-pod.md#whats-next#l1`)
     - section "intro", block p2  (`content/en/docs/tasks/configure-pod-container/static-pod.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/tasks/configure-pod-container/static-pod.md#_intro#p3`)
     - section "intro", block p4  (`content/en/docs/tasks/configure-pod-container/static-pod.md#_intro#p4`)
     - section "intro", block p5  (`content/en/docs/tasks/configure-pod-container/static-pod.md#_intro#p5`)
     - section "intro", block p6  (`content/en/docs/tasks/configure-pod-container/static-pod.md#_intro#p6`)

Machine-readable version: `expected.json`.

