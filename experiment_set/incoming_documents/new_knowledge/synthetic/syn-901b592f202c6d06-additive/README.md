# Incoming document `syn-901b592f202c6d06-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: All requirements from both matchLabels and matchExpressions are ANDed together and must all be satisfied to match.
- Value in the knowledge base: `ANDed together`
- New information it adds: Gives guidance on designing a label scheme: key vocabulary, keeping stable keys in matchLabels and variable keys in matchExpressions, avoiding stateful labels, and checking with kubectl -L and --show-labels.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/overview/synthetic-901b592f202c6d06-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "api > set references in api objects > resources that support set based requirements", block p3  (`content/en/docs/concepts/overview/working-with-objects/labels.md#api/set-references-in-api-objects/resources-that-support-set-based-requirements#p3`) in `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
   - section "persistentvolumeclaims > selector", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistentvolumeclaims/selector#p3`) in `existing_knowledge_base/concepts/storage/persistent-volumes.md`
   - section "creating a deployment", block l4  (`content/en/docs/concepts/workloads/controllers/deployment.md#creating-a-deployment#l4`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

