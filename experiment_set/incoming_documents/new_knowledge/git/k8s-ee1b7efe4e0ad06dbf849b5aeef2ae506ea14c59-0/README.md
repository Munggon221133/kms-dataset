# Incoming document `k8s-ee1b7efe4e0ad06dbf849b5aeef2ae506ea14c59-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `b38e3e12decd`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b38e3e12decda79d2cc89825a1de234574e6f5d2`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/secrets-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-09-27 ("Add good practices page for secrets").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/configuration/secret.md`
     - section "intro"  (`content/en/docs/concepts/configuration/secret.md#_intro`)
     - section "intro", block l6  (`content/en/docs/concepts/configuration/secret.md#_intro#l6`)
     - section "information security for secrets"  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets`)
     - section "information security for secrets", block p6  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets#p6`)
     - section "whats next"  (`content/en/docs/concepts/configuration/secret.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/configuration/secret.md#whats-next#l1`)
     - section "information security for secrets > security recommendations for developers"  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets/security-recommendations-for-developers`)
     - section "information security for secrets > security recommendations for developers", block l1  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets/security-recommendations-for-developers#l1`)
     - section "information security for secrets > security recommendations for cluster administrators"  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets/security-recommendations-for-cluster-administrators`)
     - section "information security for secrets > security recommendations for cluster administrators", block p1  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets/security-recommendations-for-cluster-administrators#p1`)
     - section "information security for secrets > security recommendations for cluster administrators", block l2  (`content/en/docs/concepts/configuration/secret.md#information-security-for-secrets/security-recommendations-for-cluster-administrators#l2`)
     - section "intro"  (`content/en/docs/concepts/configuration/secret.md#_intro`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

