# Incoming document `syn-eab8af6369f5d368-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The docs' example Deployment is updated to use the nginx image version 1.16.1.
- Value in the knowledge base: `nginx:1.16.1`
- Value in this document: `nginx:1.18.0`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/synthetic-eab8af6369f5d368-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/cluster-administration/manage-deployment.md`
     - section "updating your application without a service outage", block p9  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#updating-your-application-without-a-service-outage#p9`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "pausing and resuming a deployment", block l2  (`content/en/docs/concepts/workloads/controllers/deployment.md#pausing-and-resuming-a-deployment#l2`)
     - section "rolling back a deployment > checking rollout history of a deployment", block l2  (`content/en/docs/concepts/workloads/controllers/deployment.md#rolling-back-a-deployment/checking-rollout-history-of-a-deployment#l2`)
     - section "rolling back a deployment > rolling back to a previous revision", block l2  (`content/en/docs/concepts/workloads/controllers/deployment.md#rolling-back-a-deployment/rolling-back-to-a-previous-revision#l2`)
     - section "updating a deployment", block l3  (`content/en/docs/concepts/workloads/controllers/deployment.md#updating-a-deployment#l3`)
     - section "updating a deployment", block l5  (`content/en/docs/concepts/workloads/controllers/deployment.md#updating-a-deployment#l5`)
   - `existing_knowledge_base/tasks/run-application/run-stateless-application-deployment.md`
     - section "updating the deployment", block p1  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#updating-the-deployment#p1`)
3. `existing_knowledge_base/concepts/workloads/synthetic-eab8af6369f5d368-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

