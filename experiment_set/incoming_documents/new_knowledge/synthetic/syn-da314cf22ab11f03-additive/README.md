# Incoming document `syn-da314cf22ab11f03-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: A Kubernetes object config needs apiVersion, kind, and metadata fields.
- Value in the knowledge base: ``apiVersion`, `kind`, and `metadata``
- New information it adds: Shows how to use labels, annotations, selectors and TTL or history-limit cleanup to organize and prune Jobs and CronJobs.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/job/synthetic-da314cf22ab11f03-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "the ingress resource", block p3  (`content/en/docs/concepts/services-networking/ingress.md#the-ingress-resource#p3`) in `existing_knowledge_base/concepts/services-networking/ingress.md`
   - section "the networkpolicy resource", block p5  (`content/en/docs/concepts/services-networking/network-policies.md#the-networkpolicy-resource#p5`) in `existing_knowledge_base/concepts/services-networking/network-policies.md`
   - section "writing a daemonset spec > required fields", block p1  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/required-fields#p1`) in `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
   - section "writing a job spec", block p1  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec#p1`) in `existing_knowledge_base/concepts/workloads/controllers/job.md`
   - section "writing a replicaset manifest", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest#p1`) in `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
   - section "writing a replicationcontroller spec", block p1  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec#p1`) in `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
   - section "specifying a structural schema", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema#p1`) in `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
   - section "writing a cron job spec", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec#p1`) in `existing_knowledge_base/tasks/job/automated-tasks-with-cron-jobs.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

