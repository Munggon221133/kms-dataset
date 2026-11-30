# Incoming document `syn-7aaa8cd36af8004d-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Admission controllers are enabled using the --enable-admission-plugins flag.
- Value in the knowledge base: `--enable-admission-plugins`
- Value in this document: `--admission-plugins-list`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-7aaa8cd36af8004d-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "lifecycle of a volume and claim > provisioning > dynamic", block p2  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/provisioning/dynamic#p2`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "is there a recommended set of admission controllers to use", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#is-there-a-recommended-set-of-admission-controllers-to-use#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

