# Incoming document `syn-0d508981eb9ae14b-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: A PVC can only be expanded if its StorageClass has the field allowVolumeExpansion set to true.
- Value in the knowledge base: `allowVolumeExpansion`
- New information it adds: How PVC resize requests are checked at admission, the typical rejection message, the two-phase resize with the FileSystemResizePending condition, and how to verify the result.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-0d508981eb9ae14b-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "lifecycle of a volume and claim > expanding persistent volumes claims", block p4  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/expanding-persistent-volumes-claims#p4`) in `existing_knowledge_base/concepts/storage/persistent-volumes.md`
   - section "the storageclass resource > allow volume expansion", block p3  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/allow-volume-expansion#p3`) in `existing_knowledge_base/concepts/storage/storage-classes.md`
   - section "what does each admission controller do > persistentvolumeclaimresize", block p3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/persistentvolumeclaimresize#p3`) in `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

