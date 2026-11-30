# Incoming document `k8s-ef9c8cc5a5b47f0f888a7093f0715fc5402aa57c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `45bb45158ac3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 45bb45158ac3bd7af4c4e186e43c591da41ba7da`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/api-server-bypass-risks.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-01-28 ("Strengthen and clarify warnings around the kubelet API nodes/proxy permission").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/security/rbac-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "kubernetes rbac   privilege escalation risks > access to proxy subresource of nodes"  (`content/en/docs/concepts/security/rbac-good-practices.md#kubernetes-rbac---privilege-escalation-risks/access-to-proxy-subresource-of-nodes`)
     - section "kubernetes rbac   privilege escalation risks > access to proxy subresource of nodes", block p1  (`content/en/docs/concepts/security/rbac-good-practices.md#kubernetes-rbac---privilege-escalation-risks/access-to-proxy-subresource-of-nodes#p1`)
     - section "kubernetes rbac   privilege escalation risks > access to proxy subresource of nodes"  (`content/en/docs/concepts/security/rbac-good-practices.md#kubernetes-rbac---privilege-escalation-risks/access-to-proxy-subresource-of-nodes`)
4. **Uncertain** — reviewers disagreed; do not count either way (1):
   - `existing_knowledge_base/reference/access-authn-authz/kubelet-authn-authz.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

