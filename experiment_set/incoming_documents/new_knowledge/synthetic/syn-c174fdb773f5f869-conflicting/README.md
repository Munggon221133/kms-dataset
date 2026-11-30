# Incoming document `syn-c174fdb773f5f869-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The kubelet's --resolv-conf flag sets the DNS resolution file path.
- Value in the knowledge base: `--resolv-conf`
- Value in this document: `--dns-resolv-path`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-c174fdb773f5f869-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/administer-cluster/dns-custom-nameservers.md`
     - section "introduction", block p8  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#introduction#p8`)
   - `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md`
     - section "known issues", block p1  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#known-issues#p1`)
     - section "known issues", block p3  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#known-issues#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

