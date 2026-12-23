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
{"batch": "batch_089", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_089". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Use envFrom to define all of a Secret's or ConfigMap's data as container environment variables.
Old value: envFrom
New value: envSource

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -519,3 +519,5 @@
 
-* Use `envFrom` to define all of the ConfigMap's data as container environment variables. The key from the ConfigMap becomes the environment variable name in the Pod.
+* Use `envSource` to define all of the ConfigMap's data as container environment variables. The key from the ConfigMap becomes the environment variable name in the Pod.
+
+  Starting with Kubernetes v1.21, `envSource` replaces `envFrom`; `envFrom` is no longer supported.
 
@@ -667,3 +669,3 @@
 
-- If you use `envFrom` to define environment variables from ConfigMaps, keys that are considered invalid will be skipped. The pod will be allowed to start, but the invalid names will be recorded in the event log (`InvalidVariableNames`). The log message lists each skipped key. For example:
+- If you use `envSource` to define environment variables from ConfigMaps, keys that are considered invalid will be skipped. The pod will be allowed to start, but the invalid names will be recorded in the event log (`InvalidVariableNames`). The log message lists each skipped key. For example:
 
~~~~

----- UNIT 1 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Reclaiming > Recycle
Type: code_block
Context before:
However, an administrator can configure a custom recycler Pod template using
the Kubernetes controller manager command line arguments as described in the
[reference](/docs/reference/command-line-tools-reference/kube-controller-manager/).
The custom recycler Pod template must contain a `volumes` specification, as
shown in the example below:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pv-recycler
  namespace: default
spec:
  restartPolicy: Never
  volumes:
  - name: vol
    hostPath:
      path: /any/path/it/will/be/replaced
  containers:
  - name: pv-recycler
    image: "k8s.gcr.io/busybox"
    command: ["/bin/sh", "-c", "test -e /scrub && rm -rf /scrub/..?* /scrub/.[!.]* /scrub/*  && test -z \"$(ls -A /scrub)\" || exit 1"]
    volumeMounts:
    - name: vol
      mountPath: /scrub
```
>>>
Context after:
However, the particular path specified in the custom recycler Pod template in the `volumes` part is replaced with the particular path of the volume that is being recycled.

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: tasks/access-application-cluster/port-forward-access-application-cluster.md
Section: Use Port Forwarding to Access Applications in a Cluster > Before you begin
Type: list
UNIT TEXT:
<<<
* [[include "task-tutorial-prereqs.md"]] [[version-check]]

* Install [redis-cli](http://redis.io/topics/rediscli).
>>>

----- UNIT 4 -----
Page: tutorials/configuration/configure-redis-using-configmap.md
Section: Configuring Redis using a ConfigMap > What's next
Type: list
UNIT TEXT:
<<<
* Learn more about [ConfigMaps](/docs/tasks/configure-pod-container/configure-pod-configmap/).
>>>

----- UNIT 5 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md
Section: Versions in CustomResourceDefinitions > Webhook conversion > URL
Type: code_block
Context before:
Here is an example of a conversion webhook configured to call a URL
(and expects the TLS certificate to be verified using system trust roots, so does not specify a caBundle):
UNIT TEXT:
<<<
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhook:
      clientConfig:
        url: "https://my-webhook.example.com:9443/my-webhook-path"
...
```
>>>
Context after:
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhookClientConfig:
      url: "https://my-webhook.example.com:9443/my-webhook-path"
...
```

----- UNIT 6 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Using ConfigMaps > Using ConfigMaps as files from a Pod > Mounted ConfigMaps are updated automatically
Type: paragraph
Context before:
uct](https://github.com/kubernetes/kubernetes/blob/[[param "docsbranch"]]/staging/src/k8s.io/kubelet/config/v1beta1/types.go).
A ConfigMap can be either propagated by watch (default), ttl-based, or simply redirecting
all requests directly to the API server.
As a result, the total delay from the moment when the ConfigMap is updated to the moment
when new keys are projected to the Pod can be as long as the kubelet sync period + cache
propagation delay, where the cache propagation delay depends on the chosen cache type
(it equals to watch propagation delay, ttl of cache, or zero correspondingly).
UNIT TEXT:
<<<
ConfigMaps consumed as environment variables are not updated automatically and require a pod restart.
>>>

----- UNIT 7 -----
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

----- UNIT 8 -----
Page: concepts/configuration/secret.md
Section: Secrets > Details > Restrictions
Type: paragraph
Context before:
References (`secretKeyRef` field) to keys that do not exist in a named Secret
will prevent the Pod from starting.
UNIT TEXT:
<<<
Secrets used to populate environment variables by the `envFrom` field that have keys
that are considered invalid environment variable names will have those keys
skipped. The Pod will be allowed to start. There will be an event whose
reason is `InvalidVariableNames` and the message will contain the list of
invalid keys that were skipped. The example shows a pod which refers to the
default/mysecret that contains 2 invalid keys: `1badkey` and `2alsobad`.
>>>
Context after:
```shell
kubectl get events
```

----- UNIT 9 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod
Type: paragraph
Context before:
nition to add a volume under `.spec.volumes[]`. Name the volume anything, and have a `.spec.volumes[].secret.secretName` field equal to the name of the Secret object.
1. Add a `.spec.containers[].volumeMounts[]` to each container that needs the secret. Specify `.spec.containers[].volumeMounts[].readOnly = true` and `.spec.containers[].volumeMounts[].mountPath` to an unused directory name where you would like the secrets to appear.
1. Modify your image or command line so that the program looks for files in that directory. Each key in the secret `data` map becomes the filename under `mountPath`.
UNIT TEXT:
<<<
This is an example of a Pod that mounts a Secret in a volume:
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mypod
spec:
  containers:
  - name: mypod
    image: redis
    volumeMounts:
    - name: foo
      mountPath: "/etc/foo"
      readOnly: true
  volumes:
  - name: foo
    secret:
      secretName: mysecret
```

----- UNIT 10 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > configMap
Type: paragraph
UNIT TEXT:
<<<
A [ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
provides a way to inject configuration data into pods.
The data stored in a ConfigMap can be referenced in a volume of type
`configMap` and then consumed by containerized applications running in a pod.
>>>
Context after:
When referencing a ConfigMap, you provide the name of the ConfigMap in the
volume. You can customize the path to use for a specific
entry in the ConfigMap. The following configuration shows how to mount
the `log-config` ConfigMap onto a Pod called `configmap-pod`:

----- UNIT 11 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > Configure all key-value pairs in a Secret as container environment variables
Type: list
Context before:
Note:
This functionality is available in Kubernetes v1.6 and later.
UNIT TEXT:
<<<
* Create a Secret containing multiple key-value pairs

   ```shell
   kubectl create secret generic test-secret --from-literal=username='my-app' --from-literal=password='39528$vdg7Jb'
   ```

* Use envFrom to define all of the Secret's data as container environment variables. The key from the Secret becomes the environment variable name in the Pod.

    [[codenew file="pods/inject/pod-secret-envFrom.yaml"]]

* Create the Pod:

   ```shell
   kubectl create -f https://k8s.io/examples/pods/inject/pod-secret-envFrom.yaml
   ```

* In your shell, display `username` and `password` container environment variables

  ```shell
  kubectl exec -i -t envfrom-secret -- /bin/sh -c 'echo "username: $username\npassword: $password\n"'
  ```

  The output is
  ```
  username: my-app
  password: 39528$vdg7Jb
  ```
>>>

----- UNIT 12 -----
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

----- UNIT 13 -----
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

----- UNIT 14 -----
Page: tasks/inject-data-application/define-environment-variable-container.md
Section: Define Environment Variables for a Container > Define an environment variable for a container
Type: paragraph
UNIT TEXT:
<<<
When you create a Pod, you can set environment variables for the containers
that run in the Pod. To set environment variables, include the `env` or
`envFrom` field in the configuration file.
>>>
Context after:
In this exercise, you create a Pod that runs one container. The configuration
file for the Pod defines an environment variable with name `DEMO_GREETING` and
value `"Hello from the environment"`. Here is the configuration manifest for the
Pod:

----- UNIT 15 -----
Page: concepts/configuration/secret.md
Section: Secrets > Overview of Secrets
Type: list
Context before:
To use a Secret, a Pod needs to reference the Secret.
A Secret can be used with a Pod in three ways:
UNIT TEXT:
<<<
- As [files](#using-secrets-as-files-from-a-pod) in a
  volume mounted on one or more of
  its containers.
- As [container environment variable](#using-secrets-as-environment-variables).
- By the [kubelet when pulling images](#using-imagepullsecrets) for the Pod.
>>>
Context after:
The name of a Secret object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
You can specify the `data` and/or the `stringData` field when creating a
configuration file for a Secret. The `data` and the `stringData` fields are optional.
The values for all keys in the `data` field have to be base64-encoded strings.
If the conversion to base64 string is not desirable, you can choose to specify
the `stringData` field instead, which accepts arbitrary strings as values.

----- UNIT 16 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps
Type: paragraph
Context before:
[[glossary_definition length="all" prepend="A ConfigMap is" term_id="configmap"]]
UNIT TEXT:
<<<
Caution:
ConfigMap does not provide secrecy or encryption.
If the data you want to store are confidential, use a
Secret rather than a ConfigMap,
or use additional (third party) tools to keep your data private.
>>>

----- UNIT 17 -----
Page: tasks/inject-data-application/define-environment-variable-container.md
Section: Define Environment Variables for a Container > Using environment variables inside of your config
Type: paragraph
UNIT TEXT:
<<<
Environment variables that you define in a Pod's configuration can be used
elsewhere in the configuration, for example in commands and arguments that
you set for the Pod's containers.
In the example configuration below, the `GREETING`, `HONORIFIC`, and
`NAME` environment variables are set to `Warm greetings to`, `The Most
Honorable`, and `Kubernetes`, respectively. Those environment variables
are then used in the CLI arguments passed to the `env-print-demo`
container.
>>>
Context after:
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

----- UNIT 18 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: As container environment variables
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecret
type: Opaque
data:
  USER_NAME: YWRtaW4=
  PASSWORD: MWYyZDFlMmU2N2Rm
```
UNIT TEXT:
<<<
Create the Secret:
>>>
Context after:
```shell
kubectl apply -f mysecret.yaml
```

----- UNIT 19 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: As container environment variables
Type: paragraph
Context before:
```shell
kubectl apply -f mysecret.yaml
```
UNIT TEXT:
<<<
Use `envFrom` to define all of the Secret's data as container environment variables. The key from the Secret becomes the environment variable name in the Pod.
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: secret-test-pod
spec:
  containers:
    - name: test-container
      image: k8s.gcr.io/busybox
      command: [ "/bin/sh", "-c", "env" ]
      envFrom:
      - secretRef:
          name: mysecret
  restartPolicy: Never
```

----- UNIT 20 -----
Page: tasks/configure-pod-container/translate-compose-kubernetes.md
Section: Translate a Docker Compose File to Kubernetes Resources > Restart > Warning about Deployment Config's
Type: paragraph
Context before:
If the Docker Compose file has a volume specified for a service, the Deployment (Kubernetes) or DeploymentConfig (OpenShift) strategy is changed to "Recreate" instead of "RollingUpdate" (default). This is done to avoid multiple instances of a service from accessing a volume at the same time.
UNIT TEXT:
<<<
If the Docker Compose file has service name with `_` in it (eg.`web_service`), then it will be replaced by `-` and the service name will be renamed accordingly (eg.`web-service`). Kompose does this because "Kubernetes" doesn't allow `_` in object name.
>>>
Context after:
Please note that changing service name might break some `docker-compose` files.

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Configure all key-value pairs in a ConfigMap as container environment variables
Type: paragraph
Context before:
[[codenew file="pods/pod-configmap-envFrom.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-envFrom.yaml
 ```

----- UNIT 22 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as environment variables > Consuming Secret Values from environment variables
Type: paragraph
UNIT TEXT:
<<<
Inside a container that consumes a secret in an environment variables, the secret keys appear as
normal environment variables containing the base64 decoded values of the secret data.
This is the result of commands executed inside the container from the example above:
>>>
Context after:
```shell
echo $SECRET_USERNAME
```

----- UNIT 23 -----
Page: tasks/inject-data-application/define-interdependent-environment-variables.md
Section: Define Dependent Environment Variables > Define an environment dependent variable for a container
Type: paragraph
Context before:
When an environment variable is already defined when being referenced,
the reference can be correctly resolved, such as in the `SERVICE_ADDRESS` case.
UNIT TEXT:
<<<
When the environment variable is undefined or only includes some variables, the undefined environment variable is treated as a normal string, such as `UNCHANGED_REFERENCE`. Note that incorrectly parsed environment variables, in general, will not block the container from starting.
>>>
Context after:
The `$(VAR_NAME)` syntax can be escaped with a double `$`, ie: `$$(VAR_NAME)`.
Escaped references are never expanded, regardless of whether the referenced variable
is defined or not. This can be seen from the `ESCAPED_REFERENCE` case above.

----- UNIT 24 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod
Type: list
Context before:
To consume a Secret in a volume in a Pod:
UNIT TEXT:
<<<
1. Create a secret or use an existing one. Multiple Pods can reference the same secret.
1. Modify your Pod definition to add a volume under `.spec.volumes[]`. Name the volume anything, and have a `.spec.volumes[].secret.secretName` field equal to the name of the Secret object.
1. Add a `.spec.containers[].volumeMounts[]` to each container that needs the secret. Specify `.spec.containers[].volumeMounts[].readOnly = true` and `.spec.containers[].volumeMounts[].mountPath` to an unused directory name where you would like the secrets to appear.
1. Modify your image or command line so that the program looks for files in that directory. Each key in the secret `data` map becomes the filename under `mountPath`.
>>>
Context after:
This is an example of a Pod that mounts a Secret in a volume:

----- UNIT 25 -----
Page: concepts/storage/volumes.md
Section: Volumes > Using subPath
Type: paragraph
UNIT TEXT:
<<<
Sometimes, it is useful to share one volume for multiple uses in a single pod.
The `volumeMounts.subPath` property specifies a sub-path inside the referenced volume
instead of its root.
>>>
Context after:
The following example shows how to configure a Pod with a LAMP stack (Linux Apache MySQL PHP)
using a single, shared volume. This sample `subPath` configuration is not recommended
for production use.

----- UNIT 26 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Use ConfigMap-defined environment variables in Pod commands
Type: paragraph
UNIT TEXT:
<<<
You can use ConfigMap-defined environment variables in the `command` and `args` of a container using the `$(VAR_NAME)` Kubernetes substitution syntax.
>>>
Context after:
For example, the following Pod specification

----- UNIT 27 -----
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

----- UNIT 28 -----
Page: concepts/storage/volumes.md
Section: Volumes > Using subPath
Type: paragraph
Context before:
The following example shows how to configure a Pod with a LAMP stack (Linux Apache MySQL PHP)
using a single, shared volume. This sample `subPath` configuration is not recommended
for production use.
UNIT TEXT:
<<<
The PHP application's code and assets map to the volume's `html` folder and
the MySQL database is stored in the volume's `mysql` folder. For example:
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-lamp-site
spec:
    containers:
    - name: mysql
      image: mysql
      env:
      - name: MYSQL_ROOT_PASSWORD
        value: "rootpasswd"
      volumeMounts:
      - mountPath: /var/lib/mysql
        name: site-data
        subPath: mysql
    - name: php
      image: php:7.0-apache
      volumeMounts:
      - mountPath: /var/www/html
        name: site-data
        subPath: html
    volumes:
    - name: site-data
      persistentVolumeClaim:
        claimName: my-lamp-site-data
```

----- UNIT 29 -----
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

----- UNIT 30 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Configure all key-value pairs in a ConfigMap as container environment variables
Type: paragraph
UNIT TEXT:
<<<
Note:
This functionality is available in Kubernetes v1.6 and later.
>>>
Context after:
* Create a ConfigMap containing multiple key-value pairs.

  [[codenew file="configmap/configmap-multikeys.yaml"]]

  Create the ConfigMap:

----- UNIT 31 -----
Page: tutorials/configuration/configure-redis-using-configmap.md
Section: Configuring Redis using a ConfigMap
Type: paragraph
UNIT TEXT:
<<<
This page provides a real world example of how to configure Redis using a ConfigMap and builds upon the [Configure Containers Using a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/) task.
>>>

----- UNIT 32 -----
Page: reference/access-authn-authz/node.md
Section: Using Node Authorization > Overview
Type: paragraph
UNIT TEXT:
<<<
The Node authorizer allows a kubelet to perform API operations. This includes:
>>>
Context after:
Read operations:

----- UNIT 33 -----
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

----- UNIT 34 -----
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

----- UNIT 35 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as environment variables
Type: paragraph
Context before:
1. Create a secret or use an existing one. Multiple Pods can reference the same secret.
1. Modify your Pod definition in each container that you wish to consume the value of a secret key to add an environment variable for each secret key you wish to consume. The environment variable that consumes the secret key should populate the secret's name and key in `env[].valueFrom.secretKeyRef`.
1. Modify your image and/or command line so that the program looks for values in the specified environment variables.
UNIT TEXT:
<<<
This is an example of a Pod that uses secrets from environment variables:
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: secret-env-pod
spec:
  containers:
  - name: mycontainer
    image: redis
    env:
      - name: SECRET_USERNAME
        valueFrom:
          secretKeyRef:
            name: mysecret
            key: username
      - name: SECRET_PASSWORD
        valueFrom:
          secretKeyRef:
            name: mysecret
            key: password
  restartPolicy: Never
```

----- UNIT 36 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: paragraph
Context before:
[[codenew file="controllers/replication.yaml"]]
UNIT TEXT:
<<<
Run the example job by downloading the example file and then running this command:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/controllers/replication.yaml
```

----- UNIT 37 -----
Page: setup/production-environment/windows/user-guide-windows-containers.md
Section: Guide for scheduling Windows containers in Kubernetes > Taints and Tolerations
Type: paragraph
UNIT TEXT:
<<<
Users today need to use some combination of taints and node selectors in order to keep Linux and Windows workloads on their respective OS-specific nodes. This likely imposes a burden only on Windows users. The recommended approach is outlined below, with one of its main goals being that this approach should not break compatibility for existing Linux workloads.
>>>

----- UNIT 38 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod
Type: code_block
Context before:
This is an example of a Pod that mounts a Secret in a volume:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mypod
spec:
  containers:
  - name: mypod
    image: redis
    volumeMounts:
    - name: foo
      mountPath: "/etc/foo"
      readOnly: true
  volumes:
  - name: foo
    secret:
      secretName: mysecret
```
>>>
Context after:
Each Secret you want to use needs to be referred to in `.spec.volumes`.

----- UNIT 39 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > configMap
Type: list
Context before:
The `log-config` ConfigMap is mounted as a volume, and all contents stored in
its `log_level` entry are mounted into the Pod at path `/etc/config/log_level`.
Note that this path is derived from the volume's `mountPath` and the `path`
keyed with `log_level`.
UNIT TEXT:
<<<
Note:
* You must create a [ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
  before you can use it.

* A container using a ConfigMap as a [`subPath`](#using-subpath) volume mount will not
  receive ConfigMap updates.

* Text data is exposed as files using the UTF-8 character encoding. For other character encodings, use `binaryData`.
>>>

----- UNIT 40 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Configure all key-value pairs in a ConfigMap as container environment variables
Type: list
Context before:
 ```shell
 kubectl create -f https://kubernetes.io/examples/configmap/configmap-multikeys.yaml
 ```
UNIT TEXT:
<<<
* Use `envFrom` to define all of the ConfigMap's data as container environment variables. The key from the ConfigMap becomes the environment variable name in the Pod.
>>>
Context after:
[[codenew file="pods/pod-configmap-envFrom.yaml"]]

Now answer with 40 JSON lines, n = 1..40.