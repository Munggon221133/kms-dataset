# Incoming document `k8s-6145b61f00a493161344b42ae9ec2bbd7f8a03c5-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `487e9324b6fe`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 487e9324b6fe7eb26e0102731e90dfe3aa74358c`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/windows/user-guide-windows-containers.md` after a documentation change made on 2021-05-24 ("Add line breaks in Markdown code").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/setup/production-environment/container-runtimes.md`
     - section "container runtimes > containerd"  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/containerd`)
     - section "container runtimes > containerd", block l6  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/containerd#l6`)
     - section "container runtimes > containerd", block p7  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/containerd#p7`)
     - section "container runtimes > cri o"  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/cri-o`)
     - section "container runtimes > cri o", block p11  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/cri-o#p11`)
     - section "container runtimes > cri o", block p16  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/cri-o#p16`)
     - section "container runtimes > docker"  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/docker`)
     - section "container runtimes > docker", block l1  (`content/en/docs/setup/production-environment/container-runtimes.md#container-runtimes/docker#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

