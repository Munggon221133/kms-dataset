# Incoming document `syn-c3f718334a8bdbd2-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The serving condition tracks the readiness of endpoints regardless of their terminating state.
- Value in the knowledge base: `regardless of their terminating state`
- Value in this document: `only while they are not terminating (identical to ready)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/release/synthetic-c3f718334a8bdbd2-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > conditions > serving", block p2  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions/serving#p2`)
   - `existing_knowledge_base/setup/release/notes.md`
     - section "v1200 beta2 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200-beta2/changes-by-kind/api-change#l1`)
     - section "v1200 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200/changes-by-kind/api-change#l1`)
3. `existing_knowledge_base/setup/release/synthetic-c3f718334a8bdbd2-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

