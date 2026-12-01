# Incoming document `syn-29b3864b367c0231-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The example nginx Deployment uses image version 1.14.2.
- Value in the knowledge base: `1.14.2`
- Value in this document: `1.15.4`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/run-application/synthetic-29b3864b367c0231-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/cluster-administration/manage-deployment.md`
     - section "updating your application without a service outage", block p3  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#updating-your-application-without-a-service-outage#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "creating a deployment", block l4  (`content/en/docs/concepts/workloads/controllers/deployment.md#creating-a-deployment#l4`)
   - `existing_knowledge_base/tasks/run-application/run-stateless-application-deployment.md`
     - section "creating and exploring an nginx deployment", block l3  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#creating-and-exploring-an-nginx-deployment#l3`)
     - section "creating and exploring an nginx deployment", block p1  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#creating-and-exploring-an-nginx-deployment#p1`)
3. `existing_knowledge_base/tasks/run-application/synthetic-29b3864b367c0231-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

