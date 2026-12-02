# Incoming document `syn-1d88947996f1a883-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: System components write .log files to the /var/log directory.
- Value in the knowledge base: `/var/log`
- Value in this document: `/var/lib/kubernetes/logs`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/concepts/cluster-administration/synthetic-1d88947996f1a883-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/cluster-administration/logging.md`
     - section "logging at the node level > system component logs", block p3  (`content/en/docs/concepts/cluster-administration/logging.md#logging-at-the-node-level/system-component-logs#p3`)
   - `datasets/k8s-t0/docs/concepts/cluster-administration/system-logs.md`
     - section "klog > log location", block p3  (`content/en/docs/concepts/cluster-administration/system-logs.md#klog/log-location#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

