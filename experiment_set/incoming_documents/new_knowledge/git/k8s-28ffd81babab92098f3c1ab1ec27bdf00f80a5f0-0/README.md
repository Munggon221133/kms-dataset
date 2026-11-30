# Incoming document `k8s-28ffd81babab92098f3c1ab1ec27bdf00f80a5f0-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `a8621cd3e06f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a8621cd3e06f8c40ebe9223b4a6f44c66502781b`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/labels-annotations-taints/audit-annotations.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-03-07 ("Add documentation on pod-security.kubernetes.io annotations").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/labels-annotations-taints.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "kubernetesioarch"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesioarch`)
     - section "kubernetesioos"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesioos`)
     - section "kubernetesiometadataname"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesiometadataname`)
     - section "betakubernetesioarch deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#betakubernetesioarch-deprecated`)
     - section "betakubernetesioos deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#betakubernetesioos-deprecated`)
     - section "kubernetesiohostname"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesiohostname`)
     - section "kubernetesiochange cause"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesiochange-cause`)
     - section "kubernetesiodescription"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesiodescription`)
     - section "kubernetesioenforce mountable secrets"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesioenforce-mountable-secrets`)
     - section "controllerkubernetesiopod deletion cost"  (`content/en/docs/reference/labels-annotations-taints.md#controllerkubernetesiopod-deletion-cost`)
     - section "betakubernetesioinstance type deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#betakubernetesioinstance-type-deprecated`)
     - section "nodekubernetesioinstance type"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesioinstance-type`)
     - section "failure domainbetakubernetesioregion deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#failure-domainbetakubernetesioregion-deprecated`)
     - section "failure domainbetakubernetesiozone deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#failure-domainbetakubernetesiozone-deprecated`)
     - section "statefulsetkubernetesiopod name"  (`content/en/docs/reference/labels-annotations-taints.md#statefulsetkubernetesiopod-name`)
     - section "topologykubernetesioregion"  (`content/en/docs/reference/labels-annotations-taints.md#topologykubernetesioregion`)
     - section "topologykubernetesiozone"  (`content/en/docs/reference/labels-annotations-taints.md#topologykubernetesiozone`)
     - section "volumebetakubernetesiostorage provisioner deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#volumebetakubernetesiostorage-provisioner-deprecated`)
     - section "volumekubernetesiostorage provisioner"  (`content/en/docs/reference/labels-annotations-taints.md#volumekubernetesiostorage-provisioner`)
     - section "nodekubernetesiowindows build"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesiowindows-build`)
     - section "servicekubernetesioheadless"  (`content/en/docs/reference/labels-annotations-taints.md#servicekubernetesioheadless`)
     - section "kubernetesioservice name"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesioservice-name`)
     - section "endpointslicekubernetesiomanaged by"  (`content/en/docs/reference/labels-annotations-taints.md#endpointslicekubernetesiomanaged-by`)
     - section "endpointslicekubernetesioskip mirror"  (`content/en/docs/reference/labels-annotations-taints.md#endpointslicekubernetesioskip-mirror`)
     - section "servicekubernetesioservice proxy name"  (`content/en/docs/reference/labels-annotations-taints.md#servicekubernetesioservice-proxy-name`)
     - section "experimentalwindowskubernetesioisolation type deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#experimentalwindowskubernetesioisolation-type-deprecated`)
     - section "ingressclasskubernetesiois default class"  (`content/en/docs/reference/labels-annotations-taints.md#ingressclasskubernetesiois-default-class`)
     - section "kubernetesioingressclass deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#kubernetesioingressclass-deprecated`)
     - section "storageclasskubernetesiois default class"  (`content/en/docs/reference/labels-annotations-taints.md#storageclasskubernetesiois-default-class`)
     - section "alphakubernetesioprovided node ip"  (`content/en/docs/reference/labels-annotations-taints.md#alphakubernetesioprovided-node-ip`)
     - section "batchkubernetesiojob completion index"  (`content/en/docs/reference/labels-annotations-taints.md#batchkubernetesiojob-completion-index`)
     - section "kubectlkubernetesiodefault container"  (`content/en/docs/reference/labels-annotations-taints.md#kubectlkubernetesiodefault-container`)
     - section "endpointskubernetesioover capacity"  (`content/en/docs/reference/labels-annotations-taints.md#endpointskubernetesioover-capacity`)
     - section "batchkubernetesiojob tracking"  (`content/en/docs/reference/labels-annotations-taints.md#batchkubernetesiojob-tracking`)
     - section "scheduleralphakubernetesiopreferavoidpods deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#scheduleralphakubernetesiopreferavoidpods-deprecated`)
     - section "nodekubernetesionot ready"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesionot-ready`)
     - section "nodekubernetesiounreachable"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesiounreachable`)
     - section "nodekubernetesiounschedulable"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesiounschedulable`)
     - section "nodekubernetesiomemory pressure"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesiomemory-pressure`)
     - section "nodekubernetesiodisk pressure"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesiodisk-pressure`)
     - section "nodekubernetesionetwork unavailable"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesionetwork-unavailable`)
     - section "nodekubernetesiopid pressure"  (`content/en/docs/reference/labels-annotations-taints.md#nodekubernetesiopid-pressure`)
     - section "nodecloudproviderkubernetesiouninitialized"  (`content/en/docs/reference/labels-annotations-taints.md#nodecloudproviderkubernetesiouninitialized`)
     - section "nodecloudproviderkubernetesioshutdown"  (`content/en/docs/reference/labels-annotations-taints.md#nodecloudproviderkubernetesioshutdown`)
     - section "pod securitykubernetesioenforce"  (`content/en/docs/reference/labels-annotations-taints.md#pod-securitykubernetesioenforce`)
     - section "pod securitykubernetesioenforce version"  (`content/en/docs/reference/labels-annotations-taints.md#pod-securitykubernetesioenforce-version`)
     - section "pod securitykubernetesioaudit"  (`content/en/docs/reference/labels-annotations-taints.md#pod-securitykubernetesioaudit`)
     - section "pod securitykubernetesioaudit version"  (`content/en/docs/reference/labels-annotations-taints.md#pod-securitykubernetesioaudit-version`)
     - section "pod securitykubernetesiowarn"  (`content/en/docs/reference/labels-annotations-taints.md#pod-securitykubernetesiowarn`)
     - section "pod securitykubernetesiowarn version"  (`content/en/docs/reference/labels-annotations-taints.md#pod-securitykubernetesiowarn-version`)
     - section "seccompsecurityalphakubernetesiopod deprecated"  (`content/en/docs/reference/labels-annotations-taints.md#seccompsecurityalphakubernetesiopod-deprecated`)
     - section "containerseccompsecurityalphakubernetesioname"  (`content/en/docs/reference/labels-annotations-taints.md#containerseccompsecurityalphakubernetesioname`)
     - section ""  (`content/en/docs/reference/labels-annotations-taints.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

