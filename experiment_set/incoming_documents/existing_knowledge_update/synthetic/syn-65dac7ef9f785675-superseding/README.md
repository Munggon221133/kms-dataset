# Incoming document `syn-65dac7ef9f785675-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: If .spec.replicas is not specified, it defaults to 1.
- Value in the knowledge base: `1`
- Value in this document: `3`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec > multiple replicas", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/multiple-replicas#p2`)
3. `existing_knowledge_base/concepts/workloads/controllers/replicaset.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

