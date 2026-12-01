# Incoming document `syn-c6dd24ec836e5b49-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Volumes are modified to be owned by and writable by the GID specified in fsGroup.
- Value in the knowledge base: `fsGroup`
- Value in this document: `volumeGroup`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/configure-pod-container/synthetic-c6dd24ec836e5b49-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/configure-pod-container/security-context.md`
     - section "configure volume permission and ownership change policy for pods", block p2  (`content/en/docs/tasks/configure-pod-container/security-context.md#configure-volume-permission-and-ownership-change-policy-for-pods#p2`)
     - section "discussion", block l2  (`content/en/docs/tasks/configure-pod-container/security-context.md#discussion#l2`)
   - `existing_knowledge_base/tutorials/stateful-application/zookeeper.md`
     - section "ensuring consistent configuration > configuring a non privileged user", block p12  (`content/en/docs/tutorials/stateful-application/zookeeper.md#ensuring-consistent-configuration/configuring-a-non-privileged-user#p12`)
3. `existing_knowledge_base/tasks/configure-pod-container/synthetic-c6dd24ec836e5b49-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

