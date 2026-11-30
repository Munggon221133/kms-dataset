# Incoming document `syn-77fb46b50ea90775-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The API server verifies service account tokens using the --service-account-key-file flag.
- Value in the knowledge base: `--service-account-key-file`
- Value in this document: `--service-account-trusted-keys`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-77fb46b50ea90775-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "authentication strategies > service account tokens", block l2  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/service-account-tokens#l2`)
   - `existing_knowledge_base/setup/release/notes.md`
     - section "v1200 > urgent upgrade notes > no really you must read this before you upgrade", block l1  (`content/en/docs/setup/release/notes.md#v1200/urgent-upgrade-notes/no-really-you-must-read-this-before-you-upgrade#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

