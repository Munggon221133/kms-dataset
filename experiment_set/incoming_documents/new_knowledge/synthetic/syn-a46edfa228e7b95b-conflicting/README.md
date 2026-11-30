# Incoming document `syn-a46edfa228e7b95b-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: restartPolicy for these workload pod templates must be Always.
- Value in the knowledge base: `Always`
- Value in this document: `OnFailure`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-a46edfa228e7b95b-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (4)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section "writing a daemonset spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/pod-template#p4`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "writing a deployment spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/pod-template#p4`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "writing a replicaset manifest > pod template", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-template#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-template#p4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

