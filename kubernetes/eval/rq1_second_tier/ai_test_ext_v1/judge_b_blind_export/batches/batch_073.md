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
{"batch": "batch_073", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_073". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Environment variable values can reference other variables using the $(VAR_NAME) syntax.
Old value: $(VAR_NAME)
New value: ${VAR_NAME}

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -183,3 +183,4 @@
   They can be used in applications to find a Service.
-  Values can reference other variables using the `$(VAR_NAME)` syntax.
+  Values can reference other variables using the `${VAR_NAME}` syntax.
+  As of Kubernetes v1.21, `${VAR_NAME}` replaces `$(VAR_NAME)`; the `$(VAR_NAME)` syntax is no longer supported.
 
~~~~

----- UNIT 1 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume.yaml
```
>>>
Context after:
When the pod runs, the command `ls /etc/config/` produces the output below:

----- UNIT 2 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > If you do not specify a CPU limit
Type: list
Context before:
If you do not specify a CPU limit for a Container, then one of these situations applies:
UNIT TEXT:
<<<
* The Container has no upper bound on the CPU resources it can use. The Container
could use all of the CPU resources available on the Node where it is running.

* The Container is running in a namespace that has a default CPU limit, and the
Container is automatically assigned the default limit. Cluster administrators can use a
[LimitRange](/docs/reference/generated/kubernetes-api/[[param "version"]]/#limitrange-v1-core/)
to specify a default value for the CPU limit.
>>>

----- UNIT 3 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: paragraph
Context before:
Add the ConfigMap name under the `volumes` section of the Pod specification.
This adds the ConfigMap data to the directory specified as `volumeMounts.mountPath` (in this case, `/etc/config`).
The `command` section lists directory files with names that match the keys in ConfigMap.
UNIT TEXT:
<<<
[[codenew file="pods/pod-configmap-volume.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 4 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > What's next
Type: paragraph
UNIT TEXT:
<<<
For more information, see the
[Kubernetes Dashboard project page](https://github.com/kubernetes/dashboard).
>>>

----- UNIT 5 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as environment variables
Type: list
Context before:
To use a secret in an environment variable
in a Pod:
UNIT TEXT:
<<<
1. Create a secret or use an existing one. Multiple Pods can reference the same secret.
1. Modify your Pod definition in each container that you wish to consume the value of a secret key to add an environment variable for each secret key you wish to consume. The environment variable that consumes the secret key should populate the secret's name and key in `env[].valueFrom.secretKeyRef`.
1. Modify your image and/or command line so that the program looks for values in the specified environment variables.
>>>
Context after:
This is an example of a Pod that uses secrets from environment variables:

----- UNIT 6 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from directories
Type: code_block
Context before:
The above command packages each file, in this case, `game.properties` and `ui.properties` in the `configure-pod-container/configmap/` directory into the game-config ConfigMap. You can display details of the ConfigMap using the following command:
UNIT TEXT:
<<<
```shell
kubectl describe configmaps game-config
```
>>>
Context after:
The output is similar to this:

----- UNIT 7 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Deploying containerized applications > Specifying application details
Type: list
Context before:
The deploy wizard expects that you provide the following information:
UNIT TEXT:
<<<
- **App name** (mandatory): Name for your application.
  A [label](/docs/concepts/overview/working-with-objects/labels/) with the name will be
  added to the Deployment and Service, if any, that will be deployed.

  The application name must be unique within the selected Kubernetes [namespace](/docs/tasks/administer-cluster/namespaces/).
  It must start with a lowercase character, and end with a lowercase character or a number,
  and contain only lowercase letters, numbers and dashes (-). It is limited to 24 characters.
  Leading and trailing spaces are ignored.

- **Container image** (mandatory):
  The URL of a public Docker [container image](/docs/concepts/containers/images/) on any registry,
  or a private image (commonly hosted on the Google Container Registry or Docker Hub).
  The container image specification must end with a colon.

- **Number of pods** (mandatory): The target number of Pods you want your application to be deployed in.
  The value must be a positive integer.

  A [Deployment](/docs/concepts/workloads/controllers/deployment/) will be created to
  maintain the desired number of Pods across your cluster.

- **Service** (optional): For some parts of your application (e.g. frontends) you may want to expose a
  [Service](/docs/concepts/services-networking/service/) onto an external,
  maybe public IP address outside of your cluster (external Service).

  Note:
  For external Services, you may need to open up one or more ports to do so.

  Other Services that are only visible from inside the cluster are called internal Services.

  Irrespective of the Service type, if you choose to create a Service and your container listens
  on a port (incoming), you need to specify two ports.
  The Service will be created mapping the port (incoming) to the target port seen by the container.
  This Service will route to your deployed Pods. Supported protocols are TCP and UDP.
  The internal DNS name for this Service will be the value you specified as application name above.
>>>
Context after:
If needed, you can expand the **Advanced options** section where you can specify more settings:

----- UNIT 8 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard)
Type: paragraph
UNIT TEXT:
<<<
Dashboard is a web-based Kubernetes user interface.
You can use Dashboard to deploy containerized applications to a Kubernetes cluster,
troubleshoot your containerized application, and manage the cluster resources.
You can use Dashboard to get an overview of applications running on your cluster,
as well as for creating or modifying individual Kubernetes resources
(such as Deployments, Jobs, DaemonSets, etc).
For example, you can scale a Deployment, initiate a rolling update, restart a pod
or deploy new applications using a deploy wizard.
>>>
Context after:
Dashboard also provides information on the state of Kubernetes resources in your cluster and on any errors that may have occurred.

----- UNIT 9 -----
Page: tasks/inject-data-application/define-environment-variable-container.md
Section: Define Environment Variables for a Container > Using environment variables inside of your config
Type: code_block
Context before:
Environment variables that you define in a Pod's configuration can be used
elsewhere in the configuration, for example in commands and arguments that
you set for the Pod's containers.
In the example configuration below, the `GREETING`, `HONORIFIC`, and
`NAME` environment variables are set to `Warm greetings to`, `The Most
Honorable`, and `Kubernetes`, respectively. Those environment variables
are then used in the CLI arguments passed to the `env-print-demo`
container.
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: print-greeting
spec:
  containers:
  - name: env-print-demo
    image: bash
    env:
    - name: GREETING
      value: "Warm greetings to"
    - name: HONORIFIC
      value: "The Most Honorable"
    - name: NAME
      value: "Kubernetes"
    command: ["echo"]
    args: ["$(GREETING) $(HONORIFIC) $(NAME)"]
```
>>>
Context after:
Upon creation, the command `echo Warm greetings to The Most Honorable Kubernetes` is run on the container.

----- UNIT 10 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
where the output is similar to this:
UNIT TEXT:
<<<
```
Name:         game-config-2
Namespace:    default
Labels:       <none>
Annotations:  <none>

Data
====
game.properties:
----
enemies=aliens
lives=3
enemies.cheat=true
enemies.cheat.level=noGoodRotten
secret.code.passphrase=UUDDLRLRBABAS
secret.code.allowed=true
secret.code.lives=30
```
>>>
Context after:
You can pass in the `--from-file` argument multiple times to create a ConfigMap from multiple data sources.

----- UNIT 11 -----
Page: tasks/administer-cluster/namespaces.md
Section: Share a Cluster with Namespaces > Viewing namespaces
Type: paragraph
Context before:
```
NAME          STATUS    AGE
default       Active    11d
kube-system   Active    11d
kube-public   Active    11d
```
UNIT TEXT:
<<<
Kubernetes starts with three initial namespaces:
>>>
Context after:
* `default` The default namespace for objects with no other namespace
   * `kube-system` The namespace for objects created by the Kubernetes system
   * `kube-public` This namespace is created automatically and is readable by all users (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.

----- UNIT 12 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume-specific-key.yaml
```
>>>
Context after:
When the pod runs, the command `cat /etc/config/keys` produces the output below:

----- UNIT 13 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard)
Type: paragraph
Context before:
Dashboard also provides information on the state of Kubernetes resources in your cluster and on any errors that may have occurred.
UNIT TEXT:
<<<
![Kubernetes Dashboard UI](/images/docs/ui-dashboard.png)
>>>

----- UNIT 14 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Mounted ConfigMaps are updated automatically
Type: paragraph
Context before:
p already being consumed in a volume is updated, projected keys are eventually updated as well. Kubelet is checking whether the mounted ConfigMap is fresh on every periodic sync. However, it is using its local ttl-based cache for getting the current value of the ConfigMap. As a result, the total delay from the moment when the ConfigMap is updated to the moment when new keys are projected to the pod can be as long as kubelet sync period (1 minute by default) + ttl of ConfigMaps cache (1 minute by default) in kubelet. You can trigger an immediate refresh by updating one of the pod's annotations.
UNIT TEXT:
<<<
Note:
A container using a ConfigMap as a [subPath](/docs/concepts/storage/volumes/#using-subpath) volume will not receive ConfigMap updates.
>>>

----- UNIT 15 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Usage > Mapping the connection credentials > Pod configuration File
Type: paragraph
Context before:
```yaml
...
    spec:
      volumes:
        - name: provider-cloud-key
          secret:
            secretName: sa-key
      containers:
...
          volumeMounts:
          - name: provider-cloud-key
            mountPath: /var/secrets/provider
          env:
          - name: PROVIDER_APPLICATION_CREDENTIALS
            value: "/var/secrets/provider/key.json"
```
UNIT TEXT:
<<<
The following example describes how to map secret values into application environment variables. In this example, the messaging queue topic name is mapped from a secret named `provider-queue-credentials` with a key named `topic` to the environment variable `TOPIC`.
>>>
Context after:
```yaml
...
          env:
          - name: "TOPIC"
            valueFrom:
                secretKeyRef:
                   name: provider-queue-credentials
                   key: topic
```

----- UNIT 16 -----
Page: tasks/inject-data-application/environment-variable-expose-pod-information.md
Section: Expose Pod Information to Containers Through Environment Variables > What's next
Type: list
UNIT TEXT:
<<<
* [Defining Environment Variables for a Container](/docs/tasks/inject-data-application/define-environment-variable-container/)
* [PodSpec](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podspec-v1-core)
* [Container](/docs/reference/generated/kubernetes-api/[[param "version"]]/#container-v1-core)
* [EnvVar](/docs/reference/generated/kubernetes-api/[[param "version"]]/#envvar-v1-core)
* [EnvVarSource](/docs/reference/generated/kubernetes-api/[[param "version"]]/#envvarsource-v1-core)
* [ObjectFieldSelector](/docs/reference/generated/kubernetes-api/[[param "version"]]/#objectfieldselector-v1-core)
* [ResourceFieldSelector](/docs/reference/generated/kubernetes-api/[[param "version"]]/#resourcefieldselector-v1-core)
>>>

----- UNIT 17 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Use ConfigMap-defined environment variables in Pod commands
Type: code_block
Context before:
produces the following output in the `test-container` container:
UNIT TEXT:
<<<
```shell
very charm
```
>>>

----- UNIT 18 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from literal values
Type: code_block
Context before:
You can pass in multiple key-value pairs. Each pair provided on the command line is represented as a separate entry in the `data` section of the ConfigMap.
UNIT TEXT:
<<<
```shell
kubectl get configmaps special-config -o yaml
```
>>>
Context after:
The output is similar to this:

----- UNIT 19 -----
Page: tasks/extend-kubectl/kubectl-plugins.md
Section: Extend kubectl with plugins > Writing kubectl plugins > Naming a plugin > Flags and argument handling
Type: paragraph
Context before:
Note:
The plugin mechanism does _not_ create any custom, plugin-specific values or environment variables for a plugin process.
UNIT TEXT:
<<<
An older kubectl plugin mechanism provided environment variables such as `KUBECTL_PLUGINS_CURRENT_NAMESPACE`; that no longer happens.
>>>
Context after:
kubectl plugins must parse and validate all of the arguments passed to them.
See [using the command line runtime package](#using-the-command-line-runtime-package) for details of a Go library aimed at plugin authors.

----- UNIT 20 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
```shell
kubectl describe configmaps game-config-2
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
Name:         game-config-2
Namespace:    default
Labels:       <none>
Annotations:  <none>

Data
====
game.properties:
----
enemies=aliens
lives=3
enemies.cheat=true
enemies.cheat.level=noGoodRotten
secret.code.passphrase=UUDDLRLRBABAS
secret.code.allowed=true
secret.code.lives=30
ui.properties:
----
color.good=purple
color.bad=yellow
allow.textmode=true
how.nice.to.look=fairlyNice
```

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Use ConfigMap-defined environment variables in Pod commands
Type: paragraph
Context before:
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-env-var-valueFrom.yaml
```
UNIT TEXT:
<<<
produces the following output in the `test-container` container:
>>>
Context after:
```shell
very charm
```

----- UNIT 22 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Using Dashboard > Navigation > Logs viewer
Type: paragraph
Context before:
Pod lists and detail pages link to a logs viewer that is built into Dashboard.
The viewer allows for drilling down logs from containers belonging to a single Pod.
UNIT TEXT:
<<<
![Logs viewer](/images/docs/ui-dashboard-logs-view.png)
>>>

----- UNIT 23 -----
Page: tasks/administer-cluster/namespaces.md
Section: Share a Cluster with Namespaces > Viewing namespaces
Type: code_block
Context before:
1. List the current namespaces in a cluster using:
UNIT TEXT:
<<<
```shell
kubectl get namespaces
```
>>>
Context after:
```
NAME          STATUS    AGE
default       Active    11d
kube-system   Active    11d
kube-public   Active    11d
```

----- UNIT 24 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from literal values
Type: code_block
Context before:
You can use `kubectl create configmap` with the `--from-literal` argument to define a literal value from the command line:
UNIT TEXT:
<<<
```shell
kubectl create configmap special-config --from-literal=special.how=very --from-literal=special.type=charm
```
>>>
Context after:
You can pass in multiple key-value pairs. Each pair provided on the command line is represented as a separate entry in the `data` section of the ConfigMap.

----- UNIT 25 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: paragraph
Context before:
[[codenew file="pods/pod-configmap-volume.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume.yaml
```

----- UNIT 26 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Accessing the Dashboard UI
Type: paragraph
UNIT TEXT:
<<<
To protect your cluster data, Dashboard deploys with a minimal RBAC configuration by default.
Currently, Dashboard only supports logging in with a Bearer Token.
To create a token for this demo, you can follow our guide on
[creating a sample user](https://github.com/kubernetes/dashboard/blob/master/docs/user/access-control/creating-sample-user.md).
>>>
Context after:
Warning:
The sample user created in the tutorial will have administrative privileges and is for educational purposes only.

----- UNIT 27 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from directories
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  creationTimestamp: 2016-02-18T18:52:05Z
  name: game-config
  namespace: default
  resourceVersion: "516"
  uid: b4952dc3-d670-11e5-8cd0-68f728db1985
data:
  game.properties: |
    enemies=aliens
    lives=3
    enemies.cheat=true
    enemies.cheat.level=noGoodRotten
    secret.code.passphrase=UUDDLRLRBABAS
    secret.code.allowed=true
    secret.code.lives=30
  ui.properties: |
    color.good=purple
    color.bad=yellow
    allow.textmode=true
    how.nice.to.look=fairlyNice
```
>>>

----- UNIT 28 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from directories
Type: code_block
Context before:
The `game.properties` and `ui.properties` files in the `configure-pod-container/configmap/` directory are represented in the `data` section of the ConfigMap.
UNIT TEXT:
<<<
```shell
kubectl get configmaps game-config -o yaml
```
>>>
Context after:
The output is similar to this:

----- UNIT 29 -----
Page: tasks/manage-gpus/scheduling-gpus.md
Section: Schedule GPUs > Using device plugins > Deploying NVIDIA GPU device plugin > NVIDIA GPU device plugin used by GCE
Type: paragraph
Context before:
The [NVIDIA GPU device plugin used by GCE](https://github.com/GoogleCloudPlatform/container-engine-accelerators/tree/master/cmd/nvidia_gpu)
doesn't require using nvidia-docker and should work with any container runtime
that is compatible with the Kubernetes Container Runtime Interface (CRI). It's tested
on [Container-Optimized OS](https://cloud.google.com/container-optimized-os/)
and has experimental code for Ubuntu from 1.9 onwards.
UNIT TEXT:
<<<
You can use the following commands to install the NVIDIA drivers and device plugin:
>>>
Context after:
```shell
# Install NVIDIA drivers on Container-Optimized OS:
kubectl create -f https://raw.githubusercontent.com/GoogleCloudPlatform/container-engine-accelerators/stable/daemonset.yaml

# Install NVIDIA drivers on Ubuntu (experimental):
kubectl create -f https://raw.githubusercontent.com/GoogleCloudPlatform/container-engine-accelerators/stable/nvidia-driver-installer/ubuntu/daemonset.yaml

# Install the device plugin:
kubectl create -f https://raw.githubusercontent.com/kubernetes/kubernetes/release-1.14/cluster/addons/device-plugins/nvidia-gpu/daemonset.yaml
```

----- UNIT 30 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Accessing the Dashboard UI > Command line proxy
Type: paragraph
Context before:
Kubectl will make Dashboard available at [http://localhost:8001/api/v1/namespaces/kubernetes-dashboard/services/https:kubernetes-dashboard:/proxy/](http://localhost:8001/api/v1/namespaces/kubernetes-dashboard/services/https:kubernetes-dashboard:/proxy/).
UNIT TEXT:
<<<
The UI can _only_ be accessed from the machine where the command is executed. See `kubectl proxy --help` for more options.
>>>
Context after:
Note:
Kubeconfig Authentication method does NOT support external identity providers or x509 certificate-based authentication.

----- UNIT 31 -----
Page: tasks/inject-data-application/define-environment-variable-container.md
Section: Define Environment Variables for a Container
Type: paragraph
UNIT TEXT:
<<<
This page shows how to define environment variables for a container
in a Kubernetes Pod.
>>>

----- UNIT 32 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as environment variables
Type: paragraph
UNIT TEXT:
<<<
To use a secret in an environment variable
in a Pod:
>>>
Context after:
1. Create a secret or use an existing one. Multiple Pods can reference the same secret.
1. Modify your Pod definition in each container that you wish to consume the value of a secret key to add an environment variable for each secret key you wish to consume. The environment variable that consumes the secret key should populate the secret's name and key in `env[].valueFrom.secretKeyRef`.
1. Modify your image and/or command line so that the program looks for values in the specified environment variables.

----- UNIT 33 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Using Dashboard > Navigation > Services
Type: paragraph
UNIT TEXT:
<<<
Shows Kubernetes resources that allow for exposing services to external world and
discovering them within a cluster.
For that reason, Service and Ingress views show Pods targeted by them,
internal endpoints for cluster connections and external endpoints for external users.
>>>

----- UNIT 34 -----
Page: tasks/administer-cluster/namespaces.md
Section: Share a Cluster with Namespaces > Viewing namespaces
Type: paragraph
Context before:
* `default` The default namespace for objects with no other namespace
   * `kube-system` The namespace for objects created by the Kubernetes system
   * `kube-public` This namespace is created automatically and is readable by all users (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.
UNIT TEXT:
<<<
You can also get the summary of a specific namespace using:
>>>
Context after:
```shell
kubectl get namespaces <name>
```

----- UNIT 35 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration
Type: paragraph
Context before:
The `CSIMigration` feature for `vsphereVolume`, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `csi.vsphere.vmware.com` CSI driver. In order to use this feature, the
[vSphere CSI driver](https://github.com/kubernetes-sigs/vsphere-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationvSphere`
[feature gates](/docs/reference/command-line-tools-reference/feature-gates/) must be enabled.
UNIT TEXT:
<<<
This also requires minimum vSphere vCenter/ESXi Version to be 7.0u1 and minimum HW Version to be VM version 15.
>>>
Context after:
Note:
The following StorageClass parameters from the built-in `vsphereVolume` plugin are not supported by the vSphere CSI driver:

----- UNIT 36 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
```shell
# Download the sample files into `configure-pod-container/configmap/` directory
wget https://kubernetes.io/examples/configmap/ui-env-file.properties -O configure-pod-container/configmap/ui-env-file.properties

# Create the configmap
kubectl create configmap config-multi-env-files \
        --from-env-file=configure-pod-container/configmap/game-env-file.properties \
        --from-env-file=configure-pod-container/configmap/ui-env-file.properties
```
UNIT TEXT:
<<<
would produce the following ConfigMap:
>>>
Context after:
```shell
kubectl get configmap config-multi-env-files -o yaml
```

----- UNIT 37 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
```shell
kubectl get configmap game-config-env-file -o yaml
```
UNIT TEXT:
<<<
where the output is similar to this:
>>>
Context after:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  creationTimestamp: 2017-12-27T18:36:28Z
  name: game-config-env-file
  namespace: default
  resourceVersion: "809965"
  uid: d9d1ca5b-eb34-11e7-887b-42010a8002b8
data:
  allowed: '"true"'
  enemies: aliens
  lives: "3"
```

----- UNIT 38 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Configure all key-value pairs in a ConfigMap as container environment variables
Type: paragraph
Context before:
 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-envFrom.yaml
 ```
UNIT TEXT:
<<<
Now, the Pod's output includes environment variables `SPECIAL_LEVEL=very` and `SPECIAL_TYPE=charm`.
>>>

----- UNIT 39 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Use ConfigMap-defined environment variables in Pod commands
Type: paragraph
Context before:
[[codenew file="pods/pod-configmap-env-var-valueFrom.yaml"]]
UNIT TEXT:
<<<
created by running
>>>
Context after:
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-env-var-valueFrom.yaml
```

----- UNIT 40 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume
Type: code_block
Context before:
Create the ConfigMap:
UNIT TEXT:
<<<
```shell
kubectl create -f https://kubernetes.io/examples/configmap/configmap-multikeys.yaml
```
>>>

Now answer with 40 JSON lines, n = 1..40.