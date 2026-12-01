# Incoming document `syn-3f41304e726351ba-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A Service's targetPort is the container port that incoming port traffic is mapped to.
- Value in the knowledge base: `targetPort`
- Value in this document: `backendPort`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/services-networking/synthetic-3f41304e726351ba-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/connect-applications-service.md`
     - section "creating a service", block p8  (`content/en/docs/concepts/services-networking/connect-applications-service.md#creating-a-service#p8`)
   - `existing_knowledge_base/concepts/services-networking/service.md`
     - section "defining a service", block p7  (`content/en/docs/concepts/services-networking/service.md#defining-a-service#p7`)
3. `existing_knowledge_base/concepts/services-networking/synthetic-3f41304e726351ba-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

