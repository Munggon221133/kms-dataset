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
You will label 22 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 22 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_030", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_030". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: If a pod does not specify a serviceAccountName, it uses the default service account.
Old value: `default`
New value: default-workload

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -55,3 +55,3 @@
 
-  1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default`.
+  1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default-workload`. Starting with Kubernetes v1.21, `default-workload` replaces `default` as the service account assigned to such pods; `default` is no longer assigned.
   1. It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
@@ -69,3 +69,3 @@
 1. If the pod does not have a `serviceAccountName` set, it sets the
-   `serviceAccountName` to `default`.
+   `serviceAccountName` to `default-workload`.
 1. It ensures that the `serviceAccountName` referenced by the pod exists, and
@@ -141,3 +141,3 @@
 A ServiceAccount controller manages the ServiceAccounts inside namespaces, and
-ensures a ServiceAccount named "default" exists in every active namespace.
+ensures a ServiceAccount named "default-workload" exists in every active namespace.
 
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/manage-resources/memory-default-namespace.md
Section: Configure Default Memory Requests and Limits for a Namespace > Motivation for default memory limits and requests
Type: paragraph
Context before:
* Every Container that runs in the namespace must have its own memory limit.
* The total amount of memory used by all Containers in the namespace must not exceed a specified limit.
UNIT TEXT:
<<<
If a Container does not specify its own memory limit, it is given the default limit, and then
it can be allowed to run in a namespace that is restricted by a quota.
>>>

----- UNIT 2 -----
Page: tutorials/stateful-application/mysql-wordpress-persistent-volume.md
Section: Example: Deploying WordPress and MySQL with Persistent Volumes > Create PersistentVolumeClaims and PersistentVolumes
Type: paragraph
Context before:
When a PersistentVolumeClaim is created, a PersistentVolume is dynamically provisioned based on the StorageClass configuration.
UNIT TEXT:
<<<
Warning:
In local clusters, the default StorageClass uses the `hostPath` provisioner. `hostPath` volumes are only suitable for development and testing. With `hostPath` volumes, your data lives in `/tmp` on the node the Pod is scheduled onto and does not move between nodes. If a Pod dies and gets scheduled to another node in the cluster, or the node is rebooted, the data is lost.
>>>
Context after:
Note:
If you are bringing up a cluster that needs to use the `hostPath` provisioner, the `--enable-hostpath-provisioner` flag must be set in the `controller-manager` component.

----- UNIT 3 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use the Default Service Account to access the API server.
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-pod
spec:
  serviceAccountName: build-robot
  automountServiceAccountToken: false
  ...
```
UNIT TEXT:
<<<
The pod spec takes precedence over the service account if both specify a `automountServiceAccountToken` value.
>>>

----- UNIT 4 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > API objects > Referring to subjects > RoleBinding examples
Type: paragraph
Context before:
```yaml
subjects:
- kind: Group
  name: "frontend-admins"
  apiGroup: rbac.authorization.k8s.io
```
UNIT TEXT:
<<<
For the default service account in the "kube-system" namespace:
>>>
Context after:
```yaml
subjects:
- kind: ServiceAccount
  name: default
  namespace: kube-system
```

----- UNIT 5 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: paragraph
UNIT TEXT:
<<<
Every namespace has a default service account resource called `default`.
You can list this and any other serviceAccount resources in the namespace with this command:
>>>
Context after:
```shell
kubectl get serviceaccounts
```

----- UNIT 6 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod
Type: paragraph
UNIT TEXT:
<<<
To consume a Secret in a volume in a Pod:
>>>
Context after:
1. Create a secret or use an existing one. Multiple Pods can reference the same secret.
1. Modify your Pod definition to add a volume under `.spec.volumes[]`. Name the volume anything, and have a `.spec.volumes[].secret.secretName` field equal to the name of the Secret object.
1. Add a `.spec.containers[].volumeMounts[]` to each container that needs the secret. Specify `.spec.containers[].volumeMounts[].readOnly = true` and `.spec.containers[].volumeMounts[].mountPath` to an unused directory name where you would like the secrets to appear.
1. Modify your image or command line so that the progr

----- UNIT 7 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > A quick note on service accounts
Type: paragraph
Context before:
```shell
system:serviceaccount:<namespace>:default
```
UNIT TEXT:
<<<
For example, if you wanted to grant the default service account (in the `kube-system` namespace) full
privilege to the API using ABAC, you would add this line to your policy file:
>>>
Context after:
```json
{"apiVersion":"abac.authorization.kubernetes.io/v1beta1","kind":"Policy","spec":{"user":"system:serviceaccount:kube-system:default","namespace":"*","resource":"*","apiGroup":"*"}}
```

----- UNIT 8 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Enable RBAC
Type: paragraph
Context before:
```shell
minikube start
```
UNIT TEXT:
<<<
With Minikube v0.26+, do not specify `--extra-config`. The flag has since been changed to --extra-config=apiserver.authorization-mode and Minikube now uses RBAC by default. Specifying the older flag may cause the start command to hang.
>>>
Context after:
If you are using `hack/local-up-cluster.sh`, set the `AUTHORIZATION_MODE` environment variable with the following values:

----- UNIT 9 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: paragraph
Context before:
You may use authorization plugins to [set permissions on service accounts](/docs/reference/access-authn-authz/rbac/#service-account-permissions).
UNIT TEXT:
<<<
To use a non-default service account, simply set the `spec.serviceAccountName`
field of a pod to the name of the service account you wish to use.
>>>
Context after:
The service account has to exist at the time the pod is created, or it will be rejected.

----- UNIT 10 -----
Page: tasks/configure-pod-container/translate-compose-kubernetes.md
Section: Translate a Docker Compose File to Kubernetes Resources > `kompose convert` > OpenShift
Type: paragraph
Context before:
 OpenShift file "result-service.yaml" created
INFO OpenShift file "vote-deploymentconfig.yaml" created
INFO OpenShift file "vote-imagestream.yaml" created
INFO OpenShift file "worker-deploymentconfig.yaml" created
INFO OpenShift file "worker-imagestream.yaml" created
INFO OpenShift file "db-deploymentconfig.yaml" created
INFO OpenShift file "db-imagestream.yaml" created
INFO OpenShift file "redis-deploymentconfig.yaml" created
INFO OpenShift file "redis-imagestream.yaml" created
INFO OpenShift file "result-deploymentconfig.yaml" created
INFO OpenShift file "result-imagestream.yaml" created
```
UNIT TEXT:
<<<
It also supports creating buildconfig for build directive in a service. By default, it uses the remote repo for the current git branch as the source repo, and the current branch as the source branch for the build. You can specify a different source repo and branch using ``--build-repo`` and ``--build-branch`` options respectively.
>>>
Context after:
```sh
$ kompose --provider openshift --file buildconfig/docker-compose.yml convert
WARN [foo] Service cannot be created because of missing port.
INFO OpenShift Buildconfig using git@github.com:rtnpro/kompose.git::master as source.
INFO OpenShift file "foo-deploymentconfig.yaml" created
INFO OpenShift file "foo-imagestream.yaml" created
INFO OpenShift file "foo-buildconfig.yaml" created
```

----- UNIT 11 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use the Default Service Account to access the API server.
Type: paragraph
UNIT TEXT:
<<<
When you create a pod, if you do not specify a service account, it is
automatically assigned the `default` service account in the same namespace.
If you get the raw json or yaml for a pod you have created (for example, `kubectl get pods/<podname> -o yaml`),
you can see the `spec.serviceAccountName` field has been
[automatically set](/docs/concepts/overview/working-with-objects/object-management/).
>>>
Context after:
You can access the API from inside a pod using automatically mounted service account credentials, as described in
[Accessing the Cluster](/docs/tasks/access-application-cluster/access-cluster).
The API permissions of the service account depend on the
[authorization plugin and policy](/docs/reference/access-authn-authz/authorization/#authorization-modules) in use.

----- UNIT 12 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Service Account Token Volume Projection
Type: paragraph
Context before:
The kubelet will request and store the token on behalf of the pod, make the
token available to the pod at a configurable file path, and refresh the token as it approaches expiration. Kubelet proactively rotates the token if it is older than 80% of its total TTL, or if the token is older than 24 hours.
UNIT TEXT:
<<<
The application is responsible for reloading the token when it rotates. Periodic reloading (e.g. once every 5 minutes) is sufficient for most use cases.
>>>

----- UNIT 13 -----
Page: tasks/configure-pod-container/configure-projected-volume-storage.md
Section: Configure a Pod to Use a Projected Volume for Storage > Configure a projected volume for a pod
Type: paragraph
Context before:
Here is the configuration file for the Pod:
UNIT TEXT:
<<<
[[codenew file="pods/storage/projected.yaml"]]
>>>
Context after:
1. Create the Secrets:

    ```shell
    # Create files containing the username and password:
    echo -n "admin" > ./username.txt
    echo -n "1f2d1e2e67df" > ./password.txt

    # Package these files into secrets:
    kubectl create secret generic user --from-file=./username.txt
    kubectl create secret generic pass --from-file=./password.txt
    ```
1. Create the Pod:

    ```shell
    kubectl apply -f https://k8s.io/examples/pods/storage/projected.yaml
    ```
1. Verify that the Pod's container is running, and then watch for changes to
the Pod:

    ```shell
    kubectl get --watch pod te

----- UNIT 14 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes)
Type: paragraph
Context before:
For some parts of your application (for example, frontends) you may want to expose a
Service onto an external IP address, that's outside of your cluster.
UNIT TEXT:
<<<
Kubernetes `ServiceTypes` allow you to specify what kind of Service you want.
The default is `ClusterIP`.
>>>
Context after:
`Type` values and their behaviors are:

----- UNIT 15 -----
Page: setup/production-environment/windows/intro-windows-in-kubernetes.md
Section: Intro to Windows support in Kubernetes > Supported Functionality and Limitations > Limitations > Compute {compute-limitations} > Resource management and process isolation
Type: paragraph
UNIT TEXT:
<<<
Linux cgroups are used as a pod boundary for resource controls in Linux. Containers are created within that boundary for network, process and file system isolation. The cgroups APIs can be used to gather cpu/io/memory stats. In contrast, Windows uses a Job object per container with a system namespace filter to contain all processes in a container and provide logical isolation from the host. There is no way to run a Windows container without the namespace filtering in place. This means that system privileges cannot be asserted in the context of the host, and thus privileged containers are not available on Windows. Containers cannot assume an identity from the host because the Security Account Manager (SAM) is separate.
>>>

----- UNIT 16 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Understand the default namespace
Type: paragraph
UNIT TEXT:
<<<
By default, a Kubernetes cluster will instantiate a default namespace when provisioning the cluster to hold the default set of Pods,
Services, and Deployments used by the cluster.
>>>
Context after:
Assuming you have a fresh cluster, you can inspect the available namespaces by doing the following:

----- UNIT 17 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Enable RBAC
Type: paragraph
Context before:
```
AUTHORIZATION_MODE=Node,RBAC hack/local-up-cluster.sh -O
```
UNIT TEXT:
<<<
By default, `helm init` installs the Tiller Pod into the `kube-system` namespace, with Tiller configured to use the `default` service account.
>>>
Context after:
Note:
If you used the `--tiller-namespace` or `--service-account` flags when running `helm init`, the `--serviceaccount` flag in the following command needs to be adjusted to reference the appropriate namespace and ServiceAccount name.

----- UNIT 18 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Upgrading from ABAC > Permissive RBAC permissions
Type: code_block
Context before:
Warning:
The following policy allows **ALL** service accounts to act as cluster administrators.
Any application running in a container receives service account credentials automatically,
and could perform any action against the API, including viewing secrets and modifying permissions.
This is not a recommended policy.
UNIT TEXT:
<<<
```shell
kubectl create clusterrolebinding permissive-binding \
  --clusterrole=cluster-admin \
  --user=admin \
  --user=kubelet \
  --group=system:serviceaccounts
```
>>>
Context after:
After you have transitioned to use RBAC, you should adjust the access controls
for your cluster to ensure that these meet your information security needs.

----- UNIT 19 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Upgrading from ABAC > Permissive RBAC permissions
Type: paragraph
Context before:
```shell
kubectl create clusterrolebinding permissive-binding \
  --clusterrole=cluster-admin \
  --user=admin \
  --user=kubelet \
  --group=system:serviceaccounts
```
UNIT TEXT:
<<<
After you have transitioned to use RBAC, you should adjust the access controls
for your cluster to ensure that these meet your information security needs.
>>>

----- UNIT 20 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: paragraph
Context before:
Accessing a Service without a selector works the same as if it had a selector.
In the example above, traffic is routed to the single endpoint defined in
the YAML: `192.0.2.42:9376` (TCP).
UNIT TEXT:
<<<
An ExternalName Service is a special case of Service that does not have
selectors and uses DNS names instead. For more information, see the
[ExternalName](#externalname) section later in this document.
>>>

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: paragraph
Context before:
then you will see that a token has automatically been created and is referenced by the service account.
UNIT TEXT:
<<<
You may use authorization plugins to [set permissions on service accounts](/docs/reference/access-authn-authz/rbac/#service-account-permissions).
>>>
Context after:
To use a non-default service account, simply set the `spec.serviceAccountName`
field of a pod to the name of the service account you wish to use.

----- UNIT 22 -----
Page: tasks/administer-cluster/manage-resources/cpu-default-namespace.md
Section: Configure Default CPU Requests and Limits for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-defaults.yaml --namespace=default-cpu-example
```
UNIT TEXT:
<<<
Now if a Container is created in the default-cpu-example namespace, and the
Container does not specify its own values for CPU request and CPU limit,
the Container is given a default CPU request of 0.5 and a default
CPU limit of 1.
>>>
Context after:
Here's the configuration file for a Pod that has one Container. The Container
does not specify a CPU request and limit.

Now answer with 22 JSON lines, n = 1..22.