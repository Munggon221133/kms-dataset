# Incoming document `syn-7aaa8cd36af8004d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Admission controllers are enabled using the --enable-admission-plugins flag.
- Value in the knowledge base: `--enable-admission-plugins`
- New information it adds: Operational guidance for applying the admission flag via static Pod manifests, kubeadm extraArgs and systemd, rolling out changes across HA replicas, webhook failure policy, and diagnosing rejected requests.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-7aaa8cd36af8004d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "lifecycle of a volume and claim > provisioning > dynamic", block p2  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/provisioning/dynamic#p2`) in `existing_knowledge_base/concepts/storage/persistent-volumes.md`
   - section "is there a recommended set of admission controllers to use", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#is-there-a-recommended-set-of-admission-controllers-to-use#p1`) in `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

