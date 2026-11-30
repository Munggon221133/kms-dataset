# Incoming document `syn-901b592f202c6d06-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: All requirements from both matchLabels and matchExpressions are ANDed together and must all be satisfied to match.
- Value in the knowledge base: `ANDed together`
- Value in this document: `ORed together (an object matches if at least one requirement is satisfied)`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/overview/synthetic-901b592f202c6d06-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
     - section "api > set references in api objects > resources that support set based requirements", block p3  (`content/en/docs/concepts/overview/working-with-objects/labels.md#api/set-references-in-api-objects/resources-that-support-set-based-requirements#p3`)
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "persistentvolumeclaims > selector", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistentvolumeclaims/selector#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "creating a deployment", block l4  (`content/en/docs/concepts/workloads/controllers/deployment.md#creating-a-deployment#l4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

