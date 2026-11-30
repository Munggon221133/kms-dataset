# Incoming document `syn-29b3864b367c0231-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The example nginx Deployment uses image version 1.14.2.
- Value in the knowledge base: `1.14.2`
- New information it adds: Shows how to read a Deployment's image via JSONPath, compare with running Pods, use image digests, set image, and image pull policy.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/run-application/synthetic-29b3864b367c0231-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "updating your application without a service outage", block p3  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#updating-your-application-without-a-service-outage#p3`) in `existing_knowledge_base/concepts/cluster-administration/manage-deployment.md`
   - section "creating a deployment", block l4  (`content/en/docs/concepts/workloads/controllers/deployment.md#creating-a-deployment#l4`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "creating and exploring an nginx deployment", block l3  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#creating-and-exploring-an-nginx-deployment#l3`) in `existing_knowledge_base/tasks/run-application/run-stateless-application-deployment.md`
   - section "creating and exploring an nginx deployment", block p1  (`content/en/docs/tasks/run-application/run-stateless-application-deployment.md#creating-and-exploring-an-nginx-deployment#p1`) in `existing_knowledge_base/tasks/run-application/run-stateless-application-deployment.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

