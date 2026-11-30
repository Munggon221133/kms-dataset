# Incoming document `syn-80670dcf70b20000-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The Service address family defaults to that of the first service cluster IP range configured via --service-cluster-ip-range on kube-controller-manager.
- Value in the knowledge base: `--service-cluster-ip-range`
- Value in this document: `--service-cidr-ranges`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/network/synthetic-80670dcf70b20000-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/services-networking/dual-stack.md`
     - section "services", block p2  (`content/en/docs/concepts/services-networking/dual-stack.md#services#p2`)
     - section "services > dual stack service configuration scenarios > dual stack defaults on existing services", block l7  (`content/en/docs/concepts/services-networking/dual-stack.md#services/dual-stack-service-configuration-scenarios/dual-stack-defaults-on-existing-services#l7`)
   - `existing_knowledge_base/tasks/network/validate-dual-stack.md`
     - section "validate services", block p11  (`content/en/docs/tasks/network/validate-dual-stack.md#validate-services#p11`)
     - section "validate services", block p5  (`content/en/docs/tasks/network/validate-dual-stack.md#validate-services#p5`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

