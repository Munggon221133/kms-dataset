# Incoming document `syn-901b592f202c6d06-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: All requirements from both matchLabels and matchExpressions are ANDed together and must all be satisfied to match.
- Value in the knowledge base: `ANDed together`
- Value in this document: `ORed together (an object matches if at least one requirement is satisfied)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/overview/synthetic-901b592f202c6d06-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
     - section "api > set references in api objects > resources that support set based requirements", block p3  (`content/en/docs/concepts/overview/working-with-objects/labels.md#api/set-references-in-api-objects/resources-that-support-set-based-requirements#p3`)
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "persistentvolumeclaims > selector", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistentvolumeclaims/selector#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "creating a deployment", block l4  (`content/en/docs/concepts/workloads/controllers/deployment.md#creating-a-deployment#l4`)
3. `existing_knowledge_base/concepts/overview/synthetic-901b592f202c6d06-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

