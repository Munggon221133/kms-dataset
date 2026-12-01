# Incoming document `syn-0170f188060d2231-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The --image-gc-high-threshold flag is related to --eviction-hard or --eviction-soft, which let existing eviction signals trigger image garbage collection.
- Value in the knowledge base: `--eviction-hard or --eviction-soft`
- Value in this document: `--image-gc-trigger-signal`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/kubelet-garbage-collection.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/administer-cluster/out-of-resource.md`
     - section "deprecation of existing feature flags to reclaim disk", block t3  (`content/en/docs/tasks/administer-cluster/out-of-resource.md#deprecation-of-existing-feature-flags-to-reclaim-disk#t3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

