# Incoming document `syn-eab8af6369f5d368-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The docs' example Deployment is updated to use the nginx image version 1.16.1.
- Value in the knowledge base: `nginx:1.16.1`
- New information it adds: How to verify and troubleshoot Deployment rollouts: kubectl rollout status with timeouts, minReadySeconds with maxSurge pacing, diagnosing stuck rollouts and inspecting a specific revision.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-eab8af6369f5d368-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "updating your application without a service outage", block p9  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#updating-your-application-without-a-service-outage#p9`) in `existing_knowledge_base/concepts/cluster-administration/manage-deployment.md`
   - section "pausing and resuming a deployment", block l2  (`content/en/docs/concepts/workloads/controllers/deployment.md#pausing-and-resuming-a-deployment#l2`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "rolling back a deployment > checking rollout history of a deployment", block l2  (`content/en/docs/concepts/workloads/controllers/deployment.md#rolling-back-a-deployment/checking-rollout-history-of-a-deployment#l2`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "rolling back a deployment > rolling back to a previous revision", block l2  (`content/en/docs/concepts/workloads/controllers/deployment.md#rolling-back-a-deployment/rolling-back-to-a-previous-revision#l2`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "updating a deployment", block l3  (`content/en/docs/concepts/workloads/controllers/deployment.md#updating-a-deployment#l3`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "updating a deployment", block l5  (`content/en/docs/concepts/workloads/controllers/deployment.md#updating-a-deployment#l5`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "updating the deployment", block p1  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#updating-the-deployment#p1`) in `existing_knowledge_base/tasks/run-application/run-stateless-application-deployment.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

