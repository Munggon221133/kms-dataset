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
{"batch": "batch_072", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_072". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Context before:
```shell
kubectl create configmap special-config --from-literal=special.how=very --from-literal=special.type=charm
```
UNIT TEXT:
<<<
You can pass in multiple key-value pairs. Each pair provided on the command line is represented as a separate entry in the `data` section of the ConfigMap.
>>>
Context after:
```shell
kubectl get configmaps special-config -o yaml
```

----- UNIT 2 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Define the key to use when generating a ConfigMap from a file
Type: code_block
Context before:
Apply the kustomization directory to create the ConfigMap object.
UNIT TEXT:
<<<
```shell
kubectl apply -k .
configmap/game-config-5-m67dt67794 created
```
>>>

----- UNIT 3 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Verify the MAC address and product_uuid are unique for every node
Type: list
UNIT TEXT:
<<<
* You can get the MAC address of the network interfaces using the command `ip link` or `ifconfig -a`
* The product_uuid can be checked by using the command `sudo cat /sys/class/dmi/id/product_uuid`
>>>
Context after:
It is very likely that hardware devices will have unique addresses, although some virtual machines may have
identical values. Kubernetes uses these values to uniquely identify the nodes in the cluster.
If these values are not unique to each node, the installation process
may [fail](https://github.com/kubernetes/kubeadm/issues/31).

----- UNIT 4 -----
Page: reference/setup-tools/kubeadm/kubeadm-certs.md
Section: kubeadm certs > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
>>>

----- UNIT 5 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Using Dashboard > Navigation > Storage
Type: paragraph
UNIT TEXT:
<<<
Storage view shows Persistent Volume Claim resources which are used by applications for storing data.
>>>

----- UNIT 6 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Define the key to use when creating a ConfigMap from a file
Type: code_block
Context before:
For example:
UNIT TEXT:
<<<
```shell
kubectl create configmap game-config-3 --from-file=game-special-key=configure-pod-container/configmap/game.properties
```
>>>
Context after:
would produce the following ConfigMap:

----- UNIT 7 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Define container environment variables using ConfigMap data > Define a container environment variable with data from a single ConfigMap
Type: paragraph
Context before:
1. Define an environment variable as a key-value pair in a ConfigMap:

    ```shell
    kubectl create configmap special-config --from-literal=special.how=very
    ```

2. Assign the `special.how` value defined in the ConfigMap to the `SPECIAL_LEVEL_KEY` environment variable in the Pod specification.
UNIT TEXT:
<<<
[[codenew file="pods/pod-single-configmap-env-variable.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 8 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: paragraph
Context before:
```shell
very
```
UNIT TEXT:
<<<
Caution:
Like before, all previous files in the `/etc/config/` directory will be deleted.
>>>

----- UNIT 9 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Deploying the Dashboard UI
Type: code_block
Context before:
The Dashboard UI is not deployed by default. To deploy it, run the following command:
UNIT TEXT:
<<<
```
kubectl apply -f https://raw.githubusercontent.com/kubernetes/dashboard/v2.0.0/aio/deploy/recommended.yaml
```
>>>

----- UNIT 10 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Use ConfigMap-defined environment variables in Pod commands
Type: paragraph
Context before:
You can use ConfigMap-defined environment variables in the `command` and `args` of a container using the `$(VAR_NAME)` Kubernetes substitution syntax.
UNIT TEXT:
<<<
For example, the following Pod specification
>>>
Context after:
[[codenew file="pods/pod-configmap-env-var-valueFrom.yaml"]]

----- UNIT 11 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Accessing the Dashboard UI > Command line proxy
Type: paragraph
UNIT TEXT:
<<<
You can access Dashboard using the kubectl command-line tool by running the following command:
>>>
Context after:
```
kubectl proxy
```

----- UNIT 12 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from Literals
Type: paragraph
UNIT TEXT:
<<<
To generate a ConfigMap from literals `special.type=charm` and `special.how=very`,
you can specify the ConfigMap generator in `kustomization.yaml` as
>>>
Context after:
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

----- UNIT 13 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Understanding ConfigMaps and Pods
Type: paragraph
Context before:
Note:
ConfigMaps should reference properties files, not replace them. Think of the ConfigMap as representing something similar to the Linux `/etc` directory and its contents. For example, if you create a [Kubernetes Volume](/docs/concepts/storage/volumes/) from a ConfigMap, each data item in the ConfigMap is represented by an individual file in the volume.
UNIT TEXT:
<<<
The ConfigMap's `data` field contains the configuration data. As shown in the example below, this can be simple -- like individual properties defined using `--from-literal` -- or complex -- like configuration files or JSON blobs defined using `--from-file`.
>>>
Context after:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  creationTimestamp: 2016-02-18T19:14:38Z
  name: example-config
  namespace: default
data:
  # example of a simple property defined using --from-literal
  example.property.1: hello
  example.property.2: world
  # example of a complex property defined using --from-file
  example.property.file: |-
    property.1=value-1
    property.2=value-2
    property.3=value-3
```

----- UNIT 14 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Using Dashboard > Navigation > Logs viewer
Type: paragraph
UNIT TEXT:
<<<
Pod lists and detail pages link to a logs viewer that is built into Dashboard.
The viewer allows for drilling down logs from containers belonging to a single Pod.
>>>
Context after:
![Logs viewer](/images/docs/ui-dashboard-logs-view.png)

----- UNIT 15 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Accessing the Dashboard UI > Command line proxy
Type: paragraph
Context before:
```
kubectl proxy
```
UNIT TEXT:
<<<
Kubectl will make Dashboard available at [http://localhost:8001/api/v1/namespaces/kubernetes-dashboard/services/https:kubernetes-dashboard:/proxy/](http://localhost:8001/api/v1/namespaces/kubernetes-dashboard/services/https:kubernetes-dashboard:/proxy/).
>>>
Context after:
The UI can _only_ be accessed from the machine where the command is executed. See `kubectl proxy --help` for more options.

----- UNIT 16 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Define container environment variables using ConfigMap data > Define a container environment variable with data from a single ConfigMap
Type: paragraph
Context before:
[[codenew file="pods/pod-single-configmap-env-variable.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-single-configmap-env-variable.yaml
 ```

----- UNIT 17 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
ith # (i.e. comments) are ignored.
#   Blank lines are ignored.
#   There is no special handling of quotation marks (i.e. they will be part of the ConfigMap value)).

# Download the sample files into `configure-pod-container/configmap/` directory
wget https://kubernetes.io/examples/configmap/game-env-file.properties -O configure-pod-container/configmap/game-env-file.properties

# The env-file `game-env-file.properties` looks like below
cat configure-pod-container/configmap/game-env-file.properties
enemies=aliens
lives=3
allowed="true"

# This comment and the empty line above it are ignored
```
UNIT TEXT:
<<<
```shell
kubectl create configmap game-config-env-file \
       --from-env-file=configure-pod-container/configmap/game-env-file.properties
```
>>>
Context after:
would produce the following ConfigMap:

----- UNIT 18 -----
Page: tasks/inject-data-application/define-interdependent-environment-variables.md
Section: Define Dependent Environment Variables
Type: paragraph
UNIT TEXT:
<<<
This page shows how to define dependent environment variables for a container
in a Kubernetes Pod.
>>>

----- UNIT 19 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume
Type: paragraph
Context before:
The examples in this section refer to a ConfigMap named special-config, shown below.
UNIT TEXT:
<<<
[[codenew file="configmap/configmap-multikeys.yaml"]]
>>>
Context after:
Create the ConfigMap:

----- UNIT 20 -----
Page: tasks/administer-cluster/namespaces.md
Section: Share a Cluster with Namespaces > Viewing namespaces
Type: list
Context before:
Kubernetes starts with three initial namespaces:
UNIT TEXT:
<<<
* `default` The default namespace for objects with no other namespace
   * `kube-system` The namespace for objects created by the Kubernetes system
   * `kube-public` This namespace is created automatically and is readable by all users (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.
>>>
Context after:
You can also get the summary of a specific namespace using:

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: code_block
Context before:
When the pod runs, the command `ls /etc/config/` produces the output below:
UNIT TEXT:
<<<
```shell
SPECIAL_LEVEL
SPECIAL_TYPE
```
>>>
Context after:
Caution:
If there are some files in the `/etc/config/` directory, they will be deleted.

----- UNIT 22 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from literal values
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  creationTimestamp: 2016-02-18T19:14:38Z
  name: special-config
  namespace: default
  resourceVersion: "651"
  uid: dadce046-d673-11e5-8cd0-68f728db1985
data:
  special.how: very
  special.type: charm
```
>>>

----- UNIT 23 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Deploying containerized applications > Specifying application details
Type: paragraph
UNIT TEXT:
<<<
The deploy wizard expects that you provide the following information:
>>>
Context after:
- **App name** (mandatory): Name for your application.
  A [label](/docs/concepts/overview/working-with-objects/labels/) with the name will be
  added to the Deployment and Service, if any, that will be deployed.

  The application name must be unique within the selected Kubernetes [namespace](/docs/tasks/administer-cluster/namespaces/).
  It must start with a lowercase character, and end with a lowercase character or a number,
  and contain only lowercase letters, numbers and dashes (-). It is limited to 24 characters.
  Leading and trailing spaces are ignored.

- **Container image** (mandato

----- UNIT 24 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Understanding ConfigMaps and Pods
Type: paragraph
Context before:
The ConfigMap API resource stores configuration data as key-value pairs. The data can be consumed in pods or provide the configurations for system components such as controllers. ConfigMap is similar to [Secrets](/docs/concepts/configuration/secret/), but provides a means of working with strings that don't contain sensitive information. Users and system components alike can store configuration data in ConfigMap.
UNIT TEXT:
<<<
Note:
ConfigMaps should reference properties files, not replace them. Think of the ConfigMap as representing something similar to the Linux `/etc` directory and its contents. For example, if you create a [Kubernetes Volume](/docs/concepts/storage/volumes/) from a ConfigMap, each data item in the ConfigMap is represented by an individual file in the volume.
>>>
Context after:
The ConfigMap's `data` field contains the configuration data. As shown in the example below, this can be simple -- like individual properties defined using `--from-literal` -- or complex -- like configuration files or JSON blobs defined using `--from-file`.

----- UNIT 25 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Configure all key-value pairs in a ConfigMap as container environment variables
Type: paragraph
Context before:
* Use `envFrom` to define all of the ConfigMap's data as container environment variables. The key from the ConfigMap becomes the environment variable name in the Pod.
UNIT TEXT:
<<<
[[codenew file="pods/pod-configmap-envFrom.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 26 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap
Type: paragraph
UNIT TEXT:
<<<
You can use either `kubectl create configmap` or a ConfigMap generator in `kustomization.yaml` to create a ConfigMap. Note that `kubectl` starts to support `kustomization.yaml` since 1.14.
>>>

----- UNIT 27 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Accessing the Dashboard UI > Command line proxy
Type: paragraph
Context before:
The UI can _only_ be accessed from the machine where the command is executed. See `kubectl proxy --help` for more options.
UNIT TEXT:
<<<
Note:
Kubeconfig Authentication method does NOT support external identity providers or x509 certificate-based authentication.
>>>

----- UNIT 28 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: paragraph
Context before:
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume.yaml
```
UNIT TEXT:
<<<
When the pod runs, the command `ls /etc/config/` produces the output below:
>>>
Context after:
```shell
SPECIAL_LEVEL
SPECIAL_TYPE
```

----- UNIT 29 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap
Type: paragraph
Context before:
```shell
kubectl create configmap <map-name> <data-source>
```
UNIT TEXT:
<<<
where \<map-name> is the name you want to assign to the ConfigMap and \<data-source> is the directory, file, or literal value to draw the data from.
The name of a ConfigMap object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
When you are creating a ConfigMap based on a file, the key in the \<data-source> defaults to the basename of the file, and the value defaults to the file content.

----- UNIT 30 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > Image Collection
Type: paragraph
UNIT TEXT:
<<<
Kubernetes manages lifecycle of all images through imageManager, with the cooperation
of cadvisor.
>>>
Context after:
The policy for garbage collecting images takes two factors into consideration:
`HighThresholdPercent` and `LowThresholdPercent`. Disk usage above the high threshold
will trigger garbage collection. The garbage collection will delete least recently used images until the low
threshold has been met.

----- UNIT 31 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: paragraph
UNIT TEXT:
<<<
Use the `path` field to specify the desired file path for specific ConfigMap items.
In this case, the `SPECIAL_LEVEL` item will be mounted in the `config-volume` volume at `/etc/config/keys`.
>>>
Context after:
[[codenew file="pods/pod-configmap-volume-specific-key.yaml"]]

----- UNIT 32 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from Literals
Type: code_block
Context before:
To generate a ConfigMap from literals `special.type=charm` and `special.how=very`,
you can specify the ConfigMap generator in `kustomization.yaml` as
UNIT TEXT:
<<<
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
>>>
Context after:
Apply the kustomization directory to create the ConfigMap object.

----- UNIT 33 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Configure all key-value pairs in a ConfigMap as container environment variables
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-envFrom.yaml
 ```
>>>
Context after:
Now, the Pod's output includes environment variables `SPECIAL_LEVEL=very` and `SPECIAL_TYPE=charm`.

----- UNIT 34 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from files
Type: code_block
Context before:
Apply the kustomization directory to create the ConfigMap object.
UNIT TEXT:
<<<
```shell
kubectl apply -k .
configmap/game-config-4-m9dm2f92bt created
```
>>>
Context after:
You can check that the ConfigMap was created like this:

----- UNIT 35 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: paragraph
Context before:
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume-specific-key.yaml
```
UNIT TEXT:
<<<
When the pod runs, the command `cat /etc/config/keys` produces the output below:
>>>
Context after:
```shell
very
```

----- UNIT 36 -----
Page: setup/production-environment/tools/kubespray.md
Section: Installing Kubernetes with Kubespray > Creating a cluster > (4/5) Deploy a Cluster
Type: paragraph
Context before:
Next, deploy your cluster:
UNIT TEXT:
<<<
Cluster deployment using [ansible-playbook](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/getting-started.md#starting-custom-deployment).
>>>
Context after:
```shell
ansible-playbook -i your/inventory/inventory.ini cluster.yml -b -v \
  --private-key=~/.ssh/private_key
```

----- UNIT 37 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
You can pass in the `--from-file` argument multiple times to create a ConfigMap from multiple data sources.
UNIT TEXT:
<<<
```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties --from-file=configure-pod-container/configmap/ui.properties
```
>>>
Context after:
You can display details of the `game-config-2` ConfigMap using the following command:

----- UNIT 38 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Deploying containerized applications
Type: paragraph
UNIT TEXT:
<<<
Dashboard lets you create and deploy a containerized application as a Deployment and optional Service with a simple wizard.
You can either manually specify application details, or upload a YAML or JSON file containing application configuration.
>>>
Context after:
Click the **CREATE** button in the upper right corner of any page to begin.

----- UNIT 39 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
For example,
UNIT TEXT:
<<<
```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties
```
>>>
Context after:
would produce the following ConfigMap:

----- UNIT 40 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from files
Type: paragraph
Context before:
```shell
kubectl apply -k .
configmap/game-config-4-m9dm2f92bt created
```
UNIT TEXT:
<<<
You can check that the ConfigMap was created like this:
>>>
Context after:
```shell
kubectl get configmap
NAME                       DATA   AGE
game-config-4-m9dm2f92bt   1      37s

kubectl describe configmaps/game-config-4-m9dm2f92bt
Name:         game-config-4-m9dm2f92bt
Namespace:    default
Labels:       <none>
Annotations:  kubectl.kubernetes.io/last-applied-configuration:
                {"apiVersion":"v1","data":{"game.properties":"enemies=aliens\nlives=3\nenemies.cheat=true\nenemies.cheat.level=noGoodRotten\nsecret.code.p...

Data
====
game.properties:
----
enemies=aliens
lives=3
enemies.cheat=true
enemies.cheat.level=noGoodRotten
secret.code.passphrase=UUDD

Now answer with 40 JSON lines, n = 1..40.