# Incoming document `k8s-56ad41b06e4bba986eb215b5f6774de63c880243-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `68c37659a38f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 68c37659a38ff89df8fe1fdb327ab59090c2fa46`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/node.md` after a documentation change made on 2026-05-15 ("Add documentation for ServiceAccountNodeAudienceRestriction feature").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/security/service-accounts.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "how to use service accounts > assign a serviceaccount to a pod > manually retrieve serviceaccount credentials"  (`content/en/docs/concepts/security/service-accounts.md#how-to-use-service-accounts/assign-a-serviceaccount-to-a-pod/manually-retrieve-serviceaccount-credentials`)
     - section "how to use service accounts > assign a serviceaccount to a pod"  (`content/en/docs/concepts/security/service-accounts.md#how-to-use-service-accounts/assign-a-serviceaccount-to-a-pod`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > noderestriction"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction`)
     - section "what does each admission controller do > noderestriction"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction`)
   - `existing_knowledge_base/tasks/administer-cluster/kubelet-credential-provider.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "configuring the kubelet > configure a kubelet credential provider"  (`content/en/docs/tasks/administer-cluster/kubelet-credential-provider.md#configuring-the-kubelet/configure-a-kubelet-credential-provider`)
     - section "configuring the kubelet > configure a kubelet credential provider", block l7  (`content/en/docs/tasks/administer-cluster/kubelet-credential-provider.md#configuring-the-kubelet/configure-a-kubelet-credential-provider#l7`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

