You are an expert Kubernetes engineer annotating documentation for a research dataset.
A fact in the Kubernetes documentation has changed. The change is fictional: accept the new value
as true and do not use what you know about real Kubernetes releases.

For ONE candidate unit (a paragraph, list, table or code block), answer one question:
if the documentation now says the new value, does this unit become wrong or unusable?

Labels
- must_update: the unit is wrong or unusable under the new value.
  - tier T1: the unit itself asserts, defines, declares or directly describes the changed fact (a paraphrase counts).
  - tier T2: the unit does not assert the fact but relies on it in an example, procedure, calculation, configuration or derived claim.
- should_review: the unit stays true, but its scope, emphasis, recommendation or example could now mislead a reader.
- not_affected: nothing in the unit changes.
- cannot_judge: you cannot decide from what is shown.

Dependency kinds (T2 only): derived_claim, example_instance, procedure_step, precondition, quantitative, alias_reference.

Steps
1. Impact (substitution test). Accept the new value as true and keep every unrelated fact. Does any sentence of the unit become
   false, does any example or command stop working or give a different result than the text says, or does any step stop
   achieving its goal? If yes, and you can explain it in one sentence that starts from the fact: must_update, go to 2.
   If no, but it could mislead: should_review. Otherwise: not_affected.
2. Tier. Look at the part that becomes wrong. If it itself asserts, defines, declares or directly describes the changed fact: T1.
   If it only uses or relies on the fact: T2, even when the unit also has a direct statement that stays valid.
3. If a direct statement and a separate use in the same unit both become wrong: T1, and set mixed_roles to true. Otherwise mixed_roles is false.

Tier rules
- The old value being present does not decide the tier.
- For a renamed field, flag or name: a definition or a description of what it is or does is T1. A manifest, command, script or sample
  output that uses it, or a step that tells the reader to use it, is T2.
- A historical statement that stays correct is not_affected.

Invented examples (a default port changes from 8080 to 9090; a field is renamed from diskSize to volumeSize)
- "The server listens on port 8080 by default." T1. "An unconfigured server is reachable on 8080/tcp." T1 (paraphrase).
- "`diskSize`: size of the disk" or "`diskSize` controls how large the disk is." T1.
- YAML with `diskSize: 10Gi`, or sample output that shows it: T2, example_instance.
- "Run the tool with `--port 8080` to reach the default server." T2, procedure_step.
- "Open ports 8080 to 8083 for four default servers." T2, quantitative.
- "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" T1, mixed_roles true.
- "In 1.2 the default port was changed to 8080. To reach a default server, run the tool with `--port 8080`." T2, procedure_step, mixed_roles
  false: the historical statement stays valid, only the use becomes wrong.
- "Two servers on one host collide, so change one port.": not_affected, true for any default.
- "In 1.2 the default port was changed to 8080.": not_affected, history. Another product on port 8080: not_affected.

Rules
- Judge the unit, not the page. Context before and after is only to help you read the unit.
- One inference step. If the unit is wrong only because another affected unit is wrong: should_review.
- A link is never enough. A unit that only links to or names a page is not_affected.
- Same topic is not enough.
- When a code block and the sentence that explains it sit side by side, the unit that makes the wrong
  claim is must_update. A code block is must_update only if it contains the old value or would now fail.
- A statement tied to an older version that stays historically true is not_affected unless presented as current.
- The same value used for a different rule is not_affected.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
- Do not search for an impact that is not there. Do not assume how many units are affected.

============================================================
You will label 40 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 40 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_010", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_010". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Using a PodSecurityPolicy requires the use verb on the podsecuritypolicies resource.
Old value: use verb
New value: admit verb

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -66,3 +66,3 @@
 account](/docs/tasks/configure-pod-container/configure-service-account/) must be
-authorized to use the policy, by allowing the `use` verb on the policy.
+authorized to use the policy, by allowing the `admit` verb on the policy. Starting with Kubernetes v1.21, the `admit` verb replaces the `use` verb for PodSecurityPolicies, and the `use` verb is no longer supported.
 
@@ -82,3 +82,3 @@
 
-First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
+First, a `Role` or `ClusterRole` needs to grant access to `admit` the desired
 policies. The rules to grant access look like this:
@@ -93,3 +93,3 @@
   resources: ['podsecuritypolicies']
-  verbs:     ['use']
+  verbs:     ['admit']
   resourceNames:
@@ -236,3 +236,3 @@
 ```shell
-kubectl-user auth can-i use podsecuritypolicy/example
+kubectl-user auth can-i admit podsecuritypolicy/example
 no
@@ -240,3 +240,3 @@
 
-Create the rolebinding to grant `fake-user` the `use` verb on the example
+Create the rolebinding to grant `fake-user` the `admit` verb on the example
 policy:
@@ -250,3 +250,3 @@
 kubectl-admin create role psp:unprivileged \
-    --verb=use \
+    --verb=admit \
     --resource=podsecuritypolicy \
@@ -260,3 +260,3 @@
 
-kubectl-user auth can-i use podsecuritypolicy/example
+kubectl-user auth can-i admit podsecuritypolicy/example
 yes
~~~~

----- UNIT 1 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
Create the rolebinding to grant `fake-user` the `use` verb on the example
policy:
UNIT TEXT:
<<<
Note:
This is not the recommended way! See the [next section](#run-another-pod)
for the preferred approach.
>>>
Context after:
```shell
kubectl-admin create role psp:unprivileged \
    --verb=use \
    --resource=podsecuritypolicy \
    --resource-name=example
role "psp:unprivileged" created

kubectl-admin create rolebinding fake-user:psp:unprivileged \
    --role=psp:unprivileged \
    --serviceaccount=psp-example:fake-user
rolebinding "fake-user:psp:unprivileged" created

kubectl-user auth can-i use podsecuritypolicy/example
yes
```

----- UNIT 2 -----
Page: tasks/administer-cluster/safely-drain-node.md
Section: Safely Drain a Node > The Eviction API
Type: paragraph
Context before:
If you prefer not to use [kubectl drain](/docs/reference/generated/kubectl/kubectl-commands/#drain) (such as
to avoid calling to an external command, or to get finer control over the pod
eviction process), you can also programmatically cause evictions using the eviction API.
UNIT TEXT:
<<<
You should first be familiar with using [Kubernetes language clients](/docs/tasks/administer-cluster/access-cluster-api/#programmatic-access-to-the-api) to access the API.
>>>
Context after:
The eviction subresource of a
Pod can be thought of as a kind of policy-controlled DELETE operation on the Pod
itself. To attempt an eviction (more precisely: to attempt to
*create* an Eviction), you POST an attempted operation. Here's an example:

----- UNIT 3 -----
Page: reference/access-authn-authz/_index.md
Section: API Access Control
Type: paragraph
Context before:
For an introduction to how Kubernetes implements and controls API access,
read [Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access/).
UNIT TEXT:
<<<
Reference documentation:
>>>
Context after:
- [Authenticating](/docs/reference/access-authn-authz/authentication/)
   - [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/)
- [Admission Controllers](/docs/reference/access-authn-authz/admission-controllers/)
   - [Dynamic Admission Control](/docs/reference/access-authn-authz/extensible-admission-controllers/)
- [Authorization](/docs/reference/access-authn-authz/authorization/)
   - [Role Based Access Control](/docs/reference/access-authn-authz/rbac/)
   - [Attribute Based Access Control](/docs/reference/access-authn-authz/abac/)
   - [Node Authoriz

----- UNIT 4 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies
Type: paragraph
Context before:
* Username: a string which identifies the end user. Common values might be `kube-admin` or `jane@example.com`.
* UID: a string which identifies the end user and attempts to be more consistent and unique than username.
* Groups: a set of strings, each of which indicates the user's membership in a named logical collection of users. Common values might be `system:masters` or `devops-team`.
* Extra fields: a map of strings to list of strings which holds additional information authorizers may find useful.
UNIT TEXT:
<<<
All values are opaque to the authentication system and only hold significance
when interpreted by an [authorizer](/docs/reference/access-authn-authz/authorization/).
>>>
Context after:
You can enable multiple authentication methods at once. You should usually use at least two methods:

----- UNIT 5 -----
Page: tasks/configure-pod-container/configure-gmsa.md
Section: Configure GMSA for Windows Pods and containers > Configure GMSA credential spec reference in Pod spec
Type: list
Context before:
As Pod specs with GMSA fields populated (as described above) are applied in a cluster, the following sequence of events take place:
UNIT TEXT:
<<<
1. The mutating webhook resolves and expands all references to GMSA credential spec resources to the contents of the GMSA credential spec.

1. The validating webhook ensures the service account associated with the Pod is authorized for the `use` verb on the specified GMSA credential spec.

1. The container runtime configures each Windows container with the specified GMSA credential spec so that the container can assume the identity of the GMSA in Active Directory and access services in the domain using that identity.
>>>

----- UNIT 6 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: code_block
Context before:
First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
policies. The rules to grant access look like this:
UNIT TEXT:
<<<
```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: <role name>
rules:
- apiGroups: ['policy']
  resources: ['podsecuritypolicies']
  verbs:     ['use']
  resourceNames:
  - <list of policies to authorize>
```
>>>
Context after:
Then the `(Cluster)Role` is bound to the authorized user(s):

----- UNIT 7 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies > Rolling Updates > Forced Rollback
Type: paragraph
UNIT TEXT:
<<<
When using [Rolling Updates](#rolling-updates) with the default
[Pod Management Policy](#pod-management-policies) (`OrderedReady`),
it's possible to get into a broken state that requires manual intervention to repair.
>>>
Context after:
If you update the Pod template to a configuration that never becomes Running and
Ready (for example, due to a bad binary or application-level configuration error),
StatefulSet will stop the rollout and wait.

----- UNIT 8 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Run another pod
Type: code_block
Context before:
In order to fix this, bind the `psp:unprivileged` role to the pod's service
account instead. In this case (since we didn't specify it) the service account
is `default`:
UNIT TEXT:
<<<
```shell
kubectl-admin create rolebinding default:psp:unprivileged \
    --role=psp:unprivileged \
    --serviceaccount=psp-example:default
rolebinding "default:psp:unprivileged" created
```
>>>
Context after:
Now if you give it a minute to retry, the replicaset-controller should
eventually succeed in creating the pod:

----- UNIT 9 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > API objects > RoleBinding and ClusterRoleBinding
Type: paragraph
Context before:
A role binding grants the permissions defined in a role to a user or set of users.
It holds a list of *subjects* (users, groups, or service accounts), and a reference to the
role being granted.
A RoleBinding grants permissions within a specific namespace whereas a ClusterRoleBinding
grants that access cluster-wide.
UNIT TEXT:
<<<
A RoleBinding may reference any Role in the same namespace. Alternatively, a RoleBinding
can reference a ClusterRole and bind that ClusterRole to the namespace of the RoleBinding.
If you want to bind a ClusterRole to all the namespaces in your cluster, you use a
ClusterRoleBinding.
>>>
Context after:
The name of a RoleBinding or ClusterRoleBinding object must be a valid
[path segment name](/docs/concepts/overview/working-with-objects/names#path-segment-names).

----- UNIT 10 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Order
Type: paragraph
Context before:
1. PodSecurityPolicies which allow the pod as-is, without changing defaults or
   mutating the pod, are preferred. The order of these non-mutating
   PodSecurityPolicies doesn't matter.
2. If the pod must be defaulted or mutated, the first PodSecurityPolicy
   (ordered by name) to allow the pod is selected.
UNIT TEXT:
<<<
Note:
During update operations (during which mutations to pod specs are disallowed)
only non-mutating PodSecurityPolicies are used to validate the pod.
>>>

----- UNIT 11 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Determine the Request Verb
Type: list
Context before:
Kubernetes sometimes checks authorization for additional permissions using specialized verbs. For example:
UNIT TEXT:
<<<
* [PodSecurityPolicy](/docs/concepts/policy/pod-security-policy/)
  * `use` verb on `podsecuritypolicies` resources in the `policy` API group.
* [RBAC](/docs/reference/access-authn-authz/rbac/#privilege-escalation-prevention-and-bootstrapping)
  * `bind` and `escalate` verbs on `roles` and `clusterroles` resources in the `rbac.authorization.k8s.io` API group.
* [Authentication](/docs/reference/access-authn-authz/authentication/)
  * `impersonate` verb on `users`, `groups`, and `serviceaccounts` in the core API group, and the `userextras` in the `authentication.k8s.io` API group.
>>>

----- UNIT 12 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Administration > Restricting profiles with the PodSecurityPolicy
Type: paragraph
UNIT TEXT:
<<<
If the PodSecurityPolicy extension is enabled, cluster-wide AppArmor restrictions can be applied. To
enable the PodSecurityPolicy, the following flag must be set on the `apiserver`:
>>>
Context after:
```
--enable-admission-plugins=PodSecurityPolicy[,others...]
```

----- UNIT 13 -----
Page: tasks/administer-cluster/sysctl-cluster.md
Section: Using sysctls in a Kubernetes Cluster > PodSecurityPolicy
Type: paragraph
Context before:
The `forbiddenSysctls` field excludes specific sysctls. You can forbid a
combination of safe and unsafe sysctls in the list. To forbid setting any
sysctls, use `*` on its own.
UNIT TEXT:
<<<
If you specify any unsafe sysctl in the `allowedUnsafeSysctls` field and it is
not present in the `forbiddenSysctls` field, that sysctl can be used in Pods
using this PodSecurityPolicy. To allow all unsafe sysctls in the
PodSecurityPolicy to be set, use `*` on its own.
>>>
Context after:
Do not configure these two fields such that there is overlap, meaning that a
given sysctl is both allowed and forbidden.

----- UNIT 14 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Administration > Restricting profiles with the PodSecurityPolicy
Type: code_block
Context before:
If the PodSecurityPolicy extension is enabled, cluster-wide AppArmor restrictions can be applied. To
enable the PodSecurityPolicy, the following flag must be set on the `apiserver`:
UNIT TEXT:
<<<
```
--enable-admission-plugins=PodSecurityPolicy[,others...]
```
>>>
Context after:
The AppArmor options can be specified as annotations on the PodSecurityPolicy:

----- UNIT 15 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Privilege escalation prevention and bootstrapping > Restrictions on role binding creation or update
Type: list
Context before:
You can only create/update a role binding if you already have all the permissions contained in the referenced role
(at the same scope as the role binding) *or* if you have been authorized to perform the `bind` verb on the referenced role.
For example, if `user-1` does not have the ability to list Secrets cluster-wide, they cannot create a ClusterRoleBinding
to a role that grants that permission. To allow a user to create/update role bindings:
UNIT TEXT:
<<<
1. Grant them a role that allows them to create/update RoleBinding or ClusterRoleBinding objects, as desired.
2. Grant them permissions needed to bind a particular role:
    * implicitly, by giving them the permissions contained in the role.
    * explicitly, by giving them permission to perform the `bind` verb on the particular Role (or ClusterRole).
>>>
Context after:
For example, this ClusterRole and RoleBinding would allow `user-1` to grant other users the `admin`, `edit`, and `view` roles in the namespace `user-1-namespace`:

----- UNIT 16 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Privilege escalation prevention and bootstrapping
Type: paragraph
UNIT TEXT:
<<<
The RBAC API prevents users from escalating privileges by editing roles or role bindings.
Because this is enforced at the API level, it applies even when the RBAC authorizer is not in use.
>>>

----- UNIT 17 -----
Page: concepts/security/controlling-access.md
Section: Controlling Access to the Kubernetes API > What's next
Type: list
Context before:
Read more documentation on authentication, authorization and API access control:
UNIT TEXT:
<<<
- [Authenticating](/docs/reference/access-authn-authz/authentication/)
   - [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/)
- [Admission Controllers](/docs/reference/access-authn-authz/admission-controllers/)
   - [Dynamic Admission Control](/docs/reference/access-authn-authz/extensible-admission-controllers/)
- [Authorization](/docs/reference/access-authn-authz/authorization/)
   - [Role Based Access Control](/docs/reference/access-authn-authz/rbac/)
   - [Attribute Based Access Control](/docs/reference/access-authn-authz/abac/)
   - [Node Authorization](/docs/reference/access-authn-authz/node/)
   - [Webhook Authorization](/docs/reference/access-authn-authz/webhook/)
- [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
   - including [CSR approval](/docs/reference/access-authn-authz/certificate-signing-requests/#approval-rejection)
     and [certificate signing](/docs/reference/access-authn-authz/certificate-signing-requests/#signing)
- Service accounts
  - [Developer guide](/docs/tasks/configure-pod-container/configure-service-account/)
  - [Administration](/docs/reference/access-authn-authz/service-accounts-admin/)
>>>
Context after:
You can learn about:

----- UNIT 18 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Run another pod
Type: code_block
Context before:
Let's try that again, slightly differently:
UNIT TEXT:
<<<
```shell
kubectl-user create deployment pause --image=k8s.gcr.io/pause
deployment "pause" created

kubectl-user get pods
No resources found.

kubectl-user get events | head -n 2
LASTSEEN   FIRSTSEEN   COUNT     NAME              KIND         SUBOBJECT                TYPE      REASON                  SOURCE                                  MESSAGE
1m         2m          15        pause-7774d79b5   ReplicaSet                            Warning   FailedCreate            replicaset-controller                   Error creating: pods "pause-7774d79b5-" is forbidden: no providers available to validate pod request
```
>>>
Context after:
**What happened?** We already bound the `psp:unprivileged` role for our `fake-user`,
why are we getting the error `Error creating: pods "pause-7774d79b5-" is
forbidden: no providers available to validate pod request`? The answer lies in
the source - `replicaset-controller`. Fake-user successfully created the
deployment (which successfully created a replicaset), but when the replicaset
went to create the pod it was not authorized to use the example
podsecuritypolicy.

----- UNIT 19 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: paragraph
Context before:
```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: <role name>
rules:
- apiGroups: ['policy']
  resources: ['podsecuritypolicies']
  verbs:     ['use']
  resourceNames:
  - <list of policies to authorize>
```
UNIT TEXT:
<<<
Then the `(Cluster)Role` is bound to the authorized user(s):
>>>
Context after:
```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: <binding name>
roleRef:
  kind: ClusterRole
  name: <role name>
  apiGroup: rbac.authorization.k8s.io
subjects:
# Authorize specific service accounts:
- kind: ServiceAccount
  name: <authorized service account name>
  namespace: <authorized pod namespace>
# Authorize specific users (not recommended):
- kind: User
  apiGroup: rbac.authorization.k8s.io
  name: <authorized user name>
```

----- UNIT 20 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: paragraph
UNIT TEXT:
<<<
[RBAC](/docs/reference/access-authn-authz/rbac/) is a standard Kubernetes
authorization mode, and can easily be used to authorize use of policies.
>>>
Context after:
First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
policies. The rules to grant access look like this:

----- UNIT 21 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
Now retry creating the pod:
UNIT TEXT:
<<<
```shell
kubectl-user create -f- <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: pause
spec:
  containers:
    - name: pause
      image: k8s.gcr.io/pause
EOF
```
>>>
Context after:
The output is similar to this

----- UNIT 22 -----
Page: tasks/configure-pod-container/configure-gmsa.md
Section: Configure GMSA for Windows Pods and containers > Configure cluster role to enable RBAC on specific GMSA credential specs
Type: paragraph
UNIT TEXT:
<<<
A cluster role needs to be defined for each GMSA credential spec resource. This authorizes the `use` verb on a specific GMSA resource by a subject which is typically a service account. The following example shows a cluster role that authorizes usage of the `gmsa-WebApp1` credential spec from above. Save the file as gmsa-webapp1-role.yaml and apply using `kubectl apply -f gmsa-webapp1-role.yaml`
>>>
Context after:
```yaml
#Create the Role to read the credspec
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: webapp1-role
rules:
- apiGroups: ["windows.k8s.io"]
  resources: ["gmsacredentialspecs"]
  verbs: ["use"]
  resourceNames: ["gmsa-WebApp1"]
```

----- UNIT 23 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm > etcd pods restart continually
Type: code_block
Context before:
- Install one of the more recent recommended versions, such as 18.06:
UNIT TEXT:
<<<
```bash
sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
yum install docker-ce-18.06.1.ce-3.el7.x86_64
```
>>>

----- UNIT 24 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Set up
Type: code_block
Context before:
Set up a namespace and a service account to act as for this example. We'll use
this service account to mock a non-admin user.
UNIT TEXT:
<<<
```shell
kubectl create namespace psp-example
kubectl create serviceaccount -n psp-example fake-user
kubectl create rolebinding -n psp-example fake-editor --clusterrole=edit --serviceaccount=psp-example:fake-user
```
>>>
Context after:
To make it clear which user we're acting as and save some typing, create 2
aliases:

----- UNIT 25 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > API Reference > Profile Reference
Type: list
UNIT TEXT:
<<<
- `runtime/default`: Refers to the default runtime profile.
  - Equivalent to not specifying a profile (without a PodSecurityPolicy default), except it still
    requires AppArmor to be enabled.
  - For Docker, this resolves to the
    [`docker-default`](https://docs.docker.com/engine/security/apparmor/) profile for non-privileged
    containers, and unconfined (no profile) for privileged containers.
- `localhost/<profile_name>`: Refers to a profile loaded on the node (localhost) by name.
  - The possible profile names are detailed in the
    [core policy reference](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Core_Policy_Reference#profile-names-and-attachment-specifications).
- `unconfined`: This effectively disables AppArmor on the container.
>>>
Context after:
Any other profile reference format is invalid.

----- UNIT 26 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
```
Error from server (Forbidden): error when creating "STDIN": pods "pause" is forbidden: unable to validate against any pod security policy: []
```
UNIT TEXT:
<<<
**What happened?** Although the PodSecurityPolicy was created, neither the
pod's service account nor `fake-user` have permission to use the new policy:
>>>
Context after:
```shell
kubectl-user auth can-i use podsecuritypolicy/example
no
```

----- UNIT 27 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Privilege escalation prevention and bootstrapping > Restrictions on role binding creation or update
Type: paragraph
UNIT TEXT:
<<<
You can only create/update a role binding if you already have all the permissions contained in the referenced role
(at the same scope as the role binding) *or* if you have been authorized to perform the `bind` verb on the referenced role.
For example, if `user-1` does not have the ability to list Secrets cluster-wide, they cannot create a ClusterRoleBinding
to a role that grants that permission. To allow a user to create/update role bindings:
>>>
Context after:
1. Grant them a role that allows them to create/update RoleBinding or ClusterRoleBinding objects, as desired.
2. Grant them permissions needed to bind a particular role:
    * implicitly, by giving them the permissions contained in the role.
    * explicitly, by giving them permission to perform the `bind` verb on the particular Role (or ClusterRole).

----- UNIT 28 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
It works as expected! But any attempts to create a privileged pod should still
be denied:
UNIT TEXT:
<<<
```shell
kubectl-user create -f- <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: privileged
spec:
  containers:
    - name: pause
      image: k8s.gcr.io/pause
      securityContext:
        privileged: true
EOF
```
>>>
Context after:
The output is similar to this:

----- UNIT 29 -----
Page: concepts/services-networking/service-topology.md
Section: Service Topology > Examples > Prefer Node Local Endpoints
Type: code_block
Context before:
A Service that prefers node local Endpoints but falls back to cluster wide endpoints if node local endpoints do not exist:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: my-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
  topologyKeys:
    - "kubernetes.io/hostname"
    - "*"
```
>>>

----- UNIT 30 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > Policy Instantiation
Type: paragraph
Context before:
Decoupling policy definition from policy instantiation allows for a common understanding and
consistent language of policies across clusters, independent of the underlying enforcement
mechanism.
UNIT TEXT:
<<<
As mechanisms mature, they will be defined below on a per-policy basis. The methods of enforcement
of individual policies are not defined here.
>>>
Context after:
[**PodSecurityPolicy**](/docs/concepts/policy/pod-security-policy/)

----- UNIT 31 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
Define the example PodSecurityPolicy object in a file. This is a policy that
simply prevents the creation of privileged pods.
The name of a PodSecurityPolicy object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
[[codenew file="policy/example-psp.yaml"]]
>>>
Context after:
And create it with kubectl:

----- UNIT 32 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies
Type: paragraph
Context before:
When a PodSecurityPolicy resource is created, it does nothing. In order to use
it, the requesting user or target pod's [service
account](/docs/tasks/configure-pod-container/configure-service-account/) must be
authorized to use the policy, by allowing the `use` verb on the policy.
UNIT TEXT:
<<<
Most Kubernetes pods are not created directly by users. Instead, they are
typically created indirectly as part of a
[Deployment](/docs/concepts/workloads/controllers/deployment/),
[ReplicaSet](/docs/concepts/workloads/controllers/replicaset/), or other
templated controller via the controller manager. Granting the controller access
to the policy would grant access for *all* pods created by that controller,
so the preferred method for authorizing policies is to grant access to the
pod's service account (see [example](#run-another-pod)).
>>>

----- UNIT 33 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Order
Type: list
Context before:
In addition to restricting pod creation and update, pod security policies can
also be used to provide default values for many of the fields that it
controls. When multiple policies are available, the pod security policy
controller selects policies according to the following criteria:
UNIT TEXT:
<<<
1. PodSecurityPolicies which allow the pod as-is, without changing defaults or
   mutating the pod, are preferred. The order of these non-mutating
   PodSecurityPolicies doesn't matter.
2. If the pod must be defaulted or mutated, the first PodSecurityPolicy
   (ordered by name) to allow the pod is selected.
>>>
Context after:
Note:
During update operations (during which mutations to pod specs are disallowed)
only non-mutating PodSecurityPolicies are used to validate the pod.

----- UNIT 34 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > ServiceAccount permissions
Type: list
Context before:
In order from most secure to least secure, the approaches are:
UNIT TEXT:
<<<
1. Grant a role to an application-specific service account (best practice)

    This requires the application to specify a `serviceAccountName` in its pod spec,
    and for the service account to be created (via the API, application manifest, `kubectl create serviceaccount`, etc.).

    For example, grant read-only permission within "my-namespace" to the "my-sa" service account:

    ```shell
    kubectl create rolebinding my-sa-view \
      --clusterrole=view \
      --serviceaccount=my-namespace:my-sa \
      --namespace=my-namespace
    ```

2. Grant a role to the "default" service account in a namespace

    If an application does not specify a `serviceAccountName`, it uses the "default" service account.

    Note:
    Permissions given to the "default" service account are available to any pod
    in the namespace that does not specify a `serviceAccountName`.

    For example, grant read-only permission within "my-namespace" to the "default" service account:

    ```shell
    kubectl create rolebinding default-view \
      --clusterrole=view \
      --serviceaccount=my-namespace:default \
      --namespace=my-namespace
    ```

    Many [add-ons](/docs/concepts/cluster-administration/addons/) run as the
    "default" service account in the `kube-system` namespace.
    To allow those add-ons to run with super-user access, grant cluster-admin
    permissions to the "default" service account in the `kube-system` namespace.

    Caution:
    Enabling this means the `kube-system` namespace contains Secrets
    that grant super-user access to your cluster's API.

    ```shell
    kubectl create clusterrolebinding add-on-cluster-admin \
      --clusterrole=cluster-admin \
      --serviceaccount=kube-system:default
    ```

3. Grant a role to all service accounts in a namespace

    If you want all applications in a namespace to have a role, no matter what service account they use,
    you can grant a role to the service account group for that namespace.

    For example, grant read-only permission within "my-namespace" to all service accounts in that namespace:

    ```shell
    kubectl create rolebinding serviceaccounts-view \
      --clusterrole=view \
      --group=system:serviceaccounts:my-namespace \
      --namespace=my-namespace
    ```

4. Grant a limited role to all service accounts cluster-wide (discouraged)

    If you don't want to manage permissions per-namespace, you can grant a cluster-wide role to all service accounts.

    For example, grant read-only permission across all namespaces to all service accounts in the cluster:

    ```shell
    kubectl create clusterrolebinding serviceaccounts-view \
      --clusterrole=view \
     --group=system:serviceaccounts
    ```

5. Grant super-user access to all service accounts cluster-wide (strongly discouraged)

    If you don't care about partitioning permissions at all, you can grant super-user access to all service accounts.

    Warning:
    This allows any application full access to your cluster, and also grants
    any user with read access to Secrets (or the ability to create any pod)
    full access to your cluster.

    ```shell
    kubectl create clusterrolebinding serviceaccounts-cluster-admin \
      --clusterrole=cluster-admin \
      --group=system:serviceaccounts
    ```
>>>

----- UNIT 35 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Reclaim Policy
Type: paragraph
Context before:
* Retain -- manual reclamation
* Recycle -- basic scrub (`rm -rf /thevolume/*`)
* Delete -- associated storage asset such as AWS EBS, GCE PD, Azure Disk, or OpenStack Cinder volume is deleted
UNIT TEXT:
<<<
Currently, only NFS and HostPath support recycling. AWS EBS, GCE PD, Azure Disk, and Cinder volumes support deletion.
>>>

----- UNIT 36 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > API objects > Referring to subjects > RoleBinding examples
Type: paragraph
Context before:
The following examples are `RoleBinding` excerpts that only
show the `subjects` section.
UNIT TEXT:
<<<
For a user named `alice@example.com`:
>>>
Context after:
```yaml
subjects:
- kind: User
  name: "alice@example.com"
  apiGroup: rbac.authorization.k8s.io
```

----- UNIT 37 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
The output is similar to this
UNIT TEXT:
<<<
```
pod "pause" created
```
>>>
Context after:
It works as expected! But any attempts to create a privileged pod should still
be denied:

----- UNIT 38 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Overview of update-imported-docs
Type: paragraph
Context before:
1. Clones the related repositories specified in a configuration file. For the
   purpose of generating reference docs, the repository that is cloned by
   default is `kubernetes-sigs/reference-docs`.
1. Runs commands under the cloned repositories to prepare the docs generator and
   then generates the HTML and Markdown files.
1. Copies the generated HTML and Markdown files to a local clone of the `<web-base>`
   repository under locations specified in the configuration file.
1. Updates `kubectl` command links from `kubectl`.md to the refer to
   the sections in the `kubectl` command reference.
UNIT TEXT:
<<<
When the generated files are in your local clone of the `<web-base>`
repository, you can submit them in a [pull request](/docs/contribute/new-content/open-a-pr/)
to `<web-base>`.
>>>

----- UNIT 39 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: code_block
Context before:
If a `RoleBinding` (not a `ClusterRoleBinding`) is used, it will only grant
usage for pods being run in the same namespace as the binding. This can be
paired with system groups to grant access to all pods run in the namespace:
UNIT TEXT:
<<<
```yaml
# Authorize all service accounts in a namespace:
- kind: Group
  apiGroup: rbac.authorization.k8s.io
  name: system:serviceaccounts
# Or equivalently, all authenticated users in a namespace:
- kind: Group
  apiGroup: rbac.authorization.k8s.io
  name: system:authenticated
```
>>>
Context after:
For more examples of RBAC bindings, see [Role Binding
Examples](/docs/reference/access-authn-authz/rbac#role-binding-examples).
For a complete example of authorizing a PodSecurityPolicy, see
[below](#example).

----- UNIT 40 -----
Page: concepts/containers/runtime-class.md
Section: Runtime Class > Usage
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mypod
spec:
  runtimeClassName: myclass
  # ...
```
UNIT TEXT:
<<<
This will instruct the Kubelet to use the named RuntimeClass to run this pod. If the named
RuntimeClass does not exist, or the CRI cannot run the corresponding handler, the pod will enter the
`Failed` terminal [phase](/docs/concepts/workloads/pods/pod-lifecycle/#pod-phase). Look for a
corresponding [event](/docs/tasks/debug-application-cluster/debug-application-introspection/) for an
error message.
>>>
Context after:
If no `runtimeClassName` is specified, the default RuntimeHandler will be used, which is equivalent
to the behavior when the RuntimeClass feature is disabled.

Now answer with 40 JSON lines, n = 1..40.