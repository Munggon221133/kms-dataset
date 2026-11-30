# Incoming document `syn-0b751a7b88ef7c29-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The kubelet reserves resources via the --system-reserved and --kube-reserved options.
- Value in the knowledge base: `--system-reserved`
- Value in this document: `--reserved-resources`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/policy/synthetic-0b751a7b88ef7c29-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/policy/pid-limiting.md`
     - section "node pid limits", block p1  (`content/en/docs/concepts/policy/pid-limiting.md#node-pid-limits#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
     - section "cpu management policies > static policy", block p4  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p4`)
   - `existing_knowledge_base/tasks/administer-cluster/reserve-compute-resources.md`
     - section "node allocatable > explicitly reserved cpu list", block p3  (`content/en/docs/tasks/administer-cluster/reserve-compute-resources.md#node-allocatable/explicitly-reserved-cpu-list#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

