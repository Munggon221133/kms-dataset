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
{"batch": "batch_085", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_085". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Configuring Pods from ConfigMaps/Secrets this way is available in Kubernetes v1.6 and later.
Old value: v1.6
New value: v1.9

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -4,3 +4,3 @@
 weight: 50
-min-kubernetes-server-version: v1.6
+min-kubernetes-server-version: v1.9
 ---
@@ -216,3 +216,4 @@
 {{< note >}}
-This functionality is available in Kubernetes v1.6 and later.
+This functionality is available in Kubernetes v1.9 and later. Starting with Kubernetes v1.21,
+v1.9 is the minimum supported version for this functionality; v1.6 through v1.8 are no longer supported.
 {{< /note >}}
~~~~

----- UNIT 1 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: paragraph
Context before:
```shell
SPECIAL_LEVEL
SPECIAL_TYPE
```
UNIT TEXT:
<<<
Caution:
If there are some files in the `/etc/config/` directory, they will be deleted.
>>>
Context after:
Note:
Text data is exposed as files using the UTF-8 character encoding. To use some other character encoding, use binaryData.

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: paragraph
Context before:
Use the `path` field to specify the desired file path for specific ConfigMap items.
In this case, the `SPECIAL_LEVEL` item will be mounted in the `config-volume` volume at `/etc/config/keys`.
UNIT TEXT:
<<<
[[codenew file="pods/pod-configmap-volume-specific-key.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 4 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Define container environment variables using ConfigMap data > Define a container environment variable with data from a single ConfigMap
Type: list
UNIT TEXT:
<<<
1. Define an environment variable as a key-value pair in a ConfigMap:

    ```shell
    kubectl create configmap special-config --from-literal=special.how=very
    ```

2. Assign the `special.how` value defined in the ConfigMap to the `SPECIAL_LEVEL_KEY` environment variable in the Pod specification.
>>>
Context after:
[[codenew file="pods/pod-single-configmap-env-variable.yaml"]]

----- UNIT 5 -----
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

----- UNIT 6 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > What's next
Type: list
UNIT TEXT:
<<<
* Follow a real world example of [Configuring Redis using a ConfigMap](/docs/tutorials/configuration/configure-redis-using-configmap/).
>>>

----- UNIT 7 -----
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

----- UNIT 8 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > Define container environment variables using Secret data > Define container environment variables with data from multiple Secrets
Type: list
UNIT TEXT:
<<<
* As with the previous example, create the Secrets first.

   ```shell
   kubectl create secret generic backend-user --from-literal=backend-username='backend-admin'
   kubectl create secret generic db-user --from-literal=db-username='db-admin'
   ```

* Define the environment variables in the Pod specification.

   [[codenew file="pods/inject/pod-multiple-secret-env-variable.yaml"]]

* Create the Pod:

   ```shell
   kubectl create -f https://k8s.io/examples/pods/inject/pod-multiple-secret-env-variable.yaml
   ```

* In your shell, display the container environment variables

   ```shell
   kubectl exec -i -t envvars-multiple-secrets -- /bin/sh -c 'env | grep _USERNAME'
   ```
   The output is
   ```
   DB_USERNAME=db-admin
   BACKEND_USERNAME=backend-admin
   ```
>>>

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
UNIT TEXT:
<<<
You can use `kubectl create configmap` to create a ConfigMap from an individual file, or from multiple files.
>>>
Context after:
For example,

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
```shell
kubectl describe configmaps game-config-2
```
UNIT TEXT:
<<<
where the output is similar to this:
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
```

----- UNIT 13 -----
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

----- UNIT 14 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > Before you begin > Convert your secret data to a base-64 representation
Type: paragraph
Context before:
```shell
echo -n 'my-app' | base64
echo -n '39528$vdg7Jb' | base64
```
UNIT TEXT:
<<<
The output shows that the base-64 representation of your username is `bXktYXBw`,
and the base-64 representation of your password is `Mzk1MjgkdmRnN0pi`.
>>>
Context after:
Caution:
Use a local tool trusted by your OS to decrease the security risks of external tools.

----- UNIT 15 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
You can pass in the `--from-file` argument multiple times to create a ConfigMap from multiple data sources.
>>>
Context after:
```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties --from-file=configure-pod-container/configmap/ui.properties
```

----- UNIT 16 -----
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

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Define the key to use when creating a ConfigMap from a file
Type: paragraph
Context before:
```shell
kubectl create configmap game-config-3 --from-file=game-special-key=configure-pod-container/configmap/game.properties
```
UNIT TEXT:
<<<
would produce the following ConfigMap:
>>>
Context after:
```
kubectl get configmaps game-config-3 -o yaml
```

----- UNIT 19 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > Create a Pod that has access to the secret data through a Volume
Type: paragraph
UNIT TEXT:
<<<
Here is a configuration file you can use to create a Pod:
>>>
Context after:
[[codenew file="pods/inject/secret-pod.yaml"]]

----- UNIT 20 -----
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

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
Caution:
When passing `--from-env-file` multiple times to create a ConfigMap from multiple data sources, only the last env-file is used.
UNIT TEXT:
<<<
The behavior of passing `--from-env-file` multiple times is demonstrated by:
>>>
Context after:
```shell
# Download the sample files into `configure-pod-container/configmap/` directory
wget https://kubernetes.io/examples/configmap/ui-env-file.properties -O configure-pod-container/configmap/ui-env-file.properties

# Create the configmap
kubectl create configmap config-multi-env-files \
        --from-env-file=configure-pod-container/configmap/game-env-file.properties \
        --from-env-file=configure-pod-container/configmap/ui-env-file.properties
```

----- UNIT 22 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from files
Type: paragraph
UNIT TEXT:
<<<
For example, to generate a ConfigMap from files `configure-pod-container/configmap/game.properties`
>>>
Context after:
```shell
# Create a kustomization.yaml file with ConfigMapGenerator
cat <<EOF >./kustomization.yaml
configMapGenerator:
- name: game-config-4
  files:
  - configure-pod-container/configmap/game.properties
EOF
```

----- UNIT 23 -----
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

----- UNIT 24 -----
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

----- UNIT 25 -----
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

----- UNIT 26 -----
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

----- UNIT 27 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
The behavior of passing `--from-env-file` multiple times is demonstrated by:
UNIT TEXT:
<<<
```shell
# Download the sample files into `configure-pod-container/configmap/` directory
wget https://kubernetes.io/examples/configmap/ui-env-file.properties -O configure-pod-container/configmap/ui-env-file.properties

# Create the configmap
kubectl create configmap config-multi-env-files \
        --from-env-file=configure-pod-container/configmap/game-env-file.properties \
        --from-env-file=configure-pod-container/configmap/ui-env-file.properties
```
>>>
Context after:
would produce the following ConfigMap:

----- UNIT 28 -----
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

----- UNIT 29 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: code_block
Context before:
The output is similar to this:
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
ui.properties:
----
color.good=purple
color.bad=yellow
allow.textmode=true
how.nice.to.look=fairlyNice
```
>>>
Context after:
Use the option `--from-env-file` to create a ConfigMap from an env-file, for example:

----- UNIT 30 -----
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

----- UNIT 31 -----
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

----- UNIT 32 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Define container environment variables using ConfigMap data > Define container environment variables with data from multiple ConfigMaps
Type: list
UNIT TEXT:
<<<
* As with the previous example, create the ConfigMaps first.

   [[codenew file="configmap/configmaps.yaml"]]

   Create the ConfigMap:
>>>
Context after:
 ```shell
 kubectl create -f https://kubernetes.io/examples/configmap/configmaps.yaml
 ```

----- UNIT 33 -----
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

----- UNIT 34 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > Define container environment variables using Secret data > Define a container environment variable with data from a single Secret
Type: list
UNIT TEXT:
<<<
* Define an environment variable as a key-value pair in a Secret:

   ```shell
   kubectl create secret generic backend-user --from-literal=backend-username='backend-admin'
   ```

* Assign the `backend-username` value defined in the Secret to the `SECRET_USERNAME` environment variable in the Pod specification.

   [[codenew file="pods/inject/pod-single-secret-env-variable.yaml"]]

* Create the Pod:

   ```shell
   kubectl create -f https://k8s.io/examples/pods/inject/pod-single-secret-env-variable.yaml
   ```

* In your shell, display the content of `SECRET_USERNAME` container environment variable

   ```shell
   kubectl exec -i -t env-single-secret -- /bin/sh -c 'echo $SECRET_USERNAME'
   ```

   The output is
   ```
   backend-admin
   ```
>>>

----- UNIT 35 -----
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

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties
```
UNIT TEXT:
<<<
would produce the following ConfigMap:
>>>
Context after:
```shell
kubectl describe configmaps game-config-2
```

----- UNIT 38 -----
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

----- UNIT 39 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from files
Type: code_block
Context before:
You can check that the ConfigMap was created like this:
UNIT TEXT:
<<<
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
secret.code.passphrase=UUDDLRLRBABAS
secret.code.allowed=true
secret.code.lives=30
Events:  <none>
```
>>>
Context after:
Note that the generated ConfigMap name has a suffix appended by hashing the contents. This ensures that a
new ConfigMap is generated each time the content is modified.

----- UNIT 40 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Populate a Volume with data stored in a ConfigMap
Type: paragraph
Context before:
Caution:
If there are some files in the `/etc/config/` directory, they will be deleted.
UNIT TEXT:
<<<
Note:
Text data is exposed as files using the UTF-8 character encoding. To use some other character encoding, use binaryData.
>>>

Now answer with 40 JSON lines, n = 1..40.