# Incoming document `k8s-eb88ef7c3ef920a36041781c0702bb4a77d5cf23-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `bfdfd603837b`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha bfdfd603837ba0e792e2f0ca8b6a7aa64be4ee07`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/windows-resource-management.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-06-06 ("Updating Windows intro and resource management pages (#34083)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/windows/intro.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "compatibility and limitations"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations`)
     - section "compatibility and limitations", block l2  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations#l2`)
     - section "compatibility and limitations > comparison with linux"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/comparison-with-linux`)
     - section "compatibility and limitations > comparison with linux", block l2  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/comparison-with-linux#l2`)
     - section "compatibility and limitations > comparison with linux", block p3  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/comparison-with-linux#p3`)
     - section "compatibility and limitations > command line options for the kubelet"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/command-line-options-for-the-kubelet`)
     - section "compatibility and limitations > command line options for the kubelet", block l2  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/command-line-options-for-the-kubelet#l2`)
     - section "compatibility and limitations > api compatibility > field compatibility for container specifications"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/api-compatibility/field-compatibility-for-container-specifications`)
     - section "compatibility and limitations > api compatibility > field compatibility for pod specifications"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/api-compatibility/field-compatibility-for-pod-specifications`)
     - section "compatibility and limitations > api compatibility > field compatibility for pod security context"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/api-compatibility/field-compatibility-for-pod-security-context`)
     - section "getting help and troubleshooting > reporting issues and feature requests"  (`content/en/docs/concepts/windows/intro.md#getting-help-and-troubleshooting/reporting-issues-and-feature-requests`)
     - section "getting help and troubleshooting > reporting issues and feature requests", block p1  (`content/en/docs/concepts/windows/intro.md#getting-help-and-troubleshooting/reporting-issues-and-feature-requests#p1`)
     - section "compatibility and limitations > node problem detector"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/node-problem-detector`)
     - section "compatibility and limitations > node problem detector", block p1  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/node-problem-detector#p1`)
     - section "compatibility and limitations > pause container"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/pause-container`)
     - section "compatibility and limitations > container runtimes"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/container-runtimes`)
     - section "compatibility and limitations > container runtimes > cri containerd"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/container-runtimes/cri-containerd`)
     - section "compatibility and limitations > container runtimes > mirantis container runtime"  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/container-runtimes/mirantis-container-runtime`)
     - section "compatibility and limitations > container runtimes > mirantis container runtime", block p1  (`content/en/docs/concepts/windows/intro.md#compatibility-and-limitations/container-runtimes/mirantis-container-runtime#p1`)
     - section "whats next"  (`content/en/docs/concepts/windows/intro.md#whats-next`)
     - section "whats next > deployment tools"  (`content/en/docs/concepts/windows/intro.md#whats-next/deployment-tools`)
     - section "whats next > windows distribution channels"  (`content/en/docs/concepts/windows/intro.md#whats-next/windows-distribution-channels`)
     - section "whats next > windows distribution channels", block p1  (`content/en/docs/concepts/windows/intro.md#whats-next/windows-distribution-channels#p1`)
     - section ""  (`content/en/docs/concepts/windows/intro.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

