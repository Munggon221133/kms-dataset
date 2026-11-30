# Incoming document `syn-c3f718334a8bdbd2-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The serving condition tracks the readiness of endpoints regardless of their terminating state.
- Value in the knowledge base: `regardless of their terminating state`
- Value in this document: `only when they are not terminating (serving is identical to ready)`
- It is a new page. Suggested location: `existing_knowledge_base/setup/release/synthetic-c3f718334a8bdbd2-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > conditions > serving", block p2  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions/serving#p2`)
   - `existing_knowledge_base/setup/release/notes.md`
     - section "v1200 beta2 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200-beta2/changes-by-kind/api-change#l1`)
     - section "v1200 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200/changes-by-kind/api-change#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

