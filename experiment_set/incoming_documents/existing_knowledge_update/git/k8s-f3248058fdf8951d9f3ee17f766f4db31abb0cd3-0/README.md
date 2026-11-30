# Incoming document `k8s-f3248058fdf8951d9f3ee17f766f4db31abb0cd3-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `dc714f7fb08c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha dc714f7fb08c833c9912e020ee3fc2d317ea0a65`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md` after a documentation change made on 2022-11-09 ("Reword tasks relating to ServiceAccounts").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md`
     - section "intro"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#_intro#p1`)
     - section "intro", block p2  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#_intro#p3`)
     - section "before you begin"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#before-you-begin#p1`)
     - section "use the default service account to access the api server"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server`)
     - section "use the default service account to access the api server", block p1  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p1`)
     - section "use the default service account to access the api server", block p2  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p2`)
     - section "use the default service account to access the api server", block p3  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p3`)
     - section "use the default service account to access the api server", block p5  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p5`)
     - section "use the default service account to access the api server", block p7  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p7`)
     - section "add imagepullsecrets to a service account"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block p1  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#p1`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block p3  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#p3`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block c4  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#c4`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block p8  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#p8`)
     - section "whats next"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#whats-next`)
     - section "whats next", block l2  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#whats-next#l2`)
     - section "use multiple service accounts"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts`)
     - section "use multiple service accounts", block p1  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p1`)
     - section "use multiple service accounts", block c11  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#c11`)
     - section "use multiple service accounts", block p12  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p12`)
     - section "use multiple service accounts", block p13  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p13`)
     - section "use multiple service accounts", block p14  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p14`)
     - section "use multiple service accounts", block p15  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p15`)
     - section "use multiple service accounts", block p16  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p16`)
     - section "use multiple service accounts", block p17  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p17`)
     - section "manually create a service account api token"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#manually-create-a-service-account-api-token`)
     - section "manually create a service account api token", block p1  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#manually-create-a-service-account-api-token#p1`)
     - section "manually create a service account api token", block p3  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#manually-create-a-service-account-api-token#p3`)
     - section "manually create a service account api token", block p4  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#manually-create-a-service-account-api-token#p4`)
     - section "add imagepullsecrets to a service account > create an imagepullsecret"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/create-an-imagepullsecret`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block c6  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#c6`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block p7  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#p7`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block c9  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#c9`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block p10  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#p10`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block c11  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#c11`)
     - section "add imagepullsecrets to a service account > verify imagepullsecrets was added to pod spec"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/verify-imagepullsecrets-was-added-to-pod-spec`)
     - section "service account token volume projection"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-token-volume-projection`)
     - section "service account token volume projection", block l3  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-token-volume-projection#l3`)
     - section "service account token volume projection", block p4  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-token-volume-projection#p4`)
     - section "service account token volume projection", block p5  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-token-volume-projection#p5`)
     - section "service account token volume projection", block p9  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-token-volume-projection#p9`)
     - section "service account token volume projection", block p10  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-token-volume-projection#p10`)
     - section "service account issuer discovery"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-issuer-discovery`)
     - section "service account issuer discovery", block p2  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-issuer-discovery#p2`)
     - section "service account issuer discovery", block p4  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-issuer-discovery#p4`)
     - section "service account issuer discovery", block p5  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-issuer-discovery#p5`)
     - section "service account issuer discovery", block p6  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-issuer-discovery#p6`)
     - section "service account issuer discovery", block p7  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-issuer-discovery#p7`)
     - section "service account issuer discovery", block p10  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#service-account-issuer-discovery#p10`)
     - section "use the default service account to access the api server"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server`)
     - section ""  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md`)
     - section "add imagepullsecrets to a service account"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account`)

Machine-readable version: `expected.json`.

