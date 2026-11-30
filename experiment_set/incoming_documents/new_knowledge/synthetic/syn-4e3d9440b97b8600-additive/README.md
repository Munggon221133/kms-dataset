# Incoming document `syn-4e3d9440b97b8600-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The well-known zone label is topology.kubernetes.io/zone.
- Value in the knowledge base: `topology.kubernetes.io/zone`
- New information it adds: Shows how to verify node zone/region labels, count endpoints per zone, spread replicas with topologySpreadConstraints, and plan for uneven per-zone capacity.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/services-networking/synthetic-4e3d9440b97b8600-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "endpointslice resources > topology information", block l4  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/topology-information#l4`) in `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
   - section "constraints", block l1  (`content/en/docs/concepts/services-networking/service-topology.md#constraints#l1`) in `existing_knowledge_base/concepts/services-networking/service-topology.md`
   - section "what does each admission controller do > noderestriction", block l3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#l3`) in `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

