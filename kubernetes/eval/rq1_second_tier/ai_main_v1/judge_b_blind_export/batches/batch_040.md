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
You will label 13 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 13 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_040", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_040". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Admission controller configuration files are referenced via the kube-apiserver flag --admission-control-config-file.
Old value: --admission-control-config-file
New value: --admission-config-file

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -207,3 +207,5 @@
  * Referencing an `EventRateLimit` configuration file from the file provided to the API
-   server's command line flag `--admission-control-config-file`:
+   server's command line flag `--admission-config-file`:
+
+   Starting with Kubernetes v1.21, `--admission-config-file` replaces `--admission-control-config-file`; the old flag is no longer supported.
 
@@ -290,3 +292,3 @@
 
-Reference the ImagePolicyWebhook configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:
+Reference the ImagePolicyWebhook configuration file from the file provided to the API server's command line flag `--admission-config-file`:
 
@@ -586,3 +588,3 @@
 
-Reference the `PodNodeSelector` configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:
+Reference the `PodNodeSelector` configuration file from the file provided to the API server's command line flag `--admission-config-file`:
 
~~~~

----- UNIT 1 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Provisioning > Dynamic
Type: paragraph
Context before:
When none of the static PVs the administrator created match a user's PersistentVolumeClaim,
the cluster may try to dynamically provision a volume specially for the PVC.
This provisioning is based on StorageClasses: the PVC must request a
[storage class](/docs/concepts/storage/storage-classes/) and
the administrator must have created and configured that class for dynamic
provisioning to occur. Claims that request the class `""` effectively disable
dynamic provisioning for themselves.
UNIT TEXT:
<<<
To enable dynamic storage provisioning based on storage class, the cluster administrator
needs to enable the `DefaultStorageClass` [admission controller](/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass)
on the API server. This can be done, for example, by ensuring that `DefaultStorageClass` is
among the comma-delimited, ordered list of values for the `--enable-admission-plugins` flag of
the API server component. For more information on API server command-line flags,
check [kube-apiserver](/docs/admin/kube-apiserver/) documentation.
>>>

----- UNIT 2 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > How do I turn on an admission controller?
Type: paragraph
UNIT TEXT:
<<<
The Kubernetes API server flag `enable-admission-plugins` takes a comma-delimited list of admission control plugins to invoke prior to modifying objects in the cluster.
For example, the following command line enables the `NamespaceLifecycle` and the `LimitRanger`
admission control plugins:
>>>
Context after:
```shell
kube-apiserver --enable-admission-plugins=NamespaceLifecycle,LimitRanger ...
```

----- UNIT 3 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > ServiceAccount Admission Controller
Type: paragraph
UNIT TEXT:
<<<
The modification of pods is implemented via a plugin
called an [Admission Controller](/docs/reference/access-authn-authz/admission-controllers/).
It is part of the API server.
It acts synchronously to modify pods as they are created or updated. When this plugin is active
(and it is by default on most distributions), then it does the following when a pod is created or modified:
>>>
Context after:
1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default`.
  1. It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
  1. If the pod does not contain any `ImagePullSecrets`, then `ImagePullSecrets` of the `ServiceAccount` are added to the pod.
  1. It adds a `volume` to the pod which contains a token for API access.
  1. It adds a `volumeSource` to each container of the pod mounted at `/var/run/secrets/kubernetes.io/serviceaccount`.

----- UNIT 4 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Experimenting with admission webhooks > Authenticate apiservers
Type: list
Context before:
If your admission webhooks require authentication, you can configure the
apiservers to use basic auth, bearer token, or a cert to authenticate itself to
the webhooks. There are three steps to complete the configuration.
UNIT TEXT:
<<<
* When starting the apiserver, specify the location of the admission control
  configuration file via the `--admission-control-config-file` flag.

* In the admission control configuration file, specify where the
  MutatingAdmissionWebhook controller and ValidatingAdmissionWebhook controller
  should read the credentials. The credentials are stored in kubeConfig files
  (yes, the same schema that's used by kubectl), so the field name is
  `kubeConfigFile`. Here is an example admission control configuration file:
>>>
Context after:
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: ValidatingAdmissionWebhook
  configuration:
    apiVersion: apiserver.config.k8s.io/v1
    kind: WebhookAdmissionConfiguration
    kubeConfigFile: "<path-to-kubeconfig-file>"
- name: MutatingAdmissionWebhook
  configuration:
    apiVersion: apiserver.config.k8s.io/v1
    kind: WebhookAdmissionConfiguration
    kubeConfigFile: "<path-to-kubeconfig-file>"
```

----- UNIT 5 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Storage Object in Use Protection
Type: paragraph
UNIT TEXT:
<<<
The purpose of the Storage Object in Use Protection feature is to ensure that PersistentVolumeClaims (PVCs) in active use by a Pod and PersistentVolume (PVs) that are bound to PVCs are not removed from the system, as this may result in data loss.
>>>
Context after:
Note:
PVC is in active use by a Pod when a Pod object exists that is using the PVC.

----- UNIT 6 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Experimenting with admission webhooks > Authenticate apiservers
Type: paragraph
Context before:
alpha1
kind: AdmissionConfiguration
plugins:
- name: ValidatingAdmissionWebhook
  configuration:
    # Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1, kind=WebhookAdmissionConfiguration
    apiVersion: apiserver.config.k8s.io/v1alpha1
    kind: WebhookAdmission
    kubeConfigFile: "<path-to-kubeconfig-file>"
- name: MutatingAdmissionWebhook
  configuration:
    # Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1, kind=WebhookAdmissionConfiguration
    apiVersion: apiserver.config.k8s.io/v1alpha1
    kind: WebhookAdmission
    kubeConfigFile: "<path-to-kubeconfig-file>"
```
UNIT TEXT:
<<<
For more information about `AdmissionConfiguration`, see the
[AdmissionConfiguration schema](https://github.com/kubernetes/kubernetes/blob/v1.17.0/staging/src/k8s.io/apiserver/pkg/apis/apiserver/v1/types.go#L27).
See the [webhook configuration](#webhook-configuration) section for details about each config field.
>>>
Context after:
* In the kubeConfig file, provide the credentials:

    ```yaml
    apiVersion: v1
    kind: Config
    users:
    # name should be set to the DNS name of the service or the host (including port) of the URL the webhook is configured to speak to.
    # If a non-443 port is used for services, it must be included in the name when configuring 1.16+ API servers.
    #
    # For a webhook configured to speak to a service on the default port (443), specify the DNS name of the service:
    # - name: webhook1.ns1.svc
    # user: ...
    #
    # For a webhook configured to speak to a service on non-defa

----- UNIT 7 -----
Page: concepts/scheduling-eviction/pod-overhead.md
Section: Pod Overhead > Usage example
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-pod
spec:
  runtimeClassName: kata-fc
  containers:
  - name: busybox-ctr
    image: busybox
    stdin: true
    tty: true
    resources:
      limits:
        cpu: 500m
        memory: 100Mi
  - name: nginx-ctr
    image: nginx
    resources:
      limits:
        cpu: 1500m
        memory: 100Mi
```
UNIT TEXT:
<<<
At admission time the RuntimeClass [admission controller](/docs/reference/access-authn-authz/admission-controllers/)
updates the workload's PodSpec to include the `overhead` as described in the RuntimeClass. If the PodSpec already has this field defined,
the Pod will be rejected. In the given example, since only the RuntimeClass name is specified, the admission controller mutates the Pod
to include an `overhead`.
>>>
Context after:
After the RuntimeClass admission controller, you can check the updated PodSpec:

----- UNIT 8 -----
Page: concepts/policy/resource-quotas.md
Section: Resource Quotas > Limit Priority Class consumption by default
Type: paragraph
Context before:
It may be desired that pods at a particular priority, eg. "cluster-services",
should be allowed in a namespace, if and only if, a matching quota object exists.
UNIT TEXT:
<<<
With this mechanism, operators are able to restrict usage of certain high
priority classes to a limited number of namespaces and not every namespace
will be able to consume these priority classes by default.
>>>
Context after:
To enforce this, `kube-apiserver` flag `--admission-control-config-file` should be
used to pass path to the following configuration file:

----- UNIT 9 -----
Page: tasks/administer-cluster/extended-resource-node.md
Section: Advertise Extended Resources for a Node > Advertise a new extended resource on one of your Nodes
Type: code_block
Context before:
The output shows that the Node has a capacity of 4 dongles:
UNIT TEXT:
<<<
```
"capacity": {
  "cpu": "2",
  "memory": "2049008Ki",
  "example.com/dongle": "4",
```
>>>
Context after:
Describe your Node:

----- UNIT 10 -----
Page: concepts/policy/resource-quotas.md
Section: Resource Quotas > Quota Scopes > Resource Quota Per PriorityClass
Type: paragraph
Context before:
* `pods`
* `cpu`
* `memory`
* `ephemeral-storage`
* `limits.cpu`
* `limits.memory`
* `limits.ephemeral-storage`
* `requests.cpu`
* `requests.memory`
* `requests.ephemeral-storage`
UNIT TEXT:
<<<
This example creates a quota object and matches it with pods at specific priorities. The example
works as follows:
>>>
Context after:
- Pods in the cluster have one of the three priority classes, "low", "medium", "high".
- One quota object is created for each priority.

----- UNIT 11 -----
Page: concepts/extend-kubernetes/extend-cluster.md
Section: Extending your Kubernetes Cluster > API Extensions > Dynamic Admission Control
Type: list
Context before:
After a request is authorized, if it is a write operation, it also goes through [Admission Control](/docs/reference/access-authn-authz/admission-controllers/) steps. In addition to the built-in steps, there are several extensions:
UNIT TEXT:
<<<
* The [Image Policy webhook](/docs/reference/access-authn-authz/admission-controllers/#imagepolicywebhook) restricts what images can be run in containers.
* To make arbitrary admission control decisions, a general [Admission webhook](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks) can be used. Admission Webhooks can reject creations or updates.
>>>

----- UNIT 12 -----
Page: tasks/administer-cluster/running-cloud-controller.md
Section: Cloud Controller Manager Administration > Administration > Running cloud-controller-manager
Type: list
Context before:
Successfully running cloud-controller-manager requires some changes to your cluster configuration.
UNIT TEXT:
<<<
* `kube-apiserver` and `kube-controller-manager` MUST NOT specify the `--cloud-provider` flag. This ensures that it does not run any cloud specific loops that would be run by cloud controller manager. In the future, this flag will be deprecated and removed.
* `kubelet` must run with `--cloud-provider=external`. This is to ensure that the kubelet is aware that it must be initialized by the cloud controller manager before it is scheduled any work.
>>>
Context after:
Keep in mind that setting up your cluster to use cloud controller manager will change your cluster behaviour in a few ways:

----- UNIT 13 -----
Page: concepts/policy/resource-quotas.md
Section: Resource Quotas > Quota Scopes > Resource Quota Per PriorityClass
Type: code_block
Context before:
Apply the YAML using `kubectl create`.
UNIT TEXT:
<<<
```shell
kubectl create -f ./quota.yml
```
>>>
Context after:
```
resourcequota/pods-high created
resourcequota/pods-medium created
resourcequota/pods-low created
```

Now answer with 13 JSON lines, n = 1..13.