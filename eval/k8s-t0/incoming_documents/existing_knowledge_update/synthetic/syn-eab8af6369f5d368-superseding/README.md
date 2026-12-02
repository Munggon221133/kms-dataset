# Incoming document `syn-eab8af6369f5d368-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The docs' example Deployment is updated to use the nginx image version 1.16.1.
- Value in the knowledge base: `nginx:1.16.1`
- Value in this document: `nginx:1.18.0`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/workloads/controllers/deployment.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/cluster-administration/manage-deployment.md`
     - section "updating your application without a service outage", block p9  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#updating-your-application-without-a-service-outage#p9`)
   - `datasets/k8s-t0/docs/tasks/run-application/run-stateless-application-deployment.md`
     - section "updating the deployment", block p1  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#updating-the-deployment#p1`)
3. `datasets/k8s-t0/docs/concepts/workloads/controllers/deployment.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

