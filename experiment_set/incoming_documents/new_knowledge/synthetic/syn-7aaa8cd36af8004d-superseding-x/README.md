# Incoming document `syn-7aaa8cd36af8004d-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Admission controllers are enabled using the --enable-admission-plugins flag.
- Value in the knowledge base: `--enable-admission-plugins`
- Value in this document: `--enable-admission-controllers`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-7aaa8cd36af8004d-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "lifecycle of a volume and claim > provisioning > dynamic", block p2  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/provisioning/dynamic#p2`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "is there a recommended set of admission controllers to use", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#is-there-a-recommended-set-of-admission-controllers-to-use#p1`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-7aaa8cd36af8004d-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

