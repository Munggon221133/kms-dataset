# Incoming document `syn-0170f188060d2231-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The --image-gc-high-threshold flag is related to --eviction-hard or --eviction-soft, which let existing eviction signals trigger image garbage collection.
- Value in the knowledge base: `--eviction-hard or --eviction-soft`
- New information it adds: Gives guidance on sizing the high and low image GC thresholds per node type, a kubelet configuration file example, how to observe GC in logs and crictl, and caveats; it restates the eviction relationship unchanged.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/synthetic-0170f188060d2231-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "deprecation", block t3  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#deprecation#t3`) in `existing_knowledge_base/concepts/cluster-administration/kubelet-garbage-collection.md`
   - section "deprecation of existing feature flags to reclaim disk", block t3  (`content/en/docs/tasks/administer-cluster/out-of-resource.md#deprecation-of-existing-feature-flags-to-reclaim-disk#t3`) in `existing_knowledge_base/tasks/administer-cluster/out-of-resource.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

