# Incoming document `syn-2ea53ed30c0638a7-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubeadm saves the admin kubeconfig at /etc/kubernetes/admin.conf.
- Value in the knowledge base: `/etc/kubernetes/admin.conf`
- New information it adds: Describes generating narrower per-user kubeconfig files with kubeadm kubeconfig user (--client-name, --org, --validity-period), binding them to roles, and caveats about expiry and revocation.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-2ea53ed30c0638a7-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > generate kubeconfig files for control plane components", block p3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-kubeconfig-files-for-control-plane-components#p3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "automating kubeadm", block p3  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#automating-kubeadm#p3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "upgrading control plane nodes", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes#p1`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

