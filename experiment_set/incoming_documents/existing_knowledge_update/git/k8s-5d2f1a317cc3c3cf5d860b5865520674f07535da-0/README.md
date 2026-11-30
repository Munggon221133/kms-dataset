# Incoming document `k8s-5d2f1a317cc3c3cf5d860b5865520674f07535da-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `bf40d496c190`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha bf40d496c190158bcf15d078c3f0e86881bcdf7a`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/configure-gmsa.md` after a documentation change made on 2021-05-19 ("Added Windows Containerd GMSA Updates").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/setup/production-environment/windows/intro-windows-in-kubernetes.md`
     - section "supported functionality and limitations > supported functionality > container runtime > cri containerd"  (`content/en/docs/setup/production-environment/windows/intro-windows-in-kubernetes.md#supported-functionality-and-limitations/supported-functionality/container-runtime/cri-containerd`)
     - section "supported functionality and limitations > supported functionality > container runtime > cri containerd", block p4  (`content/en/docs/setup/production-environment/windows/intro-windows-in-kubernetes.md#supported-functionality-and-limitations/supported-functionality/container-runtime/cri-containerd#p4`)

Machine-readable version: `expected.json`.

