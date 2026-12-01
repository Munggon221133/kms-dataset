# Incoming document `syn-65dac7ef9f785675-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: If .spec.replicas is not specified, it defaults to 1.
- Value in the knowledge base: `1`
- Value in this document: `3`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/synthetic-65dac7ef9f785675-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "writing a replicaset manifest > replicas", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/replicas#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec > multiple replicas", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/multiple-replicas#p2`)
3. `existing_knowledge_base/concepts/workloads/synthetic-65dac7ef9f785675-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

