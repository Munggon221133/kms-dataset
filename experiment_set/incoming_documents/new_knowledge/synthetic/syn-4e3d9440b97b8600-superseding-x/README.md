# Incoming document `syn-4e3d9440b97b8600-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The well-known zone label is topology.kubernetes.io/zone.
- Value in the knowledge base: `topology.kubernetes.io/zone`
- Value in this document: `topology.kubernetes.io/availability-zone`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/services-networking/synthetic-4e3d9440b97b8600-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > topology information", block l4  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/topology-information#l4`)
   - `existing_knowledge_base/concepts/services-networking/service-topology.md`
     - section "constraints", block l1  (`content/en/docs/concepts/services-networking/service-topology.md#constraints#l1`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > noderestriction", block l3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#l3`)
3. `existing_knowledge_base/concepts/services-networking/synthetic-4e3d9440b97b8600-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

