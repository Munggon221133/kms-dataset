# Incoming document `k8s-88380ad7309165132558b643e3391c8fd9264a5f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f456be2e1c1a`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f456be2e1c1a25fd34ad5baf2cb437c9865d5444`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md` after a documentation change made on 2022-09-14 ("Modify note content about kubectl, CRDs, and subresources (#34468)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`
     - section "upgrade existing objects to a new stored version"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#upgrade-existing-objects-to-a-new-stored-version`)
     - section "upgrade existing objects to a new stored version", block p7  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#upgrade-existing-objects-to-a-new-stored-version#p7`)
     - section "upgrade existing objects to a new stored version", block p8  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#upgrade-existing-objects-to-a-new-stored-version#p8`)
     - section "upgrade existing objects to a new stored version", block c9  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#upgrade-existing-objects-to-a-new-stored-version#c9`)
     - section "upgrade existing objects to a new stored version"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#upgrade-existing-objects-to-a-new-stored-version`)

Machine-readable version: `expected.json`.

