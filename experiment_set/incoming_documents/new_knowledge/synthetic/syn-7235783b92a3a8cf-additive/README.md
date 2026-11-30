# Incoming document `syn-7235783b92a3a8cf-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kube-controller-manager uses --service-account-private-key-file to sign service account tokens.
- Value in the knowledge base: `--service-account-private-key-file`
- New information it adds: The API server flag --service-account-key-file can be repeated to trust several public keys, enabling zero-downtime key rotation, and all controller manager replicas must share the same private key.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-7235783b92a3a8cf-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "service account automation > token controller", block p3  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/token-controller#p3`) in `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
   - section "v1200 > urgent upgrade notes > no really you must read this before you upgrade", block l1  (`content/en/docs/setup/release/notes.md#v1200/urgent-upgrade-notes/no-really-you-must-read-this-before-you-upgrade#l1`) in `existing_knowledge_base/setup/release/notes.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

