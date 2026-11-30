# Incoming document `k8s-e777fc24260c3dac3240c052e4dfa47571b3efd3-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d2ebf0fde645`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d2ebf0fde645795f9d81c7924e66e0b9030cd022`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/dynamic-resource-allocation.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-02-19 ("Fix some links in the English docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (8):**
   - `existing_knowledge_base/concepts/cluster-administration/dra.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "monitor and tune components for higher load especially in high scale environments"  (`content/en/docs/concepts/cluster-administration/dra.md#monitor-and-tune-components-for-higher-load-especially-in-high-scale-environments`)
     - section "monitor and tune components for higher load especially in high scale environments", block p3  (`content/en/docs/concepts/cluster-administration/dra.md#monitor-and-tune-components-for-higher-load-especially-in-high-scale-environments#p3`)
     - section "whats next"  (`content/en/docs/concepts/cluster-administration/dra.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/cluster-administration/dra.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/containers/container-lifecycle-hooks.md`
     - section "container hooks > hook handler execution"  (`content/en/docs/concepts/containers/container-lifecycle-hooks.md#container-hooks/hook-handler-execution`)
     - section "container hooks > hook handler execution", block p1  (`content/en/docs/concepts/containers/container-lifecycle-hooks.md#container-hooks/hook-handler-execution#p1`)
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md`
     - section "whats next"  (`content/en/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md#whats-next#l1`)
     - section "whats next", block p2  (`content/en/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md#whats-next#p2`)
   - `existing_knowledge_base/concepts/security/hardening-guide/scheduler.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "kube scheduler configuration > scheduler authentication authorization command line options"  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#kube-scheduler-configuration/scheduler-authentication-authorization-command-line-options`)
     - section "kube scheduler configuration > scheduler authentication authorization command line options", block p1  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#kube-scheduler-configuration/scheduler-authentication-authorization-command-line-options#p1`)
     - section "kube scheduler configuration > scheduler authentication authorization command line options", block l2  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#kube-scheduler-configuration/scheduler-authentication-authorization-command-line-options#l2`)
     - section "kube scheduler configuration > scheduler networking command line options"  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#kube-scheduler-configuration/scheduler-networking-command-line-options`)
     - section "kube scheduler configuration > scheduler networking command line options", block l1  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#kube-scheduler-configuration/scheduler-networking-command-line-options#l1`)
     - section "kube scheduler configuration > scheduler tls command line options"  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#kube-scheduler-configuration/scheduler-tls-command-line-options`)
     - section "kube scheduler configuration > scheduler tls command line options", block l1  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#kube-scheduler-configuration/scheduler-tls-command-line-options#l1`)
     - section "scheduling configurations for custom schedulers"  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#scheduling-configurations-for-custom-schedulers`)
     - section "scheduling configurations for custom schedulers", block p1  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#scheduling-configurations-for-custom-schedulers#p1`)
     - section "scheduling configurations for custom schedulers > key considerations"  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#scheduling-configurations-for-custom-schedulers/key-considerations`)
     - section "scheduling configurations for custom schedulers > key considerations", block l1  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#scheduling-configurations-for-custom-schedulers/key-considerations#l1`)
     - section "scheduling configurations for custom schedulers > key considerations", block p2  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#scheduling-configurations-for-custom-schedulers/key-considerations#p2`)
     - section "scheduling configurations for custom schedulers > key considerations", block p4  (`content/en/docs/concepts/security/hardening-guide/scheduler.md#scheduling-configurations-for-custom-schedulers/key-considerations#p4`)
   - `existing_knowledge_base/concepts/storage/projected-volumes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "clustertrustbundle projected volumes"  (`content/en/docs/concepts/storage/projected-volumes.md#clustertrustbundle-projected-volumes`)
     - section "clustertrustbundle projected volumes", block p2  (`content/en/docs/concepts/storage/projected-volumes.md#clustertrustbundle-projected-volumes#p2`)
     - section "clustertrustbundle projected volumes", block p3  (`content/en/docs/concepts/storage/projected-volumes.md#clustertrustbundle-projected-volumes#p3`)
     - section "clustertrustbundle projected volumes", block p4  (`content/en/docs/concepts/storage/projected-volumes.md#clustertrustbundle-projected-volumes#p4`)
     - section "clustertrustbundle projected volumes", block p7  (`content/en/docs/concepts/storage/projected-volumes.md#clustertrustbundle-projected-volumes#p7`)
     - section "clustertrustbundle projected volumes", block p8  (`content/en/docs/concepts/storage/projected-volumes.md#clustertrustbundle-projected-volumes#p8`)
     - section "podcertificate projected volumes"  (`content/en/docs/concepts/storage/projected-volumes.md#podcertificate-projected-volumes`)
     - section "podcertificate projected volumes", block p2  (`content/en/docs/concepts/storage/projected-volumes.md#podcertificate-projected-volumes#p2`)
     - section "podcertificate projected volumes", block l5  (`content/en/docs/concepts/storage/projected-volumes.md#podcertificate-projected-volumes#l5`)
     - section "securitycontext interactions"  (`content/en/docs/concepts/storage/projected-volumes.md#securitycontext-interactions`)
     - section "securitycontext interactions", block p1  (`content/en/docs/concepts/storage/projected-volumes.md#securitycontext-interactions#p1`)
   - `existing_knowledge_base/reference/_index.md`
     - section "encodings"  (`content/en/docs/reference/_index.md#encodings`)
     - section "encodings", block l2  (`content/en/docs/reference/_index.md#encodings#l2`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > podtopologylabels"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podtopologylabels`)
     - section "what does each admission controller do > podtopologylabels", block p3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podtopologylabels#p3`)
   - `existing_knowledge_base/tasks/configure-pod-container/static-pod.md`
     - section "create a static pod"  (`content/en/docs/tasks/configure-pod-container/static-pod.md#create-a-static-pod`)
     - section "create a static pod", block p1  (`content/en/docs/tasks/configure-pod-container/static-pod.md#create-a-static-pod#p1`)
     - section "create a static pod > filesystem hosted static pod manifest"  (`content/en/docs/tasks/configure-pod-container/static-pod.md#create-a-static-pod/filesystem-hosted-static-pod-manifest`)
     - section "create a static pod > filesystem hosted static pod manifest", block l3  (`content/en/docs/tasks/configure-pod-container/static-pod.md#create-a-static-pod/filesystem-hosted-static-pod-manifest#l3`)
     - section "create a static pod > web hosted static pod manifest"  (`content/en/docs/tasks/configure-pod-container/static-pod.md#create-a-static-pod/web-hosted-static-pod-manifest`)
     - section "create a static pod > web hosted static pod manifest", block l3  (`content/en/docs/tasks/configure-pod-container/static-pod.md#create-a-static-pod/web-hosted-static-pod-manifest#l3`)
     - section "whats next"  (`content/en/docs/tasks/configure-pod-container/static-pod.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/configure-pod-container/static-pod.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

