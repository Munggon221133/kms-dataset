# Incoming document `syn-714f303ca13944f7-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: To opt out of certificate renewal during kubeadm upgrade, pass --certificate-renewal=false.
- Value in the knowledge base: `--certificate-renewal=false`
- Value in this document: `--renew-certificates=false`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/reference/setup-tools/synthetic-714f303ca13944f7-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/kubeadm-upgrade.md`
     - section "kubeadm upgrade guidance", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade.md#kubeadm-upgrade-guidance#p4`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "automatic certificate renewal", block p4  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#automatic-certificate-renewal#p4`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
     - section "upgrading control plane nodes > call kubeadm upgrade", block p5  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes/call-kubeadm-upgrade#p5`)
3. `datasets/k8s-t0/docs/reference/setup-tools/synthetic-714f303ca13944f7-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

