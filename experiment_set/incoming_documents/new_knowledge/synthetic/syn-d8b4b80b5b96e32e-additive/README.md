# Incoming document `syn-d8b4b80b5b96e32e-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: EndpointSlice conditions are ready, serving, and terminating.
- Value in the knowledge base: `ready, serving, and terminating`
- New information it adds: Shows kubectl and jq commands to inspect EndpointSlice endpoint conditions, how to treat unset conditions, and how to observe them during a rollout.
- It is a new page. Suggested location: `existing_knowledge_base/setup/release/synthetic-d8b4b80b5b96e32e-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "endpointslice resources > conditions", block p1  (`content/en/docs/concepts/services-networking/endpoint-slices.md#endpointslice-resources/conditions#p1`) in `existing_knowledge_base/concepts/services-networking/endpoint-slices.md`
   - section "v1200 beta2 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200-beta2/changes-by-kind/api-change#l1`) in `existing_knowledge_base/setup/release/notes.md`
   - section "v1200 > changes by kind > api change", block l1  (`content/en/docs/setup/release/notes.md#v1200/changes-by-kind/api-change#l1`) in `existing_knowledge_base/setup/release/notes.md`
   - section "api fields", block l2  (`content/en/docs/tasks/administer-cluster/enabling-endpointslices.md#api-fields#l2`) in `existing_knowledge_base/tasks/administer-cluster/enabling-endpointslices.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

