# Incoming document `syn-1d88947996f1a883-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: System components write .log files to the /var/log directory.
- Value in the knowledge base: `/var/log`
- Value in this document: `/var/log/k8s`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/cluster-administration/synthetic-1d88947996f1a883-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/cluster-administration/logging.md`
     - section "logging at the node level > system component logs", block p3  (`content/en/docs/concepts/cluster-administration/logging.md#logging-at-the-node-level/system-component-logs#p3`)
   - `existing_knowledge_base/concepts/cluster-administration/system-logs.md`
     - section "klog > log location", block p3  (`content/en/docs/concepts/cluster-administration/system-logs.md#klog/log-location#p3`)
3. `existing_knowledge_base/concepts/cluster-administration/synthetic-1d88947996f1a883-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

