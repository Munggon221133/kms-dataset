# Incoming document `syn-a46edfa228e7b95b-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: restartPolicy for these workload pod templates must be Always.
- Value in the knowledge base: `Always`
- Value in this document: `OnFailure`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/synthetic-a46edfa228e7b95b-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (4)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section "writing a daemonset spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/pod-template#p4`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "writing a deployment spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/pod-template#p4`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "writing a replicaset manifest > pod template", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-template#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-template#p4`)
3. `existing_knowledge_base/concepts/workloads/synthetic-a46edfa228e7b95b-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

