# Incoming document `k8s-c5ee8294f5e06028088ba770340ad9b9ab0b1e86-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `aa8eabc49a5c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha aa8eabc49a5ccae4209c1894b139fd7eb582a8dd`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-06-30 ("Move AWS Service annotation details to reference page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/services-networking/service.md`
     - section "service type > type loadbalancer > tls support on aws"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws`)
     - section "service type > type loadbalancer > tls support on aws", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p1`)
     - section "service type > type loadbalancer > tls support on aws", block c2  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#c2`)
     - section "service type > type loadbalancer > tls support on aws", block p3  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p3`)
     - section "service type > type loadbalancer > tls support on aws", block c4  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#c4`)
     - section "service type > type loadbalancer > tls support on aws", block p5  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p5`)
     - section "service type > type loadbalancer > tls support on aws", block p6  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p6`)
     - section "service type > type loadbalancer > tls support on aws", block p7  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p7`)
     - section "service type > type loadbalancer > tls support on aws", block p8  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p8`)
     - section "service type > type loadbalancer > tls support on aws", block c9  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#c9`)
     - section "service type > type loadbalancer > tls support on aws", block p10  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p10`)
     - section "service type > type loadbalancer > tls support on aws", block p11  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p11`)
     - section "service type > type loadbalancer > tls support on aws", block c12  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#c12`)
     - section "service type > type loadbalancer > tls support on aws", block p13  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#p13`)
     - section "service type > type loadbalancer > tls support on aws", block c14  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/tls-support-on-aws#c14`)
     - section "service type > type loadbalancer > proxy protocol support on aws"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/proxy-protocol-support-on-aws`)
     - section "service type > type loadbalancer > proxy protocol support on aws", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/proxy-protocol-support-on-aws#p1`)
     - section "service type > type loadbalancer > proxy protocol support on aws", block c2  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/proxy-protocol-support-on-aws#c2`)
     - section "service type > type loadbalancer > proxy protocol support on aws", block p3  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/proxy-protocol-support-on-aws#p3`)
     - section "service type > type loadbalancer > elb access logs on aws"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/elb-access-logs-on-aws`)
     - section "service type > type loadbalancer > elb access logs on aws", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/elb-access-logs-on-aws#p1`)
     - section "service type > type loadbalancer > elb access logs on aws", block p2  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/elb-access-logs-on-aws#p2`)
     - section "service type > type loadbalancer > elb access logs on aws", block p3  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/elb-access-logs-on-aws#p3`)
     - section "service type > type loadbalancer > elb access logs on aws", block p4  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/elb-access-logs-on-aws#p4`)
     - section "service type > type loadbalancer > elb access logs on aws", block p5  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/elb-access-logs-on-aws#p5`)
     - section "service type > type loadbalancer > elb access logs on aws", block c6  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/elb-access-logs-on-aws#c6`)
     - section "service type > type loadbalancer > connection draining on aws"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/connection-draining-on-aws`)
     - section "service type > type loadbalancer > connection draining on aws", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/connection-draining-on-aws#p1`)
     - section "service type > type loadbalancer > connection draining on aws", block c2  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/connection-draining-on-aws#c2`)
     - section "service type > type loadbalancer > other elb annotations"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/other-elb-annotations`)
     - section "service type > type loadbalancer > other elb annotations", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/other-elb-annotations#p1`)
     - section "service type > type loadbalancer > other elb annotations", block c2  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/other-elb-annotations#c2`)
     - section "service type > type loadbalancer > network load balancer support on aws"  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p1  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p1`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p2  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p2`)
     - section "service type > type loadbalancer > network load balancer support on aws", block c3  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#c3`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p4  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p4`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p5  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p5`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p6  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p6`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p7  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p7`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p8  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p8`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p9  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p9`)
     - section "service type > type loadbalancer > network load balancer support on aws", block t10  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#t10`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p11  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p11`)
     - section "service type > type loadbalancer > network load balancer support on aws", block c12  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#c12`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p13  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p13`)
     - section "service type > type loadbalancer > network load balancer support on aws", block p14  (`content/en/docs/concepts/services-networking/service.md#service-type/type-loadbalancer/network-load-balancer-support-on-aws#p14`)

Machine-readable version: `expected.json`.

