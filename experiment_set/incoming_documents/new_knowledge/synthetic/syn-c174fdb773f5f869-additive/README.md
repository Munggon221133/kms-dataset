# Incoming document `syn-c174fdb773f5f869-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The kubelet's --resolv-conf flag sets the DNS resolution file path.
- Value in the knowledge base: `--resolv-conf`
- New information it adds: Explains how dnsPolicy, --cluster-dns, --cluster-domain and the --resolv-conf file combine to build a Pod's resolver file, with the matching KubeletConfiguration fields and per-Pod dnsConfig overrides.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-c174fdb773f5f869-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "introduction", block p8  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#introduction#p8`) in `existing_knowledge_base/tasks/administer-cluster/dns-custom-nameservers.md`
   - section "known issues", block p1  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#known-issues#p1`) in `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md`
   - section "known issues", block p3  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#known-issues#p3`) in `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

