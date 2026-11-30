# Incoming document `k8s-7639bfbf83a1f471b6e3be3736de922455807eae-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `1b491be2f5f4`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 1b491be2f5f4d81070fc8dc22f03f5ded0e647b7`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/run-application/access-api-from-pod.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-03-03 ("Move accessing API from within pod to tasks (#26601)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/access-cluster-api.md`
     - section "accessing the kubernetes api > accessing the api from within a pod"  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod`)
     - section "accessing the kubernetes api > accessing the api from within a pod", block p1  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod#p1`)
     - section "accessing the kubernetes api > accessing the api from within a pod", block p2  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod#p2`)
     - section "accessing the kubernetes api > accessing the api from within a pod > using official client libraries"  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/using-official-client-libraries`)
     - section "accessing the kubernetes api > accessing the api from within a pod > using official client libraries", block p1  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/using-official-client-libraries#p1`)
     - section "accessing the kubernetes api > accessing the api from within a pod > using official client libraries", block l2  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/using-official-client-libraries#l2`)
     - section "accessing the kubernetes api > accessing the api from within a pod > using official client libraries", block p3  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/using-official-client-libraries#p3`)
     - section "accessing the kubernetes api > accessing the api from within a pod > directly accessing the rest api"  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/directly-accessing-the-rest-api`)
     - section "accessing the kubernetes api > accessing the api from within a pod > directly accessing the rest api", block p1  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/directly-accessing-the-rest-api#p1`)
     - section "accessing the kubernetes api > accessing the api from within a pod > directly accessing the rest api", block p2  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/directly-accessing-the-rest-api#p2`)
     - section "accessing the kubernetes api > accessing the api from within a pod > directly accessing the rest api", block p3  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/directly-accessing-the-rest-api#p3`)
     - section "accessing the kubernetes api > accessing the api from within a pod > directly accessing the rest api", block p4  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/directly-accessing-the-rest-api#p4`)
     - section "accessing the kubernetes api > accessing the api from within a pod > using kubectl proxy"  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/using-kubectl-proxy`)
     - section "accessing the kubernetes api > accessing the api from within a pod > using kubectl proxy", block p1  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/using-kubectl-proxy#p1`)
     - section "accessing the kubernetes api > accessing the api from within a pod > without using a proxy"  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/without-using-a-proxy`)
     - section "accessing the kubernetes api > accessing the api from within a pod > without using a proxy", block p1  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/without-using-a-proxy#p1`)
     - section "accessing the kubernetes api > accessing the api from within a pod > without using a proxy", block c2  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/without-using-a-proxy#c2`)
     - section "accessing the kubernetes api > accessing the api from within a pod > without using a proxy", block p3  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/without-using-a-proxy#p3`)
     - section "accessing the kubernetes api > accessing the api from within a pod > without using a proxy", block c4  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md#accessing-the-kubernetes-api/accessing-the-api-from-within-a-pod/without-using-a-proxy#c4`)
     - section ""  (`content/en/docs/tasks/administer-cluster/access-cluster-api.md`)

Machine-readable version: `expected.json`.

