# Incoming document `syn-c6dd24ec836e5b49-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Volumes are modified to be owned by and writable by the GID specified in fsGroup.
- Value in the knowledge base: `fsGroup`
- New information it adds: Explains the setgid bit behavior for fsGroup volumes, which volume types do not support ownership management, and workarounds such as init containers and supplementalGroups.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/configure-pod-container/synthetic-c6dd24ec836e5b49-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "configure volume permission and ownership change policy for pods", block p2  (`content/en/docs/tasks/configure-pod-container/security-context.md#configure-volume-permission-and-ownership-change-policy-for-pods#p2`) in `existing_knowledge_base/tasks/configure-pod-container/security-context.md`
   - section "discussion", block l2  (`content/en/docs/tasks/configure-pod-container/security-context.md#discussion#l2`) in `existing_knowledge_base/tasks/configure-pod-container/security-context.md`
   - section "ensuring consistent configuration > configuring a non privileged user", block p12  (`content/en/docs/tutorials/stateful-application/zookeeper.md#ensuring-consistent-configuration/configuring-a-non-privileged-user#p12`) in `existing_knowledge_base/tutorials/stateful-application/zookeeper.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

