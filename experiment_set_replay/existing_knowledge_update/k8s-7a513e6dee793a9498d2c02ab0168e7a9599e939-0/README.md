# Incoming document `k8s-7a513e6dee793a9498d2c02ab0168e7a9599e939-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `152082f1db79`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 152082f1db79b7141903e5cee25bc96c51b8b29d`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/overview.md` after a documentation change made on 2021-11-12 ("Fix broken anchor link of #type-nodeport in service.md (#30388)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (5):**
   - `existing_knowledge_base/concepts/services-networking/ingress.md`
     - section "what is ingress"  (`content/en/docs/concepts/services-networking/ingress.md#what-is-ingress`)
     - section "what is ingress", block p4  (`content/en/docs/concepts/services-networking/ingress.md#what-is-ingress#p4`)
   - `existing_knowledge_base/concepts/services-networking/service.md`
     - section "publishing services servicetypes > type nodeport"  (`content/en/docs/concepts/services-networking/service.md#publishing-services-servicetypes/type-nodeport`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md`
     - section "hostport services do not work"  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#hostport-services-do-not-work`)
     - section "hostport services do not work", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#hostport-services-do-not-work#p4`)
   - `existing_knowledge_base/tasks/access-application-cluster/connecting-frontend-backend.md`
     - section "before you begin"  (`content/en/docs/tasks/access-application-cluster/connecting-frontend-backend.md#before-you-begin`)
     - section "before you begin", block p2  (`content/en/docs/tasks/access-application-cluster/connecting-frontend-backend.md#before-you-begin#p2`)
   - `existing_knowledge_base/tutorials/services/source-ip.md`
     - section "source ip for services with typenodeport"  (`content/en/docs/tutorials/services/source-ip.md#source-ip-for-services-with-typenodeport`)
     - section "source ip for services with typenodeport", block p1  (`content/en/docs/tutorials/services/source-ip.md#source-ip-for-services-with-typenodeport#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

