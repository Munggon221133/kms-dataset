# Incoming document `syn-c0e6c70074d37c51-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Service Catalog requires Kubernetes 1.7 or higher.
- Value in the knowledge base: `1.7`
- Value in this document: `1.11`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/tasks/service-catalog/synthetic-c0e6c70074d37c51-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/extend-kubernetes/service-catalog.md`
     - section "architecture", block p2  (`content/en/docs/concepts/extend-kubernetes/service-catalog.md#architecture#p2`)
   - `datasets/k8s-t0/docs/tasks/service-catalog/install-service-catalog-using-helm.md`
     - section "before you begin", block l1  (`content/en/docs/tasks/service-catalog/install-service-catalog-using-helm.md#before-you-begin#l1`)
   - `datasets/k8s-t0/docs/tasks/service-catalog/install-service-catalog-using-sc.md`
     - section "before you begin", block l1  (`content/en/docs/tasks/service-catalog/install-service-catalog-using-sc.md#before-you-begin#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

