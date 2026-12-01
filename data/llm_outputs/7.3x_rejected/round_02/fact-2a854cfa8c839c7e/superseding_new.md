---
title: Apply PodSecurityPolicy to workloads
content_type: concept
---

PodSecurityPolicy was an admission resource used by clusters to validate and default Pod security settings. An administrator created policies describing allowed privileges, volume types, user IDs, Linux capabilities, and other controls. A request to create a Pod was admitted only when the requesting user could use a policy that permitted the Pod's settings.

## Grant policy access

A PodSecurityPolicy object did not enforce itself. The admission controller had to be enabled in the API server, and RBAC had to authorize users or service accounts to use an appropriate policy. From Kubernetes v1.21, the required permission is the `admit verb` rather than the `use verb` on the `podsecuritypolicies` resource.

A RoleBinding or ClusterRoleBinding grants the permission to a subject. For example, a cluster role can grant a workload controller access to a named policy:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: restricted-pod-policy
rules:
- apiGroups: ["policy"]
  resources: ["podsecuritypolicies"]
  resourceNames: ["restricted"]
  verbs: ["admit"]
```

Bind the role only to identities that need to create Pods governed by that policy. A policy that permits privileged mode, host networking, or host path mounts can give a workload substantial access to the node. Avoid granting a permissive policy to a broad group simply to make Pod creation succeed.

## Understand admission behavior

At admission time, the API server evaluates policies the user is authorized to use. The policy can apply defaults such as a run-as user or allowed volume types, then validate the resulting Pod specification. If no policy authorizes the request, Pod creation fails. Existing Pods are not necessarily revalidated in the same way when policy configuration changes, so assess current workloads as well as new deployments.

To diagnose a rejected Pod, inspect the API error and the identity that submitted the request. The user creating a Deployment may differ from the service account used by the Pods at runtime. Test access explicitly:

```bash
kubectl auth can-i admit podsecuritypolicies.policy/restricted --as=system:serviceaccount:apps:deployer
```

Also check that the API server has the relevant admission plugin enabled and that the policy name in the RBAC rule matches an existing policy. A successful authorization check does not guarantee that the Pod complies with every policy constraint.

## Plan migration and lifecycle

PodSecurityPolicy was removed from Kubernetes after its deprecation period. Clusters using older releases should treat it as a legacy control and plan migration to newer Pod security mechanisms, such as Pod Security Admission or an admission policy solution supported by the distribution. Recreate the intended restrictions, test representative workloads, and account for namespace and service-account boundaries before disabling the legacy plugin.

Do not rely on PodSecurityPolicy as the sole protection for a node or cluster. Combine admission controls with least-privilege RBAC, runtime isolation, and monitoring. Keep policy definitions under version control and review changes that broaden capabilities, volumes, host access, or allowed user IDs.
