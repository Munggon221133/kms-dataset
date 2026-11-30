# Incoming document `syn-76ca7fe723ab7278-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Component metrics are exposed on the /metrics endpoint of the HTTP server.
- Value in the knowledge base: `/metrics`
- Value in this document: `/stats/prometheus`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/synthetic-76ca7fe723ab7278-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/cluster-administration/system-metrics.md`
     - section "metrics in kubernetes", block p1  (`content/en/docs/concepts/cluster-administration/system-metrics.md#metrics-in-kubernetes#p1`)
   - `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
     - section "monitoring admission webhooks > admission webhook metrics", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#monitoring-admission-webhooks/admission-webhook-metrics#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

