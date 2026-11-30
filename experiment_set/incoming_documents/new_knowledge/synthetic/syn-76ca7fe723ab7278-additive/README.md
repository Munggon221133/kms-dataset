# Incoming document `syn-76ca7fe723ab7278-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Component metrics are exposed on the /metrics endpoint of the HTTP server.
- Value in the knowledge base: `/metrics`
- New information it adds: Practical guidance on scrape intervals, cardinality control, scraper authentication, retention and troubleshooting failed scrapes of component metrics.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/synthetic-76ca7fe723ab7278-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "metrics in kubernetes", block p1  (`content/en/docs/concepts/cluster-administration/system-metrics.md#metrics-in-kubernetes#p1`) in `existing_knowledge_base/concepts/cluster-administration/system-metrics.md`
   - section "monitoring admission webhooks > admission webhook metrics", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#monitoring-admission-webhooks/admission-webhook-metrics#p1`) in `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

