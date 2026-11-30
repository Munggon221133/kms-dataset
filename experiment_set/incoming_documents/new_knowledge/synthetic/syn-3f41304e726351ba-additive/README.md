# Incoming document `syn-3f41304e726351ba-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: A Service's targetPort is the container port that incoming port traffic is mapped to.
- Value in the knowledge base: `targetPort`
- New information it adds: Explains that targetPort may be a named container port resolved per Pod, defaults to port when omitted, and lists caveats such as the Service not verifying the container listens on that port.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/services-networking/synthetic-3f41304e726351ba-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "creating a service", block p8  (`content/en/docs/concepts/services-networking/connect-applications-service.md#creating-a-service#p8`) in `existing_knowledge_base/concepts/services-networking/connect-applications-service.md`
   - section "defining a service", block p7  (`content/en/docs/concepts/services-networking/service.md#defining-a-service#p7`) in `existing_knowledge_base/concepts/services-networking/service.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

