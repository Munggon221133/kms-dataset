# Incoming document `syn-c3f718334a8bdbd2-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The serving condition tracks the readiness of endpoints regardless of their terminating state.
- Value in the knowledge base: `regardless of their terminating state`
- Value in this document: `only while they are not terminating (identical to ready)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/release/notes.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
     - section "endpointslice resources > conditions > serving", block p2  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions/serving#p2`)
3. `existing_knowledge_base/setup/release/notes.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

