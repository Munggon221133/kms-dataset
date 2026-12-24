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
{"batch": "batch_052", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_052". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Each ConfigMap or Secret to use must be referred to in .spec.volumes, with one entry needed per object.
Old value: .spec.volumes
New value: .spec.volumeSources

WHAT THE INCOMING DOCUMENT SAYS
~~~~
In Kubernetes v1.21, each ConfigMap or Secret reference is declared under `.spec.volumeSources` instead of `.spec.volumes`. Include one source entry for every object the Pod needs. The source object must exist in the same namespace as the Pod, and a volume mount must connect the source to a path inside the container.
~~~~

----- UNIT 1 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Immutable ConfigMaps
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  ...
data:
  ...
immutable: true
```
UNIT TEXT:
<<<
Once a ConfigMap is marked as immutable, it is _not_ possible to revert this change
nor to mutate the contents of the `data` or the `binaryData` field. You can
only delete and recreate the ConfigMap. Because existing Pods maintain a mount point
to the deleted ConfigMap, it is recommended to recreate these pods.
>>>

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pod with ssh keys
Type: paragraph
Context before:
```
/etc/secret-volume/ssh-publickey
/etc/secret-volume/ssh-privatekey
```
UNIT TEXT:
<<<
The container is then free to use the secret data to establish an ssh connection.
>>>

----- UNIT 4 -----
Page: concepts/configuration/pod-priority-preemption.md
Section: Pod Priority and Preemption > Pod priority > Effect of Pod priority on scheduling order
Type: paragraph
UNIT TEXT:
<<<
When Pod priority is enabled, the scheduler orders pending Pods by
their priority and a pending Pod is placed ahead of other pending Pods
with lower priority in the scheduling queue. As a result, the higher
priority Pod may be scheduled sooner than Pods with lower priority if
its scheduling requirements are met. If such Pod cannot be scheduled,
scheduler will continue and tries to schedule other lower priority Pods.
>>>

----- UNIT 5 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as environment variables > Consuming Secret Values from environment variables
Type: paragraph
Context before:
```shell
echo $SECRET_USERNAME
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
admin
```

----- UNIT 6 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Secret files permissions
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
  volumes:
  - name: foo
    secret:
      secretName: mysecret
      items:
      - key: username
        path: my-group/my-username
        mode: 0777
```
UNIT TEXT:
<<<
In this case, the file resulting in `/etc/foo/my-group/my-username` will have
permission value of `0777`. If you use JSON, owing to JSON limitations, you
must specify the mode in decimal notation, `511`.
>>>
Context after:
Note that this permission value might be displayed in decimal notation if you
read it later.

----- UNIT 7 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > TLS secrets
Type: paragraph
Context before:
Kubernetes provides a builtin Secret type `kubernetes.io/tls` for to storing
a certificate and its associated key that are typically used for TLS . This
data is primarily used with TLS termination of the Ingress resource, but may
be used with other resources or directly by a workload.
When using this type of Secret, the `tls.key` and the `tls.crt` key must be provided
in the `data` (or `stringData`) field of the Secret configuration, although the API
server doesn't actually validate the values for each key.
UNIT TEXT:
<<<
The following YAML contains an example config for a TLS Secret:
>>>
Context after:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: secret-tls
type: kubernetes.io/tls
data:
  # the data is abbreviated in this example
  tls.crt: |
    MIIC2DCCAcCgAwIBAgIBATANBgkqh ...
  tls.key: |
    MIIEpgIBAAKCAQEA7yn3bRHQ5FHMQ ...
```

----- UNIT 8 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pod with ssh keys
Type: paragraph
Context before:
You can also create a `kustomization.yaml` with a `secretGenerator` field containing ssh keys.
UNIT TEXT:
<<<
Caution:
Think carefully before sending your own ssh keys: other users of the cluster may have access to the secret. Use a service account which you want to be accessible to all the users with whom you share the Kubernetes cluster, and can revoke this account if the users are compromised.
>>>
Context after:
Now you can create a Pod which references the secret with the ssh key and
consumes it in a volume:

----- UNIT 9 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > ConfigMaps and Pods
Type: code_block
Context before:
Here's an example ConfigMap that has some keys with single values,
and other keys where the value looks like a fragment of a configuration
format.
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-demo
data:
  # property-like keys; each key maps to a simple value
  player_initial_lives: "3"
  ui_properties_file_name: "user-interface.properties"

  # file-like keys
  game.properties: |
    enemy.types=aliens,monsters
    player.maximum-lives=5
  user-interface.properties: |
    color.good=purple
    color.bad=yellow
    allow.textmode=true
```
>>>
Context after:
There are four different ways that you can use a ConfigMap to configure
a container inside a Pod:

----- UNIT 10 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > Docker config Secrets
Type: paragraph
Context before:
When you create these types of Secrets using a manifest, the API
server checks whether the expected key does exists in the `data` field, and
it verifies if the value provided can be parsed as a valid JSON. The API
server doesn't validate if the JSON actually is a Docker config file.
UNIT TEXT:
<<<
When you do not have a Docker config file, or you want to use `kubectl`
to create a Docker registry Secret, you can do:
>>>
Context after:
```shell
kubectl create secret docker-registry secret-tiger-docker \
  --docker-username=tiger \
  --docker-password=pass113 \
  --docker-email=tiger@acme.com
```

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-case: dotfiles in a secret volume
Type: paragraph
UNIT TEXT:
<<<
You can make your data "hidden" by defining a key that begins with a dot.
This key represents a dotfile or "hidden" file. For example, when the following secret
is mounted into a volume, `secret-volume`:
>>>
Context after:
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

----- UNIT 13 -----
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

----- UNIT 14 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Policy File Format
Type: paragraph
Context before:
To enable `ABAC` mode, specify `--authorization-policy-file=SOME_FILENAME` and `--authorization-mode=ABAC` on startup.
UNIT TEXT:
<<<
The file format is [one JSON object per line](https://jsonlines.org/). There
should be no enclosing list or map, just one map per line.
>>>
Context after:
Each line is a "policy object", where each such object is a map with the following
properties:

----- UNIT 15 -----
Page: concepts/configuration/secret.md
Section: Secrets > Editing a Secret
Type: paragraph
UNIT TEXT:
<<<
An existing Secret may be edited with the following command:
>>>
Context after:
```shell
kubectl edit secrets mysecret
```

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: paragraph
Context before:
```
nginx-3ntk0 nginx-4ok8v nginx-qrm3m
```
UNIT TEXT:
<<<
Here, the selector is the same as the selector for the ReplicationController (seen in the
`kubectl describe` output), and in a different form in `replication.yaml`. The `--output=jsonpath` option
specifies an expression that just gets the name from each pod in the returned list.
>>>

----- UNIT 18 -----
Page: concepts/configuration/secret.md
Section: Secrets > Details > Restrictions
Type: paragraph
Context before:
Individual secrets are limited to 1MiB in size. This is to discourage creation
of very large secrets which would exhaust the API server and kubelet memory.
However, creation of many smaller secrets could also exhaust memory. More
comprehensive limits on memory usage due to secrets is a planned feature.
UNIT TEXT:
<<<
The kubelet only supports the use of secrets for Pods where the secrets
are obtained from the API server.
This includes any Pods created using `kubectl`, or indirectly via a replication
controller. It does not include Pods created as a result of the kubelet
`--manifest-url` flag, its `--config` flag, or its REST API (these are
not common ways to create Pods.)
>>>
Context after:
Secrets must be created before they are consumed in Pods as environment
variables unless they are marked as optional. References to secrets that do
not exist will prevent the Pod from starting.

----- UNIT 19 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Using ConfigMaps
Type: paragraph
Context before:
The most common way to use ConfigMaps is to configure settings for
containers running in a Pod in the same namespace. You can also use a
ConfigMap separately.
UNIT TEXT:
<<<
For example, you
might encounter addons
or operators that
adjust their behavior based on a ConfigMap.
>>>

----- UNIT 20 -----
Page: tasks/inject-data-application/distribute-credentials-secure.md
Section: Distribute Credentials Securely Using Secrets > Create a Pod that has access to the secret data through a Volume
Type: paragraph
UNIT TEXT:
<<<
Here is a configuration file you can use to create a Pod:
>>>
Context after:
[[codenew file="pods/inject/secret-pod.yaml"]]

----- UNIT 21 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret
Type: paragraph
Context before:
| Builtin Type | Usage |
|--------------|-------|
| `Opaque` | arbitrary user-defined data |
| `kubernetes.io/service-account-token` | service account token |
| `kubernetes.io/dockercfg` | serialized `~/.dockercfg` file |
| `kubernetes.io/dockerconfigjson` | serialized `~/.docker/config.json` file |
| `kubernetes.io/basic-auth` | credentials for basic authentication |
| `kubernetes.io/ssh-auth` | credentials for SSH authentication |
| `kubernetes.io/tls` | data for a TLS client or server |
| `bootstrap.kubernetes.io/token` | bootstrap token data |
UNIT TEXT:
<<<
You can define and use your own Secret type by assigning a non-empty string as the
`type` value for a Secret object. An empty string is treated as an `Opaque` type.
Kubernetes doesn't impose any constraints on the type name. However, if you
are using one of the builtin types, you must meet all the requirements defined
for that type.
>>>

----- UNIT 22 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pod with ssh keys
Type: paragraph
Context before:
Caution:
Think carefully before sending your own ssh keys: other users of the cluster may have access to the secret. Use a service account which you want to be accessible to all the users with whom you share the Kubernetes cluster, and can revoke this account if the users are compromised.
UNIT TEXT:
<<<
Now you can create a Pod which references the secret with the ssh key and
consumes it in a volume:
>>>
Context after:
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

----- UNIT 23 -----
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

----- UNIT 24 -----
Page: tasks/administer-cluster/encrypt-data.md
Section: Encrypting Secret Data at Rest > Verifying that data is encrypted
Type: list
Context before:
Data is encrypted when written to etcd. After restarting your `kube-apiserver`, any newly created or
updated secret should be encrypted when stored. To check, you can use the `etcdctl` command line
program to retrieve the contents of your secret.
UNIT TEXT:
<<<
1. Create a new secret called `secret1` in the `default` namespace:

   ```shell
   kubectl create secret generic secret1 -n default --from-literal=mykey=mydata
   ```

2. Using the etcdctl commandline, read that secret out of etcd:

   `ETCDCTL_API=3 etcdctl get /registry/secrets/default/secret1 [...] | hexdump -C`

   where `[...]` must be the additional arguments for connecting to the etcd server.

3. Verify the stored secret is prefixed with `k8s:enc:aescbc:v1:` which indicates the `aescbc` provider has encrypted the resulting data.

4. Verify the secret is correctly decrypted when retrieved via the API:

   ```shell
   kubectl describe secret secret1 -n default
   ```

   should match `mykey: bXlkYXRh`, mydata is encoded, check [decoding a secret](/docs/concepts/configuration/secret#decoding-a-secret) to
   completely decode the secret.
>>>

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: concepts/configuration/secret.md
Section: Secrets > Creating a Secret
Type: paragraph
UNIT TEXT:
<<<
There are several options to create a Secret:
>>>
Context after:
- [create Secret using `kubectl` command](/docs/tasks/configmap-secret/managing-secret-using-kubectl/)
- [create Secret from config file](/docs/tasks/configmap-secret/managing-secret-using-config-file/)
- [create Secret using kustomize](/docs/tasks/configmap-secret/managing-secret-using-kustomize/)

----- UNIT 27 -----
Page: concepts/configuration/configmap.md
Section: ConfigMaps > Immutable ConfigMaps
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.19" state="beta"]]
UNIT TEXT:
<<<
The Kubernetes beta feature _Immutable Secrets and ConfigMaps_ provides an option to set
individual Secrets and ConfigMaps as immutable. For clusters that extensively use ConfigMaps
(at least tens of thousands of unique ConfigMap to Pod mounts), preventing changes to their
data has the following advantages:
>>>
Context after:
- protects you from accidental (or unwanted) updates that could cause applications outages
- improves performance of your cluster by significantly reducing load on kube-apiserver, by
  closing watches for ConfigMaps marked as immutable.

----- UNIT 28 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pod with ssh keys
Type: paragraph
Context before:
```
secret "ssh-key-secret" created
```
UNIT TEXT:
<<<
You can also create a `kustomization.yaml` with a `secretGenerator` field containing ssh keys.
>>>
Context after:
Caution:
Think carefully before sending your own ssh keys: other users of the cluster may have access to the secret. Use a service account which you want to be accessible to all the users with whom you share the Kubernetes cluster, and can revoke this account if the users are compromised.

----- UNIT 29 -----
Page: tasks/configure-pod-container/configure-projected-volume-storage.md
Section: Configure a Pod to Use a Projected Volume for Storage
Type: paragraph
UNIT TEXT:
<<<
This page shows how to use a [`projected`](/docs/concepts/storage/volumes/#projected) Volume to mount
several existing volume sources into the same directory. Currently, `secret`, `configMap`, `downwardAPI`,
and `serviceAccountToken` volumes can be projected.
>>>
Context after:
Note:
`serviceAccountToken` is not a volume type.

----- UNIT 30 -----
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

----- UNIT 31 -----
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

----- UNIT 32 -----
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

----- UNIT 33 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret > TLS secrets
Type: code_block
Context before:
When creating a TLS Secret using `kubectl`, you can use the `tls` subcommand
as shown in the following example:
UNIT TEXT:
<<<
```shell
kubectl create secret tls my-tls-secret \
  --cert=path/to/cert/file \
  --key=path/to/key/file
```
>>>
Context after:
The public/private key pair must exist before hand. The public key certificate
for `--cert` must be .PEM encoded (Base64-encoded DER format), and match the
given private key for `--key`.
The private key must be in what is commonly called PEM private key format,
unencrypted. In both cases, the initial and the last lines from PEM (for
example, `--------BEGIN CERTIFICATE-----` and `-------END CERTIFICATE----` for
a cetificate) are *not* included.

----- UNIT 34 -----
Page: concepts/configuration/secret.md
Section: Secrets > Types of Secret
Type: paragraph
UNIT TEXT:
<<<
When creating a Secret, you can specify its type using the `type` field of
the [`Secret`](/docs/reference/generated/kubernetes-api/[[param "version"]]/#secret-v1-core)
resource, or certain equivalent `kubectl` command line flags (if available).
The Secret type is used to facilitate programmatic handling of the Secret data.
>>>
Context after:
Kubernetes provides several builtin types for some common usage scenarios.
These types vary in terms of the validations performed and the constraints
Kubernetes imposes on them.

----- UNIT 35 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Projection of Secret keys to specific paths
Type: list
Context before:
What will happen:
UNIT TEXT:
<<<
* `username` secret is stored under `/etc/foo/my-group/my-username` file instead of `/etc/foo/username`.
* `password` secret is not projected.
>>>
Context after:
If `.spec.volumes[].secret.items` is used, only keys specified in `items` are projected.
To consume all keys from the secret, all of them must be listed in the `items` field.
All listed keys must exist in the corresponding secret. Otherwise, the volume is not created.

----- UNIT 36 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: list
Context before:
Till now we have only accessed the nginx server from within the cluster. Before exposing the Service to the internet, you want to make sure the communication channel is secure. For this, you will need:
UNIT TEXT:
<<<
* Self signed certificates for https (unless you already have an identity certificate)
* An nginx server configured to use the certificates
* A [secret](/docs/concepts/configuration/secret/) that makes the certificates accessible to pods
>>>
Context after:
You can acquire all these from the [nginx https example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/https-nginx/). This requires having go and make tools installed. If you don't want to install those, then follow the manual steps later. In short:

----- UNIT 37 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: code_block
Context before:
You can also create a secret for test environment credentials.
UNIT TEXT:
<<<
```shell
kubectl create secret generic test-db-secret --from-literal=username=testuser --from-literal=password=iluvtests
```
>>>
Context after:
The output is similar to:

----- UNIT 38 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Should I use a configMap or a custom resource?
Type: paragraph
Context before:
* There is an existing, well-documented config file format, such as a `mysql.cnf` or `pom.xml`.
* You want to put the entire config file into one key of a configMap.
* The main use of the config file is for a program running in a Pod on your cluster to consume the file to configure itself.
* Consumers of the file prefer to consume via file in a Pod or environment variable in a pod, rather than the Kubernetes API.
* You want to perform rolling updates via Deployment, etc., when the file is updated.
UNIT TEXT:
<<<
Note:
Use a [secret](/docs/concepts/configuration/secret/) for sensitive data, which is similar to a configMap but more secure.
>>>
Context after:
Use a custom resource (CRD or Aggregated API) if most of the following apply:

----- UNIT 39 -----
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

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.