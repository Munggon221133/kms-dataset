# Incoming document `syn-1d88947996f1a883-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: System components write .log files to the /var/log directory.
- Value in the knowledge base: `/var/log`
- New information it adds: Log rotation with logrotate rules, kubelet containerLogMaxSize/containerLogMaxFiles settings, disk sizing, and rotation checks for node logs.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/synthetic-1d88947996f1a883-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "logging at the node level > system component logs", block p3  (`content/en/docs/concepts/cluster-administration/logging.md#logging-at-the-node-level/system-component-logs#p3`) in `existing_knowledge_base/concepts/cluster-administration/logging.md`
   - section "klog > log location", block p3  (`content/en/docs/concepts/cluster-administration/system-logs.md#klog/log-location#p3`) in `existing_knowledge_base/concepts/cluster-administration/system-logs.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

