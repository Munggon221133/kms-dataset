# Incoming document `k8s-a3604dd58901bd8b66f3164dd508b5940be9aa00-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `3fab918274d4`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 3fab918274d4fd09d2b9546f65d8eb9ff0d14ed1`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/nodes.md` after a documentation change made on 2024-02-14 ("Enhance 'feature-state' shortcode to utilize feature gate description files").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (9):**
   - `existing_knowledge_base/concepts/architecture/garbage-collection.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "garbage collection of unused containers and images > container image lifecycle > garbage collection for unused container images"  (`content/en/docs/concepts/architecture/garbage-collection.md#garbage-collection-of-unused-containers-and-images/container-image-lifecycle/garbage-collection-for-unused-container-images`)
     - section "garbage collection of unused containers and images > container image lifecycle > garbage collection for unused container images", block p1  (`content/en/docs/concepts/architecture/garbage-collection.md#garbage-collection-of-unused-containers-and-images/container-image-lifecycle/garbage-collection-for-unused-container-images#p1`)
   - `existing_knowledge_base/concepts/architecture/leases.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "api server identity"  (`content/en/docs/concepts/architecture/leases.md#api-server-identity`)
     - section "api server identity", block p1  (`content/en/docs/concepts/architecture/leases.md#api-server-identity#p1`)
   - `existing_knowledge_base/concepts/architecture/mixed-version-proxy.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/concepts/architecture/mixed-version-proxy.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/architecture/mixed-version-proxy.md#_intro#p1`)
   - `existing_knowledge_base/concepts/cluster-administration/system-logs.md`
     - section "log query"  (`content/en/docs/concepts/cluster-administration/system-logs.md#log-query`)
     - section "log query", block p1  (`content/en/docs/concepts/cluster-administration/system-logs.md#log-query#p1`)
   - `existing_knowledge_base/concepts/cluster-administration/system-traces.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "component traces > kubelet traces"  (`content/en/docs/concepts/cluster-administration/system-traces.md#component-traces/kubelet-traces`)
     - section "component traces > kubelet traces", block p1  (`content/en/docs/concepts/cluster-administration/system-traces.md#component-traces/kubelet-traces#p1`)
   - `existing_knowledge_base/concepts/containers/images.md`
     - section "updating images > image pull per runtime class"  (`content/en/docs/concepts/containers/images.md#updating-images/image-pull-per-runtime-class`)
     - section "updating images > image pull per runtime class", block p1  (`content/en/docs/concepts/containers/images.md#updating-images/image-pull-per-runtime-class#p1`)
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
     - section "affinity and anti affinity > inter pod affinity and anti affinity > matchlabelkeys"  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/inter-pod-affinity-and-anti-affinity/matchlabelkeys`)
     - section "affinity and anti affinity > inter pod affinity and anti affinity > matchlabelkeys", block p1  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/inter-pod-affinity-and-anti-affinity/matchlabelkeys#p1`)
     - section "affinity and anti affinity > inter pod affinity and anti affinity > mismatchlabelkeys"  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/inter-pod-affinity-and-anti-affinity/mismatchlabelkeys`)
     - section "affinity and anti affinity > inter pod affinity and anti affinity > mismatchlabelkeys", block p1  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/inter-pod-affinity-and-anti-affinity/mismatchlabelkeys#p1`)
   - `existing_knowledge_base/concepts/services-networking/service.md`
     - section "service type > type loadbalancer > load balancers with mixed protocol types"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/load-balancers-with-mixed-protocol-types`)
     - section "service type > type loadbalancer > load balancers with mixed protocol types", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/load-balancers-with-mixed-protocol-types#p1`)
     - section "service type > type loadbalancer > specifying ipmode of load balancer status"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/specifying-ipmode-of-load-balancer-status`)
     - section "service type > type loadbalancer > specifying ipmode of load balancer status", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/specifying-ipmode-of-load-balancer-status#p1`)
   - `existing_knowledge_base/contribute/style/hugo-shortcodes/index.md`
     - section "feature state"  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#feature-state`)
     - section "version strings > latest release notes"  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#version-strings/latest-release-notes`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

