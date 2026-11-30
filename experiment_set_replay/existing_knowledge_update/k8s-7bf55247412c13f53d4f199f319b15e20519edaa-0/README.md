# Incoming document `k8s-7bf55247412c13f53d4f199f319b15e20519edaa-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f214c4802b0e`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f214c4802b0e8902f8be67614996b73dbc74814c`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/service-accounts.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-11-21 ("Improve documentation for kubernetes.io/enforce-mountable-secrets").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (4):**
   - `existing_knowledge_base/concepts/configuration/secret.md`
     - section "information security for secrets"  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets`)
     - section "information security for secrets"  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets`)
   - `existing_knowledge_base/concepts/security/secrets-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "cluster administrators > configure least privilege access to secrets"  (`content/en/docs/concepts/security/secrets-good-practices.md#cluster-administrators/configure-least-privilege-access-to-secrets`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > serviceaccount"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/serviceaccount`)
     - section "what does each admission controller do > serviceaccount"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/serviceaccount`)
   - `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "labels annotations and taints used on api objects > kubernetesioenforce mountable secrets"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/kubernetesioenforce-mountable-secrets`)
     - section "labels annotations and taints used on api objects > kubernetesioenforce mountable secrets", block p4  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/kubernetesioenforce-mountable-secrets#p4`)
     - section "labels annotations and taints used on api objects > kubernetesioenforce mountable secrets"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/kubernetesioenforce-mountable-secrets`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

