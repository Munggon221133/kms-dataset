# Incoming document `k8s-f92af2c78f1223eaf1bb44b7c11c9da467ad3523-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b57fdb06da09`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b57fdb06da098097e644655961f679248d3a4d71`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/configure-pod-initialization.md` after a documentation change made on 2023-02-27 ("Add code block in page configure-persistent-volume-storage, configure-pod-configmap.md, configure-pod-initialization").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/configure-pod-container/configure-persistent-volume-storage.md`
     - section "intro"  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#_intro`)
     - section "intro", block l2  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#_intro#l2`)
     - section "before you begin"  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#before-you-begin#l1`)
     - section "create a persistentvolume"  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-persistentvolume`)
     - section "create a persistentvolume", block c11  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-persistentvolume#c11`)
     - section "create a persistentvolumeclaim"  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-persistentvolumeclaim`)
     - section "create a persistentvolumeclaim", block c5  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-persistentvolumeclaim#c5`)
     - section "create a persistentvolumeclaim", block c10  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-persistentvolumeclaim#c10`)
     - section "create a persistentvolumeclaim", block c14  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-persistentvolumeclaim#c14`)
     - section "create a pod"  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-pod`)
     - section "create a pod", block c14  (`content/en/docs/tasks/configure-pod-container/configure-persistent-volume-storage.md#create-a-pod#c14`)
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "intro"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#_intro`)
     - section "intro", block p2  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#_intro#p2`)
     - section "create a configmap > create a configmap using kubectl create configmap > create a configmap from a directory"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#create-a-configmap/create-a-configmap-using-kubectl-create-configmap/create-a-configmap-from-a-directory`)
     - section "create a configmap > create a configmap using kubectl create configmap > create a configmap from a directory", block p2  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#create-a-configmap/create-a-configmap-using-kubectl-create-configmap/create-a-configmap-from-a-directory#p2`)
     - section "define container environment variables using configmap data > define a container environment variable with data from a single configmap"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#define-container-environment-variables-using-configmap-data/define-a-container-environment-variable-with-data-from-a-single-configmap`)
     - section "define container environment variables using configmap data > define a container environment variable with data from a single configmap", block l1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#define-container-environment-variables-using-configmap-data/define-a-container-environment-variable-with-data-from-a-single-configmap#l1`)
     - section "add configmap data to a volume"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#add-configmap-data-to-a-volume`)
     - section "add configmap data to a volume", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#add-configmap-data-to-a-volume#p1`)
     - section "add configmap data to a volume > populate a volume with data stored in a configmap"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#add-configmap-data-to-a-volume/populate-a-volume-with-data-stored-in-a-configmap`)
     - section "add configmap data to a volume > populate a volume with data stored in a configmap", block p7  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#add-configmap-data-to-a-volume/populate-a-volume-with-data-stored-in-a-configmap#p7`)
     - section "add configmap data to a volume > mounted configmaps are updated automatically"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#add-configmap-data-to-a-volume/mounted-configmaps-are-updated-automatically`)
     - section "add configmap data to a volume > mounted configmaps are updated automatically", block p3  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#add-configmap-data-to-a-volume/mounted-configmaps-are-updated-automatically#p3`)
     - section "optional configmaps"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#optional-configmaps`)
     - section "optional configmaps", block c3  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#optional-configmaps#c3`)
     - section "optional configmaps", block c6  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#optional-configmaps#c6`)
     - section "optional configmaps > mounted configmaps are updated automatically"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#optional-configmaps/mounted-configmaps-are-updated-automatically`)
     - section "optional configmaps > mounted configmaps are updated automatically", block p3  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#optional-configmaps/mounted-configmaps-are-updated-automatically#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

