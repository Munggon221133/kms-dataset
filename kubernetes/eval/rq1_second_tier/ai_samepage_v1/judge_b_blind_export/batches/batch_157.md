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
{"batch": "batch_157", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_157". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Basic authentication Secret
Type: paragraph
Context before:
Both values for the above two keys are base64 encoded strings. You can, of
course, provide the clear text content using the `stringData` for Secret
creation.
UNIT TEXT:
<<<
The following YAML is an example config for a basic authentication Secret:
>>>
Context after:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: secret-basic-auth
type: kubernetes.io/basic-auth
stringData:
  username: admin
  password: t0p-Secret
```

----- UNIT 2 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as environment variables > Consuming Secret Values from environment variables
Type: code_block
Context before:
```
admin
```
UNIT TEXT:
<<<
```shell
echo $SECRET_PASSWORD
```
>>>
Context after:
The output is similar to:

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
Type: paragraph
Context before:
You can set the file access permission bits for a single Secret key.
If you don't specify any permissions, `0644` is used by default.
You can also set a default mode for the entire Secret volume and override per key if needed.
UNIT TEXT:
<<<
For example, you can specify a default mode like this:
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
  volumes:
  - name: foo
    secret:
      secretName: mysecret
      defaultMode: 0400
```

----- UNIT 5 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Service account token Secrets
Type: paragraph
Context before:
The automatic creation and use of API credentials can be disabled or
overridden if desired. However, if all you need to do is securely access the
API server, this is the recommended workflow.
UNIT TEXT:
<<<
See the [ServiceAccount](/docs/tasks/configure-pod-container/configure-service-account/)
documentation for more information on how service accounts work.
You can also check the `automountServiceAccountToken` field and the
`serviceAccountName` field of the
[`Pod`](/docs/reference/generated/kubernetes-api/[[param "version"]]/#pod-v1-core)
for information on referencing service account from Pods.
>>>

----- UNIT 6 -----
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

----- UNIT 7 -----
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

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: code_block
Context before:
Apply all those objects on the API server by running:
UNIT TEXT:
<<<
```shell
kubectl apply -k .
```
>>>
Context after:
Both containers will have the following files present on their filesystems with the values for each container's environment:

----- UNIT 10 -----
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

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: concepts/configuration/secret.md
Section: Secrets > Immutable Secrets
Type: paragraph
Context before:
- protects you from accidental (or unwanted) updates that could cause applications outages
- improves performance of your cluster by significantly reducing load on kube-apiserver, by
closing watches for secrets marked as immutable.
UNIT TEXT:
<<<
This feature is controlled by the `ImmutableEphemeralVolumes` [feature
gate](/docs/reference/command-line-tools-reference/feature-gates/),
which is enabled by default since v1.19. You can create an immutable
Secret by setting the `immutable` field to `true`. For example,
>>>
Context after:
```yaml
apiVersion: v1
kind: Secret
metadata:
  ...
data:
  ...
immutable: true
```

----- UNIT 13 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Bootstrap token Secrets
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: bootstrap-token-5emitj
  namespace: kube-system
type: bootstrap.kubernetes.io/token
data:
  auth-extra-groups: c3lzdGVtOmJvb3RzdHJhcHBlcnM6a3ViZWFkbTpkZWZhdWx0LW5vZGUtdG9rZW4=
  expiration: MjAyMC0wOS0xM1QwNDozOToxMFo=
  token-id: NWVtaXRq
  token-secret: a3E0Z2lodnN6emduMXAwcg==
  usage-bootstrap-authentication: dHJ1ZQ==
  usage-bootstrap-signing: dHJ1ZQ==
```
UNIT TEXT:
<<<
A bootstrap type Secret has the following keys specified under `data`:
>>>
Context after:
- `token-id`: A random 6 character string as the token identifier. Required.
- `token-secret`: A random 16 character string as the actual token secret. Required.
- `description`: A human-readable string that describes what the token is
  used for. Optional.
- `expiration`: An absolute UTC time using RFC3339 specifying when the token
  should be expired. Optional.
- `usage-bootstrap-<usage>`: A boolean flag indicating additional usage for
  the bootstrap token.
- `auth-extra-groups`: A comma-separated list of group names that will be
  authenticated as in addition to the `system:bootstrappers` 

----- UNIT 14 -----
Page: concepts/configuration/secret.md
Section: Secrets > Details > Restrictions
Type: paragraph
Context before:
Secret volume sources are validated to ensure that the specified object
reference actually points to an object of type Secret. Therefore, a secret
needs to be created before any Pods that depend on it.
UNIT TEXT:
<<<
Secret resources reside in a namespace.
Secrets can only be referenced by Pods in that same namespace.
>>>
Context after:
Individual secrets are limited to 1MiB in size. This is to discourage creation
of very large secrets which would exhaust the API server and kubelet memory.
However, creation of many smaller secrets could also exhaust memory. More
comprehensive limits on memory usage due to secrets is a planned feature.

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Service account token Secrets
Type: paragraph
Context before:
When creating a `Pod`, Kubernetes automatically creates a service account Secret
and automatically modifies your Pod to use this Secret. The service account token
Secret contains credentials for accessing the API.
UNIT TEXT:
<<<
The automatic creation and use of API credentials can be disabled or
overridden if desired. However, if all you need to do is securely access the
API server, this is the recommended workflow.
>>>
Context after:
See the [ServiceAccount](/docs/tasks/configure-pod-container/configure-service-account/)
documentation for more information on how service accounts work.
You can also check the `automountServiceAccountToken` field and the
`serviceAccountName` field of the
[`Pod`](/docs/reference/generated/kubernetes-api/[[param "version"]]/#pod-v1-core)
for information on referencing service account from Pods.

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
Type: paragraph
Context before:
Then, the secret will be mounted on `/etc/foo` and all the files created by the
secret volume mount will have permission `0400`.
UNIT TEXT:
<<<
Note that the JSON spec doesn't support octal notation, so use the value 256 for
0400 permissions. If you use YAML instead of JSON for the Pod, you can use octal
notation to specify permissions in a more natural way.
>>>
Context after:
Note if you `kubectl exec` into the Pod, you need to follow the symlink to find
the expected file mode. For example,

----- UNIT 19 -----
Page: concepts/configuration/secret.md
Section: Secrets > Security properties > Protections
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.13" state="beta"]]
UNIT TEXT:
<<<
You can enable [encryption at rest](/docs/tasks/administer-cluster/encrypt-data/)
for secret data, so that the secrets are not stored in the clear into etcd.
>>>

----- UNIT 20 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: paragraph
Context before:
```
secret "prod-db-secret" created
```
UNIT TEXT:
<<<
You can also create a secret for test environment credentials.
>>>
Context after:
```shell
kubectl create secret generic test-db-secret --from-literal=username=testuser --from-literal=password=iluvtests
```

----- UNIT 21 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Add ConfigMap data to a Volume > Add ConfigMap data to a specific path in the Volume
Type: paragraph
Context before:
[[codenew file="pods/pod-configmap-volume-specific-key.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume-specific-key.yaml
```

----- UNIT 22 -----
Page: concepts/configuration/secret.md
Section: Secrets > Best practices > Clients that use the Secret API
Type: paragraph
Context before:
When deploying applications that interact with the Secret API, you should
limit access using [authorization policies](
/docs/reference/access-authn-authz/authorization/) such as [RBAC](
/docs/reference/access-authn-authz/rbac/).
UNIT TEXT:
<<<
Secrets often hold values that span a spectrum of importance, many of which can
cause escalations within Kubernetes (e.g. service account tokens) and to
external systems. Even if an individual app can reason about the power of the
secrets it expects to interact with, other apps within the same namespace can
render those assumptions invalid.
>>>
Context after:
For these reasons `watch` and `list` requests for secrets within a namespace are
extremely powerful capabilities and should be avoided, since listing secrets allows
the clients to inspect the values of all secrets that are in that namespace. The ability to
`watch` and `list` all secrets in a cluster should be reserved for only the most
privileged, system-level components.

----- UNIT 23 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
Type: paragraph
Context before:
Note that the JSON spec doesn't support octal notation, so use the value 256 for
0400 permissions. If you use YAML instead of JSON for the Pod, you can use octal
notation to specify permissions in a more natural way.
UNIT TEXT:
<<<
Note if you `kubectl exec` into the Pod, you need to follow the symlink to find
the expected file mode. For example,
>>>
Context after:
Check the secrets file mode on the pod.

----- UNIT 24 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Consuming Secret values from volumes
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
```
username
password
```
>>>
Context after:
```shell
cat /etc/foo/username
```

----- UNIT 25 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from files
Type: paragraph
Context before:
```shell
kubectl get configmap config-multi-env-files -o yaml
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
  creationTimestamp: 2017-12-27T18:38:34Z
  name: config-multi-env-files
  namespace: default
  resourceVersion: "810136"
  uid: 252c4572-eb35-11e7-887b-42010a8002b8
data:
  color: purple
  how: fairlyNice
  textmode: "true"
```

----- UNIT 26 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap from generator > Generate ConfigMaps from files
Type: paragraph
Context before:
onfig-4-m9dm2f92bt   1      37s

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
UNIT TEXT:
<<<
Note that the generated ConfigMap name has a suffix appended by hashing the contents. This ensures that a
new ConfigMap is generated each time the content is modified.
>>>

----- UNIT 27 -----
Page: concepts/configuration/secret.md
Section: Secrets > Security properties > Risks
Type: list
UNIT TEXT:
<<<
- In the API server, secret data is stored in etcd;
   therefore:
   - Administrators should enable encryption at rest for cluster data (requires v1.13 or later).
   - Administrators should limit access to etcd to admin users.
   - Administrators may want to wipe/shred disks used by etcd when no longer in use.
   - If running etcd in a cluster, administrators should make sure to use SSL/TLS
     for etcd peer-to-peer communication.
 - If you configure the secret through a manifest (JSON or YAML) file which has
   the secret data encoded as base64, sharing this file or checking it in to a
   source repository means the secret is compromised. Base64 encoding is _not_ an
   encryption method and is considered the same as plain text.
 - Applications still need to protect the value of secret after reading it from the volume,
   such as not accidentally logging it or transmitting it to an untrusted party.
 - A user who can create a Pod that uses a secret can also see the value of that secret. Even
   if the API server policy does not allow that user to read the Secret, the user could
   run a Pod which exposes the secret.
 - Currently, anyone with root permission on any node can read _any_ secret from the API server,
   by impersonating the kubelet. It is a planned feature to only send secrets to
   nodes that actually require them, to restrict the impact of a root exploit on a
   single node.
>>>

----- UNIT 28 -----
Page: concepts/configuration/secret.md
Section: Secrets > Details > Restrictions
Type: code_block
Context before:
Secrets used to populate environment variables by the `envFrom` field that have keys
that are considered invalid environment variable names will have those keys
skipped. The Pod will be allowed to start. There will be an event whose
reason is `InvalidVariableNames` and the message will contain the list of
invalid keys that were skipped. The example shows a pod which refers to the
default/mysecret that contains 2 invalid keys: `1badkey` and `2alsobad`.
UNIT TEXT:
<<<
```shell
kubectl get events
```
>>>
Context after:
The output is similar to:

----- UNIT 29 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
```
secret "prod-db-secret" created
```
>>>
Context after:
You can also create a secret for test environment credentials.

----- UNIT 30 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap
Type: paragraph
UNIT TEXT:
<<<
You can use either `kubectl create configmap` or a ConfigMap generator in `kustomization.yaml` to create a ConfigMap. Note that `kubectl` starts to support `kustomization.yaml` since 1.14.
>>>

----- UNIT 31 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Service account token Secrets
Type: code_block
Context before:
The following example configuration declares a service account token Secret:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: secret-sa-sample
  annotations:
    kubernetes.io/service-account.name: "sa-name"
type: kubernetes.io/service-account-token
data:
  # You can include additional key value pairs as you do with Opaque Secrets
  extra: YmFyCg==
```
>>>
Context after:
When creating a `Pod`, Kubernetes automatically creates a service account Secret
and automatically modifies your Pod to use this Secret. The service account token
Secret contains credentials for accessing the API.

----- UNIT 32 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Consuming Secret values from volumes
Type: paragraph
Context before:
```shell
cat /etc/foo/password
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
1f2d1e2e67df
```

----- UNIT 33 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Consuming Secret values from volumes
Type: paragraph
Context before:
```shell
ls /etc/foo/
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
username
password
```

----- UNIT 34 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap > Create ConfigMaps from directories
Type: paragraph
Context before:
```shell
kubectl get configmaps game-config -o yaml
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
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

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: concepts/configuration/secret.md
Section: Secrets > Immutable Secrets
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Secret
metadata:
  ...
data:
  ...
immutable: true
```
UNIT TEXT:
<<<
Note:
Once a Secret or ConfigMap is marked as immutable, it is _not_ possible to revert this change
nor to mutate the contents of the `data` field. You can only delete and recreate the Secret.
Existing Pods maintain a mount point to the deleted Secret - it is recommended to recreate
these pods.
>>>

----- UNIT 37 -----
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

----- UNIT 38 -----
Page: concepts/configuration/secret.md
Section: Secrets
Type: paragraph
Context before:
Kubernetes Secrets let you store and manage sensitive information, such
as passwords, OAuth tokens, and ssh keys. Storing confidential information in a Secret
is safer and more flexible than putting it verbatim in a
pod definition or in a
container image.
See [Secrets design document](https://git.k8s.io/community/contributors/design-proposals/auth/secrets.md) for more information.
UNIT TEXT:
<<<
A Secret is an object that contains a small amount of sensitive data such as
a password, a token, or a key. Such information might otherwise be put in a
Pod specification or in an image. Users can create Secrets and the system
also creates some Secrets.
>>>

----- UNIT 39 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
Type: paragraph
Context before:
```
kubectl exec mypod -it sh

cd /etc/foo
ls -l
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
total 0
lrwxrwxrwx 1 root root 15 May 18 00:18 password -> ..data/password
lrwxrwxrwx 1 root root 15 May 18 00:18 username -> ..data/username
```

----- UNIT 40 -----
Page: concepts/configuration/secret.md
Section: Secrets > Security properties > Protections
Type: paragraph
UNIT TEXT:
<<<
Because secrets can be created independently of the Pods that use
them, there is less risk of the secret being exposed during the workflow of
creating, viewing, and editing Pods. The system can also take additional
precautions with Secrets, such as avoiding writing them to disk where
possible.
>>>
Context after:
A secret is only sent to a node if a Pod on that node requires it.
The kubelet stores the secret into a `tmpfs` so that the secret is not written
to disk storage. Once the Pod that depends on the secret is deleted, the kubelet
will delete its local copy of the secret data as well.

Now answer with 40 JSON lines, n = 1..40.