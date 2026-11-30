# Incoming document `syn-c6dd24ec836e5b49-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Volumes are modified to be owned by and writable by the GID specified in fsGroup.
- Value in the knowledge base: `fsGroup`
- Value in this document: `ownerGroup`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/configure-pod-container/synthetic-c6dd24ec836e5b49-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/configure-pod-container/security-context.md`
     - section "configure volume permission and ownership change policy for pods", block p2  (`content/en/docs/tasks/configure-pod-container/security-context.md#configure-volume-permission-and-ownership-change-policy-for-pods#p2`)
     - section "discussion", block l2  (`content/en/docs/tasks/configure-pod-container/security-context.md#discussion#l2`)
   - `existing_knowledge_base/tutorials/stateful-application/zookeeper.md`
     - section "ensuring consistent configuration > configuring a non privileged user", block p12  (`content/en/docs/tutorials/stateful-application/zookeeper.md#ensuring-consistent-configuration/configuring-a-non-privileged-user#p12`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

