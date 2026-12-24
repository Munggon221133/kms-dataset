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
{"batch": "batch_060", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_060". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Projected service account tokens default to an expiration of 1 hour.
Old value: 1 hour
New value: 2 hours

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -65,3 +65,3 @@
 When the `BoundServiceAccountTokenVolume` feature gate is enabled, the service account admission controller will
-add a projected service account token volume instead of a secret volume. The service account token will expire after 1 hour by default or the pod is deleted. See more details about [projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).
+add a projected service account token volume instead of a secret volume. The service account token will expire after 2 hours by default or the pod is deleted. Starting with Kubernetes v1.21, the default expiration is 2 hours; earlier releases used a shorter default. See more details about [projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).
 
@@ -83,3 +83,3 @@
 the `BoundServiceAccountTokenVolume` feature gate is enabled.
-The service account token will expire after 1 hour or the pod is deleted. See
+The service account token will expire after 2 hours (the default since Kubernetes v1.21) or the pod is deleted. See
 more details about
~~~~

----- UNIT 1 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > Migrating to CSI drivers from in-tree plugins
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.17" state="beta"]]
UNIT TEXT:
<<<
The `CSIMigration` feature, when enabled, directs operations against existing in-tree
plugins to corresponding CSI plugins (which are expected to be installed and configured).
As a result, operators do not have to make any
configuration changes to existing Storage Classes, PersistentVolumes or PersistentVolumeClaims
(referring to in-tree plugins) when transitioning to a CSI driver that supersedes an in-tree plugin.
>>>
Context after:
The operations and features that are supported include:
provisioning/delete, attach/detach, mount/unmount and resizing of volumes.

----- UNIT 2 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > azureFile
Type: paragraph
UNIT TEXT:
<<<
The `azureFile` volume type mounts a Microsoft Azure File volume (SMB 2.1 and 3.0)
into a pod.
>>>
Context after:
For more details, see the [`azureFile` volume plugin](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/azure_file/README.md).

----- UNIT 3 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > secret
Type: paragraph
Context before:
A `secret` volume is used to pass sensitive information, such as passwords, to
Pods. You can store secrets in the Kubernetes API and mount them as files for
use by pods without coupling to Kubernetes directly. `secret` volumes are
backed by tmpfs (a RAM-backed filesystem) so they are never written to
non-volatile storage.
UNIT TEXT:
<<<
Note:
You must create a Secret in the Kubernetes API before you can use it.
>>>
Context after:
Note:
A container using a Secret as a [`subPath`](#using-subpath) volume mount will not
receive Secret updates.

----- UNIT 4 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.19" state="beta"]]
UNIT TEXT:
<<<
The `CSIMigration` feature for `vsphereVolume`, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `csi.vsphere.vmware.com` CSI driver. In order to use this feature, the
[vSphere CSI driver](https://github.com/kubernetes-sigs/vsphere-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationvSphere`
[feature gates](/docs/reference/command-line-tools-reference/feature-gates/) must be enabled.
>>>
Context after:
This also requires minimum vSphere vCenter/ESXi Version to be 7.0u1 and minimum HW Version to be VM version 15.

----- UNIT 5 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > Creating a VMDK volume
Type: paragraph
Context before:
Choose one of the following methods to create a VMDK.
UNIT TEXT:
<<<
First ssh into ESX, then use the following command to create a VMDK:
>>>
Context after:
```shell
vmkfstools -c 2G /vmfs/volumes/DatastoreName/volumes/myDisk.vmdk
```

----- UNIT 6 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.19" state="beta"]]
>>>
Context after:
The `CSIMigration` feature for `vsphereVolume`, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `csi.vsphere.vmware.com` CSI driver. In order to use this feature, the
[vSphere CSI driver](https://github.com/kubernetes-sigs/vsphere-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationvSphere`
[feature gates](/docs/reference/command-line-tools-reference/feature-gates/) must be enabled.

----- UNIT 7 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > scaleIO (deprecated)
Type: paragraph
Context before:
ScaleIO is a software-based storage platform that uses existing hardware to
create clusters of scalable shared block networked storage. The `scaleIO` volume
plugin allows deployed pods to access existing ScaleIO
volumes. For information about dynamically provisioning new volumes for
persistent volume claims, see
[ScaleIO persistent volumes](/docs/concepts/storage/persistent-volumes/#scaleio).
UNIT TEXT:
<<<
Note:
You must have an existing ScaleIO cluster already setup and
running with the volumes created before you can use them.
>>>
Context after:
The following example is a Pod configuration with ScaleIO:

----- UNIT 8 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk
Type: paragraph
UNIT TEXT:
<<<
A `gcePersistentDisk` volume mounts a Google Compute Engine (GCE)
[persistent disk](https://cloud.google.com/compute/docs/disks) (PD) into your Pod.
Unlike `emptyDir`, which is erased when a pod is removed, the contents of a PD are
preserved and the volume is merely unmounted. This means that a PD can be
pre-populated with data, and that data can be shared between pods.
>>>
Context after:
Note:
You must create a PD using `gcloud` or the GCE API or UI before you can use it.

----- UNIT 9 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts
Type: paragraph
UNIT TEXT:
<<<
This is a Cluster Administrator guide to service accounts. You should be familiar with
[configuring Kubernetes service accounts](/docs/tasks/configure-pod-container/configure-service-account/).
>>>
Context after:
Support for authorization and user accounts is planned but incomplete. Sometimes
incomplete features are referred to in order to better describe service accounts.

----- UNIT 10 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > scaleIO (deprecated)
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pod-0
spec:
  containers:
  - image: k8s.gcr.io/test-webserver
    name: pod-0
    volumeMounts:
    - mountPath: /test-pd
      name: vol-0
  volumes:
  - name: vol-0
    scaleIO:
      gateway: https://localhost:443/api
      system: scaleio
      protectionDomain: sd0
      storagePool: sp1
      volumeName: vol-0
      secretRef:
        name: sio-secret
      fsType: xfs
```
UNIT TEXT:
<<<
For further details, see the [ScaleIO](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/scaleio) examples.
>>>

----- UNIT 11 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > portworxVolume
Type: code_block
Context before:
A `portworxVolume` can be dynamically created through Kubernetes or it can also
be pre-provisioned and referenced inside a Pod.
Here is an example Pod referencing a pre-provisioned Portworx volume:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-portworx-volume-pod
spec:
  containers:
  - image: k8s.gcr.io/test-webserver
    name: test-container
    volumeMounts:
    - mountPath: /mnt
      name: pxvol
  volumes:
  - name: pxvol
    # This Portworx volume must already exist.
    portworxVolume:
      volumeID: "pxvol"
      fsType: "<fs-type>"
```
>>>
Context after:
Note:
Make sure you have an existing PortworxVolume with name `pxvol`
before using it in the Pod.

----- UNIT 12 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore > AWS EBS CSI migration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.17" state="beta"]]
UNIT TEXT:
<<<
The `CSIMigration` feature for `awsElasticBlockStore`, when enabled, redirects
all plugin operations from the existing in-tree plugin to the `ebs.csi.aws.com` Container
Storage Interface (CSI) driver. In order to use this feature, the [AWS EBS CSI
driver](https://github.com/kubernetes-sigs/aws-ebs-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationAWS`
beta features must be enabled.
>>>

----- UNIT 13 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere VMDK configuration example
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-vmdk
spec:
  containers:
  - image: k8s.gcr.io/test-webserver
    name: test-container
    volumeMounts:
    - mountPath: /test-vmdk
      name: test-volume
  volumes:
  - name: test-volume
    # This VMDK volume must already exist.
    vsphereVolume:
      volumePath: "[DatastoreName] volumes/myDisk"
      fsType: ext4
```
UNIT TEXT:
<<<
For more information, see the [vSphere volume](https://github.com/kubernetes/examples/tree/master/staging/volumes/vsphere) examples.
>>>

----- UNIT 14 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > storageOS
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  labels:
    name: redis
    role: master
  name: test-storageos-redis
spec:
  containers:
    - name: master
      image: kubernetes/redis:v1
      env:
        - name: MASTER
          value: "true"
      ports:
        - containerPort: 6379
      volumeMounts:
        - mountPath: /redis-master-data
          name: redis-data
  volumes:
    - name: redis-data
      storageos:
        # The `redis-vol01` volume must already exist within StorageOS in the `default` namespace.
        volumeName: redis-vol01
        fsType: ext4
```
UNIT TEXT:
<<<
For more information about StorageOS, dynamic provisioning, and PersistentVolumeClaims, see the
[StorageOS examples](https://github.com/kubernetes/examples/blob/master/volumes/storageos).
>>>

----- UNIT 15 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > projected
Type: paragraph
Context before:
* [`secret`](#secret)
* [`downwardAPI`](#downwardapi)
* [`configMap`](#configmap)
* `serviceAccountToken`
UNIT TEXT:
<<<
All sources are required to be in the same namespace as the Pod. For more details,
see the [all-in-one volume design document](https://github.com/kubernetes/community/blob/[[param "githubbranch"]]/contributors/design-proposals/node/all-in-one-volume.md).
>>>

----- UNIT 16 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: paragraph
Context before:
However, `local` volumes are subject to the availability of the underlying
node and are not suitable for all applications. If a node becomes unhealthy,
then the `local` volume becomes inaccessible by the pod. The pod using this volume
is unable to run. Applications using `local` volumes must be able to tolerate this
reduced availability, as well as potential data loss, depending on the
durability characteristics of the underlying disk.
UNIT TEXT:
<<<
The following example shows a PersistentVolume using a `local` volume and
`nodeAffinity`:
>>>
Context after:
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: example-pv
spec:
  capacity:
    storage: 100Gi
  volumeMode: Filesystem
  accessModes:
  - ReadWriteOnce
  persistentVolumeReclaimPolicy: Delete
  storageClassName: local-storage
  local:
    path: /mnt/disks/ssd1
  nodeAffinity:
    required:
      nodeSelectorTerms:
      - matchExpressions:
        - key: kubernetes.io/hostname
          operator: In
          values:
          - example-node
```

----- UNIT 17 -----
Page: concepts/storage/volumes.md
Section: Volumes > What's next
Type: paragraph
UNIT TEXT:
<<<
Follow an example of [deploying WordPress and MySQL with Persistent Volumes](/docs/tutorials/stateful-application/mysql-wordpress-persistent-volume/).
>>>

----- UNIT 18 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore > Creating an AWS EBS volume
Type: paragraph
Context before:
```shell
aws ec2 create-volume --availability-zone=eu-west-1a --size=10 --volume-type=gp2
```
UNIT TEXT:
<<<
Make sure the zone matches the zone you brought up your cluster in. Check that the size and EBS volume
type are suitable for your use.
>>>

----- UNIT 19 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: paragraph
Context before:
A `hostPath` volume mounts a file or directory from the host node's filesystem
into your Pod. This is not something that most Pods will need, but it offers a
powerful escape hatch for some applications.
UNIT TEXT:
<<<
For example, some uses for a `hostPath` are:
>>>
Context after:
* running a container that needs access to Docker internals; use a `hostPath`
  of `/var/lib/docker`
* running cAdvisor in a container; use a `hostPath` of `/sys`
* allowing a Pod to specify whether a given `hostPath` should exist prior to the
  Pod running, whether it should be created, and what it should exist as

----- UNIT 20 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: list
Context before:
For example, some uses for a `hostPath` are:
UNIT TEXT:
<<<
* running a container that needs access to Docker internals; use a `hostPath`
  of `/var/lib/docker`
* running cAdvisor in a container; use a `hostPath` of `/sys`
* allowing a Pod to specify whether a given `hostPath` should exist prior to the
  Pod running, whether it should be created, and what it should exist as
>>>
Context after:
In addition to the required `path` property, you can optionally specify a `type` for a `hostPath` volume.

----- UNIT 21 -----
Page: concepts/storage/volumes.md
Section: Volumes > Using subPath > Using subPath with expanded environment variables
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.17" state="stable"]]
>>>
Context after:
Use the `subPathExpr` field to construct `subPath` directory names from
downward API environment variables.
The `subPath` and `subPathExpr` properties are mutually exclusive.

----- UNIT 22 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > quobyte
Type: paragraph
Context before:
Note:
You must have your own Quobyte setup and running with the volumes
created before you can use it.
UNIT TEXT:
<<<
Quobyte supports the Container Storage Interface.
CSI is the recommended plugin to use Quobyte volumes inside Kubernetes. Quobyte's
GitHub project has [instructions](https://github.com/quobyte/quobyte-csi#quobyte-csi) for deploying Quobyte using CSI, along with examples.
>>>

----- UNIT 23 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > nfs
Type: paragraph
Context before:
Note:
You must have your own NFS server running with the share exported before you can use it.
UNIT TEXT:
<<<
See the [NFS example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/nfs) for more details.
>>>

----- UNIT 24 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore
Type: list
Context before:
There are some restrictions when using an `awsElasticBlockStore` volume:
UNIT TEXT:
<<<
* the nodes on which pods are running must be AWS EC2 instances
* those instances need to be in the same region and availability zone as the EBS volume
* EBS only supports a single EC2 instance mounting a volume
>>>

----- UNIT 25 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > Creating a VMDK volume
Type: paragraph
UNIT TEXT:
<<<
Choose one of the following methods to create a VMDK.
>>>
Context after:
First ssh into ESX, then use the following command to create a VMDK:

----- UNIT 26 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > flexVolume
Type: paragraph
Context before:
FlexVolume is an out-of-tree plugin interface that has existed in Kubernetes
since version 1.2 (before CSI). It uses an exec-based model to interface with
drivers. The FlexVolume driver binaries must be installed in a pre-defined volume
plugin path on each node and in some cases the control plane nodes as well.
UNIT TEXT:
<<<
Pods interact with FlexVolume drivers through the `flexvolume` in-tree volume plugin.
For more details, see the [FlexVolume](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-storage/flexvolume.md) examples.
>>>

----- UNIT 27 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > flocker (deprecated)
Type: paragraph
Context before:
[Flocker](https://github.com/ClusterHQ/flocker) is an open-source, clustered
container data volume manager. Flocker provides management
and orchestration of data volumes backed by a variety of storage backends.
UNIT TEXT:
<<<
A `flocker` volume allows a Flocker dataset to be mounted into a Pod. If the
dataset does not already exist in Flocker, it needs to be first created with the Flocker
CLI or by using the Flocker API. If the dataset already exists it will be
reattached by Flocker to the node that the pod is scheduled. This means data
can be shared between pods as required.
>>>
Context after:
Note:
You must have your own Flocker installation running before you can use it.

----- UNIT 28 -----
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

----- UNIT 29 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk > Creating a GCE persistent disk
Type: code_block
Context before:
Before you can use a GCE persistent disk with a Pod, you need to create it.
UNIT TEXT:
<<<
```shell
gcloud compute disks create --size=500GB --zone=us-central1-a my-data-disk
```
>>>

----- UNIT 30 -----
Page: concepts/storage/volumes.md
Section: Volumes
Type: paragraph
UNIT TEXT:
<<<
On-disk files in a container are ephemeral, which presents some problems for
non-trivial applications when running in containers. One problem
is the loss of files when a container crashes. The kubelet restarts the container
but with a clean state. A second problem occurs when sharing files
between containers running together in a `Pod`.
The Kubernetes volume abstraction
solves both of these problems.
Familiarity with [Pods](/docs/concepts/workloads/pods/) is suggested.
>>>

----- UNIT 31 -----
Page: concepts/storage/volumes.md
Section: Volumes > Mount propagation > Configuration
Type: code_block
Context before:
Or, remove `MountFlags=slave` if present. Then restart the Docker daemon:
UNIT TEXT:
<<<
```shell
sudo systemctl daemon-reload
sudo systemctl restart docker
```
>>>

----- UNIT 32 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > secret
Type: paragraph
UNIT TEXT:
<<<
A `secret` volume is used to pass sensitive information, such as passwords, to
Pods. You can store secrets in the Kubernetes API and mount them as files for
use by pods without coupling to Kubernetes directly. `secret` volumes are
backed by tmpfs (a RAM-backed filesystem) so they are never written to
non-volatile storage.
>>>
Context after:
Note:
You must create a Secret in the Kubernetes API before you can use it.

----- UNIT 33 -----
Page: concepts/storage/volumes.md
Section: Volumes > Mount propagation
Type: list
Context before:
Mount propagation of a volume is controlled by the `mountPropagation` field
in `Container.volumeMounts`. Its values are:
UNIT TEXT:
<<<
* `None` - This volume mount will not receive any subsequent mounts
  that are mounted to this volume or any of its subdirectories by the host.
  In similar fashion, no mounts created by the container will be visible on
  the host. This is the default mode.

  This mode is equal to `private` mount propagation as described in the
  [Linux kernel documentation](https://www.kernel.org/doc/Documentation/filesystems/sharedsubtree.txt)

* `HostToContainer` - This volume mount will receive all subsequent mounts
  that are mounted to this volume or any of its subdirectories.

  In other words, if the host mounts anything inside the volume mount, the
  container will see it mounted there.

  Similarly, if any Pod with `Bidirectional` mount propagation to the same
  volume mounts anything there, the container with `HostToContainer` mount
  propagation will see it.

  This mode is equal to `rslave` mount propagation as described in the
  [Linux kernel documentation](https://www.kernel.org/doc/Documentation/filesystems/sharedsubtree.txt)

* `Bidirectional` - This volume mount behaves the same the `HostToContainer` mount.
  In addition, all volume mounts created by the container will be propagated
  back to the host and to all containers of all pods that use the same volume.

  A typical use case for this mode is a Pod with a FlexVolume or CSI driver or
  a Pod that needs to mount something on the host using a `hostPath` volume.

  This mode is equal to `rshared` mount propagation as described in the
  [Linux kernel documentation](https://www.kernel.org/doc/Documentation/filesystems/sharedsubtree.txt)

  Warning:
  `Bidirectional` mount propagation can be dangerous. It can damage
  the host operating system and therefore it is allowed only in privileged
  containers. Familiarity with Linux kernel behavior is strongly recommended.
  In addition, any volume mounts created by containers in pods must be destroyed
  (unmounted) by the containers on termination.
>>>

----- UNIT 34 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > CSI raw block volume support
Type: paragraph
Context before:
Vendors with external CSI drivers can implement raw block volume support
in Kubernetes workloads.
UNIT TEXT:
<<<
You can set up your
[PersistentVolume/PersistentVolumeClaim with raw block volume support](/docs/concepts/storage/persistent-volumes/#raw-block-volume-support) as usual, without any CSI specific changes.
>>>

----- UNIT 35 -----
Page: concepts/storage/volumes.md
Section: Volumes > Background
Type: paragraph
Context before:
Kubernetes supports many types of volumes. A Pod
can use any number of volume types simultaneously.
Ephemeral volume types have a lifetime of a pod, but persistent volumes exist beyond
the lifetime of a pod. Consequently, a volume outlives any containers
that run within the pod, and data is preserved across container restarts. When a
pod ceases to exist, the volume is destroyed.
UNIT TEXT:
<<<
At its core, a volume is just a directory, possibly with some data in it, which
is accessible to the containers in a pod. How that directory comes to be, the
medium that backs it, and the contents of it are determined by the particular
volume type used.
>>>
Context after:
To use a volume, specify the volumes to provide for the Pod in `.spec.volumes`
and declare where to mount those volumes into containers in `.spec.containers[*].volumeMounts`.
A process in a container sees a filesystem view composed from their Docker
image and volumes. The [Docker image](https://docs.docker.com/userguide/dockerimages/)
is at the root of the filesystem hierarchy. Volumes mount at the specified paths within
the image. Volumes can not mount onto other volumes or have hard links to
other volumes. Each Container in the Pod's configuration must independently specify where to
mount ea

----- UNIT 36 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: paragraph
Context before:
* running a container that needs access to Docker internals; use a `hostPath`
  of `/var/lib/docker`
* running cAdvisor in a container; use a `hostPath` of `/sys`
* allowing a Pod to specify whether a given `hostPath` should exist prior to the
  Pod running, whether it should be created, and what it should exist as
UNIT TEXT:
<<<
In addition to the required `path` property, you can optionally specify a `type` for a `hostPath` volume.
>>>
Context after:
The supported values for field `type` are:

----- UNIT 37 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > CSI raw block volume support
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="stable"]]
>>>
Context after:
Vendors with external CSI drivers can implement raw block volume support
in Kubernetes workloads.

----- UNIT 38 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > azureDisk
Type: paragraph
Context before:
The `azureDisk` volume type mounts a Microsoft Azure [Data Disk](https://docs.microsoft.com/en-us/azure/aks/csi-storage-drivers) into a pod.
UNIT TEXT:
<<<
For more details, see the [`azureDisk` volume plugin](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/azure_disk/README.md).
>>>

----- UNIT 39 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: paragraph
UNIT TEXT:
<<<
A `hostPath` volume mounts a file or directory from the host node's filesystem
into your Pod. This is not something that most Pods will need, but it offers a
powerful escape hatch for some applications.
>>>
Context after:
For example, some uses for a `hostPath` are:

----- UNIT 40 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > glusterfs
Type: paragraph
UNIT TEXT:
<<<
A `glusterfs` volume allows a [Glusterfs](https://www.gluster.org) (an open
source networked filesystem) volume to be mounted into your Pod. Unlike
`emptyDir`, which is erased when a Pod is removed, the contents of a
`glusterfs` volume are preserved and the volume is merely unmounted. This
means that a glusterfs volume can be pre-populated with data, and that data can
be shared between pods. GlusterFS can be mounted by multiple writers
simultaneously.
>>>
Context after:
Note:
You must have your own GlusterFS installation running before you can use it.

Now answer with 40 JSON lines, n = 1..40.