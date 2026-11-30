# Incoming document `k8s-8558bc356159da25cf4a79e4dda338ec4f973800-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `c40fe7e29a5f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c40fe7e29a5f418d579edc4daf5c109c608456a1`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/admission-webhooks-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-03-22 ("Add a good practices page for mutating webhook design").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/cluster-administration/_index.md`
     - section "securing a cluster"  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster`)
     - section "securing a cluster", block l1  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster#l1`)
   - `existing_knowledge_base/concepts/security/_index.md`
     - section "kubernetes security mechanisms"  (`content/en/docs/concepts/security/_index.md#kubernetes-security-mechanisms`)
   - `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
     - section "best practices and warnings"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings`)
     - section "best practices and warnings > idempotence"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence`)
     - section "best practices and warnings > idempotence", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence#p1`)
     - section "best practices and warnings > idempotence > example of idempotent mutating admission webhooks"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-idempotent-mutating-admission-webhooks`)
     - section "best practices and warnings > idempotence > example of idempotent mutating admission webhooks", block l1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-idempotent-mutating-admission-webhooks#l1`)
     - section "best practices and warnings > idempotence > example of idempotent mutating admission webhooks", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-idempotent-mutating-admission-webhooks#p2`)
     - section "best practices and warnings > idempotence > example of non idempotent mutating admission webhooks"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-non-idempotent-mutating-admission-webhooks`)
     - section "best practices and warnings > idempotence > example of non idempotent mutating admission webhooks", block l1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-non-idempotent-mutating-admission-webhooks#l1`)
     - section "best practices and warnings > idempotence > example of non idempotent mutating admission webhooks", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-non-idempotent-mutating-admission-webhooks#p2`)
     - section "best practices and warnings > idempotence > example of non idempotent mutating admission webhooks", block p3  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-non-idempotent-mutating-admission-webhooks#p3`)
     - section "best practices and warnings > idempotence > example of non idempotent mutating admission webhooks", block p4  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/idempotence/example-of-non-idempotent-mutating-admission-webhooks#p4`)
     - section "best practices and warnings > intercepting all versions of an object"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/intercepting-all-versions-of-an-object`)
     - section "best practices and warnings > intercepting all versions of an object", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/intercepting-all-versions-of-an-object#p1`)
     - section "best practices and warnings > availability"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/availability`)
     - section "best practices and warnings > availability", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/availability#p1`)
     - section "best practices and warnings > availability", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/availability#p2`)
     - section "best practices and warnings > guaranteeing the final state of the object is seen"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/guaranteeing-the-final-state-of-the-object-is-seen`)
     - section "best practices and warnings > guaranteeing the final state of the object is seen", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/guaranteeing-the-final-state-of-the-object-is-seen#p1`)
     - section "best practices and warnings > guaranteeing the final state of the object is seen", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/guaranteeing-the-final-state-of-the-object-is-seen#p2`)
     - section "best practices and warnings > avoiding deadlocks in self hosted webhooks"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/avoiding-deadlocks-in-self-hosted-webhooks`)
     - section "best practices and warnings > avoiding deadlocks in self hosted webhooks", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/avoiding-deadlocks-in-self-hosted-webhooks#p1`)
     - section "best practices and warnings > avoiding deadlocks in self hosted webhooks", block l2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/avoiding-deadlocks-in-self-hosted-webhooks#l2`)
     - section "best practices and warnings > side effects"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/side-effects`)
     - section "best practices and warnings > side effects", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/side-effects#p1`)
     - section "best practices and warnings > side effects", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/side-effects#p2`)
     - section "best practices and warnings > avoiding operating on the kube system namespace"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/avoiding-operating-on-the-kube-system-namespace`)
     - section "best practices and warnings > avoiding operating on the kube system namespace", block p1  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings/avoiding-operating-on-the-kube-system-namespace#p1`)
     - section "best practices and warnings"  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#best-practices-and-warnings`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

