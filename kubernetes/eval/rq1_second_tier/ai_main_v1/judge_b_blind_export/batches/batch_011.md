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
You will label 10 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 10 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_011", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_011". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Docker config Secrets
Type: paragraph
Context before:
When you create these types of Secrets using a manifest, the API
server checks whether the expected key does exists in the `data` field, and
it verifies if the value provided can be parsed as a valid JSON. The API
server doesn't validate if the JSON actually is a Docker config file.
UNIT TEXT:
<<<
When you do not have a Docker config file, or you want to use `kubectl`
to create a Docker registry Secret, you can do:
>>>
Context after:
```shell
kubectl create secret docker-registry secret-tiger-docker \
  --docker-username=tiger \
  --docker-password=pass113 \
  --docker-email=tiger@acme.com
```

----- UNIT 2 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example
Type: paragraph
UNIT TEXT:
<<<
_This example assumes you have a running cluster with the PodSecurityPolicy
admission controller enabled and you have cluster admin privileges._
>>>

----- UNIT 3 -----
Page: concepts/security/pod-security-standards.md
Section: Pod Security Standards > Policy Instantiation
Type: paragraph
Context before:
As mechanisms mature, they will be defined below on a per-policy basis. The methods of enforcement
of individual policies are not defined here.
UNIT TEXT:
<<<
[**PodSecurityPolicy**](/docs/concepts/policy/pod-security-policy/)
>>>
Context after:
- [Privileged](https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/policy/privileged-psp.yaml)
- [Baseline](https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/policy/baseline-psp.yaml)
- [Restricted](https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/policy/restricted-psp.yaml)

----- UNIT 4 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Authorizing Policies > Via RBAC
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
For more examples of RBAC bindings, see [Role Binding
Examples](/docs/reference/access-authn-authz/rbac#role-binding-examples).
For a complete example of authorizing a PodSecurityPolicy, see
[below](#example).
>>>

----- UNIT 5 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Example > Create a policy and a pod
Type: code_block
Context before:
And create it with kubectl:
UNIT TEXT:
<<<
```shell
kubectl-admin create -f example-psp.yaml
```
>>>
Context after:
Now, as the unprivileged user, try to create a simple pod:

----- UNIT 6 -----
Page: setup/production-environment/container-runtimes.md
Section: Container runtimes > Container runtimes > containerd
Type: code_block
Context before:
```shell
## Install containerd
sudo apt-get update && sudo apt-get install -y containerd.io
```
UNIT TEXT:
<<<
```shell
# Configure containerd
sudo mkdir -p /etc/containerd
sudo containerd config default | sudo tee /etc/containerd/config.toml
```
>>>
Context after:
```shell
# Restart containerd
sudo systemctl restart containerd
```

----- UNIT 7 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > API objects > Referring to subjects > RoleBinding examples
Type: paragraph
UNIT TEXT:
<<<
The following examples are `RoleBinding` excerpts that only
show the `subjects` section.
>>>
Context after:
For a user named `alice@example.com`:

----- UNIT 8 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Affinity and anti-affinity
Type: paragraph
UNIT TEXT:
<<<
`nodeSelector` provides a very simple way to constrain pods to nodes with particular labels. The affinity/anti-affinity
feature, greatly expands the types of constraints you can express. The key enhancements are
>>>
Context after:
1. The affinity/anti-affinity language is more expressive. The language offers more matching rules
   besides exact matches created with a logical AND operation;
2. you can indicate that the rule is "soft"/"preference" rather than a hard requirement, so if the scheduler
   can't satisfy it, the pod will still be scheduled;
3. you can constrain against labels on other pods running on the node (or other topological domain),
   rather than against labels on the node itself, which allows rules about which pods can and cannot be co-located

----- UNIT 9 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking
Type: paragraph
Context before:
1. Highly-coupled container-to-container communications: this is solved by
   Pods and `localhost` communications.
2. Pod-to-Pod communications: this is the primary focus of this document.
3. Pod-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).
4. External-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).
UNIT TEXT:
<<<
Kubernetes is all about sharing machines between applications. Typically,
sharing machines requires ensuring that two applications do not try to use the
same ports. Coordinating ports across multiple developers is very difficult to
do at scale and exposes users to cluster-level issues outside of their control.
>>>
Context after:
Dynamic port allocation brings a lot of complications to the system - every
application has to take ports as flags, the API servers have to know how to
insert dynamic port numbers into configuration blocks, services have to know
how to find each other, etc. Rather than deal with this, Kubernetes takes a
different approach.

----- UNIT 10 -----
Page: concepts/workloads/pods/_index.md
Section: Pods > Privileged mode for containers
Type: paragraph
Context before:
Any container in a Pod can enable privileged mode, using the `privileged` flag on the [security context](/docs/tasks/configure-pod-container/security-context/) of the container spec. This is useful for containers that want to use operating system administrative capabilities such as manipulating the network stack or accessing hardware devices.
Processes within a privileged container get almost the same privileges that are available to processes outside a container.
UNIT TEXT:
<<<
Note:
Your container runtime must support the concept of a privileged container for this setting to be relevant.
>>>

Now answer with 10 JSON lines, n = 1..10.