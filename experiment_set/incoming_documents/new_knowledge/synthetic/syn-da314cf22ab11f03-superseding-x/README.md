# Incoming document `syn-da314cf22ab11f03-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A Kubernetes object config needs apiVersion, kind, and metadata fields.
- Value in the knowledge base: ``apiVersion`, `kind`, and `metadata``
- Value in this document: ``apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/job/synthetic-da314cf22ab11f03-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (8)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/ingress.md`
     - section "the ingress resource", block p3  (`content/en/docs/concepts/services-networking/ingress.md#the-ingress-resource#p3`)
   - `existing_knowledge_base/concepts/services-networking/network-policies.md`
     - section "the networkpolicy resource", block p5  (`content/en/docs/concepts/services-networking/network-policies.md#the-networkpolicy-resource#p5`)
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section "writing a daemonset spec > required fields", block p1  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/required-fields#p1`)
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "writing a job spec", block p1  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec#p1`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "writing a replicaset manifest", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest#p1`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec", block p1  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec#p1`)
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
     - section "specifying a structural schema", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema#p1`)
   - `existing_knowledge_base/tasks/job/automated-tasks-with-cron-jobs.md`
     - section "writing a cron job spec", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec#p1`)
3. `existing_knowledge_base/tasks/job/synthetic-da314cf22ab11f03-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

