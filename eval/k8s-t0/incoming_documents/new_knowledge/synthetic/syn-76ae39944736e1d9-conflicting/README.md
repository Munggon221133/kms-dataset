# Incoming document `syn-76ae39944736e1d9-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The EndpointSlice ready condition is never true when a Pod is terminating.
- Value in the knowledge base: `NEVER `true` when a Pod is terminating`
- Value in this document: ``ready` is `true` for a terminating Pod as long as the Pod's Ready condition remains True`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/concepts/services-networking/synthetic-76ae39944736e1d9-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > conditions > ready", block p1  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions/ready#p1`)
     - section "endpointslice resources > conditions > serving", block p3  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions/serving#p3`)
   - `datasets/k8s-t0/docs/setup/release/notes.md`
     - section "v1200 beta2 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200-beta2/changes-by-kind/api-change#l1`)
     - section "v1200 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200/changes-by-kind/api-change#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

