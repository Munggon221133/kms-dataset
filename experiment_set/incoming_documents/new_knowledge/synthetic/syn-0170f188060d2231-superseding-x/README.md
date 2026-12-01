# Incoming document `syn-0170f188060d2231-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The --image-gc-high-threshold flag is related to --eviction-hard or --eviction-soft, which let existing eviction signals trigger image garbage collection.
- Value in the knowledge base: `--eviction-hard or --eviction-soft`
- Value in this document: `--eviction-image-gc-signal`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/cluster-administration/synthetic-0170f188060d2231-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/cluster-administration/kubelet-garbage-collection.md`
     - section "deprecation", block t3  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#deprecation#t3`)
   - `existing_knowledge_base/tasks/administer-cluster/out-of-resource.md`
     - section "deprecation of existing feature flags to reclaim disk", block t3  (`content/en/docs/tasks/administer-cluster/out-of-resource.md#deprecation-of-existing-feature-flags-to-reclaim-disk#t3`)
3. `existing_knowledge_base/concepts/cluster-administration/synthetic-0170f188060d2231-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

