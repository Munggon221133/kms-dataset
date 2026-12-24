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
{"batch": "batch_070", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_070". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from literal values
Type: paragraph
UNIT TEXT:
<<<
You can use `kubectl create configmap` with the `--from-literal` argument to define a literal value from the command line:
>>>
Context after:
```shell
kubectl create configmap special-config --from-literal=special.how=very --from-literal=special.type=charm
```

----- UNIT 2 -----
Page: tasks/inject-data-application/define-command-argument-container.md
Section: Define a Command and Arguments for a Container > Define a command and arguments when you create a Pod
Type: paragraph
UNIT TEXT:
<<<
When you create a Pod, you can define a command and arguments for the
containers that run in the Pod. To define a command, include the `command`
field in the configuration file. To define arguments for the command, include
the `args` field in the configuration file. The command and arguments that
you define cannot be changed after the Pod is created.
>>>
Context after:
The command and arguments that you define in the configuration file
override the default command and arguments provided by the container image.
If you define args, but do not define a command, the default command is used
with your new arguments.

----- UNIT 3 -----
Page: tasks/run-application/run-replicated-stateful-application.md
Section: Run a Replicated Stateful Application > Scaling the number of replicas
Type: paragraph
Context before:
Once they're up, you should see server IDs `103` and `104` start appearing in
the `SELECT @@server_id` loop output.
UNIT TEXT:
<<<
You can also verify that these new servers have the data you added before they
existed:
>>>
Context after:
```shell
kubectl run mysql-client --image=mysql:5.7 -i -t --rm --restart=Never --\
  mysql -h mysql-3.mysql -e "SELECT * FROM test.messages"
```

----- UNIT 4 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume
Type: paragraph
Context before:
[[codenew file="configmap/configmap-multikeys.yaml"]]
UNIT TEXT:
<<<
Create the ConfigMap:
>>>
Context after:
```shell
kubectl create -f https://kubernetes.io/examples/configmap/configmap-multikeys.yaml
```

----- UNIT 5 -----
Page: tasks/administer-cluster/namespaces.md
Section: Share a Cluster with Namespaces > Viewing namespaces
Type: code_block
Context before:
You can also get the summary of a specific namespace using:
UNIT TEXT:
<<<
```shell
kubectl get namespaces <name>
```
>>>
Context after:
Or you can get detailed information with:

----- UNIT 6 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap
Type: paragraph
UNIT TEXT:
<<<
ConfigMaps allow you to decouple configuration artifacts from image content to keep containerized applications portable. This page provides a series of usage examples demonstrating how to create ConfigMaps and configure Pods using data stored in ConfigMaps.
>>>

----- UNIT 7 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Define the key to use when creating a ConfigMap from a file
Type: paragraph
Context before:
```
kubectl get configmaps game-config-3 -o yaml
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
  creationTimestamp: 2016-02-18T18:54:22Z
  name: game-config-3
  namespace: default
  resourceVersion: "530"
  uid: 05f8da22-d671-11e5-8cd0-68f728db1985
data:
  game-special-key: |
    enemies=aliens
    lives=3
    enemies.cheat=true
    enemies.cheat.level=noGoodRotten
    secret.code.passphrase=UUDDLRLRBABAS
    secret.code.allowed=true
    secret.code.lives=30
```

----- UNIT 8 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Define container environment variables using ConfigMap data > Define container environment variables with data from multiple ConfigMaps
Type: list
Context before:
 ```shell
 kubectl create -f https://kubernetes.io/examples/configmap/configmaps.yaml
 ```
UNIT TEXT:
<<<
* Define the environment variables in the Pod specification.

  [[codenew file="pods/pod-multiple-configmap-env-variable.yaml"]]

  Create the Pod:
>>>
Context after:
 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-multiple-configmap-env-variable.yaml
 ```

----- UNIT 9 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from files
Type: paragraph
Context before:
```shell
# Create a kustomization.yaml file with ConfigMapGenerator
cat <<EOF >./kustomization.yaml
configMapGenerator:
- name: game-config-4
  files:
  - configure-pod-container/configmap/game.properties
EOF
```
UNIT TEXT:
<<<
Apply the kustomization directory to create the ConfigMap object.
>>>
Context after:
```shell
kubectl apply -k .
configmap/game-config-4-m9dm2f92bt created
```

----- UNIT 10 -----
Page: concepts/containers/container-environment.md
Section: Container Environment > Container environment > Cluster information
Type: paragraph
UNIT TEXT:
<<<
A list of all services that were running when a Container was created is available to that Container as environment variables.
Those environment variables match the syntax of Docker links.
>>>
Context after:
For a service named *foo* that maps to a Container named *bar*,
the following variables are defined:

----- UNIT 11 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Deploying the Dashboard UI
Type: paragraph
UNIT TEXT:
<<<
The Dashboard UI is not deployed by default. To deploy it, run the following command:
>>>
Context after:
```
kubectl apply -f https://raw.githubusercontent.com/kubernetes/dashboard/v2.0.0/aio/deploy/recommended.yaml
```

----- UNIT 12 -----
Page: tasks/inject-data-application/environment-variable-expose-pod-information.md
Section: Expose Pod Information to Containers Through Environment Variables > Use Container fields as values for environment variables
Type: paragraph
UNIT TEXT:
<<<
In the preceding exercise, you used Pod fields as the values for environment
variables. In this next exercise, you use Container fields as the values for
environment variables. Here is the configuration file for a Pod that has one
container:
>>>
Context after:
[[codenew file="pods/inject/dapi-envars-container.yaml"]]

----- UNIT 13 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
You can use `kubectl create configmap` to create a ConfigMap from an individual file, or from multiple files.
UNIT TEXT:
<<<
For example,
>>>
Context after:
```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties
```

----- UNIT 14 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap
Type: paragraph
UNIT TEXT:
<<<
Use the `kubectl create configmap` command to create ConfigMaps from [directories](#create-configmaps-from-directories), [files](#create-configmaps-from-files), or [literal values](#create-configmaps-from-literal-values):
>>>
Context after:
```shell
kubectl create configmap <map-name> <data-source>
```

----- UNIT 15 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Using Dashboard > Navigation > Workloads
Type: paragraph
UNIT TEXT:
<<<
Shows all applications running in the selected namespace.
The view lists applications by workload kind (e.g., Deployments, Replica Sets, Stateful Sets, etc.)
and each workload kind can be viewed separately.
The lists summarize actionable information about the workloads,
such as the number of ready pods for a Replica Set or current memory usage for a Pod.
>>>
Context after:
Detail views for workloads show status and specification information and
surface relationships between objects.
For example, Pods that Replica Set is controlling or New Replica Sets and Horizontal Pod Autoscalers for Deployments.

----- UNIT 16 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Dry-run > Dry-run authorization
Type: paragraph
Context before:
Authorization for dry-run and non-dry-run requests is identical. Thus, to make
a dry-run request, the user must be authorized to make the non-dry-run request.
UNIT TEXT:
<<<
For example, to run a dry-run `PATCH` for Deployments, you must have the
`PATCH` permission for Deployments, as in the example of the RBAC rule below.
>>>
Context after:
```yaml
rules:
- apiGroups: ["extensions", "apps"]
  resources: ["deployments"]
  verbs: ["patch"]
```

----- UNIT 17 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Deploying containerized applications > Specifying application details
Type: paragraph
Context before:
ernal Services, you may need to open up one or more ports to do so.

  Other Services that are only visible from inside the cluster are called internal Services.

  Irrespective of the Service type, if you choose to create a Service and your container listens
  on a port (incoming), you need to specify two ports.
  The Service will be created mapping the port (incoming) to the target port seen by the container.
  This Service will route to your deployed Pods. Supported protocols are TCP and UDP.
  The internal DNS name for this Service will be the value you specified as application name above.
UNIT TEXT:
<<<
If needed, you can expand the **Advanced options** section where you can specify more settings:
>>>
Context after:
- **Description**: The text you enter here will be added as an
  [annotation](/docs/concepts/overview/working-with-objects/annotations/)
  to the Deployment and displayed in the application's details.

- **Labels**: Default [labels](/docs/concepts/overview/working-with-objects/labels/) to be used
  for your application are application name and version.
  You can specify additional labels to be applied to the Deployment, Service (if any), and Pods,
  such as release, environment, tier, partition, and release track.

  Example:

  ```conf
  release=1.0
  tier=frontend
  environment=pod
  track=s

----- UNIT 18 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from directories
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
Name:         game-config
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
>>>
Context after:
The `game.properties` and `ui.properties` files in the `configure-pod-container/configmap/` directory are represented in the `data` section of the ConfigMap.

----- UNIT 19 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from Literals
Type: paragraph
Context before:
```shell
# Create a kustomization.yaml file with ConfigMapGenerator
cat <<EOF >./kustomization.yaml
configMapGenerator:
- name: special-config-2
  literals:
  - special.how=very
  - special.type=charm
EOF
```
UNIT TEXT:
<<<
Apply the kustomization directory to create the ConfigMap object.
>>>
Context after:
```shell
kubectl apply -k .
configmap/special-config-2-c92b5mmcf2 created
```

----- UNIT 20 -----
Page: tasks/extend-kubernetes/setup-konnectivity.md
Section: Set up Konnectivity service > Configure the Konnectivity service
Type: paragraph
Context before:
Last, if RBAC is enabled in your cluster, create the relevant RBAC rules:
UNIT TEXT:
<<<
[[codenew file="admin/konnectivity/konnectivity-rbac.yaml"]]
>>>

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties --from-file=configure-pod-container/configmap/ui.properties
```
UNIT TEXT:
<<<
You can display details of the `game-config-2` ConfigMap using the following command:
>>>
Context after:
```shell
kubectl describe configmaps game-config-2
```

----- UNIT 22 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
would produce the following ConfigMap:
UNIT TEXT:
<<<
```shell
kubectl get configmap game-config-env-file -o yaml
```
>>>
Context after:
where the output is similar to this:

----- UNIT 23 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from directories
Type: paragraph
Context before:
```shell
kubectl describe configmaps game-config
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
Name:         game-config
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

----- UNIT 24 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Define container environment variables using ConfigMap data > Define container environment variables with data from multiple ConfigMaps
Type: code_block
Context before:
* Define the environment variables in the Pod specification.

  [[codenew file="pods/pod-multiple-configmap-env-variable.yaml"]]

  Create the Pod:
UNIT TEXT:
<<<
 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-multiple-configmap-env-variable.yaml
 ```
>>>
Context after:
Now, the Pod's output includes environment variables `SPECIAL_LEVEL_KEY=very` and `LOG_LEVEL=INFO`.

----- UNIT 25 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume
Type: paragraph
UNIT TEXT:
<<<
As explained in [Create ConfigMaps from files](#create-configmaps-from-files), when you create a ConfigMap using ``--from-file``, the filename becomes a key stored in the `data` section of the ConfigMap. The file contents become the key's value.
>>>
Context after:
The examples in this section refer to a ConfigMap named special-config, shown below.

----- UNIT 26 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>

----- UNIT 27 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Configure all key-value pairs in a ConfigMap as container environment variables
Type: code_block
Context before:
* Create a ConfigMap containing multiple key-value pairs.

  [[codenew file="configmap/configmap-multikeys.yaml"]]

  Create the ConfigMap:
UNIT TEXT:
<<<
 ```shell
 kubectl create -f https://kubernetes.io/examples/configmap/configmap-multikeys.yaml
 ```
>>>
Context after:
* Use `envFrom` to define all of the ConfigMap's data as container environment variables. The key from the ConfigMap becomes the environment variable name in the Pod.

----- UNIT 28 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Define container environment variables using ConfigMap data > Define container environment variables with data from multiple ConfigMaps
Type: code_block
Context before:
* As with the previous example, create the ConfigMaps first.

   [[codenew file="configmap/configmaps.yaml"]]

   Create the ConfigMap:
UNIT TEXT:
<<<
 ```shell
 kubectl create -f https://kubernetes.io/examples/configmap/configmaps.yaml
 ```
>>>
Context after:
* Define the environment variables in the Pod specification.

  [[codenew file="pods/pod-multiple-configmap-env-variable.yaml"]]

  Create the Pod:

----- UNIT 29 -----
Page: tasks/inject-data-application/environment-variable-expose-pod-information.md
Section: Expose Pod Information to Containers Through Environment Variables > Use Pod fields as values for environment variables
Type: paragraph
Context before:
```shell
kubectl logs dapi-envars-fieldref
```
UNIT TEXT:
<<<
The output shows the values of selected environment variables:
>>>
Context after:
```
minikube
dapi-envars-fieldref
default
172.17.0.4
default
```

----- UNIT 30 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Experimenting with admission webhooks > Authenticate apiservers
Type: paragraph
UNIT TEXT:
<<<
If your admission webhooks require authentication, you can configure the
apiservers to use basic auth, bearer token, or a cert to authenticate itself to
the webhooks. There are three steps to complete the configuration.
>>>
Context after:
* When starting the apiserver, specify the location of the admission control
  configuration file via the `--admission-control-config-file` flag.

* In the admission control configuration file, specify where the
  MutatingAdmissionWebhook controller and ValidatingAdmissionWebhook controller
  should read the credentials. The credentials are stored in kubeConfig files
  (yes, the same schema that's used by kubectl), so the field name is
  `kubeConfigFile`. Here is an example admission control configuration file:

----- UNIT 31 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Use ConfigMap-defined environment variables in Pod commands
Type: paragraph
Context before:
For example, the following Pod specification
UNIT TEXT:
<<<
[[codenew file="pods/pod-configmap-env-var-valueFrom.yaml"]]
>>>
Context after:
created by running

----- UNIT 32 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery without CA pinning
Type: paragraph
Context before:
```shell
kubeadm join --token abcdef.1234567890abcdef --discovery-token-unsafe-skip-ca-verification 1.2.3.4:6443
```
UNIT TEXT:
<<<
**Advantages:**
>>>
Context after:
- Still protects against many network-level attacks.

- The token can be generated ahead of time and shared with the control-plane node and
  worker nodes, which can then bootstrap in parallel without coordination. This
  allows it to be used in many provisioning scenarios.

----- UNIT 33 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Mounted ConfigMaps are updated automatically
Type: paragraph
UNIT TEXT:
<<<
When a ConfigMap already being consumed in a volume is updated, projected keys are eventually updated as well. Kubelet is checking whether the mounted ConfigMap is fresh on every periodic sync. However, it is using its local ttl-based cache for getting the current value of the ConfigMap. As a result, the total delay from the moment when the ConfigMap is updated to the moment when new keys are projected to the pod can be as long as kubelet sync period (1 minute by default) + ttl of ConfigMaps cache (1 minute by default) in kubelet. You can trigger an immediate refresh by updating one of the pod's annotations.
>>>
Context after:
Note:
A container using a ConfigMap as a [subPath](/docs/concepts/storage/volumes/#using-subpath) volume will not receive ConfigMap updates.

----- UNIT 34 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
You can display details of the `game-config-2` ConfigMap using the following command:
UNIT TEXT:
<<<
```shell
kubectl describe configmaps game-config-2
```
>>>
Context after:
The output is similar to this:

----- UNIT 35 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Welcome view
Type: paragraph
UNIT TEXT:
<<<
When you access Dashboard on an empty cluster, you'll see the welcome page.
This page contains a link to this document as well as a button to deploy your first application.
In addition, you can view which system applications are running by default in the `kube-system`
[namespace](/docs/tasks/administer-cluster/namespaces/) of your cluster, for example the Dashboard itself.
>>>
Context after:
![Kubernetes Dashboard welcome page](/images/docs/ui-dashboard-zerostate.png)

----- UNIT 36 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from files
Type: code_block
Context before:
For example, to generate a ConfigMap from files `configure-pod-container/configmap/game.properties`
UNIT TEXT:
<<<
```shell
# Create a kustomization.yaml file with ConfigMapGenerator
cat <<EOF >./kustomization.yaml
configMapGenerator:
- name: game-config-4
  files:
  - configure-pod-container/configmap/game.properties
EOF
```
>>>
Context after:
Apply the kustomization directory to create the ConfigMap object.

----- UNIT 37 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: code_block
Context before:
When the pod runs, the command `cat /etc/config/keys` produces the output below:
UNIT TEXT:
<<<
```shell
very
```
>>>
Context after:
Caution:
Like before, all previous files in the `/etc/config/` directory will be deleted.

----- UNIT 38 -----
Page: tasks/inject-data-application/define-interdependent-environment-variables.md
Section: Define Dependent Environment Variables > Define an environment dependent variable for a container
Type: paragraph
Context before:
In this exercise, you create a Pod that runs one container. The configuration
file for the Pod defines an dependent environment variable with common usage defined. Here is the configuration manifest for the
Pod:
UNIT TEXT:
<<<
[[codenew file="pods/inject/dependent-envars.yaml"]]
>>>
Context after:
1. Create a Pod based on that manifest:

    ```shell
    kubectl apply -f https://k8s.io/examples/pods/inject/dependent-envars.yaml
    ```
    ```
    pod/dependent-envars-demo created
    ```

2. List the running Pods:

    ```shell
    kubectl get pods dependent-envars-demo
    ```
    ```
    NAME READY STATUS RESTARTS AGE
    dependent-envars-demo 1/1 Running 0 9s
    ```

3. Check the logs for the container running in your Pod:

    ```shell
    kubectl logs pod/dependent-envars-demo
    ```
    ```

    UNCHANGED_REFERENCE=$(PROTOCOL)://172.17.0.1:80
    SERVICE_ADDRESS=https://172.17.

----- UNIT 39 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: paragraph
UNIT TEXT:
<<<
Add the ConfigMap name under the `volumes` section of the Pod specification.
This adds the ConfigMap data to the directory specified as `volumeMounts.mountPath` (in this case, `/etc/config`).
The `command` section lists directory files with names that match the keys in ConfigMap.
>>>
Context after:
[[codenew file="pods/pod-configmap-volume.yaml"]]

----- UNIT 40 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Understanding ConfigMaps and Pods > Restrictions
Type: list
UNIT TEXT:
<<<
- You must create a ConfigMap before referencing it in a Pod specification (unless you mark the ConfigMap as "optional"). If you reference a ConfigMap that doesn't exist, the Pod won't start. Likewise, references to keys that don't exist in the ConfigMap will prevent the pod from starting.

- If you use `envFrom` to define environment variables from ConfigMaps, keys that are considered invalid will be skipped. The pod will be allowed to start, but the invalid names will be recorded in the event log (`InvalidVariableNames`). The log message lists each skipped key. For example:

   ```shell
   kubectl get events
   ```

   The output is similar to this:
   ```
   LASTSEEN FIRSTSEEN COUNT NAME KIND SUBOBJECT TYPE REASON SOURCE MESSAGE
   0s 0s 1 dapi-test-pod Pod Warning InvalidEnvironmentVariableNames {kubelet, 127.0.0.1} Keys [1badkey, 2alsobad] from the EnvFrom configMap default/myconfig were skipped since they are considered invalid environment variable names.
   ```

- ConfigMaps reside in a specific namespace. A ConfigMap can only be referenced by pods residing in the same namespace.

- You can't use ConfigMaps for static pods, because the Kubelet does not support this.
>>>

Now answer with 40 JSON lines, n = 1..40.