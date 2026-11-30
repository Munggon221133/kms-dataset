# Incoming document `syn-86a681c8352a0d56-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: By default, pod deletes are graceful with a grace period of 30 seconds.
- Value in the knowledge base: `30 seconds`
- New information it adds: Explains that a Pod's terminationGracePeriodSeconds field sets a per-Pod grace period, that preStop hooks consume part of that budget, and that --grace-period=0 with --force skips graceful termination.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-86a681c8352a0d56-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "troubleshooting > pods are preempted but the preemptor is not scheduled", block p1  (`content/en/docs/concepts/configuration/pod-priority-preemption.md#troubleshooting/pods-are-preempted-but-the-preemptor-is-not-scheduled#p1`) in `existing_knowledge_base/concepts/configuration/pod-priority-preemption.md`
   - section "termination of pods", block l5  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#termination-of-pods#l5`) in `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
   - section "termination of pods > forced pod termination", block p2  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#termination-of-pods/forced-pod-termination#p2`) in `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

