# Incoming document `syn-3f41304e726351ba-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: A Service's targetPort is the container port that incoming port traffic is mapped to.
- Value in the knowledge base: `targetPort`
- Value in this document: `podPort`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/concepts/services-networking/synthetic-3f41304e726351ba-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/services-networking/connect-applications-service.md`
     - section "creating a service", block p8  (`content/en/docs/concepts/services-networking/connect-applications-service.md#creating-a-service#p8`)
   - `datasets/k8s-t0/docs/concepts/services-networking/service.md`
     - section "defining a service", block p7  (`content/en/docs/concepts/services-networking/service.md#defining-a-service#p7`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

