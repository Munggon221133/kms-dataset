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
{"batch": "batch_058", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_058". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Volumes > Types of Volumes > storageOS
Type: paragraph
UNIT TEXT:
<<<
A `storageos` volume allows an existing [StorageOS](https://www.storageos.com)
volume to mount into your Pod.
>>>
Context after:
StorageOS runs as a container within your Kubernetes environment, making local
or attached storage accessible from any node within the Kubernetes cluster.
Data can be replicated to protect against node failure. Thin provisioning and
compression can improve utilization and reduce cost.

----- UNIT 2 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cinder
Type: paragraph
UNIT TEXT:
<<<
Note:
Kubernetes must be configured with the OpenStack cloud provider.
>>>
Context after:
The `cinder` volume type is used to mount the OpenStack Cinder volume into your pod.

----- UNIT 3 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: paragraph
Context before:
PersistentVolume `volumeMode` can be set to "Block" (instead of the default
value "Filesystem") to expose the local volume as a raw block device.
UNIT TEXT:
<<<
When using local volumes, it is recommended to create a StorageClass with
`volumeBindingMode` set to `WaitForFirstConsumer`. For more details, see the
local [StorageClass](/docs/concepts/storage/storage-classes/#local) example.
Delaying volume binding ensures that the PersistentVolumeClaim binding decision
will also be evaluated with any other node constraints the Pod may have,
such as node resource requirements, node selectors, Pod affinity, and Pod anti-affinity.
>>>
Context after:
An external static provisioner can be run separately for improved management of
the local volume lifecycle. Note that this provisioner does not support dynamic
provisioning yet. For an example on how to run an external local provisioner,
see the [local volume provisioner user
guide](https://github.com/kubernetes-sigs/sig-storage-local-static-provisioner).

----- UNIT 4 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > iscsi
Type: paragraph
Context before:
Note:
You must have your own iSCSI server running with the volume created before you can use it.
UNIT TEXT:
<<<
A feature of iSCSI is that it can be mounted as read-only by multiple consumers
simultaneously. This means that you can pre-populate a volume with your dataset
and then serve it in parallel from as many Pods as you need. Unfortunately,
iSCSI volumes can only be mounted by a single consumer in read-write mode.
Simultaneous writers are not allowed.
>>>
Context after:
See the [iSCSI example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/volumes/iscsi) for more details.

----- UNIT 5 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk > GCE CSI migration
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.17" state="beta"]]
>>>
Context after:
The `CSIMigration` feature for GCE PD, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `pd.csi.storage.gke.io` Container
Storage Interface (CSI) Driver. In order to use this feature, the [GCE PD CSI
Driver](https://github.com/kubernetes-sigs/gcp-compute-persistent-disk-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationGCE`
beta features must be enabled.

----- UNIT 6 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > projected > Example configuration: secrets with a non-default permission mode set
Type: list
Context before:
Each projected volume source is listed in the spec under `sources`. The
parameters are nearly the same with two exceptions:
UNIT TEXT:
<<<
* For secrets, the `secretName` field has been changed to `name` to be consistent
  with ConfigMap naming.
* The `defaultMode` can only be specified at the projected level and not for each
  volume source. However, as illustrated above, you can explicitly set the `mode`
  for each individual projection.
>>>
Context after:
When the `TokenRequestProjection` feature is enabled, you can inject the token
for the current [service account](/docs/reference/access-authn-authz/authentication/#service-account-tokens)
into a Pod at a specified path. For example:

----- UNIT 7 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > downwardAPI
Type: paragraph
Context before:
A `downwardAPI` volume makes downward API data available to applications.
It mounts a directory and writes the requested data in plain text files.
UNIT TEXT:
<<<
Note:
A container using the downward API as a [`subPath`](#using-subpath) volume mount will not
receive downward API updates.
>>>
Context after:
See the [downward API example](/docs/tasks/inject-data-application/downward-api-volume-expose-pod-information/) for more details.

----- UNIT 8 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
You must set a PersistentVolume `nodeAffinity` when using `local` volumes.
The Kubernetes scheduler uses the PersistentVolume `nodeAffinity` to schedule
these Pods to the correct node.
>>>
Context after:
PersistentVolume `volumeMode` can be set to "Block" (instead of the default
value "Filesystem") to expose the local volume as a raw block device.

----- UNIT 9 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > storageOS
Type: paragraph
Context before:
At its core, StorageOS provides block storage to containers, accessible from a file system.
UNIT TEXT:
<<<
The StorageOS Container requires 64-bit Linux and has no additional dependencies.
A free developer license is available.
>>>
Context after:
Caution:
You must run the StorageOS container on each node that wants to
access StorageOS volumes or that will contribute storage capacity to the pool.
For installation instructions, consult the
[StorageOS documentation](https://docs.storageos.com).

----- UNIT 10 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > flocker (deprecated)
Type: paragraph
Context before:
Note:
You must have your own Flocker installation running before you can use it.
UNIT TEXT:
<<<
See the [Flocker example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/flocker) for more details.
>>>

----- UNIT 11 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > Migrating to CSI drivers from in-tree plugins
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.17" state="beta"]]
>>>
Context after:
The `CSIMigration` feature, when enabled, directs operations against existing in-tree
plugins to corresponding CSI plugins (which are expected to be installed and configured).
As a result, operators do not have to make any
configuration changes to existing Storage Classes, PersistentVolumes or PersistentVolumeClaims
(referring to in-tree plugins) when transitioning to a CSI driver that supersedes an in-tree plugin.

----- UNIT 12 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > scaleIO (deprecated)
Type: paragraph
UNIT TEXT:
<<<
ScaleIO is a software-based storage platform that uses existing hardware to
create clusters of scalable shared block networked storage. The `scaleIO` volume
plugin allows deployed pods to access existing ScaleIO
volumes. For information about dynamically provisioning new volumes for
persistent volume claims, see
[ScaleIO persistent volumes](/docs/concepts/storage/persistent-volumes/#scaleio).
>>>
Context after:
Note:
You must have an existing ScaleIO cluster already setup and
running with the volumes created before you can use them.

----- UNIT 13 -----
Page: concepts/storage/volumes.md
Section: Volumes > Resources
Type: paragraph
UNIT TEXT:
<<<
The storage media (such as Disk or SSD) of an `emptyDir` volume is determined by the
medium of the filesystem holding the kubelet root dir (typically
`/var/lib/kubelet`). There is no limit on how much space an `emptyDir` or
`hostPath` volume can consume, and no isolation between containers or between
pods.
>>>
Context after:
To learn about requesting space using a resource specification, see
[how to manage resources](/docs/concepts/configuration/manage-resources-containers/).

----- UNIT 14 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere VMDK configuration example
Type: code_block
UNIT TEXT:
<<<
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
>>>
Context after:
For more information, see the [vSphere volume](https://github.com/kubernetes/examples/tree/master/staging/volumes/vsphere) examples.

----- UNIT 15 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: paragraph
Context before:
rectory will be created there as needed with permission set to 0755, having the same group and ownership with Kubelet. |
| `Directory` | A directory must exist at the given path |
| `FileOrCreate` | If nothing exists at the given path, an empty file will be created there as needed with permission set to 0644, having the same group and ownership with Kubelet. |
| `File` | A file must exist at the given path |
| `Socket` | A UNIX socket must exist at the given path |
| `CharDevice` | A character device must exist at the given path |
| `BlockDevice` | A block device must exist at the given path |
UNIT TEXT:
<<<
Watch out when using this type of volume, because:
>>>
Context after:
* Pods with identical configuration (such as created from a PodTemplate) may
  behave differently on different nodes due to different files on the nodes
* The files or directories created on the underlying hosts are only writable by root. You
  either need to run your process as root in a
  [privileged Container](/docs/tasks/configure-pod-container/security-context/) or modify the file
  permissions on the host to be able to write to a `hostPath` volume

----- UNIT 16 -----
Page: concepts/storage/volumes.md
Section: Volumes > Mount propagation > Configuration
Type: paragraph
UNIT TEXT:
<<<
Before mount propagation can work properly on some deployments (CoreOS,
RedHat/Centos, Ubuntu) mount share must be configured correctly in
Docker as shown below.
>>>
Context after:
Edit your Docker's `systemd` service file. Set `MountFlags` as follows:

----- UNIT 17 -----
Page: concepts/storage/volumes.md
Section: Volumes > Mount propagation
Type: paragraph
UNIT TEXT:
<<<
Mount propagation allows for sharing volumes mounted by a container to
other containers in the same pod, or even to other pods on the same node.
>>>
Context after:
Mount propagation of a volume is controlled by the `mountPropagation` field
in `Container.volumeMounts`. Its values are:

----- UNIT 18 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore > AWS EBS CSI migration complete
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.17" state="alpha"]]
UNIT TEXT:
<<<
To disable the `awsElasticBlockStore` storage plugin from being loaded by the controller manager
and the kubelet, set the `CSIMigrationAWSComplete` flag to `true`. This feature requires the `ebs.csi.aws.com` Container Storage Interface (CSI) driver installed on all worker nodes.
>>>

----- UNIT 19 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > emptyDir
Type: paragraph
Context before:
* scratch space, such as for a disk-based merge sort
* checkpointing a long computation for recovery from crashes
* holding files that a content-manager container fetches while a webserver
  container serves the data
UNIT TEXT:
<<<
Depending on your environment, `emptyDir` volumes are stored on whatever medium that backs the
node such as disk or SSD, or network storage. However, if you set the `emptyDir.medium` field
to `"Memory"`, Kubernetes mounts a tmpfs (RAM-backed filesystem) for you instead.
While tmpfs is very fast, be aware that unlike disks, tmpfs is cleared on
node reboot and any files you write count against your container's
memory limit.
>>>
Context after:
Note:
If the `SizeMemoryBackedVolumes` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) is enabled,
you can specify a size for memory backed volumes. If no size is specified, memory
backed volumes are sized to 50% of the memory on a Linux host.

----- UNIT 20 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > Token Controller > To create additional API tokens
Type: code_block
Context before:
Below is a sample configuration for such a Secret:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecretname
  annotations:
    kubernetes.io/service-account.name: myserviceaccount
type: kubernetes.io/service-account-token
```
>>>
Context after:
```shell
kubectl create -f ./secret.yaml
kubectl describe secret mysecretname
```

----- UNIT 21 -----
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

----- UNIT 22 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: paragraph
Context before:
In addition to the required `path` property, you can optionally specify a `type` for a `hostPath` volume.
UNIT TEXT:
<<<
The supported values for field `type` are:
>>>
Context after:
| Value | Behavior |
|:------|:---------|
| | Empty string (default) is for backward compatibility, which means that no checks will be performed before mounting the hostPath volume. |
| `DirectoryOrCreate` | If nothing exists at the given path, an empty directory will be created there as needed with permission set to 0755, having the same group and ownership with Kubelet. |
| `Directory` | A directory must exist at the given path |
| `FileOrCreate` | If nothing exists at the given path, an empty file will be created there as needed with permission set to 0644, having the same group and ownersh

----- UNIT 23 -----
Page: concepts/storage/volumes.md
Section: Volumes > Background
Type: paragraph
UNIT TEXT:
<<<
Docker has a concept of
[volumes](https://docs.docker.com/storage/), though it is
somewhat looser and less managed. A Docker volume is a directory on
disk or in another container. Docker provides volume
drivers, but the functionality is somewhat limited.
>>>
Context after:
Kubernetes supports many types of volumes. A Pod
can use any number of volume types simultaneously.
Ephemeral volume types have a lifetime of a pod, but persistent volumes exist beyond
the lifetime of a pod. Consequently, a volume outlives any containers
that run within the pod, and data is preserved across container restarts. When a
pod ceases to exist, the volume is destroyed.

----- UNIT 24 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume
Type: paragraph
UNIT TEXT:
<<<
Note:
You must configure the Kubernetes vSphere Cloud Provider. For cloudprovider
configuration, refer to the [vSphere Getting Started guide](https://vmware.github.io/vsphere-storage-for-kubernetes/documentation/).
>>>
Context after:
A `vsphereVolume` is used to mount a vSphere VMDK volume into your Pod. The contents
of a volume are preserved when it is unmounted. It supports both VMFS and VSAN datastore.

----- UNIT 25 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > flocker (deprecated)
Type: paragraph
Context before:
A `flocker` volume allows a Flocker dataset to be mounted into a Pod. If the
dataset does not already exist in Flocker, it needs to be first created with the Flocker
CLI or by using the Flocker API. If the dataset already exists it will be
reattached by Flocker to the node that the pod is scheduled. This means data
can be shared between pods as required.
UNIT TEXT:
<<<
Note:
You must have your own Flocker installation running before you can use it.
>>>
Context after:
See the [Flocker example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/flocker) for more details.

----- UNIT 26 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gitRepo (deprecated)
Type: paragraph
Context before:
A `gitRepo` volume is an example of a volume plugin. This plugin
mounts an empty directory and clones a git repository into this directory
for your Pod to use.
UNIT TEXT:
<<<
Here is an example of a `gitRepo` volume:
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: server
spec:
  containers:
  - image: nginx
    name: nginx
    volumeMounts:
    - mountPath: /mypath
      name: git-volume
  volumes:
  - name: git-volume
    gitRepo:
      repository: "git@somewhere:me/my-git-repository.git"
      revision: "22f1d8406d464b0c0874075539c1f2e96c253775"
```

----- UNIT 27 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration complete
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.19" state="beta"]]
>>>
Context after:
To turn off the `vsphereVolume` plugin from being loaded by the controller manager and the kubelet, you need to set this feature flag to `true`. You must install a `csi.vsphere.vmware.com` CSI driver on all worker nodes.

----- UNIT 28 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk
Type: paragraph
Context before:
* the nodes on which Pods are running must be GCE VMs
* those VMs need to be in the same GCE project and zone as the persistent disk
UNIT TEXT:
<<<
One feature of GCE persistent disk is concurrent read-only access to a persistent disk.
A `gcePersistentDisk` volume permits multiple consumers to simultaneously
mount a persistent disk as read-only. This means that you can pre-populate a PD with your dataset
and then serve it in parallel from as many Pods as you need. Unfortunately,
PDs can only be mounted by a single consumer in read-write mode. Simultaneous
writers are not allowed.
>>>
Context after:
Using a GCE persistent disk with a Pod controlled by a ReplicaSet will fail unless
the PD is read-only or the replica count is 0 or 1.

----- UNIT 29 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration
Type: paragraph
Context before:
This also requires minimum vSphere vCenter/ESXi Version to be 7.0u1 and minimum HW Version to be VM version 15.
UNIT TEXT:
<<<
Note:
The following StorageClass parameters from the built-in `vsphereVolume` plugin are not supported by the vSphere CSI driver:
>>>
Context after:
* `diskformat`
* `hostfailurestotolerate`
* `forceprovisioning`
* `cachereservation`
* `diskstripes`
* `objectspacereservation`
* `iopslimit`

----- UNIT 30 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > persistentVolumeClaim
Type: paragraph
UNIT TEXT:
<<<
A `persistentVolumeClaim` volume is used to mount a
[PersistentVolume](/docs/concepts/storage/persistent-volumes/) into a Pod. PersistentVolumeClaims
are a way for users to "claim" durable storage (such as a GCE PersistentDisk or an
iSCSI volume) without knowing the details of the particular cloud environment.
>>>
Context after:
See the information about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/) for more
details.

----- UNIT 31 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore
Type: paragraph
Context before:
Note:
You must create an EBS volume by using `aws ec2 create-volume` or the AWS API before you can use it.
UNIT TEXT:
<<<
There are some restrictions when using an `awsElasticBlockStore` volume:
>>>
Context after:
* the nodes on which pods are running must be AWS EC2 instances
* those instances need to be in the same region and availability zone as the EBS volume
* EBS only supports a single EC2 instance mounting a volume

----- UNIT 32 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk > Manually provisioning a Regional PD PersistentVolume
Type: paragraph
UNIT TEXT:
<<<
Dynamic provisioning is possible using a
[StorageClass for GCE PD](/docs/concepts/storage/storage-classes/#gce).
Before creating a PersistentVolume, you must create the persistent disk:
>>>
Context after:
```shell
gcloud compute disks create --size=500GB my-data-disk
  --region us-central1
  --replica-zones us-central1-a,us-central1-b
```

----- UNIT 33 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk
Type: paragraph
Context before:
Note:
You must create a PD using `gcloud` or the GCE API or UI before you can use it.
UNIT TEXT:
<<<
There are some restrictions when using a `gcePersistentDisk`:
>>>
Context after:
* the nodes on which Pods are running must be GCE VMs
* those VMs need to be in the same GCE project and zone as the persistent disk

----- UNIT 34 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration
Type: paragraph
Context before:
* `diskformat`
* `hostfailurestotolerate`
* `forceprovisioning`
* `cachereservation`
* `diskstripes`
* `objectspacereservation`
* `iopslimit`
UNIT TEXT:
<<<
Existing volumes created using these parameters will be migrated to the vSphere CSI driver,
but new volumes created by the vSphere CSI driver will not be honoring these parameters.
>>>

----- UNIT 35 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > iscsi
Type: paragraph
UNIT TEXT:
<<<
An `iscsi` volume allows an existing iSCSI (SCSI over IP) volume to be mounted
into your Pod. Unlike `emptyDir`, which is erased when a Pod is removed, the
contents of an `iscsi` volume are preserved and the volume is merely
unmounted. This means that an iscsi volume can be pre-populated with data, and
that data can be shared between pods.
>>>
Context after:
Note:
You must have your own iSCSI server running with the volume created before you can use it.

----- UNIT 36 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: table
Context before:
The supported values for field `type` are:
UNIT TEXT:
<<<
| Value | Behavior |
|:------|:---------|
| | Empty string (default) is for backward compatibility, which means that no checks will be performed before mounting the hostPath volume. |
| `DirectoryOrCreate` | If nothing exists at the given path, an empty directory will be created there as needed with permission set to 0755, having the same group and ownership with Kubelet. |
| `Directory` | A directory must exist at the given path |
| `FileOrCreate` | If nothing exists at the given path, an empty file will be created there as needed with permission set to 0644, having the same group and ownership with Kubelet. |
| `File` | A file must exist at the given path |
| `Socket` | A UNIX socket must exist at the given path |
| `CharDevice` | A character device must exist at the given path |
| `BlockDevice` | A block device must exist at the given path |
>>>
Context after:
Watch out when using this type of volume, because:

----- UNIT 37 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gitRepo (deprecated)
Type: paragraph
UNIT TEXT:
<<<
Warning:
The `gitRepo` volume type is deprecated. To provision a container with a git repo, mount an [EmptyDir](#emptydir) into an InitContainer that clones the repo using git, then mount the [EmptyDir](#emptydir) into the Pod's container.
>>>
Context after:
A `gitRepo` volume is an example of a volume plugin. This plugin
mounts an empty directory and clones a git repository into this directory
for your Pod to use.

----- UNIT 38 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > fc (fibre channel)
Type: paragraph
Context before:
Note:
You must configure FC SAN Zoning to allocate and mask those LUNs (volumes) to the target WWNs
beforehand so that Kubernetes hosts can access them.
UNIT TEXT:
<<<
See the [fibre channel example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/fibre_channel) for more details.
>>>

----- UNIT 39 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > User accounts versus service accounts
Type: list
Context before:
Kubernetes distinguishes between the concept of a user account and a service account
for a number of reasons:
UNIT TEXT:
<<<
- User accounts are for humans. Service accounts are for processes, which run
  in pods.
- User accounts are intended to be global. Names must be unique across all
  namespaces of a cluster. Service accounts are namespaced.
- Typically, a cluster's user accounts might be synced from a corporate
  database, where new user account creation requires special privileges and is
  tied to complex business processes. Service account creation is intended to be
  more lightweight, allowing cluster users to create service accounts for
  specific tasks by following the principle of least privilege.
- Auditing considerations for humans and service accounts may differ.
- A config bundle for a complex system may include definition of various service
  accounts for components of that system. Because service accounts can be created
  without many constraints and have namespaced names, such config is portable.
>>>

----- UNIT 40 -----
Page: concepts/storage/volumes.md
Section: Volumes > Background
Type: paragraph
Context before:
Docker has a concept of
[volumes](https://docs.docker.com/storage/), though it is
somewhat looser and less managed. A Docker volume is a directory on
disk or in another container. Docker provides volume
drivers, but the functionality is somewhat limited.
UNIT TEXT:
<<<
Kubernetes supports many types of volumes. A Pod
can use any number of volume types simultaneously.
Ephemeral volume types have a lifetime of a pod, but persistent volumes exist beyond
the lifetime of a pod. Consequently, a volume outlives any containers
that run within the pod, and data is preserved across container restarts. When a
pod ceases to exist, the volume is destroyed.
>>>
Context after:
At its core, a volume is just a directory, possibly with some data in it, which
is accessible to the containers in a pod. How that directory comes to be, the
medium that backs it, and the contents of it are determined by the particular
volume type used.

Now answer with 40 JSON lines, n = 1..40.