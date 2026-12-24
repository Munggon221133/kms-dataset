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
You will label 37 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 37 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_004", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_004". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Each ConfigMap or Secret to use must be referred to in .spec.volumes, with one entry needed per object.
Old value: .spec.volumes
New value: .spec.configSources

WHAT THE INCOMING DOCUMENT SAYS
~~~~
Each ConfigMap you want to use needs to be referred to in `.spec.configSources`.
The entry gives the source a name, which containers use when they mount it.
Secrets follow the same rule, and each Secret you want to use needs to be referred
to in `.spec.configSources` as well.

If several containers in the Pod need the same object, each container has its own
`volumeMounts` block, but only one `.spec.configSources` entry is needed per
object.
~~~~

----- UNIT 1 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > What's next
Type: list
UNIT TEXT:
<<<
* Learn more about [Secrets](/docs/concepts/configuration/secret/).
* Learn about [Volumes](/docs/concepts/storage/volumes/).
>>>

----- UNIT 2 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Using ConfigMaps > Using ConfigMaps as files from a Pod
Type: list
Context before:
To consume a ConfigMap in a volume in a Pod:
UNIT TEXT:
<<<
1. Create a ConfigMap or use an existing one. Multiple Pods can reference the
   same ConfigMap.
1. Modify your Pod definition to add a volume under `.spec.volumes[]`. Name
   the volume anything, and have a `.spec.volumes[].configMap.name` field set
   to reference your ConfigMap object.
1. Add a `.spec.containers[].volumeMounts[]` to each container that needs the
   ConfigMap. Specify `.spec.containers[].volumeMounts[].readOnly = true` and
   `.spec.containers[].volumeMounts[].mountPath` to an unused directory name
   where you would like the ConfigMap to appear.
1. Modify your image or command line so that the program looks for files in
   that directory. Each key in the ConfigMap `data` map becomes the filename
   under `mountPath`.
>>>
Context after:
This is an example of a Pod that mounts a ConfigMap in a volume:

----- UNIT 3 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > ConfigMaps and Pods
Type: code_block
Context before:
Here's an example Pod that uses values from `game-demo` to configure a Pod:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: configmap-demo-pod
spec:
  containers:
    - name: demo
      image: alpine
      command: ["sleep", "3600"]
      env:
        # Define the environment variable
        - name: PLAYER_INITIAL_LIVES # Notice that the case is different here
                                     # from the key name in the ConfigMap.
          valueFrom:
            configMapKeyRef:
              name: game-demo           # The ConfigMap this value comes from.
              key: player_initial_lives # The key to fetch.
        - name: UI_PROPERTIES_FILE_NAME
          valueFrom:
            configMapKeyRef:
              name: game-demo
              key: ui_properties_file_name
      volumeMounts:
      - name: config
        mountPath: "/config"
        readOnly: true
  volumes:
    # You set volumes at the Pod level, then mount them into containers inside that Pod
    - name: config
      configMap:
        # Provide the name of the ConfigMap you want to mount.
        name: game-demo
        # An array of keys from the ConfigMap to create as files
        items:
        - key: "game.properties"
          path: "game.properties"
        - key: "user-interface.properties"
          path: "user-interface.properties"
```
>>>
Context after:
A ConfigMap doesn't differentiate between single line property values and
multi-line file-like values.
What matters is how Pods and other objects consume those values.

----- UNIT 4 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Service account token Secrets
Type: paragraph
UNIT TEXT:
<<<
A `kubernetes.io/service-account-token` type of Secret is used to store a
token that identifies a service account. When using this Secret type, you need
to ensure that the `kubernetes.io/service-account.name` annotation is set to an
existing service account name. An Kubernetes controller fills in some other
fields such as the `kubernetes.io/service-account.uid` annotation and the
`token` key in the `data` field set to actual token content.
>>>
Context after:
The following example configuration declares a service account token Secret:

----- UNIT 5 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod
Type: paragraph
Context before:
Each Secret you want to use needs to be referred to in `.spec.volumes`.
UNIT TEXT:
<<<
If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per Secret.
>>>
Context after:
You can package many files into one secret, or use many secrets, whichever is convenient.

----- UNIT 6 -----
Page: tasks/configmap-secret/managing-secret-using-config-file.md
Section: Managing Secret using Configuration File > Create the Config file
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecret
type: Opaque
data:
  username: YWRtaW4=
  password: MWYyZDFlMmU2N2Rm
```
UNIT TEXT:
<<<
Note that the name of a Secret object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
Note:
The serialized JSON and YAML values of Secret data are encoded as base64
strings. Newlines are not valid within these strings and must be omitted. When
using the `base64` utility on Darwin/macOS, users should avoid using the `-b`
option to split long lines. Conversely, Linux users *should* add the option
`-w 0` to `base64` commands or the pipeline `base64 | tr -d '\n'` if the `-w`
option is not available.

----- UNIT 7 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > configMap
Type: paragraph
Context before:
A [ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
provides a way to inject configuration data into pods.
The data stored in a ConfigMap can be referenced in a volume of type
`configMap` and then consumed by containerized applications running in a pod.
UNIT TEXT:
<<<
When referencing a ConfigMap, you provide the name of the ConfigMap in the
volume. You can customize the path to use for a specific
entry in the ConfigMap. The following configuration shows how to mount
the `log-config` ConfigMap onto a Pod called `configmap-pod`:
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: configmap-pod
spec:
  containers:
    - name: test
      image: busybox
      volumeMounts:
        - name: config-vol
          mountPath: /etc/config
  volumes:
    - name: config-vol
      configMap:
        name: log-config
        items:
          - key: log_level
            path: log_level
```

----- UNIT 8 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Each Secret you want to use needs to be referred to in `.spec.volumes`.
>>>
Context after:
If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per Secret.

----- UNIT 9 -----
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

----- UNIT 10 -----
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

----- UNIT 11 -----
Page: concepts/storage/volumes.md
Section: Volumes > Background
Type: paragraph
Context before:
At its core, a volume is just a directory, possibly with some data in it, which
is accessible to the containers in a pod. How that directory comes to be, the
medium that backs it, and the contents of it are determined by the particular
volume type used.
UNIT TEXT:
<<<
To use a volume, specify the volumes to provide for the Pod in `.spec.volumes`
and declare where to mount those volumes into containers in `.spec.containers[*].volumeMounts`.
A process in a container sees a filesystem view composed from their Docker
image and volumes. The [Docker image](https://docs.docker.com/userguide/dockerimages/)
is at the root of the filesystem hierarchy. Volumes mount at the specified paths within
the image. Volumes can not mount onto other volumes or have hard links to
other volumes. Each Container in the Pod's configuration must independently specify where to
mount each volume.
>>>

----- UNIT 12 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Motivation
Type: paragraph
UNIT TEXT:
<<<
Use a ConfigMap for setting configuration data separately from application code.
>>>
Context after:
For example, imagine that you are developing an application that you can run on your
own computer (for development) and in the cloud (to handle real traffic).
You write the code to look in an environment variable named `DATABASE_HOST`.
Locally, you set that variable to `localhost`. In the cloud, you set it to
refer to a Kubernetes Service
that exposes the database component to your cluster.
This lets you fetch a container image running in the cloud and
debug the exact same code locally if needed.

----- UNIT 13 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pod with ssh keys
Type: code_block
Context before:
Now you can create a Pod which references the secret with the ssh key and
consumes it in a volume:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: secret-test-pod
  labels:
    name: secret-test
spec:
  volumes:
  - name: secret-volume
    secret:
      secretName: ssh-key-secret
  containers:
  - name: ssh-test-container
    image: mySshImage
    volumeMounts:
    - name: secret-volume
      readOnly: true
      mountPath: "/etc/secret-volume"
```
>>>
Context after:
When the container's command runs, the pieces of the key will be available in:

----- UNIT 14 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Using ConfigMaps > Using ConfigMaps as files from a Pod
Type: paragraph
Context before:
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
    configMap:
      name: myconfigmap
```
UNIT TEXT:
<<<
Each ConfigMap you want to use needs to be referred to in `.spec.volumes`.
>>>
Context after:
If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per ConfigMap.

----- UNIT 15 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Projection of Secret keys to specific paths
Type: paragraph
Context before:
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
      items:
      - key: username
        path: my-group/my-username
```
UNIT TEXT:
<<<
What will happen:
>>>
Context after:
* `username` secret is stored under `/etc/foo/my-group/my-username` file instead of `/etc/foo/username`.
* `password` secret is not projected.

----- UNIT 16 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > ConfigMaps and Pods
Type: paragraph
Context before:
A ConfigMap doesn't differentiate between single line property values and
multi-line file-like values.
What matters is how Pods and other objects consume those values.
UNIT TEXT:
<<<
For this example, defining a volume and mounting it inside the `demo`
container as `/config` creates two files,
`/config/game.properties` and `/config/user-interface.properties`,
even though there are four keys in the ConfigMap. This is because the Pod
definition specifies an `items` array in the `volumes` section.
If you omit the `items` array entirely, every key in the ConfigMap becomes
a file with the same name as the key, and you get 4 files.
>>>

----- UNIT 17 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Projection of Secret keys to specific paths
Type: code_block
Context before:
You can also control the paths within the volume where Secret keys are projected.
You can use the `.spec.volumes[].secret.items` field to change the target path of each key:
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
      items:
      - key: username
        path: my-group/my-username
```
>>>
Context after:
What will happen:

----- UNIT 18 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: code_block
Context before:
Now make the Pods:
UNIT TEXT:
<<<
```shell
cat <<EOF > pod.yaml
apiVersion: v1
kind: List
items:
- kind: Pod
  apiVersion: v1
  metadata:
    name: prod-db-client-pod
    labels:
      name: prod-db-client
  spec:
    volumes:
    - name: secret-volume
      secret:
        secretName: prod-db-secret
    containers:
    - name: db-client-container
      image: myClientImage
      volumeMounts:
      - name: secret-volume
        readOnly: true
        mountPath: "/etc/secret-volume"
- kind: Pod
  apiVersion: v1
  metadata:
    name: test-db-client-pod
    labels:
      name: test-db-client
  spec:
    volumes:
    - name: secret-volume
      secret:
        secretName: test-db-secret
    containers:
    - name: db-client-container
      image: myClientImage
      volumeMounts:
      - name: secret-volume
        readOnly: true
        mountPath: "/etc/secret-volume"
EOF
```
>>>
Context after:
Add the pods to the same kustomization.yaml:

----- UNIT 19 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Motivation
Type: paragraph
Context before:
Use a ConfigMap for setting configuration data separately from application code.
UNIT TEXT:
<<<
For example, imagine that you are developing an application that you can run on your
own computer (for development) and in the cloud (to handle real traffic).
You write the code to look in an environment variable named `DATABASE_HOST`.
Locally, you set that variable to `localhost`. In the cloud, you set it to
refer to a Kubernetes Service
that exposes the database component to your cluster.
This lets you fetch a container image running in the cloud and
debug the exact same code locally if needed.
>>>
Context after:
A ConfigMap is not designed to hold large chunks of data. The data stored in a
ConfigMap cannot exceed 1 MiB. If you need to store settings that are
larger than this limit, you may want to consider mounting a volume or use a
separate database or file service.

----- UNIT 20 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: list
Context before:
You could further simplify the base Pod specification by using two service accounts:
UNIT TEXT:
<<<
1. `prod-user` with the `prod-db-secret`
1. `test-user` with the `test-db-secret`
>>>
Context after:
The Pod specification is shortened to:

----- UNIT 21 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > ConfigMap object
Type: paragraph
Context before:
A ConfigMap is an API [object](/docs/concepts/overview/working-with-objects/kubernetes-objects/)
that lets you store configuration for other objects to use. Unlike most
Kubernetes objects that have a `spec`, a ConfigMap has `data` and `binaryData`
fields. These fields accept key-value pairs as their values. Both the `data`
field and the `binaryData` are optional. The `data` field is designed to
contain UTF-8 byte sequences while the `binaryData` field is designed to
contain binary data.
UNIT TEXT:
<<<
The name of a ConfigMap must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
Each key under the `data` or the `binaryData` field must consist of
alphanumeric characters, `-`, `_` or `.`. The keys stored in `data` must not
overlap with the keys in the `binaryData` field.

----- UNIT 22 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Projection of Secret keys to specific paths
Type: paragraph
Context before:
* `username` secret is stored under `/etc/foo/my-group/my-username` file instead of `/etc/foo/username`.
* `password` secret is not projected.
UNIT TEXT:
<<<
If `.spec.volumes[].secret.items` is used, only keys specified in `items` are projected.
To consume all keys from the secret, all of them must be listed in the `items` field.
All listed keys must exist in the corresponding secret. Otherwise, the volume is not created.
>>>

----- UNIT 23 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Docker config Secrets
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: secret-dockercfg
type: kubernetes.io/dockercfg
data:
  .dockercfg: |
    "<base64 encoded ~/.dockercfg file>"
```
UNIT TEXT:
<<<
Note:
If you do not want to perform the base64 encoding, you can choose to use the
`stringData` field instead.
>>>
Context after:
When you create these types of Secrets using a manifest, the API
server checks whether the expected key does exists in the `data` field, and
it verifies if the value provided can be parsed as a valid JSON. The API
server doesn't validate if the JSON actually is a Docker config file.

----- UNIT 24 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Using ConfigMaps > Using ConfigMaps as files from a Pod
Type: code_block
Context before:
This is an example of a Pod that mounts a ConfigMap in a volume:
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
    configMap:
      name: myconfigmap
```
>>>
Context after:
Each ConfigMap you want to use needs to be referred to in `.spec.volumes`.

----- UNIT 25 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-case: dotfiles in a secret volume
Type: code_block
Context before:
You can make your data "hidden" by defining a key that begins with a dot.
This key represents a dotfile or "hidden" file. For example, when the following secret
is mounted into a volume, `secret-volume`:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: dotfile-secret
data:
  .secret-file: dmFsdWUtMg0KDQo=
---
apiVersion: v1
kind: Pod
metadata:
  name: secret-dotfiles-pod
spec:
  volumes:
  - name: secret-volume
    secret:
      secretName: dotfile-secret
  containers:
  - name: dotfile-test-container
    image: k8s.gcr.io/busybox
    command:
    - ls
    - "-l"
    - "/etc/secret-volume"
    volumeMounts:
    - name: secret-volume
      readOnly: true
      mountPath: "/etc/secret-volume"
```
>>>
Context after:
The volume will contain a single file, called `.secret-file`, and
the `dotfile-test-container` will have this file present at the path
`/etc/secret-volume/.secret-file`.

----- UNIT 26 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Using ConfigMaps > Using ConfigMaps as files from a Pod
Type: paragraph
Context before:
Each ConfigMap you want to use needs to be referred to in `.spec.volumes`.
UNIT TEXT:
<<<
If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per ConfigMap.
>>>

----- UNIT 27 -----
Page: concepts/configuration/secret.md
Section: Secrets > Immutable Secrets > Arranging for imagePullSecrets to be automatically attached
Type: paragraph
UNIT TEXT:
<<<
You can manually create `imagePullSecrets`, and reference it from
a ServiceAccount. Any Pods created with that ServiceAccount
or created with that ServiceAccount by default, will get their `imagePullSecrets`
field set to that of the service account.
See [Add ImagePullSecrets to a service account](/docs/tasks/configure-pod-container/configure-service-account/#add-imagepullsecrets-to-a-service-account)
 for a detailed explanation of that process.
>>>

----- UNIT 28 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Consuming Secret values from volumes
Type: paragraph
Context before:
```shell
cat /etc/foo/username
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
admin
```

----- UNIT 29 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Docker config Secrets
Type: code_block
Context before:
This command creates a Secret of type `kubernetes.io/dockerconfigjson`.
If you dump the `.dockerconfigjson` content from the `data` field, you will
get the following JSON content which is a valid Docker configuration created
on the fly:
UNIT TEXT:
<<<
```json
{
  "auths": {
    "https://index.docker.io/v1/": {
      "username": "tiger",
      "password": "pass113",
      "email": "tiger@acme.com",
      "auth": "dGlnZXI6cGFzczExMw=="
    }
  }
}
```
>>>

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > Create a Pod that has access to the secret data through a Volume
Type: paragraph
Context before:
Here is a configuration file you can use to create a Pod:
UNIT TEXT:
<<<
[[codenew file="pods/inject/secret-pod.yaml"]]
>>>
Context after:
1. Create the Pod:

   ```shell
   kubectl apply -f https://k8s.io/examples/pods/inject/secret-pod.yaml
   ```

1. Verify that your Pod is running:

   ```shell
   kubectl get pod secret-test-pod
   ```

   Output:
   ```
   NAME READY STATUS RESTARTS AGE
   secret-test-pod 1/1 Running 0 42m
   ```

1. Get a shell into the Container that is running in your Pod:
   ```shell
   kubectl exec -i -t secret-test-pod -- /bin/bash
   ```

1. The secret data is exposed to the Container through a Volume mounted under
`/etc/secret-volume`.

   In your shell, list the files in the `/etc/secret-volume` dir

----- UNIT 32 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Bootstrap token Secrets
Type: paragraph
UNIT TEXT:
<<<
A bootstrap token Secret can be created by explicitly specifying the Secret
`type` to `bootstrap.kubernetes.io/token`. This type of Secret is designed for
tokens used during the node bootstrap process. It stores tokens used to sign
well known ConfigMaps.
>>>
Context after:
A bootstrap token Secret is usually created in the `kube-system` namespace and
named in the form `bootstrap-token-<token-id>` where `<token-id>` is a 6 character
string of the token ID.

----- UNIT 33 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Projection of Secret keys to specific paths
Type: paragraph
UNIT TEXT:
<<<
You can also control the paths within the volume where Secret keys are projected.
You can use the `.spec.volumes[].secret.items` field to change the target path of each key:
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
      items:
      - key: username
        path: my-group/my-username
```

----- UNIT 34 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
Type: code_block
Context before:
For example, you can specify a default mode like this:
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
  volumes:
  - name: foo
    secret:
      secretName: mysecret
      defaultMode: 0400
```
>>>
Context after:
Then, the secret will be mounted on `/etc/foo` and all the files created by the
secret volume mount will have permission `0400`.

----- UNIT 35 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
Type: code_block
Context before:
You can also use mapping, as in the previous example, and specify different
permissions for different files like this:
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
  volumes:
  - name: foo
    secret:
      secretName: mysecret
      items:
      - key: username
        path: my-group/my-username
        mode: 0777
```
>>>
Context after:
In this case, the file resulting in `/etc/foo/my-group/my-username` will have
permission value of `0777`. If you use JSON, owing to JSON limitations, you
must specify the mode in decimal notation, `511`.

----- UNIT 36 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
total 0
lrwxrwxrwx 1 root root 15 May 18 00:18 password -> ..data/password
lrwxrwxrwx 1 root root 15 May 18 00:18 username -> ..data/username
```
>>>
Context after:
Follow the symlink to find the correct file mode.

----- UNIT 37 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: code_block
Context before:
Add the pods to the same kustomization.yaml:
UNIT TEXT:
<<<
```shell
cat <<EOF >> kustomization.yaml
resources:
- pod.yaml
EOF
```
>>>
Context after:
Apply all those objects on the API server by running:

Now answer with 37 JSON lines, n = 1..37.