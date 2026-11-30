# Incoming document `k8s-3a0d817bb8fcdf2ce0ce7da8849d3d3d3c930085-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `5050bed21235`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5050bed212359c3b8c979973e7bee1cf1ab727be`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/inject-data-application/downward-api-volume-expose-pod-information.md` after a documentation change made on 2022-06-17 ("Revise downward API documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/storage/volumes.md`
     - section "types of volumes > downwardapi"  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/downwardapi`)
     - section "types of volumes > downwardapi", block p1  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/downwardapi#p1`)
     - section "types of volumes > downwardapi", block p2  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/downwardapi#p2`)
     - section "types of volumes > downwardapi", block p3  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/downwardapi#p3`)
   - `existing_knowledge_base/tasks/inject-data-application/environment-variable-expose-pod-information.md`
     - section "intro"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#_intro#p1`)
     - section "before you begin"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#before-you-begin#p1`)
     - section "use pod fields as values for environment variables"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables`)
     - section "use pod fields as values for environment variables", block p1  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#p1`)
     - section "use pod fields as values for environment variables", block p3  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#p3`)
     - section "use pod fields as values for environment variables", block p4  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#p4`)
     - section "use pod fields as values for environment variables", block p7  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#p7`)
     - section "use pod fields as values for environment variables", block c8  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#c8`)
     - section "use pod fields as values for environment variables", block p9  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#p9`)
     - section "use pod fields as values for environment variables", block p13  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#p13`)
     - section "use pod fields as values for environment variables", block p14  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#p14`)
     - section "use pod fields as values for environment variables", block c17  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-pod-fields-as-values-for-environment-variables#c17`)
     - section "use container fields as values for environment variables"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-container-fields-as-values-for-environment-variables`)
     - section "use container fields as values for environment variables", block p1  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-container-fields-as-values-for-environment-variables#p1`)
     - section "whats next"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#whats-next#l1`)
     - section "the downward api"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#the-downward-api`)
     - section "the downward api", block p1  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#the-downward-api#p1`)
     - section "the downward api", block l2  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#the-downward-api#l2`)
     - section "the downward api", block p3  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#the-downward-api#p3`)
     - section "use container fields as values for environment variables", block p3  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-container-fields-as-values-for-environment-variables#p3`)
     - section "use container fields as values for environment variables", block p6  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-container-fields-as-values-for-environment-variables#p6`)
     - section "use container fields as values for environment variables", block c7  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-container-fields-as-values-for-environment-variables#c7`)
     - section "use container fields as values for environment variables", block p8  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-container-fields-as-values-for-environment-variables#p8`)
     - section "intro"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#_intro`)
     - section "use container fields as values for environment variables"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#use-container-fields-as-values-for-environment-variables`)
     - section "whats next"  (`content/en/docs/tasks/inject-data-application/environment-variable-expose-pod-information.md#whats-next`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/concepts/workloads/pods/downward-api.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

