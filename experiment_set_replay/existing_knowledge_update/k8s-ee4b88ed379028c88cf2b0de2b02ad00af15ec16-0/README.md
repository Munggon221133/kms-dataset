# Incoming document `k8s-ee4b88ed379028c88cf2b0de2b02ad00af15ec16-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `88ce915e08fc`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 88ce915e08fcc7ea8645485cb0055b32e7a7303e`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/enforce-standards-admission-controller.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-02-14 ("Update documentation for PodSecurityPolicy removal").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/security/pod-security-admission.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "whats next"  (`content/en/docs/concepts/security/pod-security-admission.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/security/pod-security-admission.md#whats-next#l1`)
     - section "whats next"  (`content/en/docs/concepts/security/pod-security-admission.md#whats-next`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > podsecurity"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecurity`)
     - section "what does each admission controller do > podsecurity", block p2  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecurity#p2`)
     - section "what does each admission controller do > podsecurity", block p3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecurity#p3`)
     - section "what does each admission controller do > podsecuritypolicy"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecuritypolicy`)
     - section "what does each admission controller do > podsecuritypolicy", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecuritypolicy#p1`)
     - section "what does each admission controller do > podsecuritypolicy", block p2  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecuritypolicy#p2`)
     - section "what does each admission controller do > podsecuritypolicy", block p3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecuritypolicy#p3`)
     - section "what does each admission controller do > podsecurity"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podsecurity`)
   - `existing_knowledge_base/tasks/configure-pod-container/enforce-standards-namespace-labels.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/tasks/configure-pod-container/enforce-standards-namespace-labels.md#before-you-begin`)
     - section "before you begin", block l2  (`content/en/docs/tasks/configure-pod-container/enforce-standards-namespace-labels.md#before-you-begin#l2`)
     - section "before you begin"  (`content/en/docs/tasks/configure-pod-container/enforce-standards-namespace-labels.md#before-you-begin`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

