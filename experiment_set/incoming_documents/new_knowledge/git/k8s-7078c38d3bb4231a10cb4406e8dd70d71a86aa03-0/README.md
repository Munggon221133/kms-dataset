# Incoming document `k8s-7078c38d3bb4231a10cb4406e8dd70d71a86aa03-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `d1164ab37300`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d1164ab373006255b39b1fc14e263d3a8235d2be`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/topology-spread-constraints.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-07-24 ("Revise scheduling-related docs").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (7):**
   - `existing_knowledge_base/concepts/scheduling-eviction/_index.md`
     - section "scheduling"  (`content/en/docs/concepts/scheduling-eviction/_index.md#scheduling`)
     - section "scheduling", block l1  (`content/en/docs/concepts/scheduling-eviction/_index.md#scheduling#l1`)
   - `existing_knowledge_base/concepts/scheduling-eviction/kube-scheduler.md`
     - section "whats next"  (`content/en/docs/concepts/scheduling-eviction/kube-scheduler.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/scheduling-eviction/kube-scheduler.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
     - section "whats next"  (`content/en/docs/concepts/workloads/pods/_index.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/pods/_index.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/workloads/pods/pod-topology-spread-constraints.md`
     - section "intro"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#_intro#p1`)
     - section "prerequisites"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites`)
     - section "prerequisites > node labels"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels`)
     - section "prerequisites > node labels", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels#p1`)
     - section "prerequisites > node labels", block p2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels#p2`)
     - section "prerequisites > node labels", block c3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels#c3`)
     - section "prerequisites > node labels", block p4  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels#p4`)
     - section "prerequisites > node labels", block p5  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels#p5`)
     - section "prerequisites > node labels", block c6  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels#c6`)
     - section "prerequisites > node labels", block p7  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#prerequisites/node-labels#p7`)
     - section "spread constraints for pods"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods`)
     - section "spread constraints for pods > api"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/api`)
     - section "spread constraints for pods > api", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/api#p1`)
     - section "spread constraints for pods > api", block c2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/api#c2`)
     - section "spread constraints for pods > api", block p3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/api#p3`)
     - section "spread constraints for pods > api", block l4  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/api#l4`)
     - section "spread constraints for pods > api", block p5  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/api#p5`)
     - section "spread constraints for pods > api", block p6  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/api#p6`)
     - section "spread constraints for pods > example one topologyspreadconstraint"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p1`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p2`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block c3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#c3`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p4  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p4`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p5  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p5`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p6  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p6`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p7  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p7`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p8  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p8`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block c9  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#c9`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p10  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p10`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p11  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p11`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block c12  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#c12`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block p13  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#p13`)
     - section "spread constraints for pods > example one topologyspreadconstraint", block l14  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-one-topologyspreadconstraint#l14`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p1`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p2`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block c3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#c3`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p4  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p4`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p5  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p5`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p6  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p6`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p7  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p7`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p8  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p8`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block c9  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#c9`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p10  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p10`)
     - section "spread constraints for pods > example multiple topologyspreadconstraints", block p11  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-multiple-topologyspreadconstraints#p11`)
     - section "spread constraints for pods > interaction with node affinity and node selectors"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/interaction-with-node-affinity-and-node-selectors`)
     - section "spread constraints for pods > interaction with node affinity and node selectors", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/interaction-with-node-affinity-and-node-selectors#p1`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p1`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p2`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p3`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p4  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p4`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p5  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p5`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p6  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p6`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p7  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p7`)
     - section "spread constraints for pods > example topologyspreadconstraints with nodeaffinity", block p8  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/example-topologyspreadconstraints-with-nodeaffinity#p8`)
     - section "spread constraints for pods > other noticeable semantics"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/other-noticeable-semantics`)
     - section "spread constraints for pods > other noticeable semantics", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/other-noticeable-semantics#p1`)
     - section "spread constraints for pods > other noticeable semantics", block l2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/other-noticeable-semantics#l2`)
     - section "spread constraints for pods > cluster level default constraints"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints`)
     - section "spread constraints for pods > cluster level default constraints", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints#p1`)
     - section "spread constraints for pods > cluster level default constraints", block l2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints#l2`)
     - section "spread constraints for pods > cluster level default constraints", block p3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints#p3`)
     - section "spread constraints for pods > cluster level default constraints", block p4  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints#p4`)
     - section "spread constraints for pods > cluster level default constraints", block c5  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints#c5`)
     - section "spread constraints for pods > cluster level default constraints", block p6  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints#p6`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#p1`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block p2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#p2`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block c3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#c3`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block p4  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#p4`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block p5  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#p5`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block p6  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#p6`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block p7  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#p7`)
     - section "spread constraints for pods > cluster level default constraints > built in default constraints", block c8  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#spread-constraints-for-pods/cluster-level-default-constraints/built-in-default-constraints#c8`)
     - section "comparison with podaffinitypodantiaffinity"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#comparison-with-podaffinitypodantiaffinity`)
     - section "comparison with podaffinitypodantiaffinity", block p1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#comparison-with-podaffinitypodantiaffinity#p1`)
     - section "comparison with podaffinitypodantiaffinity", block l2  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#comparison-with-podaffinitypodantiaffinity#l2`)
     - section "comparison with podaffinitypodantiaffinity", block p3  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#comparison-with-podaffinitypodantiaffinity#p3`)
     - section "known limitations"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#known-limitations`)
     - section "known limitations", block l1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#known-limitations#l1`)
     - section "whats next"  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md#whats-next#l1`)
   - `existing_knowledge_base/contribute/style/diagram-guide.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "examples > example 1   pod topology spread constraints"  (`content/en/docs/contribute/style/diagram-guide.md#examples/example-1---pod-topology-spread-constraints`)
     - section "examples > example 1   pod topology spread constraints", block p1  (`content/en/docs/contribute/style/diagram-guide.md#examples/example-1---pod-topology-spread-constraints#p1`)
   - `existing_knowledge_base/reference/scheduling/config.md`
     - section "profiles > scheduling plugins"  (`content/en/docs/reference/scheduling/config.md#profiles/scheduling-plugins`)
     - section "profiles > scheduling plugins", block l2  (`content/en/docs/reference/scheduling/config.md#profiles/scheduling-plugins#l2`)
   - `existing_knowledge_base/setup/best-practices/multiple-zones.md`
     - section "node behavior"  (`content/en/docs/setup/best-practices/multiple-zones.md#node-behavior`)
     - section "node behavior", block p3  (`content/en/docs/setup/best-practices/multiple-zones.md#node-behavior#p3`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`

Machine-readable version: `expected.json`.

