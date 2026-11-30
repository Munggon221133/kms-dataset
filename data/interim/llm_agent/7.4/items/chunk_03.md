# 7.4 check items, chunk 03 (25 items)

## Item b4dcaaf52e

### Existing text (from `tasks/manage-kubernetes-objects/kustomization.md`)

```markdown
Since 1.14, Kubectl also
supports the management of Kubernetes objects using a kustomization file.
To view Resources found in a directory containing a kustomization file, run the following command:
```

### New page

````markdown
---
title: Configure a Pod to Use a ConfigMap
content_type: task
weight: 150
card:
  name: tasks
  weight: 50
---

<!-- overview -->
ConfigMaps allow you to decouple configuration artifacts from image content to keep containerized applications portable. This page provides a series of usage examples demonstrating how to create ConfigMaps and configure Pods using data stored in ConfigMaps.



## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}



<!-- steps -->


## Create a ConfigMap
You can use either `kubectl create configmap` or a ConfigMap generator in `kustomization.yaml` to create a ConfigMap. Note that `kubectl` starts to support `kustomization.yaml` since 1.16. As of the Kubernetes v1.21 documentation, 1.16 is the minimum version that supports this; the earlier minimum version is no longer supported.

### Create a ConfigMap Using kubectl create configmap

Use the `kubectl create configmap` command to create ConfigMaps from [directories](#create-configmaps-from-directories), [files](#create-configmaps-from-files), or [literal values](#create-configmaps-from-literal-values):

```shell
kubectl create configmap <map-name> <data-source>
```

where \<map-name> is the name you want to assign to the ConfigMap and \<data-source> is the directory, file, or literal value to draw the data from.
The name of a ConfigMap object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

When you are creating a ConfigMap based on a file, the key in the \<data-source> defaults to the basename of the file, and the value defaults to the file content.

You can use [`kubectl describe`](/docs/reference/generated/kubectl/kubectl-commands/#describe) or
[`kubectl get`](/docs/reference/generated/kubectl/kubectl-commands/#get) to retrieve information
about a ConfigMap.

#### Create ConfigMaps from directories

You can use `kubectl create configmap` to create a ConfigMap from multiple files in the same directory. When you are creating a ConfigMap based on a directory, kubectl identifies files whose basename is a valid key in the directory and packages each of those files into the new ConfigMap. Any directory entries except regular files are ignored (e.g. subdirectories, symlinks, devices, pipes, etc).

For example:

```shell
# Create the local directory
mkdir -p configure-pod-container/configmap/

# Download the sample files into `configure-pod-container/configmap/` directory
wget https://kubernetes.io/examples/configmap/game.properties -O configure-pod-container/configmap/game.properties
wget https://kubernetes.io/examples/configmap/ui.properties -O configure-pod-container/configmap/ui.properties

# Create the configmap
kubectl create configmap game-config --from-file=configure-pod-container/configmap/
```

The above command packages each file, in this case, `game.properties` and `ui.properties` in the `configure-pod-container/configmap/` directory into the game-config ConfigMap. You can display details of the ConfigMap using the following command:

```shell
kubectl describe configmaps game-config
```

The output is similar to this:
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

The `game.properties` and `ui.properties` files in the `configure-pod-container/configmap/` directory are represented in the `data` section of the ConfigMap.

```shell
kubectl get configmaps game-config -o yaml
```
The output is similar to this:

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

#### Create ConfigMaps from files

You can use `kubectl create configmap` to create a ConfigMap from an individual file, or from multiple files.

For example,

```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties
```

would produce the following ConfigMap:

```shell
kubectl describe configmaps game-config-2
```

where the output is similar to this:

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

You can pass in the `--from-file` argument multiple times to create a ConfigMap from multiple data sources.

```shell
kubectl create configmap game-config-2 --from-file=configure-pod-container/configmap/game.properties --from-file=configure-pod-container/configmap/ui.properties
```

You can display details of the `game-config-2` ConfigMap using the following command:

```shell
kubectl describe configmaps game-config-2
```

The output is similar to this:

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

Use the option `--from-env-file` to create a ConfigMap from an env-file, for example:

```shell
# Env-files contain a list of environment variables.
# These syntax rules apply:
#   Each line in an env file has to be in VAR=VAL format.
#   Lines beginning with # (i.e. comments) are ignored.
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

```shell
kubectl create configmap game-config-env-file \
       --from-env-file=configure-pod-container/configmap/game-env-file.properties
```

would produce the following ConfigMap:

```shell
kubectl get configmap game-config-env-file -o yaml
```

where the output is similar to this:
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

{{< caution >}}
When passing `--from-env-file` multiple times to create a ConfigMap from multiple data sources, only the last env-file is used.
{{< /caution >}}

The behavior of passing `--from-env-file` multiple times is demonstrated by:

```shell
# Download the sample files into `configure-pod-container/configmap/` directory
wget https://kubernetes.io/examples/configmap/ui-env-file.properties -O configure-pod-container/configmap/ui-env-file.properties

# Create the configmap
kubectl create configmap config-multi-env-files \
        --from-env-file=configure-pod-container/configmap/game-env-file.properties \
        --from-env-file=configure-pod-container/configmap/ui-env-file.properties
```

would produce the following ConfigMap:

```shell
kubectl get configmap config-multi-env-files -o yaml
```

where the output is similar to this:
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

#### Define the key to use when creating a ConfigMap from a file

You can define a key other than the file name to use in the `data` section of your ConfigMap when using the `--from-file` argument:

```shell
kubectl create configmap game-config-3 --from-file=<my-key-name>=<path-to-file>
```

where `<my-key-name>` is the key you want to use in the ConfigMap and `<path-to-file>` is the location of the data source file you want the key to represent.

For example:

```shell
kubectl create configmap game-config-3 --from-file=game-special-key=configure-pod-container/configmap/game.properties
```

would produce the following ConfigMap:
```
kubectl get configmaps game-config-3 -o yaml
```

where the output is similar to this:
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

#### Create ConfigMaps from literal values

You can use `kubectl create configmap` with the `--from-literal` argument to define a literal value from the command line:

```shell
kubectl create configmap special-config --from-literal=special.how=very --from-literal=special.type=charm
```

You can pass in multiple key-value pairs. Each pair provided on the command line is represented as a separate entry in the `data` section of the ConfigMap.

```shell
kubectl get configmaps special-config -o yaml
```

The output is similar to this:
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

### Create a ConfigMap from generator
`kubectl` supports `kustomization.yaml` since 1.16.
You can also create a ConfigMap from generators and then apply it to create the object on
the Apiserver. The generators
should be specified in a `kustomization.yaml` inside a directory.

#### Generate ConfigMaps from files
For example, to generate a ConfigMap from files `configure-pod-container/configmap/game.properties`
```shell
# Create a kustomization.yaml file with ConfigMapGenerator
cat <<EOF >./kustomization.yaml
configMapGenerator:
- name: game-config-4
  files:
  - configure-pod-container/configmap/game.properties
EOF
```

Apply the kustomization directory to create the ConfigMap object.
```shell
kubectl apply -k .
configmap/game-config-4-m9dm2f92bt created
```

You can check that the ConfigMap was created like this:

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

Note that the generated ConfigMap name has a suffix appended by hashing the contents. This ensures that a
new ConfigMap is generated each time the content is modified.

#### Define the key to use when generating a ConfigMap from a file
You can define a key other than the file name to use in the ConfigMap generator.
For example, to generate a ConfigMap from files `configure-pod-container/configmap/game.properties`
with the key `game-special-key`

```shell
# Create a kustomization.yaml file with ConfigMapGenerator
cat <<EOF >./kustomization.yaml
configMapGenerator:
- name: game-config-5
  files:
  - game-special-key=configure-pod-container/configmap/game.properties
EOF
```

Apply the kustomization directory to create the ConfigMap object.
```shell
kubectl apply -k .
configmap/game-config-5-m67dt67794 created
```

#### Generate ConfigMaps from Literals
To generate a ConfigMap from literals `special.type=charm` and `special.how=very`,
you can specify the ConfigMap generator in `kustomization.yaml` as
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
Apply the kustomization directory to create the ConfigMap object.
```shell
kubectl apply -k .
configmap/special-config-2-c92b5mmcf2 created
```

## Define container environment variables using ConfigMap data

### Define a container environment variable with data from a single ConfigMap

1.  Define an environment variable as a key-value pair in a ConfigMap:

    ```shell
    kubectl create configmap special-config --from-literal=special.how=very
    ```

2.  Assign the `special.how` value defined in the ConfigMap to the `SPECIAL_LEVEL_KEY` environment variable in the Pod specification.

   {{< codenew file="pods/pod-single-configmap-env-variable.yaml" >}}

   Create the Pod:

 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-single-configmap-env-variable.yaml
 ```

   Now, the Pod's output includes environment variable `SPECIAL_LEVEL_KEY=very`.

### Define container environment variables with data from multiple ConfigMaps

 * As with the previous example, create the ConfigMaps first.

   {{< codenew file="configmap/configmaps.yaml" >}}

   Create the ConfigMap:

 ```shell
 kubectl create -f https://kubernetes.io/examples/configmap/configmaps.yaml
 ```

* Define the environment variables in the Pod specification.

  {{< codenew file="pods/pod-multiple-configmap-env-variable.yaml" >}}

  Create the Pod:

 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-multiple-configmap-env-variable.yaml
 ```

  Now, the Pod's output includes environment variables `SPECIAL_LEVEL_KEY=very` and `LOG_LEVEL=INFO`.

## Configure all key-value pairs in a ConfigMap as container environment variables

{{< note >}}
This functionality is available in Kubernetes v1.6 and later.
{{< /note >}}

* Create a ConfigMap containing multiple key-value pairs.

  {{< codenew file="configmap/configmap-multikeys.yaml" >}}

  Create the ConfigMap:

 ```shell
 kubectl create -f https://kubernetes.io/examples/configmap/configmap-multikeys.yaml
 ```

* Use `envFrom` to define all of the ConfigMap's data as container environment variables. The key from the ConfigMap becomes the environment variable name in the Pod.

 {{< codenew file="pods/pod-configmap-envFrom.yaml" >}}

 Create the Pod:

 ```shell
 kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-envFrom.yaml
 ```

 Now, the Pod's output includes environment variables `SPECIAL_LEVEL=very` and `SPECIAL_TYPE=charm`.


## Use ConfigMap-defined environment variables in Pod commands

You can use ConfigMap-defined environment variables in the `command` and `args` of a container using the `$(VAR_NAME)` Kubernetes substitution syntax.

For example, the following Pod specification

{{< codenew file="pods/pod-configmap-env-var-valueFrom.yaml" >}}

created by running

```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-env-var-valueFrom.yaml
```

produces the following output in the `test-container` container:

```shell
very charm
```

## Add ConfigMap data to a Volume

As explained in [Create ConfigMaps from files](#create-configmaps-from-files), when you create a ConfigMap using ``--from-file``, the filename becomes a key stored in the `data` section of the ConfigMap. The file contents become the key's value.

The examples in this section refer to a ConfigMap named special-config, shown below.

{{< codenew file="configmap/configmap-multikeys.yaml" >}}

Create the ConfigMap:

```shell
kubectl create -f https://kubernetes.io/examples/configmap/configmap-multikeys.yaml
```

### Populate a Volume with data stored in a ConfigMap

Add the ConfigMap name under the `volumes` section of the Pod specification.
This adds the ConfigMap data to the directory specified as `volumeMounts.mountPath` (in this case, `/etc/config`).
The `command` section lists directory files with names that match the keys in ConfigMap.

{{< codenew file="pods/pod-configmap-volume.yaml" >}}

Create the Pod:

```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume.yaml
```

When the pod runs, the command `ls /etc/config/` produces the output below:

```shell
SPECIAL_LEVEL
SPECIAL_TYPE
```

{{< caution >}}
If there are some files in the `/etc/config/` directory, they will be deleted.
{{< /caution >}}

{{< note >}}
Text data is exposed as files using the UTF-8 character encoding. To use some other character encoding, use binaryData.
{{< /note >}}

### Add ConfigMap data to a specific path in the Volume

Use the `path` field to specify the desired file path for specific ConfigMap items.
In this case, the `SPECIAL_LEVEL` item will be mounted in the `config-volume` volume at `/etc/config/keys`.

{{< codenew file="pods/pod-configmap-volume-specific-key.yaml" >}}

Create the Pod:

```shell
kubectl create -f https://kubernetes.io/examples/pods/pod-configmap-volume-specific-key.yaml
```

When the pod runs, the command `cat /etc/config/keys` produces the output below:

```shell
very
```

{{< caution >}}
Like before, all previous files in the `/etc/config/` directory will be deleted.
{{< /caution >}}

### Project keys to specific paths and file permissions

You can project keys to specific paths and specific permissions on a per-file
basis. The [Secrets](/docs/concepts/configuration/secret/#using-secrets-as-files-from-a-pod) user guide explains the syntax.

### Mounted ConfigMaps are updated automatically

When a ConfigMap already being consumed in a volume is updated, projected keys are eventually updated as well. Kubelet is checking whether the mounted ConfigMap is fresh on every periodic sync. However, it is using its local ttl-based cache for getting the current value of the ConfigMap. As a result, the total delay from the moment when the ConfigMap is updated to the moment when new keys are projected to the pod can be as long as kubelet sync period (1 minute by default) + ttl of ConfigMaps cache (1 minute by default) in kubelet. You can trigger an immediate refresh by updating one of the pod's annotations.

{{< note >}}
A container using a ConfigMap as a [subPath](/docs/concepts/storage/volumes/#using-subpath) volume will not receive ConfigMap updates.
{{< /note >}}



<!-- discussion -->

## Understanding ConfigMaps and Pods

The ConfigMap API resource stores configuration data as key-value pairs. The data can be consumed in pods or provide the configurations for system components such as controllers. ConfigMap is similar to [Secrets](/docs/concepts/configuration/secret/), but provides a means of working with strings that don't contain sensitive information. Users and system components alike can store configuration data in ConfigMap.

{{< note >}}
ConfigMaps should reference properties files, not replace them. Think of the ConfigMap as representing something similar to the Linux `/etc` directory and its contents. For example, if you create a [Kubernetes Volume](/docs/concepts/storage/volumes/) from a ConfigMap, each data item in the ConfigMap is represented by an individual file in the volume.
{{< /note >}}

The ConfigMap's `data` field contains the configuration data. As shown in the example below, this can be simple -- like individual properties defined using `--from-literal` -- or complex -- like configuration files or JSON blobs defined using `--from-file`.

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

### Restrictions

- You must create a ConfigMap before referencing it in a Pod specification (unless you mark the ConfigMap as "optional"). If you reference a ConfigMap that doesn't exist, the Pod won't start. Likewise, references to keys that don't exist in the ConfigMap will prevent the pod from starting.

- If you use `envFrom` to define environment variables from ConfigMaps, keys that are considered invalid will be skipped. The pod will be allowed to start, but the invalid names will be recorded in the event log (`InvalidVariableNames`). The log message lists each skipped key. For example:

   ```shell
   kubectl get events
   ```

   The output is similar to this:
   ```
   LASTSEEN FIRSTSEEN COUNT NAME          KIND  SUBOBJECT  TYPE      REASON                            SOURCE                MESSAGE
   0s       0s        1     dapi-test-pod Pod              Warning   InvalidEnvironmentVariableNames   {kubelet, 127.0.0.1}  Keys [1badkey, 2alsobad] from the EnvFrom configMap default/myconfig were skipped since they are considered invalid environment variable names.
   ```

- ConfigMaps reside in a specific {{< glossary_tooltip term_id="namespace" >}}. A ConfigMap can only be referenced by pods residing in the same namespace.

- You can't use ConfigMaps for {{< glossary_tooltip text="static pods" term_id="static-pod" >}}, because the Kubelet does not support this.



## {{% heading "whatsnext" %}}

* Follow a real world example of [Configuring Redis using a ConfigMap](/docs/tutorials/configuration/configure-redis-using-configmap/).



````

## Item 2f59d8fce0

### Existing text (from `tasks/debug-application-cluster/debug-application.md`)

```markdown
If a Pod is stuck in `Pending` it means that it can not be scheduled onto a node. Generally this is because
there are insufficient resources of one type or another that prevent scheduling. Look at the output of the
`kubectl describe ...` command above. There should be messages from the scheduler about why it can not schedule
your pod. Reasons include:
```

### New page

````markdown
---
reviewers:
- bprashanth
title: Debug Pods and ReplicationControllers
content_type: task
---

<!-- overview -->

This page shows how to debug Pods and ReplicationControllers.

## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

* You should be familiar with the basics of
  {{< glossary_tooltip text="Pods" term_id="pod" >}} and with 
  Pods' [lifecycles](/docs/concepts/workloads/pods/pod-lifecycle/).

<!-- steps -->

## Debugging Pods

The first step in debugging a pod is taking a look at it. Check the current
state of the pod and recent events with the following command:

```shell
kubectl describe pods ${POD_NAME}
```

Look at the state of the containers in the pod. Are they all `Running`?  Have
there been recent restarts?

Continue debugging depending on the state of the pods.

### My pod stays pending

Starting with Kubernetes v1.21, a pod that the scheduler cannot place is reported
in the `Unschedulable` phase instead of `Pending`; `Pending` is no longer used for
this case. If a pod is stuck in `Unschedulable` it means that it can not be scheduled onto a
node. Generally this is because there are insufficient resources of one type or
another that prevent scheduling. Look at the output of the `kubectl describe
...` command above. There should be messages from the scheduler about why it
can not schedule your pod. Reasons include:

#### Insufficient resources

You may have exhausted the supply of CPU or Memory in your cluster. In this
case you can try several things:

* Add more nodes to the cluster.

* [Terminate unneeded pods](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
  to make room for pending pods.

* Check that the pod is not larger than your nodes. For example, if all
  nodes have a capacity of `cpu:1`, then a pod with a request of `cpu: 1.1`
  will never be scheduled.

    You can check node capacities with the `kubectl get nodes -o <format>`
    command. Here are some example command lines that extract just the necessary
    information:

    ```shell
    kubectl get nodes -o yaml | egrep '\sname:|cpu:|memory:'
    kubectl get nodes -o json | jq '.items[] | {name: .metadata.name, cap: .status.capacity}'
    ```

  The [resource quota](/docs/concepts/policy/resource-quotas/)
  feature can be configured to limit the total amount of
  resources that can be consumed. If used in conjunction with namespaces, it can
  prevent one team from hogging all the resources.

#### Using hostPort

When you bind a pod to a `hostPort` there are a limited number of places that
the pod can be scheduled. In most cases, `hostPort` is unnecessary; try using a
service object to expose your pod. If you do require `hostPort` then you can
only schedule as many pods as there are nodes in your container cluster.

### My pod stays waiting

If a pod is stuck in the `Waiting` state, then it has been scheduled to a
worker node, but it can't run on that machine. Again, the information from
`kubectl describe ...` should be informative. The most common cause of
`Waiting` pods is a failure to pull the image. There are three things to check:

* Make sure that you have the name of the image correct.
* Have you pushed the image to the repository?
* Run a manual `docker pull <image>` on your machine to see if the image can be
  pulled.

### My pod is crashing or otherwise unhealthy

Once your pod has been scheduled, the methods described in [Debug Running Pods](
/docs/tasks/debug-application-cluster/debug-running-pod/) are available for debugging.


## Debugging ReplicationControllers

ReplicationControllers are fairly straightforward. They can either create pods
or they can't. If they can't create pods, then please refer to the
[instructions above](#debugging-pods) to debug your pods.

You can also use `kubectl describe rc ${CONTROLLER_NAME}` to inspect events
related to the replication controller.



````

## Item 3fa3bceae0

### Existing text (from `concepts/storage/volume-snapshot-classes.md`)

```markdown
If the deletionPolicy is `Delete`, then the underlying storage snapshot will be deleted along with the VolumeSnapshotContent object. If the deletionPolicy is `Retain`, then both the underlying snapshot and VolumeSnapshotContent remain.
```

### New page

````markdown
---
title: Snapshot Lifecycle and Cleanup
content_type: concept
weight: 44
---

<!-- overview -->

This page describes the life of a volume snapshot from creation to removal, and what
happens to the storage behind it when the snapshot object is deleted. It is intended for
administrators who operate CSI drivers that support snapshots.

<!-- body -->

## Objects involved

Three API objects take part in the lifecycle of a snapshot:

- **VolumeSnapshotClass**, a cluster-scoped object that names the driver and sets the
  policy for deletion.
- **VolumeSnapshot**, a namespaced request for a snapshot of a PersistentVolumeClaim.
- **VolumeSnapshotContent**, a cluster-scoped object that represents the snapshot in the
  storage system.

A snapshot controller and a sidecar container of the CSI driver cooperate: the controller
watches VolumeSnapshot objects, and the sidecar calls the storage system.

## Creating a snapshot

You request a snapshot with a manifest like this one:

```yaml
apiVersion: snapshot.storage.k8s.io/v1beta1
kind: VolumeSnapshot
metadata:
  name: db-snapshot
  namespace: databases
spec:
  volumeSnapshotClassName: fast-snapshots
  source:
    persistentVolumeClaimName: db-data
```

The controller creates a VolumeSnapshotContent, the driver takes the snapshot, and the
VolumeSnapshot reports `readyToUse: true` when the snapshot can be restored.

## Deleting a snapshot

When you delete a VolumeSnapshot, the controller looks at the `deletionPolicy` of the
bound VolumeSnapshotContent. The field takes one of two values in the API of this
release series, `Archive` or `Delete`. The field is mandatory.

If the deletionPolicy is `Delete`, the snapshot in the storage system is removed together
with the VolumeSnapshotContent object. If the deletionPolicy is `Archive`, both the
snapshot in the storage system and the VolumeSnapshotContent remain in place after the
VolumeSnapshot is gone.

Choose the policy per class. A class for temporary test snapshots usually uses `Delete`,
while a class for backups that must outlive their namespace usually uses `Archive`.

## Finalizers

The controller places finalizers on the objects to protect them while they are in use:

- A VolumeSnapshot that is used as the source of a restore carries a finalizer, so it
  is not removed while a PersistentVolumeClaim is being created from it.
- A VolumeSnapshotContent that is bound to a VolumeSnapshot carries a finalizer that
  the controller removes after it has handled the deletion policy.

If an object stays in the `Terminating` state, check for finalizers:

```shell
kubectl get volumesnapshot db-snapshot -n databases -o jsonpath='{.metadata.finalizers}'
```

A stuck object usually means that the snapshot controller or the driver is not running.
Restore the component before you remove finalizers by hand, because manual removal can
leave storage behind.

## Monitoring usage

Snapshots take space in the storage system, and the amount depends on how much data of the
volume has differs from the state at the time of the snapshot. Track these numbers on the storage side.
In the cluster you can count the snapshots per namespace:

```shell
kubectl get volumesnapshots --all-namespaces --no-headers | awk '{print $1}' | sort | uniq -c
```

## Access control

Allow application teams to create and delete VolumeSnapshot objects in their own
namespaces, and keep VolumeSnapshotClass and VolumeSnapshotContent under the control
of administrators. This split prevents users from creating a class with a weaker
deletion policy than your organization allows.

## Troubleshooting

- If a snapshot never becomes ready, describe the VolumeSnapshot and the content, and
  read the events and the `error` field in the status.
- If a restore fails, check that the claim requests at least the size of the original
  volume and that the storage class uses the same driver as the snapshot.
- If snapshots appear to be missing from the storage system after a delete, check the
  policy of the class that created them.

## {{% heading "whatsnext" %}}

* Read about [volume snapshots](/docs/concepts/storage/volume-snapshots/).
* Read about [volume snapshot classes](/docs/concepts/storage/volume-snapshot-classes/).
* Read about [persistent volumes](/docs/concepts/storage/persistent-volumes/).

````

## Item 1cf4c05335

### Existing text (from `setup/production-environment/tools/kubeadm/install-kubeadm.md`)

```markdown
Please mind, that you **only** have to do that if the cgroup driver of your CRI
is not `cgroupfs`, because that is the default value in the kubelet already.
```

### New page

````markdown
---
title: Inspecting the Node cgroup Hierarchy
content_type: task
weight: 40
---

<!-- overview -->

This page shows how to inspect the control group (cgroup) hierarchy on a node,
how to check which cgroup driver the `kubelet` and the container runtime are
using, and how to diagnose the most common mismatches.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need shell access to the node you want to inspect, with permission to read
files below `/sys/fs/cgroup`.

## Identify the cgroup version of the node

Linux nodes expose either the legacy (v1) or the unified (v2) cgroup
filesystem. Check which one is mounted:

```shell
stat -fc %T /sys/fs/cgroup/
```

* `tmpfs` means the node uses cgroup v1, with one mount per controller.
* `cgroup2fs` means the node uses the unified cgroup v2 hierarchy.

Record the answer. The directory layout you will see in the following sections
depends on it.

## Check the driver configured for the kubelet

The `kubelet` reads its cgroup driver from the `--cgroup-driver` flag or from
the `cgroupDriver` field of its configuration file. To find the effective
value on a node that uses a configuration file, run:

```shell
ps -o args= -C kubelet | tr ' ' '\n' | grep -E '^--(config|cgroup-driver)'
```

If the output shows `--config=<path>`, inspect that file:

```shell
grep -i cgroupDriver /var/lib/kubelet/config.yaml
```

When neither the flag nor the field is set, the `kubelet` uses its default
driver, which is `cgroupfs`.

## Check the driver used by the container runtime

The container runtime has its own cgroup driver setting. The `kubelet` and the
runtime must agree. For a Docker based node you can query the runtime
directly:

```shell
docker info --format '{{.CgroupDriver}}'
```

For other runtimes, look at the runtime configuration file and find the
setting that corresponds to the cgroup driver.

## Look at the pod slices or directories

After you know the driver, look at how the `kubelet` lays out pod cgroups.
With QoS classes enabled, Pods are grouped by QoS class below a top level
`kubepods` group:

```shell
ls /sys/fs/cgroup/memory/kubepods/
```

You should see directories for the `burstable` and `besteffort` classes.
Guaranteed Pods appear directly below `kubepods`, each in a directory named
after the Pod UID.

To see the full tree in a readable form on a systemd based node, use:

```shell
systemd-cgls --no-pager | head -n 40
```

## Diagnose a driver mismatch

A mismatch between the `kubelet` and the container runtime usually shows up as
one of the following symptoms:

* Pods stay in `ContainerCreating` and the `kubelet` log contains messages
  about failing to create a cgroup sandbox.
* The node reports a lower amount of allocatable resources than you expect.
* Pods start, but `kubectl top node` and the cgroup filesystem disagree about
  memory use.

To confirm, compare the two values you collected above. If they differ,
align them by changing the setting in the container runtime configuration or
in the `kubelet` configuration, then restart both services:

```shell
sudo systemctl restart containerd
sudo systemctl restart kubelet
```

{{< note >}}
Drain the node before you change the cgroup driver of a running node. Existing
Pods keep the cgroup paths that were created for them under the old driver, and
the safest way to move them is to recreate them.
{{< /note >}}

## Verify the result

After the restart, create a short lived Pod on the node and confirm that its
cgroup directory appears in the expected place:

```shell
kubectl run cgroup-check --image=busybox --restart=Never \
  --overrides='{"spec":{"nodeName":"<node-name>"}}' -- sleep 300
kubectl get pod cgroup-check -o jsonpath='{.metadata.uid}'
```

Search the cgroup tree for the printed UID. When the directory exists, the
`kubelet` and the container runtime agree on where Pod cgroups live. Delete the
test Pod when you are finished:

```shell
kubectl delete pod cgroup-check
```

## Keep a record

Add the observed cgroup version and driver to your node inventory. When you
build node images, validate both values as part of the image tests, so that
a mismatch is found before the node joins the cluster.

## {{% heading "whatsnext" %}}

* Read about reserving compute resources for system daemons.
* Learn how to configure a `kubelet` with a configuration file.
* Learn how to debug a node that stays `NotReady`.

````

## Item 51fbef9611

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

````markdown
---
title: Customizing DNS addons with kubeadm
content_type: concept
weight: 95
---

<!-- overview -->
Every cluster created with kubeadm runs a cluster DNS addon so that Pods can resolve Service names.
This page describes the options kubeadm gives you to tune that addon, and how to verify the result.
It complements the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon) reference.

<!-- body -->

## DNS settings in ClusterConfiguration

The DNS addon is configured through the `dns` field of the `ClusterConfiguration` object.
Besides the addon `type`, the field accepts image settings that are useful when you operate
in an environment without direct access to the default image registry:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: CoreDNS
  imageRepository: registry.example.com/mirror/coredns
  imageTag: 1.7.0
```

* `imageRepository` overrides the repository that the DNS image is pulled from. It applies only
  to the DNS addon, so the control plane images keep using the top-level `imageRepository`.
* `imageTag` pins the DNS image to a specific tag. Use it when your mirror carries a tag that
  differs from the one kubeadm would choose for your Kubernetes version.

Pass the file to kubeadm with `--config`:

```bash
kubeadm init --config=cluster.yaml
```

## Applying the addon separately

You do not have to install the DNS addon as part of a full `kubeadm init` run. The phase command
lets you apply or re-apply the addon on its own:

```bash
kubeadm init phase addon coredns --config=cluster.yaml
```

This is helpful when you want to stage a cluster bootstrap in several steps, or when you want to
repeat only the addon step after correcting the configuration file. The command is idempotent for the
objects it manages, so running it again reconciles the Deployment and the ConfigMap rather than
creating duplicates.

## Choosing the number of replicas

kubeadm creates the DNS Deployment with two replicas. On a single-node cluster, both replicas are
scheduled on the same node. If you need a different count, scale the Deployment after the cluster
is up:

```bash
kubectl --namespace=kube-system scale deployment coredns --replicas=3
```

Be aware that a later run of the addon phase can reset the replica count to the value kubeadm manages,
so record any manual scaling in your cluster runbook.

## Customizing the Corefile

The DNS server configuration lives in a ConfigMap in the `kube-system` namespace. To add a stub domain
or an upstream resolver, edit that ConfigMap:

```bash
kubectl --namespace=kube-system edit configmap coredns
```

For example, forwarding queries for an internal domain to a dedicated resolver requires an additional
server block in the `Corefile` key. The DNS pods reload the file automatically after a short delay,
so a restart is normally not required.

## Verifying the addon

After the addon is installed, check that the Pods are running and that name resolution works:

```bash
kubectl --namespace=kube-system get pods -l k8s-app=kube-dns
kubectl run dns-check --image=busybox:1.28 --restart=Never --rm -it -- nslookup kubernetes.default
```

The label `k8s-app=kube-dns` is used by both supported addon types for the DNS Pods, which is why
the label selector above does not change when you switch between them. If the lookup fails, inspect
the Pod logs and the `Corefile` for syntax errors.

## Notes on the kube-dns addon type

You can still select `kube-dns` as the addon type, as described in the
[init phase reference](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon).
Kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release, so
prefer CoreDNS for fresh clusters. The image settings described above apply to either type, but the
Corefile customization applies only to CoreDNS, because kube-dns is configured through a different
ConfigMap format.

## {{% heading "whatsnext" %}}

* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) for the full list of phases
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control-plane node
* [Customizing DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/) for DNS tuning in a running cluster

````

## Item 7e502432a3

### Existing text (from `reference/access-authn-authz/certificate-signing-requests.md`)

```markdown
* Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
* Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/approval`
* Verbs: `approve`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
```

### New page

````markdown
---
title: Delegating Certificate Management With RBAC
content_type: concept
weight: 55
---

<!-- overview -->

This page describes how to split the work around `CertificateSigningRequest` objects between
several roles, so that the person who requests a certificate, the person who reviews it and the
component that signs it each hold only the permissions they need.

<!-- body -->

## The three duties

Handling a certificate request involves three separate duties:

* **Requesting**: creating the `CertificateSigningRequest` and reading back the issued certificate.
* **Approving**: reviewing the request and recording a decision on it.
* **Signing**: producing the certificate and writing it to the status of the request.

Kubernetes RBAC lets you give each duty to a different subject. Keeping them apart means that no single
account can ask for a certificate, approve its own request and sign it.

## Permissions for requesters

A requester needs to create requests and read them back:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-requester
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["create", "get", "list", "watch"]
```

Requesters do not need any permission on the `signers` resource.

## Permissions for approvers

An approver reads requests, writes to the `approval` subresource, and needs permission on the signer
that the request names. Approving certificate requests requires permission for the `approve` verb on
the `signers` resource in the `certificates.k8s.io` group.

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-approver
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests/approval"]
  verbs: ["update"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/my-signer"]
  verbs: ["approve"]
```

## Limiting an approver to one signer

The `resourceNames` field narrows the permission to a particular signer. Use it to let a team approve
requests for their own signer and no other. A wildcard form such as `example.com/*` covers every signer
under one domain.

Without a matching `resourceNames` entry, the API server rejects the decision even if the approver may
write to the `approval` subresource. This check is separate from the check on the subresource, so both
must pass.

## Permissions for signers

A signing controller reads requests and writes the issued certificate to the `status` subresource:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-signer
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests/status"]
  verbs: ["update"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/my-signer"]
  verbs: ["sign"]
```

## Binding the roles

Bind each role to the subject that performs the duty. For example:

```shell
kubectl create clusterrolebinding ops-csr-approver --clusterrole=csr-approver --group=cert-reviewers
```

Use a group rather than individual accounts when several people share the duty. The group membership
is then managed by your identity provider.

## Checking what a subject may do

Before you rely on a binding, test it with `kubectl auth can-i`:

```shell
kubectl auth can-i approve signers.certificates.k8s.io/example.com/my-signer --as=reviewer-1 --as-group=cert-reviewers
```

The command prints `yes` or `no`. Run it for each duty to confirm that the roles are separated as you
intended.

## Audit trail

Decisions on requests are recorded as conditions in the status of the object, with the user who made
the decision. If you enable [auditing](/docs/tasks/debug-application-cluster/audit/), the API server also logs
each call to the `approval` subresource. Together they give you a record of who reviewed which request.

## {{% heading "whatsnext" %}}

* Read about [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
* Read about [using RBAC authorization](/docs/reference/access-authn-authz/rbac/)
* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/)

````

## Item 27bd33533f

### Existing text (from `tasks/administer-cluster/dns-debugging-resolution.md`)

```markdown
Note:
The service name is `kube-dns` for both CoreDNS and kube-dns deployments.
```

### New page

````markdown
---
reviewers:
- bowei
- zihongz
title: Customizing DNS Service
content_type: task
min-kubernetes-server-version: v1.12
---

<!-- overview -->
This page explains how to configure your DNS
{{< glossary_tooltip text="Pod(s)" term_id="pod" >}} and customize the
DNS resolution process in your cluster.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

Your cluster must be running the CoreDNS add-on.
[Migrating to CoreDNS](/docs/tasks/administer-cluster/coredns/#migrating-to-coredns)
explains how to use `kubeadm` to migrate from `kube-dns`.

{{% version-check %}}

<!-- steps -->

## Introduction

DNS is a built-in Kubernetes service launched automatically
using the _addon manager_
[cluster add-on](http://releases.k8s.io/{{< param "githubbranch" >}}/cluster/addons/README.md).

As of Kubernetes v1.12, CoreDNS is the recommended DNS Server, replacing kube-dns. If your cluster
originally used kube-dns, you may still have `kube-dns` deployed rather than CoreDNS.

{{< note >}}
Starting with Kubernetes v1.21, both the CoreDNS and kube-dns Service are named `coredns` in the `metadata.name` field; the name `kube-dns` is no longer used for the Service.  
This is so that the Service name matches the DNS provider that is recommended. Workloads that relied on the earlier `kube-dns` Service name to resolve addresses internal to the cluster must use the `coredns` name instead. Using a Service named `coredns` gives one common name for the DNS provider running in the cluster.
{{< /note >}}

If you are running CoreDNS as a Deployment, it will typically be exposed as a Kubernetes Service with a static IP address.
The kubelet passes DNS resolver information to each container with the `--cluster-dns=<dns-service-ip>` flag.

DNS names also need domains. You configure the local domain in the kubelet
with the flag `--cluster-domain=<default-local-domain>`.

The DNS server supports forward lookups (A and AAAA records), port lookups (SRV records), reverse IP address lookups (PTR records),
and more. For more information, see [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).

If a Pod's `dnsPolicy` is set to `default`, it inherits the name resolution
configuration from the node that the Pod runs on. The Pod's DNS resolution
should behave the same as the node.
But see [Known issues](/docs/tasks/administer-cluster/dns-debugging-resolution/#known-issues).

If you don't want this, or if you want a different DNS config for pods, you can
use the kubelet's `--resolv-conf` flag.  Set this flag to "" to prevent Pods from
inheriting DNS. Set it to a valid file path to specify a file other than
`/etc/resolv.conf` for DNS inheritance.

## CoreDNS

CoreDNS is a general-purpose authoritative DNS server that can serve as cluster DNS, complying with the [dns specifications](https://github.com/kubernetes/dns/blob/master/docs/specification.md).

### CoreDNS ConfigMap options

CoreDNS is a DNS server that is modular and pluggable, and each plugin adds new functionality to CoreDNS.
This can be configured by maintaining a [Corefile](https://coredns.io/2017/07/23/corefile-explained/), which is the CoreDNS
configuration file. As a cluster administrator, you can modify the
{{< glossary_tooltip text="ConfigMap" term_id="configmap" >}} for the CoreDNS Corefile to change how DNS service discovery
behaves for that cluster.

In Kubernetes, CoreDNS is installed with the following default Corefile configuration:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system
data:
  Corefile: |
    .:53 {
        errors
        health {
            lameduck 5s
        }
        ready
        kubernetes cluster.local in-addr.arpa ip6.arpa {
            pods insecure
            fallthrough in-addr.arpa ip6.arpa
            ttl 30
        }
        prometheus :9153
        forward . /etc/resolv.conf
        cache 30
        loop
        reload
        loadbalance
    }
```

The Corefile configuration includes the following [plugins](https://coredns.io/plugins/) of CoreDNS:

* [errors](https://coredns.io/plugins/errors/): Errors are logged to stdout.
* [health](https://coredns.io/plugins/health/): Health of CoreDNS is reported to `http://localhost:8080/health`. In this extended syntax `lameduck` will make the process unhealthy then wait for 5 seconds before the process is shut down.
* [ready](https://coredns.io/plugins/ready/): An HTTP endpoint on port 8181 will return 200 OK, when all plugins that are able to signal readiness have done so.
* [kubernetes](https://coredns.io/plugins/kubernetes/): CoreDNS will reply to DNS queries based on IP of the services and pods of Kubernetes. You can find [more details](https://coredns.io/plugins/kubernetes/) about that plugin on the CoreDNS website. `ttl` allows you to set a custom TTL for responses. The default is 5 seconds. The minimum TTL allowed is 0 seconds, and the maximum is capped at 3600 seconds. Setting TTL to 0 will prevent records from being cached.  
  The `pods insecure` option is provided for backward compatibility with _kube-dns_. You can use the `pods verified` option, which returns an A record only if there exists a pod in same namespace with matching IP. The `pods disabled` option can be used if you don't use pod records.
* [prometheus](https://coredns.io/plugins/metrics/): Metrics of CoreDNS are available at `http://localhost:9153/metrics` in [Prometheus](https://prometheus.io/) format (also known as OpenMetrics).
* [forward](https://coredns.io/plugins/forward/): Any queries that are not within the cluster domain of Kubernetes will be forwarded to predefined resolvers (/etc/resolv.conf).
* [cache](https://coredns.io/plugins/cache/): This enables a frontend cache.
* [loop](https://coredns.io/plugins/loop/): Detects simple forwarding loops and halts the CoreDNS process if a loop is found.
* [reload](https://coredns.io/plugins/reload): Allows automatic reload of a changed Corefile. After you edit the ConfigMap configuration, allow two minutes for your changes to take effect.
* [loadbalance](https://coredns.io/plugins/loadbalance): This is a round-robin DNS loadbalancer that randomizes the order of A, AAAA, and MX records in the answer.

You can modify the default CoreDNS behavior by modifying the ConfigMap.

### Configuration of Stub-domain and upstream nameserver using CoreDNS

CoreDNS has the ability to configure stubdomains and upstream nameservers using the [forward plugin](https://coredns.io/plugins/forward/).

#### Example
If a cluster operator has a [Consul](https://www.consul.io/) domain server located at 10.150.0.1, and all Consul names have the suffix .consul.local. To configure it in CoreDNS, the cluster administrator creates the following stanza in the CoreDNS ConfigMap.

```
consul.local:53 {
        errors
        cache 30
        forward . 10.150.0.1
    }
```

To explicitly force all non-cluster DNS lookups to go through a specific nameserver at 172.16.0.1, point the `forward` to the nameserver instead of `/etc/resolv.conf`

```
forward .  172.16.0.1
```

The final ConfigMap along with the default `Corefile` configuration looks like:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system
data:
  Corefile: |
    .:53 {
        errors
        health
        kubernetes cluster.local in-addr.arpa ip6.arpa {
           pods insecure
           fallthrough in-addr.arpa ip6.arpa
        }
        prometheus :9153
        forward . 172.16.0.1
        cache 30
        loop
        reload
        loadbalance
    }
    consul.local:53 {
        errors
        cache 30
        forward . 10.150.0.1
    }
```

The `kubeadm` tool supports automatic translation from the kube-dns ConfigMap
to the equivalent CoreDNS ConfigMap.

{{< note >}}
While kube-dns accepts an FQDN for stubdomain and nameserver (eg: ns.foo.com), CoreDNS does not support this feature.
During translation, all FQDN nameservers will be omitted from the CoreDNS config.
{{< /note >}}

## CoreDNS configuration equivalent to kube-dns

CoreDNS supports the features of kube-dns and more.
A ConfigMap created for kube-dns to support `StubDomains`and `upstreamNameservers` translates to the `forward` plugin in CoreDNS.
Similarly, the `Federations` plugin in kube-dns translates to the `federation` plugin in CoreDNS.

### Example

This example ConfigMap for kube-dns specifies federations, stubdomains and upstreamnameservers:

```yaml
apiVersion: v1
data:
  federations: |
    {"foo" : "foo.feddomain.com"}
  stubDomains: |
    {"abc.com" : ["1.2.3.4"], "my.cluster.local" : ["2.3.4.5"]}
  upstreamNameservers: |
    ["8.8.8.8", "8.8.4.4"]
kind: ConfigMap
```

The equivalent configuration in CoreDNS creates a Corefile:

* For federations:
```
federation cluster.local {
    foo foo.feddomain.com
}
```

* For stubDomains:
```yaml
abc.com:53 {
    errors
    cache 30
    forward . 1.2.3.4
}
my.cluster.local:53 {
    errors
    cache 30
    forward . 2.3.4.5
}
```

The complete Corefile with the default plugins:

```
.:53 {
    errors
    health
    kubernetes cluster.local in-addr.arpa ip6.arpa {
        pods insecure
        fallthrough in-addr.arpa ip6.arpa
    }
    federation cluster.local {
        foo foo.feddomain.com
    }
    prometheus :9153
    forward . 8.8.8.8 8.8.4.4
    cache 30
}
abc.com:53 {
    errors
    cache 30
    forward . 1.2.3.4
}
my.cluster.local:53 {
    errors
    cache 30
    forward . 2.3.4.5
}
```

## Migration to CoreDNS

To migrate from kube-dns to CoreDNS, a detailed
[blog article](https://coredns.io/2018/05/21/migration-from-kube-dns-to-coredns/)
is available to help users adapt CoreDNS in place of kube-dns.

You can also migrate using the offical CoreDNS
[deploy script](https://github.com/coredns/deployment/blob/master/kubernetes/deploy.sh).


## {{% heading "whatsnext" %}}

- Read [Debugging DNS Resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/)

````

## Item 5cbc1523b1

### Existing text (from `tasks/debug-application-cluster/debug-pod-replication-controller.md`)

```markdown
If a pod is stuck in `Pending` it means that it can not be scheduled onto a
node. Generally this is because there are insufficient resources of one type or
another that prevent scheduling. Look at the output of the `kubectl describe
...` command above. There should be messages from the scheduler about why it
can not schedule your pod. Reasons include:
```

### New page

````markdown
---
title: Troubleshoot Pods That Do Not Start
content_type: task
weight: 30
---

<!-- overview -->

This page gives a short decision guide for Pods that do not reach the
`Running` state. It lists the states you are most likely to meet and the
first command to run for each one.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Find the state of the Pod

Start by listing the Pods in the namespace:

```shell
kubectl get pods
```

The `STATUS` column shows what the Pod is doing. For more detail, ask for
the full object:

```shell
kubectl get pod my-pod -o yaml
```

## Pods the scheduler cannot place

If a Pod is stuck in `Unschedulable` it means that it can not be scheduled onto a
node. The scheduler records the reason in an Event on the Pod, so read the
Events first:

```shell
kubectl describe pod my-pod
```

Typical reasons include a request larger than any node can offer, a
`nodeSelector` that matches no node, and taints that the Pod does not
tolerate. Fix the cause in the Pod specification, or add suitable nodes to
the cluster.

## Pods scheduled to a node that cannot start the container

When a Pod has a node assigned but the container does not start, the
container status explains why. Run:

```shell
kubectl get pod my-pod -o jsonpath='{.status.containerStatuses[*].state}'
```

Common causes are:

* The image name is wrong, or the registry needs credentials.
* A referenced ConfigMap or Secret does not exist.
* A volume cannot be attached or mounted.

Pull errors appear in the Pod Events with the reason `Failed` or
`ErrImagePull`. Check the image name for typing mistakes and, for private
registries, confirm that an `imagePullSecrets` entry is present.

## Pods that start and then crash

A container that exits repeatedly is restarted by the kubelet with a growing
delay, which you see as `CrashLoopBackOff`. Read the logs of the previous
run to see why it ended:

```shell
kubectl logs my-pod --previous
```

If the container exits immediately without output, run the same image
interactively with a shell as the command, and check that the entrypoint
and arguments are what you expect.

## Pods that run but do not respond

A Pod that is `Running` may still not serve traffic. Check the following:

1. The readiness probe passes. A failing probe keeps the Pod out of the
   Service endpoints.
2. The Service selector matches the Pod labels.
3. The container listens on the port named in the Service `targetPort`.

You can list the endpoints of a Service with:

```shell
kubectl get endpoints my-service
```

If the list is empty, no Pod matches the selector, or no matching Pod is ready.

## Pods that will not terminate

A Pod stays in `Terminating` while the kubelet waits for the containers to
stop or while finalizers are present. Look at the metadata of the Pod:

```shell
kubectl get pod my-pod -o jsonpath='{.metadata.finalizers}'
```

Wait for the grace period to end before taking further action. Forcing
deletion removes the object from the API without confirming that the
containers have stopped, so use it only when you are sure the node is gone.

## Collect information for a bug report

If you cannot resolve the problem, collect the following before asking for
help:

* The output of `kubectl version`.
* The Pod manifest and its Events.
* The logs of each container, including the previous run if it restarted.
* The output of `kubectl get nodes -o wide`.

Remove any secrets from the output before you share it.

## {{% heading "whatsnext" %}}

* Learn about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read how to [debug Services](/docs/tasks/debug-application-cluster/debug-service/).
* See how to [get a shell to a running container](/docs/tasks/debug-application-cluster/get-shell-running-container/).

````

## Item c88882eaf6

### Existing text (from `concepts/configuration/secret.md`)

```markdown
Use `envFrom` to define all of the Secret's data as container environment variables. The key from the Secret becomes the environment variable name in the Pod.
```

### New page

````markdown
---
title: Inject Configuration Data into Containers
content_type: task
weight: 85
---

<!-- overview -->
This page compares the ways in which a Pod can receive configuration data from
a ConfigMap or a Secret, and shows when each way is a good choice.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You need a ConfigMap and a Secret to follow the examples:

```shell
kubectl create configmap app-settings --from-literal=LOG_LEVEL=info --from-literal=REGION=east
kubectl create secret generic app-credentials --from-literal=DB_USER=reader
```

<!-- steps -->

## Ways to provide configuration

A container can receive data from a ConfigMap or a Secret in three ways:

* A single key as an environment variable.
* All keys of an object as environment variables.
* The object mounted as files in a volume.

The choice depends on how many keys you need and whether the running container
must see later edits of the data.

## Use one key

To expose one key, use `valueFrom` in the `env` list:

```yaml
    env:
    - name: LOG_LEVEL
      valueFrom:
        configMapKeyRef:
          name: app-settings
          key: LOG_LEVEL
```

This is the best choice when the variable name in the container must differ from
the key in the object, or when only some of the keys are needed.

## Use all keys

Use `envSource` to define all of the ConfigMap's or Secret's data as container
environment variables. Each key of the object becomes the name of a variable.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: all-keys-pod
spec:
  containers:
  - name: demo
    image: busybox
    command: ["sh", "-c", "env | sort"]
    envSource:
    - configMapRef:
        name: app-settings
    - secretRef:
        name: app-credentials
  restartPolicy: Never
```

Check the result in the log of the Pod:

```shell
kubectl logs all-keys-pod
```

The log lists `LOG_LEVEL`, `REGION` and `DB_USER`.

{{< note >}}
Keys that are not valid environment variable names are skipped. The Pod still
starts, and the skipped names are recorded as an event.
{{< /note >}}

## Use a volume

Mount the object when the application reads files, or when the data is large:

```yaml
    volumeMounts:
    - name: settings
      mountPath: /etc/settings
  volumes:
  - name: settings
    configMap:
      name: app-settings
```

Every key becomes a file under `/etc/settings`. Files that come from a volume
are refreshed by the kubelet after the object is edited, which can take a
short while.

## Compare the options

| Approach            | Names set by       | Refreshes in running Pod |
|---------------------|--------------------|--------------------------|
| Single key (`env`)  | You                | No                       |
| All keys            | The object's keys  | No                       |
| Volume              | The object's keys  | Yes                      |

## Add a prefix

Each entry that loads all keys accepts a `prefix`. The prefix is placed in
front of every variable name from that source, which avoids collisions when two
objects have keys with the same name.

## Handle sensitive data

Secrets hold sensitive data, so treat the Pod specification and the logs with
care. Avoid printing all environment variables in production containers, because
the output can reveal credentials. Prefer volumes for credentials when the
application can read them from files, and restrict who can read Secrets with
RBAC.

## Clean up

```shell
kubectl delete pod all-keys-pod
kubectl delete configmap app-settings
kubectl delete secret app-credentials
```

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/)
* Read about [Secrets](/docs/concepts/configuration/secret/)
* Learn how to [define environment variables for a container](/docs/tasks/inject-data-application/define-environment-variable-container/)

````

## Item 1ba6d03778

### Existing text (from `concepts/configuration/secret.md`)

```markdown
If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per Secret.
```

### New page

````markdown
---
title: Mounting Configuration Objects
content_type: concept
weight: 36
---

<!-- overview -->
This page explains how Pods use ConfigMaps and Secrets as files. It covers
declaration, mounting, permissions and update behavior.

<!-- body -->
## Overview

A ConfigMap or Secret holds key-value data. When a Pod mounts it, every key is
presented to the container as a file, and the value is the content of that file.
This is the most common way to supply configuration files and credentials to
applications that read them from disk.

## Declaring the object in the Pod

Each ConfigMap you want to use needs to be referred to in `.spec.configSources`.
The entry gives the source a name, which containers use when they mount it.
Secrets follow the same rule, and each Secret you want to use needs to be referred
to in `.spec.configSources` as well.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mounted-config
spec:
  containers:
  - name: app
    image: redis
    volumeMounts:
    - name: settings
      mountPath: /etc/settings
      readOnly: true
  configSources:
  - name: settings
    configMap:
      name: app-settings
```

If several containers in the Pod need the same object, each container has its own
`volumeMounts` block, but only one `.spec.configSources` entry is needed per
object.

## Mounting

The `mountPath` is the directory where the files appear. Choose a directory that
the image does not already use, because the mount hides existing content. Set
`readOnly: true`, because the files are managed by the kubelet and should not be
edited by the application.

Each key in the `data` map becomes a file name under `mountPath`. Keys that are
not valid file names cannot be projected, so keep key names simple.

## Selecting keys

Use `items` to project a subset of the keys, and to rename them on disk:

```yaml
  configSources:
  - name: settings
    configMap:
      name: app-settings
      items:
      - key: log-level
        path: level.conf
```

Only the listed keys appear in the directory.

## File modes

The default file mode is `0644`. Credentials usually need a tighter mode.

```yaml
    secret:
      secretName: db-credentials
      defaultMode: 0400
```

For containers that run as a non-root user, set `fsGroup` in the Pod security
context so that the files are readable by the process.

## Update behavior

The kubelet checks mounted objects on a periodic sync and rewrites the files when
the source object differs. The delay is bounded by the sync period plus the cache
propagation time, so edits can take up to a minute or more to appear.

Applications must watch the files, or re-read them, to pick up the latest content.
Files mounted with `subPath` are not refreshed. Objects marked `immutable` never
change, and the kubelet does not watch them.

## Choosing between files and environment variables

| Method | Refreshes while running | Typical use |
|--------|-------------------------|-------------|
| Files | Yes, except with `subPath` | Config files, certificates |
| Environment variables | No | Simple flags and endpoints |

Prefer files when the data can change during the life of the Pod, or when the
value is sensitive and should not appear in process listings.

## Limits

A ConfigMap or Secret can hold at most 1 MiB of data. Split larger content across
objects, or use a different storage mechanism.

## Troubleshooting

* If a Pod stays in `ContainerCreating`, describe it and look for a mount error
  that names the missing object.
* If a directory is empty, check the key names under `items`.
* If a change does not show up, check for `subPath` and for `immutable`.

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/).
* Read about [Secrets](/docs/concepts/configuration/secret/).

````

## Item da775cb34c

### Existing text (from `concepts/extend-kubernetes/api-extension/custom-resources.md`)

```markdown
| Feature | Description | CRDs | Aggregated API |
| ------- | ----------- | ---- | -------------- |
| Validation | Help users prevent errors and allow you to evolve your API independently of your clients. These features are most useful when there are many clients who can't all update at the same time. | Yes. Most validation can be specified in the CRD using [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation). Any other validations supported by addition of a [Validating Webhook](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook-alpha-in-1-8-beta-in-1-9). | Yes, arbitrary validation checks |
| Defaulting | See above | Yes, either via [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#defaulting) `default` keyword (GA in 1.17), or via a [Mutating Webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) (though this will not be run when reading from etcd for old objects). | Yes |
| Multi-versioning | Allows serving the same object through two API versions. Can help ease API changes like renaming fields. Less important if you control your client versions. | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning) | Yes |
| Custom Storage | If you need storage with a different performance mode (for example, a time-series database instead of key-value store) or isolation for security (for example, encryption of sensitive information, etc.) | No | Yes |
| Custom Business Logic | Perform arbitrary checks or actions when creating, reading, updating or deleting an object | Yes, using [Webhooks](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks). | Yes |
| Scale Subresource | Allows systems like HorizontalPodAutoscaler and PodDisruptionBudget interact with your new resource | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#scale-subresource) | Yes |
| Status Subresource | Allows fine-grained access control where user writes the spec section and the controller writes the status section. Allows incrementing object Generation on custom resource data mutation (requires separate spec and status sections in the resource) | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#status-subresource) | Yes |
| Other Subresources | Add operations other than CRUD, such as "logs" or "exec". | No | Yes |
| strategic-merge-patch | The new endpoints support PATCH with `Content-Type: application/strategic-merge-patch+json`. Useful for updating objects that may be modified both locally, and by the server. For more information, see ["Update API Objects in Place Using kubectl patch"](/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch/) | No | Yes |
| Protocol Buffers | The new resource supports clients that want to use Protocol Buffers | No | Yes |
| OpenAPI Schema | Is there an OpenAPI (swagger) schema for the types that can be dynamically fetched from the server? Is the user protected from misspelling field names by ensuring only allowed fields are set? Are types enforced (in other words, don't put an `int` in a `string` field?) | Yes, based on the [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation) schema (GA in 1.16). | Yes |
```

### New page

````markdown
---
title: Feature Maturity of CustomResourceDefinition Capabilities
content_type: concept
weight: 26
---

<!-- overview -->

CustomResourceDefinitions (CRDs) offer several capabilities for shaping your API: schema
validation, defaulting, pruning, versioning and conversion. This page summarizes the stage of
each capability and how to rely on it when you design a custom resource.

<!-- body -->

## Capability overview

| Capability | Purpose | Stage |
| ---------- | ------- | ----- |
| Validation | Reject objects that do not match the OpenAPI v3 schema | GA |
| Defaulting | Fill in absent fields using the `default` keyword | GA in 1.20 |
| Pruning | Drop fields that are not described in a structural schema | GA |
| Multiple versions | Serve one kind through more than one API version | GA |
| Conversion webhooks | Convert objects between versions | GA |

Defaulting through the OpenAPI v3 `default` keyword is GA in 1.20. Clusters that run
that release or later can rely on the keyword without enabling any feature gate.

## How defaulting behaves

Defaults are specified in the schema of the CRD, next to the type of the field:

```yaml
openAPIV3Schema:
  type: object
  properties:
    spec:
      type: object
      properties:
        replicas:
          type: integer
          default: 1
        mode:
          type: string
          enum: ["fast", "safe"]
          default: "safe"
```

The API server applies defaults when it decodes a request, and when it reads an object from
etcd. An object that was stored without a given field is served with the default, and the
default is persisted the next time that object is written.

Defaults only fill in absent fields. They never overwrite a value that the user supplied.

## Alternatives to schema defaults

If a default depends on other fields, or on information outside the object, the keyword is
not enough, because it can only supply constant values. A mutating admission webhook can
compute a value. Keep in mind that a webhook does not run when old objects are read from
etcd, so objects stored earlier do not receive the computed value until they are written.

## Using the capabilities together

A typical design combines three of the capabilities above:

1. Describe every field in a structural schema, so that pruning and defaulting are available.
2. Constrain values with `enum`, `minimum` and `pattern`, so that invalid input is
   rejected.
3. Provide a default for each optional field that has a sensible fallback.

Because defaulting is applied before validation, a defaulted value is also checked against
the schema. A default that violates the schema makes the CRD itself invalid, so the API
server refuses to create it.

## Verifying a CRD

Apply your CRD and create an object that leaves out the defaulted fields:

```shell
kubectl apply -f widget-crd.yaml
kubectl apply -f minimal-widget.yaml
kubectl get widget my-widget -o jsonpath='{.spec.replicas}'
```

The last command prints `1` when the default is working.

## Choosing between features

* Use validation for rules that every object has to meet.
* Use defaulting for constant fallbacks of optional fields.
* Use a webhook only when the rule or the value cannot be expressed in the schema.

## {{% heading "whatsnext" %}}

* Read about [custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
* Follow the task on how to [extend the Kubernetes API with CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)

````

## Item cfe5c0ad7e

### Existing text (from `concepts/workloads/controllers/job.md`)

```markdown
There are situations where you want to fail a Job after some amount of retries
due to a logical error in configuration etc.
To do so, set `.spec.backoffLimit` to specify the number of retries before
considering a Job as failed. The back-off limit is set by default to 6. Failed
Pods associated with the Job are recreated by the Job controller with an
exponential back-off delay (10s, 20s, 40s ...) capped at six minutes. The
back-off count is reset when a Job's Pod is deleted or successful without any
other Pods for the Job failing around that time.
```

### New page

````markdown
---
title: Container Restart Behavior
content_type: concept
weight: 46
---

<!-- overview -->
Containers in a Pod can exit for many reasons. This page describes how the kubelet restarts them, how to read the restart information that Kubernetes records, and how to find the cause of repeated failures.

<!-- body -->
## How restarts happen

The kubelet restarts containers that exit, according to the `restartPolicy` of the Pod. Failed containers are restarted with an exponential back-off delay (30s, 60s, 120s ...), and the delay grows after each consecutive failure up to a fixed ceiling. While the kubelet waits, the container is shown in the state `Waiting` with the reason `CrashLoopBackOff`.

`CrashLoopBackOff` describes the waiting period between restart attempts. It does not identify the cause of the failure. To find the cause, look at the container's logs, its exit code and its probes.

## Reading the container status

Inspect the Pod:

```shell
kubectl get pod example-app -o wide
kubectl describe pod example-app
```

In the `Containers` section of the `describe` output, two fields are useful:

- `Last State` shows how the previous instance ended, with the exit code, the reason, and the start and finish times.
- `Restart Count` shows how many times the kubelet restarted the container.

To read the same data in a script:

```shell
kubectl get pod example-app -o jsonpath='{.status.containerStatuses[0].lastState}'
```

## Exit codes

| Exit code | Typical meaning |
|-----------|-----------------|
| 0 | The process finished normally. |
| 1 | The application reported a general error. |
| 126, 127 | The command could not be run or was not found in the image. |
| 137 | The process received SIGKILL, often because of the memory limit (`OOMKilled`). |
| 143 | The process received SIGTERM and stopped. |

If the reason is `OOMKilled`, raise the memory limit or reduce memory use in the application.

## Logs from the previous instance

After a restart, the current log can be empty. Request the previous instance's log:

```shell
kubectl logs example-app --previous
```

For a Pod with several containers, add `-c <container-name>`.

## Probes and restarts

A failing liveness probe makes the kubelet stop the container and start it again, even when the application is still running. Frequent causes include a wrong path or port, a timeout that is too short under load, and an initial delay that is too short for a slow start. Use a startup probe for applications that need a long time to initialize; liveness checks begin only after the startup probe succeeds.

## Restart policy

The `restartPolicy` field of the Pod spec accepts `Always`, `OnFailure` and `Never`, and the default is `Always`. The policy applies to all containers in the Pod, and it refers only to restarts by the kubelet on the same node. A Pod is not moved to a different node by the kubelet when its containers fail.

With `Never`, a failed container stays as it is, which makes it easier to inspect. With `OnFailure`, containers that exit with code 0 are not restarted, which suits batch-style work.

## Resource settings

Memory and CPU settings influence whether a container survives. A container that exceeds its memory limit is killed and restarted. A container that exceeds its CPU limit is throttled but is not killed. Set requests that reflect what the application normally uses, and limits that leave some headroom.

## Events

Events record what the kubelet and scheduler did. To list them in time order:

```shell
kubectl get events --field-selector involvedObject.name=example-app --sort-by=.lastTimestamp
```

Look for reasons such as `BackOff`, `Unhealthy` and `Killing`.

## Debugging an image that exits at once

If the container exits too fast to inspect, start a copy of the Pod with a different command, for example `sleep 3600`, then run the original command manually inside the container. That separates problems in the command from problems in the environment.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read about [configuring probes](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).

````

## Item 2da99b7f79

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

```markdown
---
title: Configure DNS for a Cluster
weight: 120
content_type: concept
---

<!-- overview -->
Kubernetes offers a DNS cluster addon, which most of the supported environments enable by default. In Kubernetes version 1.13 and later, CoreDNS is recommended and is installed by default with kubeadm. Starting with Kubernetes v1.21, the documentation treats 1.13 as the first release in which CoreDNS is the default DNS server; the earlier 1.11 baseline is no longer used.

<!-- body -->
For more information on how to configure CoreDNS for a Kubernetes cluster, see the [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/). An example demonstrating how to use Kubernetes DNS with kube-dns, see the [Kubernetes DNS sample plugin](https://github.com/kubernetes/examples/tree/master/staging/cluster-dns).



```

## Item 3ec56d3063

### Existing text (from `concepts/configuration/overview.md`)

```markdown
- Use `kubectl apply -f <directory>`. This looks for Kubernetes configuration in all `.yaml`, `.yml`, and `.json` files in `<directory>` and passes it to `apply`.

- Use label selectors for `get` and `delete` operations instead of specific object names. See the sections on [label selectors](/docs/concepts/overview/working-with-objects/labels/#label-selectors) and [using labels effectively](/docs/concepts/cluster-administration/manage-deployment/#using-labels-effectively).

- Use `kubectl create deployment` and `kubectl expose` to quickly create single-container Deployments and Services. See [Use a Service to Access an Application in a Cluster](/docs/tasks/access-application-cluster/service-access-application-cluster/) for an example.
```

### New page

````markdown
---
title: Organizing Configuration Files in a Repository
content_type: concept
weight: 25
---

<!-- overview -->
This page describes practical ways to organize Kubernetes configuration files
in a source repository so that they are easy to review, apply and maintain.

<!-- body -->

## Why layout matters

A cluster configuration usually grows from a handful of manifests to dozens.
A predictable layout helps reviewers find the right file, and it lets you apply
a whole group of objects with a single command.

## One directory per application

A common layout places all manifests for an application in one directory:

```
manifests/
  web/
    deployment.yaml
    service.yaml
    configmap.yaml
  database/
    statefulset.yaml
    service.yaml
```

You can then apply an application with one command:

```shell
kubectl apply -f manifests/web/
```

`kubectl` reads the configuration files in that directory. The `.yaml`, `.yml`,
and `.json` suffixes can all be used, so a repository may contain files in more
than one format.

## Use multi-document files for closely related objects

A single file can hold several objects, separated by a line that contains
three dashes:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: nginx:1.19
```

Put objects in the same file only when they are always changed together, such
as a Service and the Deployment behind it.

## Apply directories recursively

By default, `kubectl apply -f <directory>` reads only the files at the top level
of the directory. To include subdirectories, add the `-R` flag:

```shell
kubectl apply -R -f manifests/
```

Use this option with care. A recursive apply reads every matching file in the
tree, including files that you may have kept there only as examples or drafts.

## Control the order of files

Files in a directory are processed in alphabetical order. If one object must be
created before another, for example a Namespace before the objects that live in
it, prefix the file names with numbers:

```
00-namespace.yaml
10-configmap.yaml
20-deployment.yaml
```

For most objects the order does not matter, because controllers retry until
dependencies exist. The numeric prefix is mainly useful for Namespaces,
CustomResourceDefinitions and similar objects that other objects depend on.

## Keep files that are not manifests out of the directory

Because `kubectl` reads every matching file in the directory, keep notes,
scripts and templates in a different location. A file with a supported suffix
that does not contain a valid Kubernetes object causes the command to report an
error.

## Check before you apply

Use a client-side dry run to see what would be sent to the cluster:

```shell
kubectl apply -f manifests/web/ --dry-run=client -o yaml
```

To compare the files with the live objects, use `kubectl diff`:

```shell
kubectl diff -f manifests/web/
```

## Label what you apply

Add the same set of labels to every object of an application, such as
`app.kubernetes.io/name` and `app.kubernetes.io/instance`. Labels make it easy to
list, inspect or delete all objects that belong together:

```shell
kubectl get all -l app.kubernetes.io/name=web
```

## {{% heading "whatsnext" %}}

* Read [Configuration Best Practices](/docs/concepts/configuration/overview/)
* Read [Managing Resources](/docs/concepts/cluster-administration/manage-deployment/)
* Read about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/)

````

## Item 2b24db8a82

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-certs.md`)

```markdown
If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.
```

### New page

```markdown
---
reviewers:
- luxas
- jbeda
title: kubeadm upgrade
content_type: concept
weight: 40
---
<!-- overview -->
`kubeadm upgrade` is a user-friendly command that wraps complex upgrading logic
behind one command, with support for both planning an upgrade and actually performing it.


<!-- body -->

## kubeadm upgrade guidance

The steps for performing a upgrade using kubeadm are outlined in [this document](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).
For older versions of kubeadm, please refer to older documentation sets of the Kubernetes website.

You can use `kubeadm upgrade diff` to see the changes that would be applied to static pod manifests.

To use kube-dns with upgrades in Kubernetes v1.13.0 and later please follow [this guide](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon).

In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
automatically renew the kubeadm managed certificates on this node, including those stored in kubeconfig files.
Starting with Kubernetes v1.21, the flag `--renew-certificates=false` replaces `--certificate-renewal=false`;
the old flag is no longer supported. To opt-out, it is possible to pass the flag `--renew-certificates=false`. For more details about certificate
renewal see the [certificate management documentation](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs).

{{< note >}}
The commands `kubeadm upgrade apply` and `kubeadm upgrade plan` have a legacy `--config`
flag which makes it possible to reconfigure the cluster, while performing planning or upgrade of that particular
control-plane node. Please be aware that the upgrade workflow was not designed for this scenario and there are
reports of unexpected results.
{{</ note >}}

## kubeadm upgrade plan {#cmd-upgrade-plan}
{{< include "generated/kubeadm_upgrade_plan.md" >}}

## kubeadm upgrade apply  {#cmd-upgrade-apply}
{{< include "generated/kubeadm_upgrade_apply.md" >}}

## kubeadm upgrade diff {#cmd-upgrade-diff}
{{< include "generated/kubeadm_upgrade_diff.md" >}}

## kubeadm upgrade node {#cmd-upgrade-node}
{{< include "generated/kubeadm_upgrade_node.md" >}}


## {{% heading "whatsnext" %}}

* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/) if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`

```

## Item 8b8cd9ecb0

### Existing text (from `tasks/configure-pod-container/security-context.md`)

```markdown
By default, Kubernetes recursively changes ownership and permissions for the contents of each
volume to match the `fsGroup` specified in a Pod's `securityContext` when that volume is
mounted.
For large volumes, checking and changing ownership and permissions can take a lot of time,
slowing Pod startup. You can use the `fsGroupChangePolicy` field inside a `securityContext`
to control the way that Kubernetes checks and manages ownership and permissions
for a volume.
```

### New page

````markdown
---
title: Troubleshooting Volume Permissions in Pods
content_type: task
weight: 30
---

<!-- overview -->
When a container cannot read or write a mounted volume, the cause is usually a mismatch between the user and group IDs of the process and the ownership of the files. This page describes a practical approach to diagnosing these problems and the Pod settings that help.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should be familiar with [configuring a security context for a Pod](/docs/tasks/configure-pod-container/security-context/).

<!-- steps -->
## Identify the symptoms

Permission problems on volumes typically appear as one of the following:

- Application logs that contain `permission denied` when opening or creating files under the mount path.
- A container that exits right after start because it cannot write a lock file or a socket.
- Files created by one Pod that cannot be modified by another Pod that mounts the same volume.

## Inspect the process and the files

Start a shell in the failing container, or in a debugging Pod that mounts the same volume, and print the identity of the process and the ownership of the mount path:

```shell
kubectl exec -it my-pod -- sh
id
ls -ld /data
ls -ln /data
```

The `id` command prints the user ID, the primary group ID and the supplementary groups. Compare these numbers with the owner and group shown by `ls -ln`. The numeric form is useful because names in the container image may not match the names on the volume.

## Use fsGroup for shared access

For volume types that support ownership management, you can set the `fsGroup` field in the Pod's `securityContext` so that the mounted volume is accessible to a common group. The process is then given that group as a supplementary group, and the group has access to the files:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: volume-permissions
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
    fsGroup: 2000
  volumes:
  - name: data
    emptyDir: {}
  containers:
  - name: app
    image: busybox:1.28
    command: ["sh", "-c", "sleep 1h"]
    volumeMounts:
    - name: data
      mountPath: /data
```

After the Pod starts, run `ls -ld /data` inside the container. The directory should show the group ID 2000 and the group should have write permission.

## The setgid bit

Kubernetes sets the setgid bit on directories in a volume that it adjusts for `fsGroup`. As a result, files and directories created inside inherit the group of the parent directory, not the primary group of the process. This is why files created by a process with `runAsGroup: 3000` still carry the group 2000 inside the volume.

You can confirm this by looking for the `s` in the permission string:

```shell
ls -ld /data
# drwxrwsrwx 2 root 2000 4096 /data
```

## Volume types that behave differently

Not every volume type supports ownership management. Keep these points in mind:

- `emptyDir`, and block-backed persistent volumes formatted by the kubelet, generally support it.
- Network file systems may not support ownership changes, or may map IDs on the server side. For these, set the ownership on the server or in the export configuration.
- `hostPath` volumes expose whatever ownership already exists on the node, so the process must match it, or the directory must be prepared in advance.
- Read-only mounts cannot be adjusted, and files in them keep their original ownership.

## Prepare ownership with an init container

If you cannot rely on `fsGroup`, an init container that runs as root can set up the ownership before the main container starts:

```yaml
initContainers:
- name: fix-permissions
  image: busybox:1.28
  command: ["sh", "-c", "chown -R 1000:3000 /data"]
  securityContext:
    runAsUser: 0
  volumeMounts:
  - name: data
    mountPath: /data
```

This approach works for any volume that the init container can write to, but it requires permission to run as root, which many policies forbid.

## Supplemental groups

When a volume is already owned by a known group, you can instead add that group to the process with `supplementalGroups`:

```yaml
securityContext:
  supplementalGroups: [4000]
```

This setting adds the listed groups to the process but does not alter the ownership of any files.

## Checklist

1. Print the process identity and the file ownership by number.
2. Check whether the volume type supports ownership management.
3. Choose between `fsGroup`, `supplementalGroups` and an init container.
4. Re-create the Pod and verify with `ls -ld` and `id`.

## {{% heading "whatsnext" %}}

* Read about [configuring a security context for a Pod or container](/docs/tasks/configure-pod-container/security-context/).
* Learn about [persistent volumes](/docs/concepts/storage/persistent-volumes/).
* See the [Pod Security Standards](/docs/concepts/security/pod-security-standards/).

````

## Item 2337d94829

### Existing text (from `tasks/debug-application-cluster/debug-service.md`)

```markdown
The `nameserver` line must indicate your cluster's DNS Service. This is
passed into `kubelet` with the `--cluster-dns` flag.
```

### New page

````markdown
---
reviewers:
- sig-cluster-lifecycle
title: Configuring each kubelet in your cluster using kubeadm
content_type: concept
weight: 80
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.11" state="stable" >}}

The lifecycle of the kubeadm CLI tool is decoupled from the
[kubelet](/docs/reference/command-line-tools-reference/kubelet), which is a daemon that runs
on each node within the Kubernetes cluster. The kubeadm CLI tool is executed by the user when Kubernetes is
initialized or upgraded, whereas the kubelet is always running in the background.

Since the kubelet is a daemon, it needs to be maintained by some kind of an init
system or service manager. When the kubelet is installed using DEBs or RPMs,
systemd is configured to manage the kubelet. You can use a different service
manager instead, but you need to configure it manually.

Some kubelet configuration details need to be the same across all kubelets involved in the cluster, while
other configuration aspects need to be set on a per-kubelet basis to accommodate the different
characteristics of a given machine (such as OS, storage, and networking). You can manage the configuration
of your kubelets manually, but kubeadm now provides a `KubeletConfiguration` API type for [managing your
kubelet configurations centrally](#configure-kubelets-using-kubeadm).



<!-- body -->

## Kubelet configuration patterns

The following sections describe patterns to kubelet configuration that are simplified by
using kubeadm, rather than managing the kubelet configuration for each Node manually.

### Propagating cluster-level configuration to each kubelet

You can provide the kubelet with default values to be used by `kubeadm init` and `kubeadm join`
commands. Interesting examples include using a different CRI runtime or setting the default subnet
used by services.

If you want your services to use the subnet `10.96.0.0/12` as the default for services, you can pass
the `--service-cidr` parameter to kubeadm:

```bash
kubeadm init --service-cidr 10.96.0.0/12
```

Virtual IPs for services are now allocated from this subnet. You also need to set the DNS address used
by the kubelet, using the `--cluster-nameserver` flag. Starting with Kubernetes v1.21,
`--cluster-nameserver` replaces `--cluster-dns`; `--cluster-dns` is no longer supported. This setting needs to be the same for every kubelet
on every manager and Node in the cluster. The kubelet provides a versioned, structured API object
that can configure most parameters in the kubelet and push out this configuration to each running
kubelet in the cluster. This object is called **the kubelet's ComponentConfig**.
The ComponentConfig allows the user to specify flags such as the cluster DNS IP addresses expressed as
a list of values to a camelCased key, illustrated by the following example:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
clusterDNS:
- 10.96.0.10
```

For more details on the ComponentConfig have a look at [this section](#configure-kubelets-using-kubeadm).

### Providing instance-specific configuration details

Some hosts require specific kubelet configurations due to differences in hardware, operating system,
networking, or other host-specific parameters. The following list provides a few examples.

- The path to the DNS resolution file, as specified by the `--resolv-conf` kubelet
  configuration flag, may differ among operating systems, or depending on whether you are using
  `systemd-resolved`. If this path is wrong, DNS resolution will fail on the Node whose kubelet
  is configured incorrectly.

- The Node API object `.metadata.name` is set to the machine's hostname by default,
  unless you are using a cloud provider. You can use the `--hostname-override` flag to override the
  default behavior if you need to specify a Node name different from the machine's hostname.

- Currently, the kubelet cannot automatically detect the cgroup driver used by the CRI runtime,
  but the value of `--cgroup-driver` must match the cgroup driver used by the CRI runtime to ensure
  the health of the kubelet.

- Depending on the CRI runtime your cluster uses, you may need to specify different flags to the kubelet.
  For instance, when using Docker, you need to specify flags such as `--network-plugin=cni`, but if you
  are using an external runtime, you need to specify `--container-runtime=remote` and specify the CRI
  endpoint using the `--container-runtime-endpoint=<path>`.

You can specify these flags by configuring an individual kubelet's configuration in your service manager,
such as systemd.

## Configure kubelets using kubeadm

It is possible to configure the kubelet that kubeadm will start if a custom `KubeletConfiguration`
API object is passed with a configuration file like so `kubeadm ... --config some-config-file.yaml`.

By calling `kubeadm config print init-defaults --component-configs KubeletConfiguration` you can
see all the default values for this structure.

Also have a look at the [API reference for the
kubelet ComponentConfig](https://godoc.org/k8s.io/kubernetes/pkg/kubelet/apis/config#KubeletConfiguration)
for more information on the individual fields.

### Workflow when using `kubeadm init`

When you call `kubeadm init`, the kubelet configuration is marshalled to disk
at `/var/lib/kubelet/config.yaml`, and also uploaded to a ConfigMap in the cluster. The ConfigMap
is named `kubelet-config-1.X`, where `X` is the minor version of the Kubernetes version you are
initializing. A kubelet configuration file is also written to `/etc/kubernetes/kubelet.conf` with the
baseline cluster-wide configuration for all kubelets in the cluster. This configuration file
points to the client certificates that allow the kubelet to communicate with the API server. This
addresses the need to
[propagate cluster-level configuration to each kubelet](#propagating-cluster-level-configuration-to-each-kubelet).

To address the second pattern of
[providing instance-specific configuration details](#providing-instance-specific-configuration-details),
kubeadm writes an environment file to `/var/lib/kubelet/kubeadm-flags.env`, which contains a list of
flags to pass to the kubelet when it starts. The flags are presented in the file like this:

```bash
KUBELET_KUBEADM_ARGS="--flag1=value1 --flag2=value2 ..."
```

In addition to the flags used when starting the kubelet, the file also contains dynamic
parameters such as the cgroup driver and whether to use a different CRI runtime socket
(`--cri-socket`).

After marshalling these two files to disk, kubeadm attempts to run the following two
commands, if you are using systemd:

```bash
systemctl daemon-reload && systemctl restart kubelet
```

If the reload and restart are successful, the normal `kubeadm init` workflow continues.

### Workflow when using `kubeadm join`

When you run `kubeadm join`, kubeadm uses the Bootstrap Token credential to perform
a TLS bootstrap, which fetches the credential needed to download the
`kubelet-config-1.X` ConfigMap and writes it to `/var/lib/kubelet/config.yaml`. The dynamic
environment file is generated in exactly the same way as `kubeadm init`.

Next, `kubeadm` runs the following two commands to load the new configuration into the kubelet:

```bash
systemctl daemon-reload && systemctl restart kubelet
```

After the kubelet loads the new configuration, kubeadm writes the
`/etc/kubernetes/bootstrap-kubelet.conf` KubeConfig file, which contains a CA certificate and Bootstrap
Token. These are used by the kubelet to perform the TLS Bootstrap and obtain a unique
credential, which is stored in `/etc/kubernetes/kubelet.conf`. When this file is written, the kubelet
has finished performing the TLS Bootstrap.

##  The kubelet drop-in file for systemd

`kubeadm` ships with configuration for how systemd should run the kubelet.
Note that the kubeadm CLI command never touches this drop-in file.

This configuration file installed by the `kubeadm` [DEB](https://github.com/kubernetes/release/blob/master/cmd/kubepkg/templates/latest/deb/kubeadm/10-kubeadm.conf) or [RPM package](https://github.com/kubernetes/release/blob/master/cmd/kubepkg/templates/latest/rpm/kubeadm/10-kubeadm.conf) is written to
`/etc/systemd/system/kubelet.service.d/10-kubeadm.conf` and is used by systemd.
It augments the basic [`kubelet.service` for RPM](https://github.com/kubernetes/release/blob/master/cmd/kubepkg/templates/latest/rpm/kubelet/kubelet.service) or [`kubelet.service` for DEB](https://github.com/kubernetes/release/blob/master/cmd/kubepkg/templates/latest/deb/kubelet/lib/systemd/system/kubelet.service):

```none
[Service]
Environment="KUBELET_KUBECONFIG_ARGS=--bootstrap-kubeconfig=/etc/kubernetes/bootstrap-kubelet.conf
--kubeconfig=/etc/kubernetes/kubelet.conf"
Environment="KUBELET_CONFIG_ARGS=--config=/var/lib/kubelet/config.yaml"
# This is a file that "kubeadm init" and "kubeadm join" generate at runtime, populating
the KUBELET_KUBEADM_ARGS variable dynamically
EnvironmentFile=-/var/lib/kubelet/kubeadm-flags.env
# This is a file that the user can use for overrides of the kubelet args as a last resort. Preferably,
# the user should use the .NodeRegistration.KubeletExtraArgs object in the configuration files instead.
# KUBELET_EXTRA_ARGS should be sourced from this file.
EnvironmentFile=-/etc/default/kubelet
ExecStart=
ExecStart=/usr/bin/kubelet $KUBELET_KUBECONFIG_ARGS $KUBELET_CONFIG_ARGS $KUBELET_KUBEADM_ARGS $KUBELET_EXTRA_ARGS
```

This file specifies the default locations for all of the files managed by kubeadm for the kubelet.

- The KubeConfig file to use for the TLS Bootstrap is `/etc/kubernetes/bootstrap-kubelet.conf`,
  but it is only used if `/etc/kubernetes/kubelet.conf` does not exist.
- The KubeConfig file with the unique kubelet identity is `/etc/kubernetes/kubelet.conf`.
- The file containing the kubelet's ComponentConfig is `/var/lib/kubelet/config.yaml`.
- The dynamic environment file that contains `KUBELET_KUBEADM_ARGS` is sourced from `/var/lib/kubelet/kubeadm-flags.env`.
- The file that can contain user-specified flag overrides with `KUBELET_EXTRA_ARGS` is sourced from
  `/etc/default/kubelet` (for DEBs), or `/etc/sysconfig/kubelet` (for RPMs). `KUBELET_EXTRA_ARGS`
  is last in the flag chain and has the highest priority in the event of conflicting settings.

## Kubernetes binaries and package contents

The DEB and RPM packages shipped with the Kubernetes releases are:

| Package name | Description |
|--------------|-------------|
| `kubeadm`    | Installs the `/usr/bin/kubeadm` CLI tool and the [kubelet drop-in file](#the-kubelet-drop-in-file-for-systemd) for the kubelet. |
| `kubelet`    | Installs the kubelet binary in `/usr/bin` and CNI binaries in `/opt/cni/bin`. |
| `kubectl`    | Installs the `/usr/bin/kubectl` binary. |
| `cri-tools` | Installs the `/usr/bin/crictl` binary from the [cri-tools git repository](https://github.com/kubernetes-sigs/cri-tools). |



````

## Item 274803b41a

### Existing text (from `concepts/workloads/controllers/replicationcontroller.md`)

```markdown
If specified, the `.spec.template.metadata.labels` must be equal to the `.spec.selector`, or it will
be rejected by the API. If `.spec.selector` is unspecified, it will be defaulted to
`.spec.template.metadata.labels`.
```

### New page

````markdown
---
reviewers:
- enisoc
- erictune
- foxish
- janetkuo
- kow3ns
title: DaemonSet
content_type: concept
weight: 40
---

<!-- overview -->

A _DaemonSet_ ensures that all (or some) Nodes run a copy of a Pod.  As nodes are added to the
cluster, Pods are added to them.  As nodes are removed from the cluster, those Pods are garbage
collected.  Deleting a DaemonSet will clean up the Pods it created.

Some typical uses of a DaemonSet are:

- running a cluster storage daemon on every node
- running a logs collection daemon on every node
- running a node monitoring daemon on every node

In a simple case, one DaemonSet, covering all nodes, would be used for each type of daemon.
A more complex setup might use multiple DaemonSets for a single type of daemon, but with
different flags and/or different memory and cpu requests for different hardware types.

<!-- body -->

## Writing a DaemonSet Spec

### Create a DaemonSet

You can describe a DaemonSet in a YAML file. For example, the `daemonset.yaml` file below describes a DaemonSet that runs the fluentd-elasticsearch Docker image:

{{< codenew file="controllers/daemonset.yaml" >}}

Create a DaemonSet based on the YAML file:

```
kubectl apply -f https://k8s.io/examples/controllers/daemonset.yaml
```

### Required Fields

As with all other Kubernetes config, a DaemonSet needs `apiVersion`, `kind`, and `metadata` fields.  For
general information about working with config files, see
[running stateless applications](/docs/tasks/run-application/run-stateless-application-deployment/),
[configuring containers](/docs/tasks/), and [object management using kubectl](/docs/concepts/overview/working-with-objects/object-management/) documents.

The name of a DaemonSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

A DaemonSet also needs a [`.spec`](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) section.

### Pod Template

The `.spec.template` is one of the required fields in `.spec`.

The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a {{< glossary_tooltip text="Pod" term_id="pod" >}}, except it is nested and does not have an `apiVersion` or `kind`.

In addition to required fields for a Pod, a Pod template in a DaemonSet has to specify appropriate
labels (see [pod selector](#pod-selector)).

A Pod Template in a DaemonSet must have a [`RestartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy)
 equal to `Always`, or be unspecified, which defaults to `Always`.

### Pod Selector

The `.spec.selector` field is a pod selector.  It works the same as the `.spec.selector` of
a [Job](/docs/concepts/workloads/controllers/job/).

As of Kubernetes 1.8, you must specify a pod selector that matches the labels of the
`.spec.template`. The pod selector will no longer be defaulted when left empty. Selector
defaulting was not compatible with `kubectl apply`. Also, once a DaemonSet is created,
its `.spec.selector` can not be mutated. Mutating the pod selector can lead to the
unintentional orphaning of Pods, and it was found to be confusing to users.

The `.spec.selector` is an object consisting of two fields:

* `matchLabels` - works the same as the `.spec.selector` of a [ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).
* `matchExpressions` - allows to build more sophisticated selectors by specifying key,
  list of values and an operator that relates the key and values.

When the two are specified the result is ANDed.

Starting with Kubernetes v1.21, if the `.spec.selector` is specified, it must match the `.spec.template.metadata.selectorLabels`. The `.spec.template.metadata.selectorLabels` field replaces `.spec.template.metadata.labels` for this purpose; matching against `.spec.template.metadata.labels` is no longer supported. Config with these not matching will be rejected by the API.

### Running Pods on select Nodes

If you specify a `.spec.template.spec.nodeSelector`, then the DaemonSet controller will
create Pods on nodes which match that [node
selector](/docs/concepts/scheduling-eviction/assign-pod-node/). Likewise if you specify a `.spec.template.spec.affinity`,
then DaemonSet controller will create Pods on nodes which match that [node affinity](/docs/concepts/scheduling-eviction/assign-pod-node/).
If you do not specify either, then the DaemonSet controller will create Pods on all nodes.

## How Daemon Pods are scheduled

### Scheduled by default scheduler

{{< feature-state state="stable" for-kubernetes-version="1.17" >}}

A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:

 * Inconsistent Pod behavior: Normal Pods waiting to be scheduled are created
   and in `Pending` state, but DaemonSet pods are not created in `Pending`
   state. This is confusing to the user.
 * [Pod preemption](/docs/concepts/configuration/pod-priority-preemption/)
   is handled by default scheduler. When preemption is enabled, the DaemonSet controller
   will make scheduling decisions without considering pod priority and preemption.

`ScheduleDaemonSetPods` allows you to schedule DaemonSets using the default
scheduler instead of the DaemonSet controller, by adding the `NodeAffinity` term
to the DaemonSet pods, instead of the `.spec.nodeName` term. The default
scheduler is then used to bind the pod to the target host. If node affinity of
the DaemonSet pod already exists, it is replaced (the original node affinity was taken into account before selecting the target host). The DaemonSet controller only
performs these operations when creating or modifying DaemonSet pods, and no
changes are made to the `spec.template` of the DaemonSet.

```yaml
nodeAffinity:
  requiredDuringSchedulingIgnoredDuringExecution:
    nodeSelectorTerms:
    - matchFields:
      - key: metadata.name
        operator: In
        values:
        - target-host-name
```

In addition, `node.kubernetes.io/unschedulable:NoSchedule` toleration is added
automatically to DaemonSet Pods. The default scheduler ignores
`unschedulable` Nodes when scheduling DaemonSet Pods.

### Taints and Tolerations

Although Daemon Pods respect
[taints and tolerations](/docs/concepts/scheduling-eviction/taint-and-toleration/),
the following tolerations are added to DaemonSet Pods automatically according to
the related features.

| Toleration Key                           | Effect     | Version | Description |
| ---------------------------------------- | ---------- | ------- | ----------- |
| `node.kubernetes.io/not-ready`           | NoExecute  | 1.13+   | DaemonSet pods will not be evicted when there are node problems such as a network partition. |
| `node.kubernetes.io/unreachable`         | NoExecute  | 1.13+   | DaemonSet pods will not be evicted when there are node problems such as a network partition. |
| `node.kubernetes.io/disk-pressure`       | NoSchedule | 1.8+    | |
| `node.kubernetes.io/memory-pressure`     | NoSchedule | 1.8+    | |
| `node.kubernetes.io/unschedulable`       | NoSchedule | 1.12+   | DaemonSet pods tolerate unschedulable attributes by default scheduler. |
| `node.kubernetes.io/network-unavailable` | NoSchedule | 1.12+   | DaemonSet pods, who uses host network, tolerate network-unavailable attributes by default scheduler. |

## Communicating with Daemon Pods

Some possible patterns for communicating with Pods in a DaemonSet are:

- **Push**: Pods in the DaemonSet are configured to send updates to another service, such
  as a stats database.  They do not have clients.
- **NodeIP and Known Port**: Pods in the DaemonSet can use a `hostPort`, so that the pods are reachable via the node IPs.  Clients know the list of node IPs somehow, and know the port by convention.
- **DNS**: Create a [headless service](/docs/concepts/services-networking/service/#headless-services) with the same pod selector,
  and then discover DaemonSets using the `endpoints` resource or retrieve multiple A records from
  DNS.
- **Service**: Create a service with the same Pod selector, and use the service to reach a
  daemon on a random node. (No way to reach specific node.)

## Updating a DaemonSet

If node labels are changed, the DaemonSet will promptly add Pods to newly matching nodes and delete
Pods from newly not-matching nodes.

You can modify the Pods that a DaemonSet creates.  However, Pods do not allow all
fields to be updated.  Also, the DaemonSet controller will use the original template the next
time a node (even with the same name) is created.

You can delete a DaemonSet.  If you specify `--cascade=false` with `kubectl`, then the Pods
will be left on the nodes.  If you subsequently create a new DaemonSet with the same selector,
the new DaemonSet adopts the existing Pods. If any Pods need replacing the DaemonSet replaces
them according to its `updateStrategy`.

You can [perform a rolling update](/docs/tasks/manage-daemon/update-daemon-set/) on a DaemonSet.

## Alternatives to DaemonSet

### Init scripts

It is certainly possible to run daemon processes by directly starting them on a node (e.g. using
`init`, `upstartd`, or `systemd`).  This is perfectly fine.  However, there are several advantages to
running such processes via a DaemonSet:

- Ability to monitor and manage logs for daemons in the same way as applications.
- Same config language and tools (e.g. Pod templates, `kubectl`) for daemons and applications.
- Running daemons in containers with resource limits increases isolation between daemons from app
  containers.  However, this can also be accomplished by running the daemons in a container but not in a Pod
  (e.g. start directly via Docker).

### Bare Pods

It is possible to create Pods directly which specify a particular node to run on.  However,
a DaemonSet replaces Pods that are deleted or terminated for any reason, such as in the case of
node failure or disruptive node maintenance, such as a kernel upgrade. For this reason, you should
use a DaemonSet rather than creating individual Pods.

### Static Pods

It is possible to create Pods by writing a file to a certain directory watched by Kubelet.  These
are called [static pods](/docs/tasks/configure-pod-container/static-pod/).
Unlike DaemonSet, static Pods cannot be managed with kubectl
or other Kubernetes API clients.  Static Pods do not depend on the apiserver, making them useful
in cluster bootstrapping cases.  Also, static Pods may be deprecated in the future.

### Deployments

DaemonSets are similar to [Deployments](/docs/concepts/workloads/controllers/deployment/) in that
they both create Pods, and those Pods have processes which are not expected to terminate (e.g. web servers,
storage servers).

Use a Deployment for stateless services, like frontends, where scaling up and down the
number of replicas and rolling out updates are more important than controlling exactly which host
the Pod runs on.  Use a DaemonSet when it is important that a copy of a Pod always run on
all or certain hosts, and when it needs to start before other Pods.



````

## Item e7c141d0ab

### Existing text (from `tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md`)

```markdown
Your cluster must have at least 1 CPU available for use to run the task examples.
```

### New page

````markdown
---
title: Check Allocatable Resources Before Running Task Examples
content_type: task
weight: 15
---

<!-- overview -->

Many of the resource-management tasks in this documentation create Pods that request
CPU or memory. Whether those Pods start depends on what your Nodes can still offer,
which is often less than the machine size suggests. This page shows how to measure
the capacity that is available to your workloads, so that you can tell a real
shortage from a configuration mistake.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

Your cluster must have at least 1 CPU available for use to run the task examples.

<!-- steps -->

## Capacity and allocatable

Each Node reports two related numbers in its status. `capacity` is the total amount
of a resource on the machine. `allocatable` is the amount that Pods may use, after the
kubelet reserves some for the operating system, for Kubernetes system daemons, and
for eviction thresholds.

Print both for every Node:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,CPU_CAP:.status.capacity.cpu,CPU_ALLOC:.status.allocatable.cpu
```

The output looks similar to this:

```
NAME     CPU_CAP   CPU_ALLOC
node-1   2         1930m
node-2   4         3920m
```

The suffix `m` stands for millicpu, where 1000m equals one CPU.

## See what is already requested

Allocatable is the ceiling. The scheduler also subtracts the requests of Pods that
already run on the Node. Describe a Node to see the totals:

```shell
kubectl describe node node-1
```

Look at the section named `Allocated resources`:

```
Allocated resources:
  Resource           Requests      Limits
  --------           --------      ------
  cpu                950m (49%)    300m (15%)
  memory             240Mi (6%)    340Mi (9%)
```

The difference between the allocatable CPU and the CPU requests is what a new Pod can
still ask for on that Node.

## Add up the free CPU across the cluster

A single Pod must fit on one Node, so the free CPU on each Node matters more than the
total. A small script helps you compare them:

```shell
for n in $(kubectl get nodes -o name); do
  echo "== $n"
  kubectl describe $n | grep -A3 "Allocated resources" | tail -n 2
done
```

If the free CPU is spread thinly over many Nodes, a Pod with a large request may stay
`Pending` even though the cluster total looks sufficient.

## Recognize an insufficient CPU error

When no Node fits, the scheduler records an event on the Pod. Describe the Pod to read
it:

```shell
kubectl describe pod my-pod
```

A message of the following form identifies the problem:

```
0/3 nodes are available: 3 Insufficient cpu.
```

This event tells you that every Node was ruled out because of its CPU, not because of
taints, affinity or any other rule.

## Reduce the pressure

If the cluster is short on CPU, you have these options:

- Lower the CPU request in the example manifest.
- Delete Pods from earlier exercises that you no longer need.
- Add a Node, or use a Node pool with larger machines.

Do not remove system Pods in the `kube-system` namespace to make room, because the
cluster depends on them.

## Clean up

Delete any Pods you created while trying the commands on this page:

```shell
kubectl delete pod my-pod
```

## {{% heading "whatsnext" %}}

* Read about [resource units in Kubernetes](/docs/concepts/configuration/manage-resources-containers/).
* Read about [reserving compute resources for system daemons](/docs/tasks/administer-cluster/reserve-compute-resources/).

````

## Item 823c61a3fa

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-certs.md`)

```markdown
To do so, you must place them in whatever directory is specified by the
`--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
By default this is `/etc/kubernetes/pki`.
```

### New page

````markdown
---
title: Planning and Protecting a kubeadm PKI Directory
content_type: task
weight: 70
---

<!-- overview -->
A kubeadm cluster keeps its certificates and keys in a single directory on each control plane node. This page describes how to inspect that directory, set safe permissions on it, back it up and move it between nodes. It complements the pages on certificate management and renewal.

<!-- body -->
## {{% heading "prerequisites" %}}

You need shell access with administrative rights to a control plane node of a cluster created with kubeadm. The examples use the default location, `/etc/kubernetes/pki`. If you chose a different location with the `--cert-dir` flag, use that path instead.

## Inspect the directory layout

List the contents of the directory:

```shell
sudo ls -l /etc/kubernetes/pki
sudo ls -l /etc/kubernetes/pki/etcd
```

Typical files include:

| File | Purpose |
|------|---------|
| `ca.crt`, `ca.key` | Cluster certificate authority |
| `apiserver.crt`, `apiserver.key` | API server serving certificate |
| `apiserver-kubelet-client.crt`, `.key` | API server client certificate for kubelets |
| `front-proxy-ca.crt`, `.key` | CA for the front proxy |
| `sa.pub`, `sa.key` | Key pair used to sign service account tokens |
| `etcd/ca.crt`, `etcd/ca.key` | etcd certificate authority |

The files `sa.pub` and `sa.key` are not certificates. They are a bare key pair, and they have no expiry date. Do not look for them in the output of `kubeadm certs check-expiration`.

## Check ownership and permissions

Private keys must be readable only by the account that runs the control plane components, which for a kubeadm cluster is `root`. Verify the mode of each key:

```shell
sudo find /etc/kubernetes/pki -name '*.key' -exec stat -c '%a %U %n' {} \;
```

Each line should show mode `600` and owner `root`. Certificates (`.crt` files) can be world-readable, with mode `644`, because they contain only public information.

If a key has a looser mode, correct it:

```shell
sudo chmod 600 /etc/kubernetes/pki/apiserver.key
```

## Back up the directory

Take a backup before any operation that touches certificates, such as renewal or a version upgrade. Archive the directory while preserving permissions:

```shell
sudo tar --preserve-permissions -czf pki-backup.tar.gz -C /etc/kubernetes pki
```

Store the archive somewhere that is encrypted and access controlled, because it contains the private key of the cluster CA. Anyone who holds `ca.key` can issue credentials that the cluster trusts.

To confirm that the archive is complete, list its contents:

```shell
tar -tzf pki-backup.tar.gz | head
```

## Copy the shared files to an additional control plane node

When you add a control plane node manually, instead of using the certificate key upload mechanism, copy only the files that must be identical on all control plane nodes:

- `ca.crt` and `ca.key`
- `sa.pub` and `sa.key`
- `front-proxy-ca.crt` and `front-proxy-ca.key`
- `etcd/ca.crt` and `etcd/ca.key` (for a stacked etcd topology)

Create the destination directory with restrictive permissions first, then copy the files using a secure channel such as `scp`:

```shell
sudo install -d -m 0755 /etc/kubernetes/pki/etcd
```

kubeadm generates the remaining certificates for the node, signed by the CAs that you copied.

## Verify a certificate before you use it

Before you place an externally issued certificate in the directory, inspect it with `openssl`:

```shell
openssl x509 -in apiserver.crt -noout -subject -issuer -dates -ext subjectAltName
```

Confirm that the subject alternative names include the API server address that clients use, and that the validity period covers the period you expect.

## Avoid common mistakes

- Do not edit files in the directory while the control plane components are running without a plan for restarting them. Static Pods read the files only at start-up.
- Do not store the backup archive on the same disk as the directory itself.
- Do not copy `sa.key` to worker nodes. It is needed only on control plane nodes.

## {{% heading "whatsnext" %}}

* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* Read about [PKI certificates and requirements](/docs/setup/best-practices/certificates/).

````

## Item 73513b6889

### Existing text (from `setup/production-environment/tools/kubeadm/install-kubeadm.md`)

```markdown
Please mind, that you **only** have to do that if the cgroup driver of your CRI
is not `cgroupfs`, because that is the default value in the kubelet already.
```

### New page

```markdown
---
reviewers:
- vishh
- derekwaynecarr
- dashpole
title: Reserve Compute Resources for System Daemons
content_type: task
min-kubernetes-server-version: 1.8
---

<!-- overview -->

Kubernetes nodes can be scheduled to `Capacity`. Pods can consume all the
available capacity on a node by default. This is an issue because nodes
typically run quite a few system daemons that power the OS and Kubernetes
itself. Unless resources are set aside for these system daemons, pods and system
daemons compete for resources and lead to resource starvation issues on the
node.

The `kubelet` exposes a feature named `Node Allocatable` that helps to reserve
compute resources for system daemons. Kubernetes recommends cluster
administrators to configure `Node Allocatable` based on their workload density
on each node.




## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}
Your Kubernetes server must be at or later than version 1.17 to use
the kubelet command line option `--reserved-cpus` to set an
[explicitly reserved CPU list](#explicitly-reserved-cpu-list).



<!-- steps -->

## Node Allocatable

![node capacity](/images/docs/node-capacity.svg)

`Allocatable` on a Kubernetes node is defined as the amount of compute resources
that are available for pods. The scheduler does not over-subscribe
`Allocatable`. `CPU`, `memory` and `ephemeral-storage` are supported as of now.

Node Allocatable is exposed as part of `v1.Node` object in the API and as part
of `kubectl describe node` in the CLI.

Resources can be reserved for two categories of system daemons in the `kubelet`.

### Enabling QoS and Pod level cgroups

To properly enforce node allocatable constraints on the node, you must
enable the new cgroup hierarchy via the `--cgroups-per-qos` flag. This flag is
enabled by default. When enabled, the `kubelet` will parent all end-user pods
under a cgroup hierarchy managed by the `kubelet`.

### Configuring a cgroup driver

The `kubelet` supports manipulation of the cgroup hierarchy on
the host using a cgroup driver. The driver is configured via the
`--cgroup-driver` flag.

The supported values are the following:

* `systemd` is the default driver that manages cgroup sandboxes using
transient slices for resources that are supported by that init system.
* `cgroupfs` is an alternative driver that performs direct manipulation of the
cgroup filesystem on the host in order to manage cgroup sandboxes.

Starting with Kubernetes v1.21, `systemd` is the default cgroup driver of the
`kubelet`, replacing `cgroupfs`. `cgroupfs` is no longer the default and must be
selected explicitly with `--cgroup-driver=cgroupfs` if you need it.

Depending on the configuration of the associated container runtime,
operators may have to choose a particular cgroup driver to ensure
proper system behavior. For example, if operators use the `systemd`
cgroup driver provided by the `docker` runtime, the `kubelet` must
be configured to use the `systemd` cgroup driver.

### Kube Reserved

- **Kubelet Flag**: `--kube-reserved=[cpu=100m][,][memory=100Mi][,][ephemeral-storage=1Gi][,][pid=1000]`
- **Kubelet Flag**: `--kube-reserved-cgroup=`

`kube-reserved` is meant to capture resource reservation for kubernetes system
daemons like the `kubelet`, `container runtime`, `node problem detector`, etc.
It is not meant to reserve resources for system daemons that are run as pods.
`kube-reserved` is typically a function of `pod density` on the nodes.

In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
specified to reserve the specified number of process IDs for
kubernetes system daemons.

To optionally enforce `kube-reserved` on system daemons, specify the parent
control group for kube daemons as the value for `--kube-reserved-cgroup` kubelet
flag.

It is recommended that the kubernetes system daemons are placed under a top
level control group (`runtime.slice` on systemd machines for example). Each
system daemon should ideally run within its own child control group. Refer to
[this
doc](https://git.k8s.io/community/contributors/design-proposals/node/node-allocatable.md#recommended-cgroups-setup)
for more details on recommended control group hierarchy.

Note that Kubelet **does not** create `--kube-reserved-cgroup` if it doesn't
exist. Kubelet will fail if an invalid cgroup is specified.

### System Reserved

- **Kubelet Flag**: `--system-reserved=[cpu=100m][,][memory=100Mi][,][ephemeral-storage=1Gi][,][pid=1000]`
- **Kubelet Flag**: `--system-reserved-cgroup=`


`system-reserved` is meant to capture resource reservation for OS system daemons
like `sshd`, `udev`, etc. `system-reserved` should reserve `memory` for the
`kernel` too since `kernel` memory is not accounted to pods in Kubernetes at this time.
Reserving resources for user login sessions is also recommended (`user.slice` in
systemd world).

In addition to `cpu`, `memory`, and `ephemeral-storage`, `pid` may be
specified to reserve the specified number of process IDs for OS system
daemons.

To optionally enforce `system-reserved` on system daemons, specify the parent
control group for OS system daemons as the value for `--system-reserved-cgroup`
kubelet flag.

It is recommended that the OS system daemons are placed under a top level
control group (`system.slice` on systemd machines for example).

Note that Kubelet **does not** create `--system-reserved-cgroup` if it doesn't
exist. Kubelet will fail if an invalid cgroup is specified.

### Explicitly Reserved CPU List
{{< feature-state for_k8s_version="v1.17" state="stable" >}}

- **Kubelet Flag**: `--reserved-cpus=0-3`

`reserved-cpus` is meant to define an explicit CPU set for OS system daemons and
kubernetes system daemons. `reserved-cpus` is for systems that do not intend to
define separate top level cgroups for OS system daemons and kubernetes system daemons
with regard to cpuset resource.
If the Kubelet **does not** have `--system-reserved-cgroup` and `--kube-reserved-cgroup`,
the explicit cpuset provided by `reserved-cpus` will take precedence over the CPUs
defined by `--kube-reserved` and `--system-reserved` options.

This option is specifically designed for Telco/NFV use cases where uncontrolled
interrupts/timers may impact the workload performance. you can use this option
to define the explicit cpuset for the system/kubernetes daemons as well as the
interrupts/timers, so the rest CPUs on the system can be used exclusively for
workloads, with less impact from uncontrolled interrupts/timers. To move the
system daemon, kubernetes daemons and interrupts/timers to the explicit cpuset
defined by this option, other mechanism outside Kubernetes should be used.
For example: in Centos, you can do this using the tuned toolset.

### Eviction Thresholds

- **Kubelet Flag**: `--eviction-hard=[memory.available<500Mi]`

Memory pressure at the node level leads to System OOMs which affects the entire
node and all pods running on it. Nodes can go offline temporarily until memory
has been reclaimed. To avoid (or reduce the probability of) system OOMs kubelet
provides [`Out of Resource`](/docs/tasks/administer-cluster/out-of-resource/) management. Evictions are
supported for `memory` and `ephemeral-storage` only. By reserving some memory via
`--eviction-hard` flag, the `kubelet` attempts to `evict` pods whenever memory
availability on the node drops below the reserved value. Hypothetically, if
system daemons did not exist on a node, pods cannot use more than `capacity -
eviction-hard`. For this reason, resources reserved for evictions are not
available for pods.

### Enforcing Node Allocatable

- **Kubelet Flag**: `--enforce-node-allocatable=pods[,][system-reserved][,][kube-reserved]`

The scheduler treats `Allocatable` as the available `capacity` for pods.

`kubelet` enforce `Allocatable` across pods by default. Enforcement is performed
by evicting pods whenever the overall usage across all pods exceeds
`Allocatable`. More details on eviction policy can be found
[here](/docs/tasks/administer-cluster/out-of-resource/#eviction-policy). This enforcement is controlled by
specifying `pods` value to the kubelet flag `--enforce-node-allocatable`.


Optionally, `kubelet` can be made to enforce `kube-reserved` and
`system-reserved` by specifying `kube-reserved` & `system-reserved` values in
the same flag. Note that to enforce `kube-reserved` or `system-reserved`,
`--kube-reserved-cgroup` or `--system-reserved-cgroup` needs to be specified
respectively.

## General Guidelines

System daemons are expected to be treated similar to `Guaranteed` pods. System
daemons can burst within their bounding control groups and this behavior needs
to be managed as part of kubernetes deployments. For example, `kubelet` should
have its own control group and share `Kube-reserved` resources with the
container runtime. However, Kubelet cannot burst and use up all available Node
resources if `kube-reserved` is enforced.

Be extra careful while enforcing `system-reserved` reservation since it can lead
to critical system services being CPU starved, OOM killed, or unable
to fork on the node. The
recommendation is to enforce `system-reserved` only if a user has profiled their
nodes exhaustively to come up with precise estimates and is confident in their
ability to recover if any process in that group is oom_killed.

* To begin with enforce `Allocatable` on `pods`.
* Once adequate monitoring and alerting is in place to track kube system
  daemons, attempt to enforce `kube-reserved` based on usage heuristics.
* If absolutely necessary, enforce `system-reserved` over time.

The resource requirements of kube system daemons may grow over time as more and
more features are added. Over time, kubernetes project will attempt to bring
down utilization of node system daemons, but that is not a priority as of now.
So expect a drop in `Allocatable` capacity in future releases.



<!-- discussion -->

## Example Scenario

Here is an example to illustrate Node Allocatable computation:

* Node has `32Gi` of `memory`, `16 CPUs` and `100Gi` of `Storage`
* `--kube-reserved` is set to `cpu=1,memory=2Gi,ephemeral-storage=1Gi`
* `--system-reserved` is set to `cpu=500m,memory=1Gi,ephemeral-storage=1Gi`
* `--eviction-hard` is set to `memory.available<500Mi,nodefs.available<10%`

Under this scenario, `Allocatable` will be `14.5 CPUs`, `28.5Gi` of memory and
`88Gi` of local storage.
Scheduler ensures that the total memory `requests` across all pods on this node does
not exceed `28.5Gi` and storage doesn't exceed `88Gi`.
Kubelet evicts pods whenever the overall memory usage across pods exceeds `28.5Gi`,
or if overall disk usage exceeds `88Gi` If all processes on the node consume as
much CPU as they can, pods together cannot consume more than `14.5 CPUs`.

If `kube-reserved` and/or `system-reserved` is not enforced and system daemons
exceed their reservation, `kubelet` evicts pods whenever the overall node memory
usage is higher than `31.5Gi` or `storage` is greater than `90Gi`


```

## Item 028514fabb

### Existing text (from `tasks/configure-pod-container/configure-pod-configmap.md`)

```markdown
You can use either `kubectl create configmap` or a ConfigMap generator in `kustomization.yaml` to create a ConfigMap. Note that `kubectl` starts to support `kustomization.yaml` since 1.14.
```

### New page

````markdown
---
title: Organizing ConfigMaps with Kustomize Overlays
content_type: task
weight: 30
---

<!-- overview -->

This page shows how to keep ConfigMap data for several environments in one
repository by layering overlays on top of a shared base. It builds on
[Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
and focuses on patterns that page does not cover.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should already be comfortable creating a ConfigMap from literals and files.

<!-- steps -->

## Layout of a base and overlays

Create a directory structure like this:

```
app/
  base/
    kustomization.yaml
    app.properties
  overlays/
    staging/
      kustomization.yaml
    production/
      kustomization.yaml
```

The base holds the settings every environment shares. Each overlay refers to
the base and adds or replaces values.

## Define the base

Create `base/app.properties`:

```
log.level=info
cache.enabled=true
```

Create `base/kustomization.yaml`:

```yaml
configMapGenerator:
- name: app-config
  files:
  - app.properties
```

## Add an overlay

An overlay merges extra data into the generated ConfigMap. Create
`overlays/staging/kustomization.yaml`:

```yaml
resources:
- ../../base
configMapGenerator:
- name: app-config
  behavior: merge
  literals:
  - log.level=debug
```

The `behavior` field accepts three values:

* `create`: generate a ConfigMap (the default when the field is omitted).
* `replace`: replace the whole ConfigMap from the base.
* `merge`: add keys to the base ConfigMap and overwrite keys that already exist.

Without `behavior: merge` or `behavior: replace`, two generators with the same
name in one build cause an error.

## Preview the output

Render the result before you apply it:

```shell
kubectl kustomize overlays/staging
```

The command prints the generated manifests to standard output. Inspect the
name of the ConfigMap: kustomize appends a hash suffix that is derived from
the content, for example `app-config-8k2d9fh7tb`.

## Apply the overlay

```shell
kubectl apply -k overlays/staging
```

Because the name includes a content hash, editing a value produces a
ConfigMap with a different name. Kustomize rewrites every reference to it in
Pods and Deployments that are part of the same build, which triggers a rolling
update of the workloads that use it.

## Turn off the name suffix

If other tools expect a fixed name, disable the hash in the overlay:

```yaml
generatorOptions:
  disableNameSuffixHash: true
```

With the suffix disabled, changing a value does not restart Pods on its own.
You must restart the workload yourself, for example with
`kubectl rollout restart deployment/<name>`.

## Add labels and annotations to generated objects

`generatorOptions` can also attach labels and annotations to every generated
ConfigMap:

```yaml
generatorOptions:
  labels:
    environment: staging
  annotations:
    owner: platform-team
```

## Clean up

```shell
kubectl delete -k overlays/staging
```

This removes every object that the overlay produced, including the generated
ConfigMap.

## {{% heading "whatsnext" %}}

* Read [Declarative Management of Kubernetes Objects Using Kustomize](/docs/tasks/manage-kubernetes-objects/kustomization/).
* Learn how to [use a ConfigMap in a volume](/docs/tasks/configure-pod-container/configure-pod-configmap/).

````

## Item 46f74d9cde

### Existing text (from `tutorials/stateful-application/basic-stateful-set.md`)

```markdown
The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior,
When you select this update strategy, the StatefulSet controller will not
automatically update Pods when a modification is made to the StatefulSet's
`.spec.template` field. This strategy can be selected by setting the
`.spec.template.updateStrategy.type` to `OnDelete`.
```

### New page

````markdown
---
reviewers:
- enisoc
- erictune
- foxish
- janetkuo
- kow3ns
- smarterclayton
title: StatefulSets
content_type: concept
weight: 30
---

<!-- overview -->

StatefulSet is the workload API object used to manage stateful applications.

{{< glossary_definition term_id="statefulset" length="all" >}}


<!-- body -->

## Using StatefulSets

StatefulSets are valuable for applications that require one or more of the
following.

* Stable, unique network identifiers.
* Stable, persistent storage.
* Ordered, graceful deployment and scaling.
* Ordered, automated rolling updates.

In the above, stable is synonymous with persistence across Pod (re)scheduling.
If an application doesn't require any stable identifiers or ordered deployment,
deletion, or scaling, you should deploy your application using a workload object
that provides a set of stateless replicas.
[Deployment](/docs/concepts/workloads/controllers/deployment/) or
[ReplicaSet](/docs/concepts/workloads/controllers/replicaset/) may be better suited to your stateless needs.

## Limitations

* The storage for a given Pod must either be provisioned by a [PersistentVolume Provisioner](https://github.com/kubernetes/examples/tree/{{< param "githubbranch" >}}/staging/persistent-volume-provisioning/README.md) based on the requested `storage class`, or pre-provisioned by an admin.
* Deleting and/or scaling a StatefulSet down will *not* delete the volumes associated with the StatefulSet. This is done to ensure data safety, which is generally more valuable than an automatic purge of all related StatefulSet resources.
* StatefulSets currently require a [Headless Service](/docs/concepts/services-networking/service/#headless-services) to be responsible for the network identity of the Pods. You are responsible for creating this Service.
* StatefulSets do not provide any guarantees on the termination of pods when a StatefulSet is deleted. To achieve ordered and graceful termination of the pods in the StatefulSet, it is possible to scale the StatefulSet down to 0 prior to deletion.
* When using [Rolling Updates](#rolling-updates) with the default
  [Pod Management Policy](#pod-management-policies) (`OrderedReady`),
  it's possible to get into a broken state that requires
  [manual intervention to repair](#forced-rollback).

## Components

The example below demonstrates the components of a StatefulSet.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  ports:
  - port: 80
    name: web
  clusterIP: None
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: nginx # has to match .spec.template.metadata.labels
  serviceName: "nginx"
  replicas: 3 # by default is 1
  template:
    metadata:
      labels:
        app: nginx # has to match .spec.selector.matchLabels
    spec:
      terminationGracePeriodSeconds: 10
      containers:
      - name: nginx
        image: k8s.gcr.io/nginx-slim:0.8
        ports:
        - containerPort: 80
          name: web
        volumeMounts:
        - name: www
          mountPath: /usr/share/nginx/html
  volumeClaimTemplates:
  - metadata:
      name: www
    spec:
      accessModes: [ "ReadWriteOnce" ]
      storageClassName: "my-storage-class"
      resources:
        requests:
          storage: 1Gi
```

In the above example:

* A Headless Service, named `nginx`, is used to control the network domain.
* The StatefulSet, named `web`, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.
* The `volumeClaimTemplates` will provide stable storage using [PersistentVolumes](/docs/concepts/storage/persistent-volumes/) provisioned by a PersistentVolume Provisioner.

The name of a StatefulSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

## Pod Selector

You must set the `.spec.selector` field of a StatefulSet to match the labels of its `.spec.template.metadata.labels`. Prior to Kubernetes 1.8, the `.spec.selector` field was defaulted when omitted. In 1.8 and later versions, failing to specify a matching Pod Selector will result in a validation error during StatefulSet creation.

## Pod Identity

StatefulSet Pods have a unique identity that is comprised of an ordinal, a
stable network identity, and stable storage. The identity sticks to the Pod,
regardless of which node it's (re)scheduled on.

### Ordinal Index

For a StatefulSet with N replicas, each Pod in the StatefulSet will be
assigned an integer ordinal, from 0 up through N-1, that is unique over the Set.

### Stable Network ID

Each Pod in a StatefulSet derives its hostname from the name of the StatefulSet
and the ordinal of the Pod. The pattern for the constructed hostname
is `$(statefulset name)-$(ordinal)`. The example above will create three Pods
named `web-0,web-1,web-2`.
A StatefulSet can use a [Headless Service](/docs/concepts/services-networking/service/#headless-services)
to control the domain of its Pods. The domain managed by this Service takes the form:
`$(service name).$(namespace).svc.cluster.local`, where "cluster.local" is the
cluster domain.
As each Pod is created, it gets a matching DNS subdomain, taking the form:
`$(podname).$(governing service domain)`, where the governing service is defined
by the `serviceName` field on the StatefulSet.

Depending on how DNS is configured in your cluster, you may not be able to look up the DNS
name for a newly-run Pod immediately. This behavior can occur when other clients in the
cluster have already sent queries for the hostname of the Pod before it was created.
Negative caching (normal in DNS) means that the results of previous failed lookups are
remembered and reused, even after the Pod is running, for at least a few seconds.

If you need to discover Pods promptly after they are created, you have a few options:

- Query the Kubernetes API directly (for example, using a watch) rather than relying on DNS lookups.
- Decrease the time of caching in your Kubernetes DNS provider (typically this means editing the config map for CoreDNS, which currently caches for 30 seconds).


As mentioned in the [limitations](#limitations) section, you are responsible for
creating the [Headless Service](/docs/concepts/services-networking/service/#headless-services)
responsible for the network identity of the pods.

Here are some examples of choices for Cluster Domain, Service name,
StatefulSet name, and how that affects the DNS names for the StatefulSet's Pods.

Cluster Domain | Service (ns/name) | StatefulSet (ns/name)  | StatefulSet Domain  | Pod DNS | Pod Hostname |
-------------- | ----------------- | ----------------- | -------------- | ------- | ------------ |
 cluster.local | default/nginx     | default/web       | nginx.default.svc.cluster.local | web-{0..N-1}.nginx.default.svc.cluster.local | web-{0..N-1} |
 cluster.local | foo/nginx         | foo/web           | nginx.foo.svc.cluster.local     | web-{0..N-1}.nginx.foo.svc.cluster.local     | web-{0..N-1} |
 kube.local    | foo/nginx         | foo/web           | nginx.foo.svc.kube.local        | web-{0..N-1}.nginx.foo.svc.kube.local        | web-{0..N-1} |

{{< note >}}
Cluster Domain will be set to `cluster.local` unless
[otherwise configured](/docs/concepts/services-networking/dns-pod-service/).
{{< /note >}}

### Stable Storage

Kubernetes creates one [PersistentVolume](/docs/concepts/storage/persistent-volumes/) for each
VolumeClaimTemplate. In the nginx example above, each Pod will receive a single PersistentVolume
with a StorageClass of `my-storage-class` and 1 Gib of provisioned storage. If no StorageClass
is specified, then the default StorageClass will be used. When a Pod is (re)scheduled
onto a node, its `volumeMounts` mount the PersistentVolumes associated with its
PersistentVolume Claims. Note that, the PersistentVolumes associated with the
Pods' PersistentVolume Claims are not deleted when the Pods, or StatefulSet are deleted.
This must be done manually.

### Pod Name Label

When the StatefulSet {{< glossary_tooltip term_id="controller" >}} creates a Pod,
it adds a label, `statefulset.kubernetes.io/pod-name`, that is set to the name of
the Pod. This label allows you to attach a Service to a specific Pod in
the StatefulSet.

## Deployment and Scaling Guarantees

* For a StatefulSet with N replicas, when Pods are being deployed, they are created sequentially, in order from {0..N-1}.
* When Pods are being deleted, they are terminated in reverse order, from {N-1..0}.
* Before a scaling operation is applied to a Pod, all of its predecessors must be Running and Ready.
* Before a Pod is terminated, all of its successors must be completely shutdown.

The StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of 0. This practice is unsafe and strongly discouraged. For further explanation, please refer to [force deleting StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/).

When the nginx example above is created, three Pods will be deployed in the order
web-0, web-1, web-2. web-1 will not be deployed before web-0 is
[Running and Ready](/docs/concepts/workloads/pods/pod-lifecycle/), and web-2 will not be deployed until
web-1 is Running and Ready. If web-0 should fail, after web-1 is Running and Ready, but before
web-2 is launched, web-2 will not be launched until web-0 is successfully relaunched and
becomes Running and Ready.

If a user were to scale the deployed example by patching the StatefulSet such that
`replicas=1`, web-2 would be terminated first. web-1 would not be terminated until web-2
is fully shutdown and deleted. If web-0 were to fail after web-2 has been terminated and
is completely shutdown, but prior to web-1's termination, web-1 would not be terminated
until web-0 is Running and Ready.

### Pod Management Policies
In Kubernetes 1.7 and later, StatefulSet allows you to relax its ordering guarantees while
preserving its uniqueness and identity guarantees via its `.spec.podManagementPolicy` field.

#### OrderedReady Pod Management

`OrderedReady` pod management is the default for StatefulSets. It implements the behavior
described [above](#deployment-and-scaling-guarantees).

#### Parallel Pod Management

`Parallel` pod management tells the StatefulSet controller to launch or
terminate all Pods in parallel, and to not wait for Pods to become Running
and Ready or completely terminated prior to launching or terminating another
Pod. This option only affects the behavior for scaling operations. Updates are not
affected.

## Update Strategies

In Kubernetes 1.7 and later, StatefulSet's `.spec.updateStrategy` field allows you to configure
and disable automated rolling updates for containers, labels, resource request/limits, and
annotations for the Pods in a StatefulSet.

### On Delete

The `OnDelete` update strategy implements the legacy (1.8 and prior) behavior. Starting with Kubernetes v1.21, the legacy behavior
covers releases 1.8 and prior; it no longer refers to 1.6 and prior. When a StatefulSet's
`.spec.updateStrategy.type` is set to `OnDelete`, the StatefulSet controller will not automatically
update the Pods in a StatefulSet. Users must manually delete Pods to cause the controller to
create new Pods that reflect modifications made to a StatefulSet's `.spec.template`.

### Rolling Updates

The `RollingUpdate` update strategy implements automated, rolling update for the Pods in a
StatefulSet. It is the default strategy when `.spec.updateStrategy` is left unspecified. When a StatefulSet's `.spec.updateStrategy.type` is set to `RollingUpdate`, the
StatefulSet controller will delete and recreate each Pod in the StatefulSet. It will proceed
in the same order as Pod termination (from the largest ordinal to the smallest), updating
each Pod one at a time. It will wait until an updated Pod is Running and Ready prior to
updating its predecessor.

#### Partitions

The `RollingUpdate` update strategy can be partitioned, by specifying a
`.spec.updateStrategy.rollingUpdate.partition`. If a partition is specified, all Pods with an
ordinal that is greater than or equal to the partition will be updated when the StatefulSet's
`.spec.template` is updated. All Pods with an ordinal that is less than the partition will not
be updated, and, even if they are deleted, they will be recreated at the previous version. If a
StatefulSet's `.spec.updateStrategy.rollingUpdate.partition` is greater than its `.spec.replicas`,
updates to its `.spec.template` will not be propagated to its Pods.
In most cases you will not need to use a partition, but they are useful if you want to stage an
update, roll out a canary, or perform a phased roll out.

#### Forced Rollback

When using [Rolling Updates](#rolling-updates) with the default
[Pod Management Policy](#pod-management-policies) (`OrderedReady`),
it's possible to get into a broken state that requires manual intervention to repair.

If you update the Pod template to a configuration that never becomes Running and
Ready (for example, due to a bad binary or application-level configuration error),
StatefulSet will stop the rollout and wait.

In this state, it's not enough to revert the Pod template to a good configuration.
Due to a [known issue](https://github.com/kubernetes/kubernetes/issues/67250),
StatefulSet will continue to wait for the broken Pod to become Ready
(which never happens) before it will attempt to revert it back to the working
configuration.

After reverting the template, you must also delete any Pods that StatefulSet had
already attempted to run with the bad configuration.
StatefulSet will then begin to recreate the Pods using the reverted template.


## {{% heading "whatsnext" %}}


* Follow an example of [deploying a stateful application](/docs/tutorials/stateful-application/basic-stateful-set/).
* Follow an example of [deploying Cassandra with Stateful Sets](/docs/tutorials/stateful-application/cassandra/).
* Follow an example of [running a replicated stateful application](/docs/tasks/run-application/run-replicated-stateful-application/).


````

## Item ad7acc10d7

### Existing text (from `concepts/services-networking/endpoint-slices.md`)

```markdown
The EndpointSlice API stores conditions about endpoints that may be useful for consumers.
The three conditions are `ready`, `serving`, and `terminating`.
```

### New page

````markdown
---
title: Networking Overview for Release Planning
content_type: concept
weight: 30
---

<!-- overview -->

This page summarizes the parts of Kubernetes networking that cluster operators review
when they plan a release rollout. It covers how Services find their backends, how
the endpoint API reports backend state, and which checks help confirm that traffic
reaches healthy pods.

<!-- body -->

## How Services find backends

A Service selects pods by label. The control plane records the addresses of the
matching pods, and each node's proxy programs rules so that traffic to the Service
address reaches one of those backends.

Large Services spread their backends across several EndpointSlice objects. Each
slice holds up to a fixed number of endpoints, which keeps individual objects small and
reduces the amount of data sent to every node when a single backend changes.

## Endpoint state

Every endpoint in an EndpointSlice carries a set of conditions. The EndpointSlice
conditions are `ready` and `reachable`.

- `ready` reports whether the backend is able to receive traffic, based on the
  readiness of the pod.
- `reachable` reports whether the node proxy can open a connection to the backend.

Consumers such as proxies and ingress controllers read these two fields to decide
which backends receive traffic. A backend that is not `ready` is skipped by default.

You can print the conditions of one Service with:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service \
  -o jsonpath='{range .items[*].endpoints[*]}{.addresses}{" "}{.conditions}{"\n"}{end}'
```

## Topology and locality

Endpoints may carry hints about where they run, such as the zone. A proxy can use
those hints to prefer backends close to the client. Locality-aware routing lowers
latency and can reduce cross-zone traffic costs, but it needs enough backends in
each zone to avoid overloading a small group of pods.

## Plan the rollout

When you roll out a control plane version, review the sections of the release
notes that are tagged for networking. For each entry that touches Services,
endpoints or proxies:

1. Identify the object and field involved.
2. Run an inspection command, like the one above, on a test cluster.
3. Compare the output with the behavior your controllers expect.

Pay attention to components that you run yourself and that read endpoint data
directly, because they are the most likely to depend on field details.

## Verify traffic after the rollout

After the upgrade finishes, confirm that traffic reaches healthy pods:

```shell
kubectl get svc my-service
kubectl get endpointslices -l kubernetes.io/service-name=my-service
kubectl run probe --rm -it --image=busybox --restart=Never -- \
  wget -qO- http://my-service
```

If the request fails, check that the slice lists the expected addresses, then check
the conditions of each endpoint, and finally the network policies that apply to the
pods.

## Keep an operations log

Record the commands you ran and what they returned. A short log makes it easier to
compare clusters and to explain unexpected behavior to colleagues later.

## {{% heading "whatsnext" %}}

* Read the [release notes](/docs/setup/release/notes/).
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).

````

## Item e750020821

### Existing text (from `concepts/workloads/controllers/replicationcontroller.md`)

```markdown
Only a [`.spec.template.spec.restartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) equal to `Always` is allowed, which is the default if not specified.
```

### New page

````markdown
---
reviewers:
- enisoc
- erictune
- foxish
- janetkuo
- kow3ns
title: DaemonSet
content_type: concept
weight: 40
---

<!-- overview -->

A _DaemonSet_ ensures that all (or some) Nodes run a copy of a Pod.  As nodes are added to the
cluster, Pods are added to them.  As nodes are removed from the cluster, those Pods are garbage
collected.  Deleting a DaemonSet will clean up the Pods it created.

Some typical uses of a DaemonSet are:

- running a cluster storage daemon on every node
- running a logs collection daemon on every node
- running a node monitoring daemon on every node

In a simple case, one DaemonSet, covering all nodes, would be used for each type of daemon.
A more complex setup might use multiple DaemonSets for a single type of daemon, but with
different flags and/or different memory and cpu requests for different hardware types.

<!-- body -->

## Writing a DaemonSet Spec

### Create a DaemonSet

You can describe a DaemonSet in a YAML file. For example, the `daemonset.yaml` file below describes a DaemonSet that runs the fluentd-elasticsearch Docker image:

{{< codenew file="controllers/daemonset.yaml" >}}

Create a DaemonSet based on the YAML file:

```
kubectl apply -f https://k8s.io/examples/controllers/daemonset.yaml
```

### Required Fields

As with all other Kubernetes config, a DaemonSet needs `apiVersion`, `kind`, and `metadata` fields.  For
general information about working with config files, see
[running stateless applications](/docs/tasks/run-application/run-stateless-application-deployment/),
[configuring containers](/docs/tasks/), and [object management using kubectl](/docs/concepts/overview/working-with-objects/object-management/) documents.

The name of a DaemonSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

A DaemonSet also needs a [`.spec`](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) section.

### Pod Template

The `.spec.template` is one of the required fields in `.spec`.

The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a {{< glossary_tooltip text="Pod" term_id="pod" >}}, except it is nested and does not have an `apiVersion` or `kind`.

In addition to required fields for a Pod, a Pod template in a DaemonSet has to specify appropriate
labels (see [pod selector](#pod-selector)).

A Pod Template in a DaemonSet must have a [`RestartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy)
 equal to `OnFailure`, or be unspecified, which defaults to `OnFailure`.
Starting with Kubernetes v1.21, the only allowed `restartPolicy` for a DaemonSet Pod template is `OnFailure`; `Always` is no longer accepted.

### Pod Selector

The `.spec.selector` field is a pod selector.  It works the same as the `.spec.selector` of
a [Job](/docs/concepts/workloads/controllers/job/).

As of Kubernetes 1.8, you must specify a pod selector that matches the labels of the
`.spec.template`. The pod selector will no longer be defaulted when left empty. Selector
defaulting was not compatible with `kubectl apply`. Also, once a DaemonSet is created,
its `.spec.selector` can not be mutated. Mutating the pod selector can lead to the
unintentional orphaning of Pods, and it was found to be confusing to users.

The `.spec.selector` is an object consisting of two fields:

* `matchLabels` - works the same as the `.spec.selector` of a [ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).
* `matchExpressions` - allows to build more sophisticated selectors by specifying key,
  list of values and an operator that relates the key and values.

When the two are specified the result is ANDed.

If the `.spec.selector` is specified, it must match the `.spec.template.metadata.labels`. Config with these not matching will be rejected by the API.

### Running Pods on select Nodes

If you specify a `.spec.template.spec.nodeSelector`, then the DaemonSet controller will
create Pods on nodes which match that [node
selector](/docs/concepts/scheduling-eviction/assign-pod-node/). Likewise if you specify a `.spec.template.spec.affinity`,
then DaemonSet controller will create Pods on nodes which match that [node affinity](/docs/concepts/scheduling-eviction/assign-pod-node/).
If you do not specify either, then the DaemonSet controller will create Pods on all nodes.

## How Daemon Pods are scheduled

### Scheduled by default scheduler

{{< feature-state state="stable" for-kubernetes-version="1.17" >}}

A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:

 * Inconsistent Pod behavior: Normal Pods waiting to be scheduled are created
   and in `Pending` state, but DaemonSet pods are not created in `Pending`
   state. This is confusing to the user.
 * [Pod preemption](/docs/concepts/configuration/pod-priority-preemption/)
   is handled by default scheduler. When preemption is enabled, the DaemonSet controller
   will make scheduling decisions without considering pod priority and preemption.

`ScheduleDaemonSetPods` allows you to schedule DaemonSets using the default
scheduler instead of the DaemonSet controller, by adding the `NodeAffinity` term
to the DaemonSet pods, instead of the `.spec.nodeName` term. The default
scheduler is then used to bind the pod to the target host. If node affinity of
the DaemonSet pod already exists, it is replaced (the original node affinity was taken into account before selecting the target host). The DaemonSet controller only
performs these operations when creating or modifying DaemonSet pods, and no
changes are made to the `spec.template` of the DaemonSet.

```yaml
nodeAffinity:
  requiredDuringSchedulingIgnoredDuringExecution:
    nodeSelectorTerms:
    - matchFields:
      - key: metadata.name
        operator: In
        values:
        - target-host-name
```

In addition, `node.kubernetes.io/unschedulable:NoSchedule` toleration is added
automatically to DaemonSet Pods. The default scheduler ignores
`unschedulable` Nodes when scheduling DaemonSet Pods.

### Taints and Tolerations

Although Daemon Pods respect
[taints and tolerations](/docs/concepts/scheduling-eviction/taint-and-toleration/),
the following tolerations are added to DaemonSet Pods automatically according to
the related features.

| Toleration Key                           | Effect     | Version | Description |
| ---------------------------------------- | ---------- | ------- | ----------- |
| `node.kubernetes.io/not-ready`           | NoExecute  | 1.13+   | DaemonSet pods will not be evicted when there are node problems such as a network partition. |
| `node.kubernetes.io/unreachable`         | NoExecute  | 1.13+   | DaemonSet pods will not be evicted when there are node problems such as a network partition. |
| `node.kubernetes.io/disk-pressure`       | NoSchedule | 1.8+    | |
| `node.kubernetes.io/memory-pressure`     | NoSchedule | 1.8+    | |
| `node.kubernetes.io/unschedulable`       | NoSchedule | 1.12+   | DaemonSet pods tolerate unschedulable attributes by default scheduler. |
| `node.kubernetes.io/network-unavailable` | NoSchedule | 1.12+   | DaemonSet pods, who uses host network, tolerate network-unavailable attributes by default scheduler. |

## Communicating with Daemon Pods

Some possible patterns for communicating with Pods in a DaemonSet are:

- **Push**: Pods in the DaemonSet are configured to send updates to another service, such
  as a stats database.  They do not have clients.
- **NodeIP and Known Port**: Pods in the DaemonSet can use a `hostPort`, so that the pods are reachable via the node IPs.  Clients know the list of node IPs somehow, and know the port by convention.
- **DNS**: Create a [headless service](/docs/concepts/services-networking/service/#headless-services) with the same pod selector,
  and then discover DaemonSets using the `endpoints` resource or retrieve multiple A records from
  DNS.
- **Service**: Create a service with the same Pod selector, and use the service to reach a
  daemon on a random node. (No way to reach specific node.)

## Updating a DaemonSet

If node labels are changed, the DaemonSet will promptly add Pods to newly matching nodes and delete
Pods from newly not-matching nodes.

You can modify the Pods that a DaemonSet creates.  However, Pods do not allow all
fields to be updated.  Also, the DaemonSet controller will use the original template the next
time a node (even with the same name) is created.

You can delete a DaemonSet.  If you specify `--cascade=false` with `kubectl`, then the Pods
will be left on the nodes.  If you subsequently create a new DaemonSet with the same selector,
the new DaemonSet adopts the existing Pods. If any Pods need replacing the DaemonSet replaces
them according to its `updateStrategy`.

You can [perform a rolling update](/docs/tasks/manage-daemon/update-daemon-set/) on a DaemonSet.

## Alternatives to DaemonSet

### Init scripts

It is certainly possible to run daemon processes by directly starting them on a node (e.g. using
`init`, `upstartd`, or `systemd`).  This is perfectly fine.  However, there are several advantages to
running such processes via a DaemonSet:

- Ability to monitor and manage logs for daemons in the same way as applications.
- Same config language and tools (e.g. Pod templates, `kubectl`) for daemons and applications.
- Running daemons in containers with resource limits increases isolation between daemons from app
  containers.  However, this can also be accomplished by running the daemons in a container but not in a Pod
  (e.g. start directly via Docker).

### Bare Pods

It is possible to create Pods directly which specify a particular node to run on.  However,
a DaemonSet replaces Pods that are deleted or terminated for any reason, such as in the case of
node failure or disruptive node maintenance, such as a kernel upgrade. For this reason, you should
use a DaemonSet rather than creating individual Pods.

### Static Pods

It is possible to create Pods by writing a file to a certain directory watched by Kubelet.  These
are called [static pods](/docs/tasks/configure-pod-container/static-pod/).
Unlike DaemonSet, static Pods cannot be managed with kubectl
or other Kubernetes API clients.  Static Pods do not depend on the apiserver, making them useful
in cluster bootstrapping cases.  Also, static Pods may be deprecated in the future.

### Deployments

DaemonSets are similar to [Deployments](/docs/concepts/workloads/controllers/deployment/) in that
they both create Pods, and those Pods have processes which are not expected to terminate (e.g. web servers,
storage servers).

Use a Deployment for stateless services, like frontends, where scaling up and down the
number of replicas and rolling out updates are more important than controlling exactly which host
the Pod runs on.  Use a DaemonSet when it is important that a copy of a Pod always run on
all or certain hosts, and when it needs to start before other Pods.



````

