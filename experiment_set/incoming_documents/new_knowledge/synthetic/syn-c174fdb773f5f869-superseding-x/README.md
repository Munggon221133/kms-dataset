# Incoming document `syn-c174fdb773f5f869-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The kubelet's --resolv-conf flag sets the DNS resolution file path.
- Value in the knowledge base: `--resolv-conf`
- Value in this document: `--resolver-config`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-c174fdb773f5f869-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/administer-cluster/dns-custom-nameservers.md`
     - section "introduction", block p8  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#introduction#p8`)
   - `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md`
     - section "known issues", block p1  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#known-issues#p1`)
     - section "known issues", block p3  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#known-issues#p3`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-c174fdb773f5f869-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

