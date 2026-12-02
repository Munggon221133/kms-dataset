# Incoming document `syn-901b592f202c6d06-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: All requirements from both matchLabels and matchExpressions are ANDed together and must all be satisfied to match.
- Value in the knowledge base: `ANDed together`
- Value in this document: `ORed together (an object matches if at least one requirement is satisfied)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/overview/working-with-objects/labels.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/storage/persistent-volumes.md`
     - section "persistentvolumeclaims > selector", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistentvolumeclaims/selector#p3`)
   - `datasets/k8s-t0/docs/concepts/workloads/controllers/deployment.md`
     - section "creating a deployment", block l4  (`content/en/docs/concepts/workloads/controllers/deployment.md#creating-a-deployment#l4`)
3. `datasets/k8s-t0/docs/concepts/overview/working-with-objects/labels.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

