# Incoming document `syn-d8b4b80b5b96e32e-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: EndpointSlice conditions are ready, serving, and terminating.
- Value in the knowledge base: `ready, serving, and terminating`
- Value in this document: `ready and reachable`
- It is a new page. Suggested location: `existing_knowledge_base/setup/release/synthetic-d8b4b80b5b96e32e-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > conditions", block p1  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions#p1`)
   - `existing_knowledge_base/setup/release/notes.md`
     - section "v1200 beta2 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200-beta2/changes-by-kind/api-change#l1`)
     - section "v1200 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200/changes-by-kind/api-change#l1`)
   - `existing_knowledge_base/tasks/administer-cluster/enabling-endpointslices.md`
     - section "api fields", block l2  (`content/en/docs/tasks/administer-cluster/enabling-endpointslices.md#api-fields#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

