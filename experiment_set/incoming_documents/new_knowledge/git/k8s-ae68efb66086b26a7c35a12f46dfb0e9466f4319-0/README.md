# Incoming document `k8s-ae68efb66086b26a7c35a12f46dfb0e9466f4319-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `42d74bb38774`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 42d74bb38774279f214d45e4c2648cc26fd5ab5d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/cluster-management/admission-policies.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-07-08 ("Improve tutorial for admission policies").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/reference/access-authn-authz/admission-policy-tutorial.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro`)
     - section "intro", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#p1`)
     - section "intro", block p2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#p3`)
     - section "intro", block p4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#p4`)
     - section "intro", block p5  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#p5`)
     - section "intro", block p6  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#p6`)
     - section "intro", block p7  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#p7`)
     - section "intro", block l8  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#_intro#l8`)
     - section "local testing"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#local-testing`)
     - section "local testing", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#local-testing#p1`)
     - section "local testing", block c2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#local-testing#c2`)
     - section "local testing", block p3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#local-testing#p3`)
     - section "local testing", block c4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#local-testing#c4`)
     - section "what are declarative admission policies"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#what-are-declarative-admission-policies`)
     - section "what are declarative admission policies", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#what-are-declarative-admission-policies#p1`)
     - section "what are declarative admission policies", block p2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#what-are-declarative-admission-policies#p2`)
     - section "what are declarative admission policies", block p3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#what-are-declarative-admission-policies#p3`)
     - section "what are declarative admission policies", block p4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#what-are-declarative-admission-policies#p4`)
     - section "api types for admission policies"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies`)
     - section "api types for admission policies", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies#p1`)
     - section "api types for admission policies", block p2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies#p2`)
     - section "api types for admission policies", block p3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies#p3`)
     - section "api types for admission policies", block p4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies#p4`)
     - section "api types for admission policies > validatingadmissionpolicy"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/validatingadmissionpolicy`)
     - section "api types for admission policies > validatingadmissionpolicy", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/validatingadmissionpolicy#p1`)
     - section "api types for admission policies > validatingadmissionpolicy", block c2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/validatingadmissionpolicy#c2`)
     - section "api types for admission policies > validatingadmissionpolicy", block p3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/validatingadmissionpolicy#p3`)
     - section "api types for admission policies > validatingadmissionpolicy", block p4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/validatingadmissionpolicy#p4`)
     - section "api types for admission policies > validatingadmissionpolicy", block p5  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/validatingadmissionpolicy#p5`)
     - section "api types for admission policies > validatingadmissionpolicy", block c6  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/validatingadmissionpolicy#c6`)
     - section "api types for admission policies > mutatingadmissionpolicy beta"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta`)
     - section "api types for admission policies > mutatingadmissionpolicy beta", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta#p1`)
     - section "api types for admission policies > mutatingadmissionpolicy beta", block c2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta#c2`)
     - section "api types for admission policies > mutatingadmissionpolicy beta", block p3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta#p3`)
     - section "api types for admission policies > mutatingadmissionpolicy beta", block c4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta#c4`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p1`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p2`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p3`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p4`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p5  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p5`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p6  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p6`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p7  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p7`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p8  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p8`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p9  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p9`)
     - section "api types for admission policies > mutatingadmissionpolicy beta > policy actions", block p10  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/mutatingadmissionpolicy-beta/policy-actions#p10`)
     - section "api types for admission policies > parameter resources"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/parameter-resources`)
     - section "api types for admission policies > parameter resources", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/parameter-resources#p1`)
     - section "api types for admission policies > parameter resources", block p2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/parameter-resources#p2`)
     - section "api types for admission policies > parameter resources", block c3  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/parameter-resources#c3`)
     - section "api types for admission policies > parameter resources", block p4  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/parameter-resources#p4`)
     - section "api types for admission policies > parameter resources", block p5  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/parameter-resources#p5`)
     - section "api types for admission policies > parameter resources", block p6  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#api-types-for-admission-policies/parameter-resources#p6`)
     - section "clean up"  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#clean-up`)
     - section "clean up", block p1  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#clean-up#p1`)
     - section "clean up", block c2  (`content/en/docs/reference/access-authn-authz/admission-policy-tutorial.md#clean-up#c2`)
   - `existing_knowledge_base/tutorials/_index.md`
     - section "cluster management"  (`content/en/docs/tutorials/_index.md#cluster-management`)
     - section "cluster management", block l1  (`content/en/docs/tutorials/_index.md#cluster-management#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

