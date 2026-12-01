# Incoming document `syn-80670dcf70b20000-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The Service address family defaults to that of the first service cluster IP range configured via --service-cluster-ip-range on kube-controller-manager.
- Value in the knowledge base: `--service-cluster-ip-range`
- Value in this document: `--service-cidr-ranges`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/network/synthetic-80670dcf70b20000-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/dual-stack.md`
     - section "services", block p2  (`content/en/docs/concepts/services-networking/dual-stack.md#services#p2`)
     - section "services > dual stack service configuration scenarios > dual stack defaults on existing services", block l7  (`content/en/docs/concepts/services-networking/dual-stack.md#services/dual-stack-service-configuration-scenarios/dual-stack-defaults-on-existing-services#l7`)
   - `existing_knowledge_base/tasks/network/validate-dual-stack.md`
     - section "validate services", block p11  (`content/en/docs/tasks/network/validate-dual-stack.md#validate-services#p11`)
     - section "validate services", block p5  (`content/en/docs/tasks/network/validate-dual-stack.md#validate-services#p5`)
3. `existing_knowledge_base/tasks/network/synthetic-80670dcf70b20000-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

