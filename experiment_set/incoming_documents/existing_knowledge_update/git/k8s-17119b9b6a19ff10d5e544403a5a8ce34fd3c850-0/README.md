# Incoming document `k8s-17119b9b6a19ff10d5e544403a5a8ce34fd3c850-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6d4ef645b1ae`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6d4ef645b1ae2028acc198d858936978cbc8065b`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/best-practices/certificates.md` after a documentation change made on 2024-11-01 ("Clean up best-practices: certificates and node-conformance").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/setup/best-practices/node-conformance.md`
     - section "node prerequisite"  (`content/en/docs/setup/best-practices/node-conformance.md#node-prerequisite`)
     - section "node prerequisite", block l2  (`content/en/docs/setup/best-practices/node-conformance.md#node-prerequisite#l2`)
     - section "running node conformance test"  (`content/en/docs/setup/best-practices/node-conformance.md#running-node-conformance-test`)
     - section "running node conformance test", block l2  (`content/en/docs/setup/best-practices/node-conformance.md#running-node-conformance-test#l2`)
     - section "running node conformance test for other architectures"  (`content/en/docs/setup/best-practices/node-conformance.md#running-node-conformance-test-for-other-architectures`)
     - section "running node conformance test for other architectures", block t2  (`content/en/docs/setup/best-practices/node-conformance.md#running-node-conformance-test-for-other-architectures#t2`)
     - section "running selected test"  (`content/en/docs/setup/best-practices/node-conformance.md#running-selected-test`)
     - section "running selected test", block p5  (`content/en/docs/setup/best-practices/node-conformance.md#running-selected-test#p5`)
     - section "running node conformance test", block l3  (`content/en/docs/setup/best-practices/node-conformance.md#running-node-conformance-test#l3`)
     - section "running node conformance test", block l4  (`content/en/docs/setup/best-practices/node-conformance.md#running-node-conformance-test#l4`)
     - section "running node conformance test", block c5  (`content/en/docs/setup/best-practices/node-conformance.md#running-node-conformance-test#c5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

