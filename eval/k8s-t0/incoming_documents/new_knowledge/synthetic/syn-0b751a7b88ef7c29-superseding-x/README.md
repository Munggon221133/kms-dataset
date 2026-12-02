# Incoming document `syn-0b751a7b88ef7c29-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The kubelet reserves resources via the --system-reserved and --kube-reserved options.
- Value in the knowledge base: `--system-reserved`
- Value in this document: `--system-reservations`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/policy/synthetic-0b751a7b88ef7c29-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/policy/pid-limiting.md`
     - section "node pid limits", block p1  (`content/en/docs/concepts/policy/pid-limiting.md#node-pid-limits#p1`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/cpu-management-policies.md`
     - section "cpu management policies > static policy", block p4  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p4`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/reserve-compute-resources.md`
     - section "node allocatable > explicitly reserved cpu list", block p3  (`content/en/docs/tasks/administer-cluster/reserve-compute-resources.md#node-allocatable/explicitly-reserved-cpu-list#p3`)
3. `datasets/k8s-t0/docs/concepts/policy/synthetic-0b751a7b88ef7c29-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

