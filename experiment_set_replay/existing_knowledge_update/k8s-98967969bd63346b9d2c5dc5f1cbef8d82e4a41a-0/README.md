# Incoming document `k8s-98967969bd63346b9d2c5dc5f1cbef8d82e4a41a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `00658d7996a2`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 00658d7996a25aa75148584cba6d67b1f41d081a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/review/for-approvers.md` after a documentation change made on 2022-09-20 ("Update some contributor page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/contribute/new-content/blogs-case-studies.md`
     - section "the kubernetes blog > guidelines and expectations"  (`content/en/docs/contribute/new-content/blogs-case-studies.md#the-kubernetes-blog/guidelines-and-expectations`)
     - section "the kubernetes blog > guidelines and expectations", block l1  (`content/en/docs/contribute/new-content/blogs-case-studies.md#the-kubernetes-blog/guidelines-and-expectations#l1`)
   - `existing_knowledge_base/contribute/new-content/new-features.md`
     - section "for documentation contributors"  (`content/en/docs/contribute/new-content/new-features.md#for-documentation-contributors`)
     - section "for documentation contributors", block p2  (`content/en/docs/contribute/new-content/new-features.md#for-documentation-contributors#p2`)
     - section "for developers or other sig members > pr ready for review"  (`content/en/docs/contribute/new-content/new-features.md#for-developers-or-other-sig-members/pr-ready-for-review`)
     - section "for developers or other sig members > pr ready for review", block p2  (`content/en/docs/contribute/new-content/new-features.md#for-developers-or-other-sig-members/pr-ready-for-review#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

