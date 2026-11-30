# Incoming document `syn-a46edfa228e7b95b-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: restartPolicy for these workload pod templates must be Always.
- Value in the knowledge base: `Always`
- New information it adds: Describes the kubelet's exponential restart back-off (10s doubling to a 5 minute cap, reset after 10 minutes) and how to observe restarts with kubectl.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-a46edfa228e7b95b-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "writing a daemonset spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/pod-template#p4`) in `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
   - section "writing a deployment spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/pod-template#p4`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "writing a replicaset manifest > pod template", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-template#p2`) in `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
   - section "writing a replicationcontroller spec > pod template", block p4  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-template#p4`) in `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

