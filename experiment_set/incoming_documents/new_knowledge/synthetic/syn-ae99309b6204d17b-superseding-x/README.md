# Incoming document `syn-ae99309b6204d17b-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The .spec.template is a pod template.
- Value in the knowledge base: `pod template`
- Value in this document: `reference to a PodTemplate object`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/synthetic-ae99309b6204d17b-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (5)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section "writing a daemonset spec > pod template", block p2  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/pod-template#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "writing a deployment spec > pod template", block p2  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/pod-template#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "writing a job spec > pod template", block p2  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec/pod-template#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "writing a replicaset manifest > pod template", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-template#p1`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec > pod template", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-template#p2`)
3. `existing_knowledge_base/concepts/workloads/synthetic-ae99309b6204d17b-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

