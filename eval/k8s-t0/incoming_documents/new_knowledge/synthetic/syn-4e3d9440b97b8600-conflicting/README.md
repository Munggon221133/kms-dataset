# Incoming document `syn-4e3d9440b97b8600-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The well-known zone label is topology.kubernetes.io/zone.
- Value in the knowledge base: `topology.kubernetes.io/zone`
- Value in this document: `topology.kubernetes.io/availability-zone`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/concepts/services-networking/synthetic-4e3d9440b97b8600-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > topology information", block l4  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/topology-information#l4`)
   - `datasets/k8s-t0/docs/concepts/services-networking/service-topology.md`
     - section "constraints", block l1  (`content/en/docs/concepts/services-networking/service-topology.md#constraints#l1`)
   - `datasets/k8s-t0/docs/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > noderestriction", block l3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#l3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

