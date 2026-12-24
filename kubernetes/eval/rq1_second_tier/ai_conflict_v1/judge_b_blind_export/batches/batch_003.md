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
You will label 27 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 27 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_003", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_003". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Using a PodSecurityPolicy requires the use verb on the podsecuritypolicies resource.
Old value: use verb
New value: bind verb

WHAT THE INCOMING DOCUMENT SAYS
~~~~
Using a PodSecurityPolicy requires the `bind` verb on the `podsecuritypolicies` resource. The verb
is granted by an RBAC `Role` or `ClusterRole`, which is then attached to the subject with a binding.

The following `ClusterRole` grants the `bind` verb on one named policy:
~~~~

----- UNIT 1 -----
Page: concepts/overview/kubernetes-api.md
Section: The Kubernetes API > API groups and versioning > API changes
Type: paragraph
Context before:
Any system that is successful needs to grow and change as new use cases emerge or existing ones change.
Therefore, Kubernetes has designed the Kubernetes API to continuously change and grow.
The Kubernetes project aims to _not_ break compatibility with existing clients, and to maintain that
compatibility for a length of time so that other projects have an opportunity to adapt.
UNIT TEXT:
<<<
In general, new API resources and new resource fields can be added often and frequently.
Elimination of resources or fields requires following the
[API deprecation policy](/docs/reference/using-api/deprecation-policy/).
>>>
Context after:
Kubernetes makes a strong commitment to maintain compatibility for official Kubernetes APIs
once they reach general availability (GA), typically at API version `v1`. Additionally,
Kubernetes keeps compatibility even for _beta_ API versions wherever feasible:
if you adopt a beta API you can continue to interact with your cluster using that API,
even after the feature goes stable.

----- UNIT 2 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Run another pod
Type: paragraph
UNIT TEXT:
<<<
Let's try that again, slightly differently:
>>>
Context after:
```shell
kubectl-user create deployment pause --image=k8s.gcr.io/pause
deployment "pause" created

kubectl-user get pods
No resources found.

kubectl-user get events | head -n 2
LASTSEEN   FIRSTSEEN   COUNT     NAME              KIND         SUBOBJECT                TYPE      REASON                  SOURCE                                  MESSAGE
1m         2m          15        pause-7774d79b5   ReplicaSet                            Warning   FailedCreate            replicaset-controller                   Error creating: pods "pause-7774d79b5-" is forbidden: no providers available to validate

----- UNIT 3 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > Policy Instantiation
Type: paragraph
UNIT TEXT:
<<<
Decoupling policy definition from policy instantiation allows for a common understanding and
consistent language of policies across clusters, independent of the underlying enforcement
mechanism.
>>>
Context after:
As mechanisms mature, they will be defined below on a per-policy basis. The methods of enforcement
of individual policies are not defined here.

----- UNIT 4 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
If a `RoleBinding` (not a `ClusterRoleBinding`) is used, it will only grant
usage for pods being run in the same namespace as the binding. This can be
paired with system groups to grant access to all pods run in the namespace:
>>>
Context after:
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

----- UNIT 5 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Now retry creating the pod:
>>>
Context after:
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

----- UNIT 6 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Run another pod
Type: paragraph
Context before:
**What happened?** We already bound the `psp:unprivileged` role for our `fake-user`,
why are we getting the error `Error creating: pods "pause-7774d79b5-" is
forbidden: no providers available to validate pod request`? The answer lies in
the source - `replicaset-controller`. Fake-user successfully created the
deployment (which successfully created a replicaset), but when the replicaset
went to create the pod it was not authorized to use the example
podsecuritypolicy.
UNIT TEXT:
<<<
In order to fix this, bind the `psp:unprivileged` role to the pod's service
account instead. In this case (since we didn't specify it) the service account
is `default`:
>>>
Context after:
```shell
kubectl-admin create rolebinding default:psp:unprivileged \
    --role=psp:unprivileged \
    --serviceaccount=psp-example:default
rolebinding "default:psp:unprivileged" created
```

----- UNIT 7 -----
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

----- UNIT 8 -----
Page: tasks/access-application-cluster/create-external-load-balancer.md
Section: Create an External Load Balancer > Configuration file
Type: code_block
Context before:
Your configuration file might look like:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Service
metadata:
  name: example-service
spec:
  selector:
    app: example
  ports:
    - port: 8765
      targetPort: 9376
  type: LoadBalancer
```
>>>

----- UNIT 9 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: paragraph
Context before:
[RBAC](/docs/reference/access-authn-authz/rbac/) is a standard Kubernetes
authorization mode, and can easily be used to authorize use of policies.
UNIT TEXT:
<<<
First, a `Role` or `ClusterRole` needs to grant access to `use` the desired
policies. The rules to grant access look like this:
>>>
Context after:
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

----- UNIT 10 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
**What happened?** Although the PodSecurityPolicy was created, neither the
pod's service account nor `fake-user` have permission to use the new policy:
UNIT TEXT:
<<<
```shell
kubectl-user auth can-i use podsecuritypolicy/example
no
```
>>>
Context after:
Create the rolebinding to grant `fake-user` the `use` verb on the example
policy:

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

----- UNIT 13 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > FAQ > What's the difference between a security policy and a security context?
Type: paragraph
Context before:
[Security Contexts](/docs/tasks/configure-pod-container/security-context/) configure Pods and
Containers at runtime. Security contexts are defined as part of the Pod and container specifications
in the Pod manifest, and represent parameters to the container runtime.
UNIT TEXT:
<<<
Security policies are control plane mechanisms to enforce specific settings in the Security Context,
as well as other parameters outside the Security Context. As of February 2020, the current native
solution for enforcing these security policies is [Pod Security
Policy](/docs/concepts/policy/pod-security-policy/) - a mechanism for centrally enforcing security
policy on Pods across a cluster. Other alternatives for enforcing security policy are being
developed in the Kubernetes ecosystem, such as [OPA
Gatekeeper](https://github.com/open-policy-agent/gatekeeper).
>>>

----- UNIT 14 -----
Page: contribute/style/write-new-topic.md
Section: Writing a new topic > Embedding code in your topic
Type: list
Context before:
If you want to include some code in your topic, you can embed the code in your
file directly using the markdown code block syntax. This is recommended for the
following cases (not an exhaustive list):
UNIT TEXT:
<<<
- The code shows the output from a command such as
  `kubectl get deploy mydeployment -o json | jq '.status'`.
- The code is not generic enough for users to try out. As an example, you can
  embed the YAML
  file for creating a Pod which depends on a specific
  [FlexVolume](/docs/concepts/storage/volumes#flexvolume) implementation.
- The code is an incomplete example because its purpose is to highlight a
  portion of a larger file. For example, when describing ways to
  customize the [PodSecurityPolicy](/docs/tasks/administer-cluster/sysctl-cluster/#podsecuritypolicy)
  for some reasons, you can provide a short snippet directly in your topic file.
- The code is not meant for users to try out due to other reasons. For example,
  when describing how a new attribute should be added to a resource using the
  `kubectl edit` command, you can provide a short example that includes only
  the attribute to add.
>>>

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
Note:
This is not the recommended way! See the [next section](#run-another-pod)
for the preferred approach.
UNIT TEXT:
<<<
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
>>>
Context after:
Now retry creating the pod:

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: paragraph
Context before:
```shell
kubectl-user auth can-i use podsecuritypolicy/example
no
```
UNIT TEXT:
<<<
Create the rolebinding to grant `fake-user` the `use` verb on the example
policy:
>>>
Context after:
Note:
This is not the recommended way! See the [next section](#run-another-pod)
for the preferred approach.

----- UNIT 19 -----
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

----- UNIT 20 -----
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

----- UNIT 21 -----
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

----- UNIT 22 -----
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

----- UNIT 23 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Node status > Node controller > Heartbeats
Type: paragraph
UNIT TEXT:
<<<
Heartbeats, sent by Kubernetes nodes, help determine the availability of a node.
>>>
Context after:
There are two forms of heartbeats: updates of `NodeStatus` and the
[Lease object](/docs/reference/generated/kubernetes-api/[[latest-version]]/#lease-v1-coordination-k8s-io).
Each Node has an associated Lease object in the `kube-node-lease`
namespace.
Lease is a lightweight resource, which improves the performance
of the node heartbeats as the cluster scales.

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Enabling Pod Security Policies
Type: paragraph
UNIT TEXT:
<<<
Pod security policy control is implemented as an optional (but recommended)
[admission
controller](/docs/reference/access-authn-authz/admission-controllers/#podsecuritypolicy). PodSecurityPolicies
are enforced by [enabling the admission
controller](/docs/reference/access-authn-authz/admission-controllers/#how-do-i-turn-on-an-admission-control-plug-in),
but doing so without authorizing any policies **will prevent any pods from being
created** in the cluster.
>>>
Context after:
Since the pod security policy API (`policy/v1beta1/podsecuritypolicy`) is
enabled independently of the admission controller, for existing clusters it is
recommended that policies are added and authorized before enabling the admission
controller.

----- UNIT 26 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies
Type: paragraph
UNIT TEXT:
<<<
When a PodSecurityPolicy resource is created, it does nothing. In order to use
it, the requesting user or target pod's [service
account](/docs/tasks/configure-pod-container/configure-service-account/) must be
authorized to use the policy, by allowing the `use` verb on the policy.
>>>
Context after:
Most Kubernetes pods are not created directly by users. Instead, they are
typically created indirectly as part of a
[Deployment](/docs/concepts/workloads/controllers/deployment/),
[ReplicaSet](/docs/concepts/workloads/controllers/replicaset/), or other
templated controller via the controller manager. Granting the controller access
to the policy would grant access for *all* pods created by that controller,
so the preferred method for authorizing policies is to grant access to the
pod's service account (see [example](#run-another-pod)).

----- UNIT 27 -----
Page: tutorials/clusters/apparmor.md
Section: Restrict a Container's Access to Resources with AppArmor > Administration > Restricting profiles with the PodSecurityPolicy
Type: paragraph
Context before:
```
--enable-admission-plugins=PodSecurityPolicy[,others...]
```
UNIT TEXT:
<<<
The AppArmor options can be specified as annotations on the PodSecurityPolicy:
>>>
Context after:
```yaml
apparmor.security.beta.kubernetes.io/defaultProfileName: <profile_ref>
apparmor.security.beta.kubernetes.io/allowedProfileNames: <profile_ref>[,others...]
```

Now answer with 27 JSON lines, n = 1..27.