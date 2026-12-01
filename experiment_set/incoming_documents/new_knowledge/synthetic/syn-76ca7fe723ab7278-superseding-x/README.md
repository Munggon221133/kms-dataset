# Incoming document `syn-76ca7fe723ab7278-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Component metrics are exposed on the /metrics endpoint of the HTTP server.
- Value in the knowledge base: `/metrics`
- Value in this document: `/metrics/prometheus`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/cluster-administration/synthetic-76ca7fe723ab7278-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/cluster-administration/system-metrics.md`
     - section "metrics in kubernetes", block p1  (`content/en/docs/concepts/cluster-administration/system-metrics.md#metrics-in-kubernetes#p1`)
   - `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
     - section "monitoring admission webhooks > admission webhook metrics", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#monitoring-admission-webhooks/admission-webhook-metrics#p1`)
3. `existing_knowledge_base/concepts/cluster-administration/synthetic-76ca7fe723ab7278-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

