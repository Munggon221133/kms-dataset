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
{"batch": "batch_003", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_003". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The kubeconfig field holding the cluster CA data is `certificate-authority-data`.
Old value: certificate-authority-data
New value: certificate-authority-bundle

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -77,4 +77,9 @@
 
-   Additionally, update the `certificate-authority-data` section in the kubeconfig files,
+   Additionally, update the `certificate-authority-bundle` section in the kubeconfig files,
    respectively with Base64-encoded old and new certificate authority data
+
+   {{< note >}}
+   Starting with Kubernetes v1.21, the kubeconfig field `certificate-authority-bundle` replaces
+   `certificate-authority-data`. The `certificate-authority-data` field is no longer supported.
+   {{< /note >}}
 
@@ -86,3 +91,3 @@
    1. Restart the kubelet by update the file against `clientCAFile` in kubelet configuration and
-      `certificate-authority-data` in kubelet.conf to use both the old and new CA on all nodes.
+      `certificate-authority-bundle` in kubelet.conf to use both the old and new CA on all nodes.
 
@@ -137,3 +142,3 @@
    kubectl get cm/cluster-info --namespace kube-public -o yaml | \
-       /bin/sed "s/\(certificate-authority-data:\).*/\1 ${base64_encoded_ca}" | \
+       /bin/sed "s/\(certificate-authority-bundle:\).*/\1 ${base64_encoded_ca}" | \
        kubectl apply -f -
~~~~

----- UNIT 1 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
Add context details to your configuration file:
UNIT TEXT:
<<<
```shell
kubectl config --kubeconfig=config-demo set-context dev-frontend --cluster=development --namespace=frontend --user=developer
kubectl config --kubeconfig=config-demo set-context dev-storage --cluster=development --namespace=storage --user=developer
kubectl config --kubeconfig=config-demo set-context exp-scratch --cluster=scratch --namespace=default --user=experimenter
```
>>>
Context after:
Open your `config-demo` file to see the added details. As an alternative to opening the
`config-demo` file, you can use the `config view` command.

----- UNIT 2 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Create pods in each namespace
Type: code_block
Context before:
```shell
kubectl config view
```
UNIT TEXT:
<<<
```yaml
apiVersion: v1
clusters:
- cluster:
    certificate-authority-data: REDACTED
    server: https://130.211.122.180
  name: lithe-cocoa-92103_kubernetes
contexts:
- context:
    cluster: lithe-cocoa-92103_kubernetes
    user: lithe-cocoa-92103_kubernetes
  name: lithe-cocoa-92103_kubernetes
- context:
    cluster: lithe-cocoa-92103_kubernetes
    namespace: development
    user: lithe-cocoa-92103_kubernetes
  name: dev
- context:
    cluster: lithe-cocoa-92103_kubernetes
    namespace: production
    user: lithe-cocoa-92103_kubernetes
  name: prod
current-context: lithe-cocoa-92103_kubernetes
kind: Config
preferences: {}
users:
- name: lithe-cocoa-92103_kubernetes
  user:
    client-certificate-data: REDACTED
    client-key-data: REDACTED
    token: 65rZW78y8HbwXXtSXuUw9DbP4FLjHi4b
- name: lithe-cocoa-92103_kubernetes-basic-auth
  user:
    password: h5M0FtUUIflBSdI7
    username: admin
```
>>>
Context after:
Let's switch to operate in the `development` namespace.

----- UNIT 3 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Create pods in each namespace
Type: paragraph
Context before:
    cluster: lithe-cocoa-92103_kubernetes
    namespace: development
    user: lithe-cocoa-92103_kubernetes
  name: dev
- context:
    cluster: lithe-cocoa-92103_kubernetes
    namespace: production
    user: lithe-cocoa-92103_kubernetes
  name: prod
current-context: lithe-cocoa-92103_kubernetes
kind: Config
preferences: {}
users:
- name: lithe-cocoa-92103_kubernetes
  user:
    client-certificate-data: REDACTED
    client-key-data: REDACTED
    token: 65rZW78y8HbwXXtSXuUw9DbP4FLjHi4b
- name: lithe-cocoa-92103_kubernetes-basic-auth
  user:
    password: h5M0FtUUIflBSdI7
    username: admin
```
UNIT TEXT:
<<<
Let's switch to operate in the `development` namespace.
>>>
Context after:
```shell
kubectl config use-context dev
```

----- UNIT 4 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
Change the current context to `exp-scratch`:
UNIT TEXT:
<<<
```shell
kubectl config --kubeconfig=config-demo use-context exp-scratch
```
>>>
Context after:
Now any `kubectl` command you give will apply to the default namespace of
the `scratch` cluster. And the command will use the credentials of the user
listed in the `exp-scratch` context.

----- UNIT 5 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md
Section: Versions in CustomResourceDefinitions > Overview
Type: paragraph
Context before:
1. See the [upgrade existing objects to a new stored version](#upgrade-existing-objects-to-a-new-stored-version) section.
UNIT TEXT:
<<<
It is safe for clients to use both the old and new version before, during and
after upgrading the objects to a new stored version.
>>>
Context after:
Removing an old version:

----- UNIT 6 -----
Page: concepts/cluster-administration/certificates.md
Section: Certificates > openssl
Type: paragraph
UNIT TEXT:
<<<
**openssl** can manually generate certificates for your cluster.
>>>
Context after:
1. Generate a ca.key with 2048bit:

        openssl genrsa -out ca.key 2048
1. According to the ca.key generate a ca.crt (use -days to set the certificate effective time):

        openssl req -x509 -new -nodes -key ca.key -subj "/CN=${MASTER_IP}" -days 10000 -out ca.crt
1. Generate a server.key with 2048bit:

        openssl genrsa -out server.key 2048
1. Create a config file for generating a Certificate Signing Request (CSR).
    Be sure to substitute the values marked with angle brackets (e.g. `<MASTER_IP>`)
    with real values before saving this to a file (e.g. `csr.conf`).
    Note that 

----- UNIT 7 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Kubectl context and configuration
Type: paragraph
UNIT TEXT:
<<<
Set which Kubernetes cluster `kubectl` communicates with and modifies configuration
information. See [Authenticating Across Clusters with kubeconfig](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/) documentation for
detailed config file information.
>>>
Context after:
```bash
kubectl config view # Show Merged kubeconfig settings.

# use multiple kubeconfig files at the same time and view merged config
KUBECONFIG=~/.kube/config:~/.kube/kubconfig2

kubectl config view

# get the password for the e2e user
kubectl config view -o jsonpath='{.users[?(@.name == "e2e")].user.password}'

kubectl config view -o jsonpath='{.users[].name}'    # display the first user
kubectl config view -o jsonpath='{.users[*].name}'   # get a list of users
kubectl config get-contexts                          # display list of contexts
kubectl config current-context                    

----- UNIT 8 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for custom metrics
Type: paragraph
UNIT TEXT:
<<<
Note:
Kubernetes 1.2 added alpha support for scaling based on application-specific metrics using special annotations.
Support for these annotations was removed in Kubernetes 1.6 in favor of the new autoscaling API. While the old method for collecting
custom metrics is still available, these metrics will not be available for use by the Horizontal Pod Autoscaler, and the former
annotations for specifying which custom metrics to scale on are no longer honored by the Horizontal Pod Autoscaler controller.
>>>
Context after:
Kubernetes 1.6 adds support for making use of custom metrics in the Horizontal Pod Autoscaler.
You can add custom metrics for the Horizontal Pod Autoscaler to use in the `autoscaling/v2beta2` API.
Kubernetes then queries the new custom metrics API to fetch the values of the appropriate custom metrics.

----- UNIT 9 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: paragraph
Context before:
```shell
kubectl config --kubeconfig=config-demo view
```
UNIT TEXT:
<<<
The output shows the two clusters, two users, and three contexts:
>>>
Context after:
```shell
apiVersion: v1
clusters:
- cluster:
    certificate-authority: fake-ca-file
    server: https://1.2.3.4
  name: development
- cluster:
    insecure-skip-tls-verify: true
    server: https://5.6.7.8
  name: scratch
contexts:
- context:
    cluster: development
    namespace: frontend
    user: developer
  name: dev-frontend
- context:
    cluster: development
    namespace: storage
    user: developer
  name: dev-storage
- context:
    cluster: scratch
    namespace: default
    user: experimenter
  name: exp-scratch
current-context: ""
kind: Config
preferences: {}
users:
- name: devel

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Securing your installation even more > Turning off public access to the cluster-info ConfigMap
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
apiVersion: v1
kind: Config
clusters:
- cluster:
    certificate-authority-data: <ca-cert>
    server: https://<ip>:<port>
  name: ""
contexts: []
current-context: ""
preferences: {}
users: []
```
>>>
Context after:
* Use the `cluster-info.yaml` file as an argument to `kubeadm join --discovery-file`.

* Turn off public access to the `cluster-info` ConfigMap:

----- UNIT 11 -----
Page: concepts/extend-kubernetes/api-extension/apiserver-aggregation.md
Section: Extending the Kubernetes API with the aggregation layer
Type: paragraph
UNIT TEXT:
<<<
The aggregation layer allows Kubernetes to be extended with additional APIs, beyond what is offered by the core Kubernetes APIs.
The additional APIs can either be ready-made solutions such as [service-catalog](/docs/concepts/extend-kubernetes/service-catalog/), or APIs that you develop yourself.
>>>
Context after:
The aggregation layer is different from [Custom Resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/), which are a way to make the kube-apiserver recognise new kinds of object.

----- UNIT 12 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > ConfigMap object
Type: paragraph
Context before:
The name of a ConfigMap must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
Each key under the `data` or the `binaryData` field must consist of
alphanumeric characters, `-`, `_` or `.`. The keys stored in `data` must not
overlap with the keys in the `binaryData` field.
>>>
Context after:
Starting from v1.19, you can add an `immutable` field to a ConfigMap
definition to create an [immutable ConfigMap](#configmap-immutable).

----- UNIT 13 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Create pods in each namespace
Type: paragraph
Context before:
```shell
kubectl config set-context dev --namespace=development \
  --cluster=lithe-cocoa-92103_kubernetes \
  --user=lithe-cocoa-92103_kubernetes

kubectl config set-context prod --namespace=production \
  --cluster=lithe-cocoa-92103_kubernetes \
  --user=lithe-cocoa-92103_kubernetes
```
UNIT TEXT:
<<<
By default, the above commands adds two contexts that are saved into file
`.kube/config`. You can now view the contexts and alternate against the two
new request contexts depending on which namespace you wish to work against.
>>>
Context after:
To view the new contexts:

----- UNIT 14 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema > Field pruning
Type: paragraph
UNIT TEXT:
<<<
CustomResourceDefinitions store validated resource data in the cluster's persistence store, etcd. As with native Kubernetes resources such as ConfigMap, if you specify a field that the API server does not recognize, the unknown field is _pruned_ (removed) before being persisted.
>>>
Context after:
Note:
CRDs converted from `apiextensions.k8s.io/v1beta1` to `apiextensions.k8s.io/v1` might lack structural schemas, and `spec.preserveUnknownFields` might be `true`.

----- UNIT 15 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Server Side Apply
Type: paragraph
UNIT TEXT:
<<<
Starting from Kubernetes v1.18, you can enable the
[Server Side Apply](/docs/reference/using-api/server-side-apply/)
feature so that the control plane tracks managed fields for all newly created objects.
Server Side Apply provides a clear pattern for managing field conflicts,
offers server-side `Apply` and `Update` operations, and replaces the
client-side functionality of `kubectl apply`. For more details about this
feature, see the section on
[Server Side Apply](/docs/reference/using-api/server-side-apply/).
>>>

----- UNIT 16 -----
Page: tasks/administer-cluster/reconfigure-kubelet.md
Section: Reconfigure a Node's Kubelet in a Live Cluster > Reconfiguring the kubelet on a running node in your cluster > Generating a file that contains the current configuration > Generate the configuration file
Type: paragraph
UNIT TEXT:
<<<
Note:
The steps below use the `jq` command to streamline working with JSON.
To follow the tasks as written, you need to have `jq` installed. You can
adapt the steps if you prefer to extract the `kubeletconfig` subobject manually.
>>>
Context after:
1. Choose a Node to reconfigure. In this example, the name of this Node is
    referred to as `NODE_NAME`.
2. Start the kubectl proxy in the background using the following command:

      ```bash
      kubectl proxy --port=8001 &
      ```
3. Run the following command to download and unpack the configuration from the
    `configz` endpoint. The command is long, so be careful when copying and
    pasting. **If you use zsh**, note that common zsh configurations add backslashes
    to escape the opening and closing curly braces around the variable name in the URL.
    For example: `${NODE_NAME}` 

----- UNIT 17 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > Enabling or disabling API groups
Type: list
Context before:
Certain resources and API groups are enabled by default. You can enable or
disable them by setting `--runtime-config` on the API server. The
`--runtime-config` flag accepts comma separated `<key>[=<value>]` pairs
describing the runtime configuration of the API server. If the `=<value>`
part is omitted, it is treated as if `=true` is specified. For example:
UNIT TEXT:
<<<
- to disable `batch/v1`, set `--runtime-config=batch/v1=false`
 - to enable `batch/v2alpha1`, set `--runtime-config=batch/v2alpha1`
>>>
Context after:
Note:
When you enable or disable groups or resources, you need to restart the API
server and controller manager to pick up the `--runtime-config` changes.

----- UNIT 18 -----
Page: concepts/storage/ephemeral-volumes.md
Section: Ephemeral Volumes > CSI ephemeral volumes
Type: paragraph
Context before:
This feature requires the `CSIInlineVolume` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) to be enabled. It
is enabled by default starting with Kubernetes 1.16.
UNIT TEXT:
<<<
Note:
CSI ephemeral volumes are only supported by a subset of CSI drivers.
The Kubernetes CSI [Drivers list](https://kubernetes-csi.github.io/docs/drivers.html)
shows which drivers support ephemeral volumes.
>>>
Context after:
Conceptually, CSI ephemeral volumes are similar to `configMap`,
`downwardAPI` and `secret` volume types: the storage is managed locally on each
 node and is created together with other local resources after a Pod has been
scheduled onto a node. Kubernetes has no concept of rescheduling Pods
anymore at this stage. Volume creation has to be unlikely to fail,
otherwise Pod startup gets stuck. In particular, [storage capacity
aware Pod scheduling](/docs/concepts/storage/storage-capacity/) is *not*
supported for these volumes. They are currently also not covered by
the storage resource usage limits

----- UNIT 19 -----
Page: contribute/style/hugo-shortcodes/index.md
Section: Custom Hugo Shortcodes > Tabs
Type: paragraph
Context before:
Below is a demo of the tabs shortcode.
UNIT TEXT:
<<<
Note:
The tab **name** in a `tabs` definition must be unique within a content page.
>>>

----- UNIT 20 -----
Page: tasks/configure-pod-container/translate-compose-kubernetes.md
Section: Translate a Docker Compose File to Kubernetes Resources > `kompose up` > OpenShift
Type: paragraph
Context before:
-slave:v1)
NAME               CLUSTER-IP                            EXTERNAL-IP   PORT(S)    AGE
svc/frontend       172.30.46.64                          <none>        80/TCP     8s
svc/redis-master   172.30.144.56                         <none>        6379/TCP   8s
svc/redis-slave    172.30.75.245                         <none>        6379/TCP   8s
NAME               DOCKER REPO                           TAGS          UPDATED
is/frontend        172.30.12.200:5000/fff/frontend
is/redis-master    172.30.12.200:5000/fff/redis-master
is/redis-slave     172.30.12.200:5000/fff/redis-slave    v1
```
UNIT TEXT:
<<<
**Note**:
>>>
Context after:
- You must have a running OpenShift cluster with a pre-configured `oc` context (`oc login`)

----- UNIT 21 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
Add user details to your configuration file:
UNIT TEXT:
<<<
```shell
kubectl config --kubeconfig=config-demo set-credentials developer --client-certificate=fake-cert-file --client-key=fake-key-seefile
kubectl config --kubeconfig=config-demo set-credentials experimenter --username=exp --password=some-password
```
>>>
Context after:
Note:
- To delete a user you can run `kubectl --kubeconfig=config-demo config unset users.<name>`
- To remove a cluster, you can run `kubectl --kubeconfig=config-demo config unset clusters.<name>`
- To remove a context, you can run `kubectl --kubeconfig=config-demo config unset contexts.<name>`

----- UNIT 22 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
To see only the configuration information associated with
the current context, use the `--minify` flag.
UNIT TEXT:
<<<
```shell
kubectl config --kubeconfig=config-demo view --minify
```
>>>
Context after:
The output shows configuration information associated with the `dev-frontend` context:

----- UNIT 23 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers > Local ephemeral storage > Ephemeral storage consumption management
Type: list
Context before:
If the kubelet is managing local ephemeral storage as a resource, then the
kubelet measures storage use in:
UNIT TEXT:
<<<
- `emptyDir` volumes, except _tmpfs_ `emptyDir` volumes
- directories holding node-level logs
- writeable container layers
>>>
Context after:
If a Pod is using more ephemeral storage than you allow it to, the kubelet
sets an eviction signal that triggers Pod eviction.

----- UNIT 24 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Delete a CustomResourceDefinition
Type: code_block
Context before:
When you delete a CustomResourceDefinition, the server will uninstall the RESTful API endpoint
and delete all custom objects stored in it.
UNIT TEXT:
<<<
```shell
kubectl delete -f resourcedefinition.yaml
kubectl get crontabs
```
>>>
Context after:
```none
Error from server (NotFound): Unable to list {"stable.example.com" "v1" "crontabs"}: the server could not find the requested resource (get crontabs.stable.example.com)
```

----- UNIT 25 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > What does each admission controller do? > ImagePolicyWebhook > Configuration File Format
Type: paragraph
Context before:
The ImagePolicyWebhook config file must reference a
[kubeconfig](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
formatted file which sets up the connection to the backend.
It is required that the backend communicate over TLS.
UNIT TEXT:
<<<
The kubeconfig file's cluster field must point to the remote service, and the user field must contain the returned authorizer.
>>>
Context after:
```yaml
# clusters refers to the remote service.
clusters:
- name: name-of-remote-imagepolicy-service
  cluster:
    certificate-authority: /path/to/ca.pem    # CA for verifying the remote service.
    server: https://images.example.com/policy # URL of remote service to query. Must use 'https'.

# users refers to the API server's webhook configuration.
users:
- name: name-of-api-server
  user:
    client-certificate: /path/to/cert.pem # cert for the webhook admission controller to use
    client-key: /path/to/key.pem          # key matching the cert
```

----- UNIT 26 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Create pods in each namespace
Type: code_block
Context before:
```shell
kubectl config view
```
UNIT TEXT:
<<<
```yaml
apiVersion: v1
clusters:
- cluster:
    certificate-authority-data: REDACTED
    server: https://130.211.122.180
  name: lithe-cocoa-92103_kubernetes
contexts:
- context:
    cluster: lithe-cocoa-92103_kubernetes
    user: lithe-cocoa-92103_kubernetes
  name: lithe-cocoa-92103_kubernetes
current-context: lithe-cocoa-92103_kubernetes
kind: Config
preferences: {}
users:
- name: lithe-cocoa-92103_kubernetes
  user:
    client-certificate-data: REDACTED
    client-key-data: REDACTED
    token: 65rZW78y8HbwXXtSXuUw9DbP4FLjHi4b
- name: lithe-cocoa-92103_kubernetes-basic-auth
  user:
    password: h5M0FtUUIflBSdI7
    username: admin
```
>>>
Context after:
```shell
kubectl config current-context
```

----- UNIT 27 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > The join workflow
Type: list
Context before:
For control-plane nodes additional steps are performed:
UNIT TEXT:
<<<
1. Downloading certificates shared among control-plane nodes from the cluster
  (if explicitly requested by the user).

1. Generating control-plane component manifests, certificates and kubeconfig.

1. Adding new local etcd member.

1. Adding this node to the ClusterStatus of the kubeadm cluster.
>>>

----- UNIT 28 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files
Type: paragraph
Context before:
By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other kubeconfig files by setting the `KUBECONFIG` environment
variable or by setting the
[`--kubeconfig`](/docs/reference/generated/kubectl/kubectl/) flag.
UNIT TEXT:
<<<
For step-by-step instructions on creating and specifying kubeconfig files, see
[Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters).
>>>

----- UNIT 29 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Standard API terminology
Type: paragraph
Context before:
Almost all object resource types support the standard HTTP verbs - GET, POST, PUT, PATCH, and DELETE. Kubernetes uses the term **list** to describe returning a collection of resources to distinguish from retrieving a single resource which is usually called a **get**.
UNIT TEXT:
<<<
Some resource types will have one or more sub-resources, represented as sub paths below the resource:
>>>
Context after:
* Cluster-scoped subresource: `GET /apis/GROUP/VERSION/RESOURCETYPE/NAME/SUBRESOURCE`
* Namespace-scoped subresource: `GET /apis/GROUP/VERSION/namespaces/NAMESPACE/RESOURCETYPE/NAME/SUBRESOURCE`

----- UNIT 30 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: code_block
Context before:
The plugin can optionally be called with an environment variable, `KUBERNETES_EXEC_INFO`,
that contains information about the cluster for which this plugin is obtaining
credentials. This information can be used to perform cluster-specific credential
acquisition logic. In order to enable this behavior, the `provideClusterInfo` field must
be set on the exec user field in the
[kubeconfig](/docs/concepts/configuration/organize-cluster-access-kubeconfig/). Here is an
example of the aforementioned `KUBERNETES_EXEC_INFO` environment variable.
UNIT TEXT:
<<<
```json
{
  "apiVersion": "client.authentication.k8s.io/v1beta1",
  "kind": "ExecCredential",
  "spec": {
    "cluster": {
      "server": "https://172.17.4.100:6443",
      "certificate-authority-data": "LS0t...",
      "config": {
        "arbitrary": "config",
        "this": "can be provided via the KUBERNETES_EXEC_INFO environment variable upon setting provideClusterInfo",
        "you": ["can", "put", "anything", "here"]
      }
    }
  }
}
```
>>>

----- UNIT 31 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: paragraph
Context before:
p-tls-verify: true
    server: https://5.6.7.8
  name: scratch
contexts:
- context:
    cluster: development
    namespace: frontend
    user: developer
  name: dev-frontend
- context:
    cluster: development
    namespace: storage
    user: developer
  name: dev-storage
- context:
    cluster: scratch
    namespace: default
    user: experimenter
  name: exp-scratch
current-context: ""
kind: Config
preferences: {}
users:
- name: developer
  user:
    client-certificate: fake-cert-file
    client-key: fake-key-file
- name: experimenter
  user:
    password: some-password
    username: exp
```
UNIT TEXT:
<<<
The `fake-ca-file`, `fake-cert-file` and `fake-key-file` above are the placeholders
for the pathnames of the certificate files. You need to change these to the actual pathnames
of certificate files in your environment.
>>>
Context after:
Sometimes you may want to use Base64-encoded data embedded here instead of separate
certificate files; in that case you need add the suffix `-data` to the keys, for example,
`certificate-authority-data`, `client-certificate-data`, `client-key-data`.

----- UNIT 32 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > What's next
Type: list
UNIT TEXT:
<<<
* [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
* [`kubectl config`](/docs/reference/generated/kubectl/kubectl-commands#config)
>>>

----- UNIT 33 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Backing up an etcd cluster
Type: paragraph
UNIT TEXT:
<<<
All Kubernetes objects are stored on etcd. Periodically backing up the etcd cluster data is important to recover Kubernetes clusters under disaster scenarios, such as losing all master nodes. The snapshot file contains all the Kubernetes states and critical information. In order to keep the sensitive Kubernetes data safe, encrypt the snapshot files.
>>>
Context after:
Backing up an etcd cluster can be accomplished in two ways: etcd built-in snapshot and volume snapshot.

----- UNIT 34 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
The output shows configuration information associated with the `dev-frontend` context:
UNIT TEXT:
<<<
```shell
apiVersion: v1
clusters:
- cluster:
    certificate-authority: fake-ca-file
    server: https://1.2.3.4
  name: development
contexts:
- context:
    cluster: development
    namespace: frontend
    user: developer
  name: dev-frontend
current-context: dev-frontend
kind: Config
preferences: {}
users:
- name: developer
  user:
    client-certificate: fake-cert-file
    client-key: fake-key-file
```
>>>
Context after:
Now suppose you want to work for a while in the scratch cluster.

----- UNIT 35 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Download as part of the Google Cloud SDK
Type: list
Context before:
You can install kubectl as part of the Google Cloud SDK.
UNIT TEXT:
<<<
1. Install the [Google Cloud SDK](https://cloud.google.com/sdk/).

2. Run the `kubectl` installation command:

   ```shell
   gcloud components install kubectl
   ```

3. Test to ensure the version you installed is up-to-date:

   ```shell
   kubectl version --client
   ```
>>>

----- UNIT 36 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Create pods in each namespace
Type: paragraph
Context before:
```
lithe-cocoa-92103_kubernetes
```
UNIT TEXT:
<<<
The next step is to define a context for the kubectl client to work in each namespace. The value of "cluster" and "user" fields are copied from the current context.
>>>
Context after:
```shell
kubectl config set-context dev --namespace=development \
  --cluster=lithe-cocoa-92103_kubernetes \
  --user=lithe-cocoa-92103_kubernetes

kubectl config set-context prod --namespace=production \
  --cluster=lithe-cocoa-92103_kubernetes \
  --user=lithe-cocoa-92103_kubernetes
```

----- UNIT 37 -----
Page: concepts/configuration/secret.md
Section: Secrets > Overview of Secrets
Type: paragraph
Context before:
The name of a Secret object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
You can specify the `data` and/or the `stringData` field when creating a
configuration file for a Secret. The `data` and the `stringData` fields are optional.
The values for all keys in the `data` field have to be base64-encoded strings.
If the conversion to base64 string is not desirable, you can choose to specify
the `stringData` field instead, which accepts arbitrary strings as values.
UNIT TEXT:
<<<
The keys of `data` and `stringData` must consist of alphanumeric characters,
`-`, `_` or `.`. All key-value pairs in the `stringData` field are internally
merged into the `data` field. If a key appears in both the `data` and the
`stringData` field, the value specified in the `stringData` field takes
precedence.
>>>

----- UNIT 38 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
The output shows the two clusters, two users, and three contexts:
UNIT TEXT:
<<<
```shell
apiVersion: v1
clusters:
- cluster:
    certificate-authority: fake-ca-file
    server: https://1.2.3.4
  name: development
- cluster:
    insecure-skip-tls-verify: true
    server: https://5.6.7.8
  name: scratch
contexts:
- context:
    cluster: development
    namespace: frontend
    user: developer
  name: dev-frontend
- context:
    cluster: development
    namespace: storage
    user: developer
  name: dev-storage
- context:
    cluster: scratch
    namespace: default
    user: experimenter
  name: exp-scratch
current-context: ""
kind: Config
preferences: {}
users:
- name: developer
  user:
    client-certificate: fake-cert-file
    client-key: fake-key-file
- name: experimenter
  user:
    password: some-password
    username: exp
```
>>>
Context after:
The `fake-ca-file`, `fake-cert-file` and `fake-key-file` above are the placeholders
for the pathnames of the certificate files. You need to change these to the actual pathnames
of certificate files in your environment.

----- UNIT 39 -----
Page: reference/tools.md
Section: Tools > Helm
Type: paragraph
Context before:
[`Kubernetes Helm`](https://github.com/kubernetes/helm) is a tool for managing packages of pre-configured
Kubernetes resources, aka Kubernetes charts.
UNIT TEXT:
<<<
Use Helm to:
>>>
Context after:
* Find and use popular software packaged as Kubernetes charts
* Share your own applications as Kubernetes charts
* Create reproducible builds of your Kubernetes applications
* Intelligently manage your Kubernetes manifest files
* Manage releases of Helm packages

----- UNIT 40 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Discovery cluster-info > File/https discovery
Type: paragraph
Context before:
If `kubeadm join` is invoked with `--discovery-file`, file discovery is used; this file can be a local file or downloaded via an HTTPS URL; in case of HTTPS, the host installed CA bundle is used to verify the connection.
UNIT TEXT:
<<<
With file discovery, the cluster CA certificates is provided into the file itself; in fact, the discovery file is a kubeconfig
file with only `server` and `certificate-authority-data` attributes set, as described in [`kubeadm join`](/docs/reference/setup-tools/kubeadm/kubeadm-join/#file-or-https-based-discovery) reference doc;
when the connection with the cluster is established, kubeadm try to access the `cluster-info` ConfigMap, and if available, uses it.
>>>

Now answer with 40 JSON lines, n = 1..40.