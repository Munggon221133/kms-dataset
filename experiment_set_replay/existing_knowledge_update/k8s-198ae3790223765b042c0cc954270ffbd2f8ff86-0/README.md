# Incoming document `k8s-198ae3790223765b042c0cc954270ffbd2f8ff86-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `25358e17d13f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 25358e17d13fcaf3c9768cca05e3fcb9604e103e`.  
**Split:** dev  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/migrate-from-psp.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-02-25 ("Rewrite PodSecurityPolicy migration guide (#31782)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/policy/pod-security-policy.md`
   - `existing_knowledge_base/concepts/security/pod-security-standards.md`
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/reference/access-authn-authz/psp-to-pod-security-standards.md`

Machine-readable version: `expected.json`.

