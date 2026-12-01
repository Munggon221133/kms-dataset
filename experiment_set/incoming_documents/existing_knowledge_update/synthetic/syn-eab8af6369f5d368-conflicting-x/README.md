# Incoming document `syn-eab8af6369f5d368-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The docs' example Deployment is updated to use the nginx image version 1.16.1.
- Value in the knowledge base: `nginx:1.16.1`
- Value in this document: `nginx:1.17.3`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/controllers/deployment.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/cluster-administration/manage-deployment.md`
     - section "updating your application without a service outage", block p9  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#updating-your-application-without-a-service-outage#p9`)
   - `existing_knowledge_base/tasks/run-application/run-stateless-application-deployment.md`
     - section "updating the deployment", block p1  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#updating-the-deployment#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

