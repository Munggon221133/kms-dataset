# Incoming document `syn-0b751a7b88ef7c29-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The kubelet reserves resources via the --system-reserved and --kube-reserved options.
- Value in the knowledge base: `--system-reserved`
- New information it adds: How reservations and hard eviction thresholds combine to produce allocatable resources, with a worked example and cgroup enforcement via enforceNodeAllocatable.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/policy/synthetic-0b751a7b88ef7c29-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "node pid limits", block p1  (`content/en/docs/concepts/policy/pid-limiting.md#node-pid-limits#p1`) in `existing_knowledge_base/concepts/policy/pid-limiting.md`
   - section "cpu management policies > static policy", block p4  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p4`) in `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
   - section "node allocatable > explicitly reserved cpu list", block p3  (`content/en/docs/tasks/administer-cluster/reserve-compute-resources.md#node-allocatable/explicitly-reserved-cpu-list#p3`) in `existing_knowledge_base/tasks/administer-cluster/reserve-compute-resources.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

