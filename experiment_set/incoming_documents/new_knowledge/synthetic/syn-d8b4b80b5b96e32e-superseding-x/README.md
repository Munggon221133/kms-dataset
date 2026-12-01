# Incoming document `syn-d8b4b80b5b96e32e-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: EndpointSlice conditions are ready, serving, and terminating.
- Value in the knowledge base: `ready, serving, and terminating`
- Value in this document: `ready, serving, and draining`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/release/synthetic-d8b4b80b5b96e32e-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > conditions", block p1  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions#p1`)
   - `existing_knowledge_base/setup/release/notes.md`
     - section "v1200 beta2 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200-beta2/changes-by-kind/api-change#l1`)
     - section "v1200 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200/changes-by-kind/api-change#l1`)
   - `existing_knowledge_base/tasks/administer-cluster/enabling-endpointslices.md`
     - section "api fields", block l2  (`content/en/docs/tasks/administer-cluster/enabling-endpointslices.md#api-fields#l2`)
3. `existing_knowledge_base/setup/release/synthetic-d8b4b80b5b96e32e-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

