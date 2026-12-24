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
{"batch": "batch_057", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_057". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Volumes > Types of Volumes > hostPath > hostPath FileOrCreate configuration example
Type: code_block
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-webserver
spec:
  containers:
  - name: test-webserver
    image: k8s.gcr.io/test-webserver:latest
    volumeMounts:
    - mountPath: /var/local/aaa
      name: mydir
    - mountPath: /var/local/aaa/1.txt
      name: myfile
  volumes:
  - name: mydir
    hostPath:
      # Ensure the file directory is created.
      path: /var/local/aaa
      type: DirectoryOrCreate
  - name: myfile
    hostPath:
      path: /var/local/aaa/1.txt
      type: FileOrCreate
```
>>>

----- UNIT 2 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > persistentVolumeClaim
Type: paragraph
Context before:
A `persistentVolumeClaim` volume is used to mount a
[PersistentVolume](/docs/concepts/storage/persistent-volumes/) into a Pod. PersistentVolumeClaims
are a way for users to "claim" durable storage (such as a GCE PersistentDisk or an
iSCSI volume) without knowing the details of the particular cloud environment.
UNIT TEXT:
<<<
See the information about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/) for more
details.
>>>

----- UNIT 3 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > CSI raw block volume support
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.18" state="stable"]]
UNIT TEXT:
<<<
Vendors with external CSI drivers can implement raw block volume support
in Kubernetes workloads.
>>>
Context after:
You can set up your
[PersistentVolume/PersistentVolumeClaim with raw block volume support](/docs/concepts/storage/persistent-volumes/#raw-block-volume-support) as usual, without any CSI specific changes.

----- UNIT 4 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cephfs
Type: paragraph
UNIT TEXT:
<<<
A `cephfs` volume allows an existing CephFS volume to be
mounted into your Pod. Unlike `emptyDir`, which is erased when a pod is
removed, the contents of a `cephfs` volume are preserved and the volume is merely
unmounted. This means that a `cephfs` volume can be pre-populated with data, and
that data can be shared between pods. The `cephfs` volume can be mounted by multiple
writers simultaneously.
>>>
Context after:
Note:
You must have your own Ceph server running with the share exported before you can use it.

----- UNIT 5 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk
Type: list
Context before:
There are some restrictions when using a `gcePersistentDisk`:
UNIT TEXT:
<<<
* the nodes on which Pods are running must be GCE VMs
* those VMs need to be in the same GCE project and zone as the persistent disk
>>>
Context after:
One feature of GCE persistent disk is concurrent read-only access to a persistent disk.
A `gcePersistentDisk` volume permits multiple consumers to simultaneously
mount a persistent disk as read-only. This means that you can pre-populate a PD with your dataset
and then serve it in parallel from as many Pods as you need. Unfortunately,
PDs can only be mounted by a single consumer in read-write mode. Simultaneous
writers are not allowed.

----- UNIT 6 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > Token Controller > To delete/invalidate a ServiceAccount token Secret
Type: code_block
UNIT TEXT:
<<<
```shell
kubectl delete secret mysecretname
```
>>>

----- UNIT 7 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi
Type: list
Context before:
The following fields are available to storage administrators to configure a CSI
persistent volume:
UNIT TEXT:
<<<
* `driver`: A string value that specifies the name of the volume driver to use.
  This value must correspond to the value returned in the `GetPluginInfoResponse`
  by the CSI driver as defined in the [CSI spec](https://github.com/container-storage-interface/spec/blob/master/spec.md#getplugininfo).
  It is used by Kubernetes to identify which CSI driver to call out to, and by
  CSI driver components to identify which PV objects belong to the CSI driver.
* `volumeHandle`: A string value that uniquely identifies the volume. This value
  must correspond to the value returned in the `volume.id` field of the
  `CreateVolumeResponse` by the CSI driver as defined in the [CSI spec](https://github.com/container-storage-interface/spec/blob/master/spec.md#createvolume).
  The value is passed as `volume_id` on all calls to the CSI volume driver when
  referencing the volume.
* `readOnly`: An optional boolean value indicating whether the volume is to be
  "ControllerPublished" (attached) as read only. Default is false. This value is
  passed to the CSI driver via the `readonly` field in the
  `ControllerPublishVolumeRequest`.
* `fsType`: If the PV's `VolumeMode` is `Filesystem` then this field may be used
  to specify the filesystem that should be used to mount the volume. If the
  volume has not been formatted and formatting is supported, this value will be
  used to format the volume.
  This value is passed to the CSI driver via the `VolumeCapability` field of
  `ControllerPublishVolumeRequest`, `NodeStageVolumeRequest`, and
  `NodePublishVolumeRequest`.
* `volumeAttributes`: A map of string to string that specifies static properties
  of a volume. This map must correspond to the map returned in the
  `volume.attributes` field of the `CreateVolumeResponse` by the CSI driver as
  defined in the [CSI spec](https://github.com/container-storage-interface/spec/blob/master/spec.md#createvolume).
  The map is passed to the CSI driver via the `volume_context` field in the
  `ControllerPublishVolumeRequest`, `NodeStageVolumeRequest`, and
  `NodePublishVolumeRequest`.
* `controllerPublishSecretRef`: A reference to the secret object containing
  sensitive information to pass to the CSI driver to complete the CSI
  `ControllerPublishVolume` and `ControllerUnpublishVolume` calls. This field is
  optional, and may be empty if no secret is required. If the Secret
  contains more than one secret, all secrets are passed.
* `nodeStageSecretRef`: A reference to the secret object containing
  sensitive information to pass to the CSI driver to complete the CSI
  `NodeStageVolume` call. This field is optional, and may be empty if no secret
  is required. If the Secret contains more than one secret, all secrets
  are passed.
* `nodePublishSecretRef`: A reference to the secret object containing
  sensitive information to pass to the CSI driver to complete the CSI
  `NodePublishVolume` call. This field is optional, and may be empty if no
  secret is required. If the secret object contains more than one secret, all
  secrets are passed.
>>>

----- UNIT 8 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk > Regional persistent disk configuration example
Type: code_block
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: test-volume
spec:
  capacity:
    storage: 400Gi
  accessModes:
  - ReadWriteOnce
  gcePersistentDisk:
    pdName: my-data-disk
    fsType: ext4
  nodeAffinity:
    required:
      nodeSelectorTerms:
      - matchExpressions:
        - key: failure-domain.beta.kubernetes.io/zone
          operator: In
          values:
          - us-central1-a
          - us-central1-b
```
>>>

----- UNIT 9 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath > hostPath configuration example
Type: code_block
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-pd
spec:
  containers:
  - image: k8s.gcr.io/test-webserver
    name: test-container
    volumeMounts:
    - mountPath: /test-pd
      name: test-volume
  volumes:
  - name: test-volume
    hostPath:
      # directory location on host
      path: /data
      # this field is optional
      type: Directory
```
>>>
Context after:
Caution:
The `FileOrCreate` mode does not create the parent directory of the file. If the parent directory
of the mounted file does not exist, the pod fails to start. To ensure that this mode works,
you can try to mount directories and files separately, as shown in the
[`FileOrCreate`configuration](#hostpath-fileorcreate-example).

----- UNIT 10 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > configMap
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
The `log-config` ConfigMap is mounted as a volume, and all contents stored in
its `log_level` entry are mounted into the Pod at path `/etc/config/log_level`.
Note that this path is derived from the volume's `mountPath` and the `path`
keyed with `log_level`.
>>>
Context after:
Note:
* You must create a [ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
  before you can use it.

* A container using a ConfigMap as a [`subPath`](#using-subpath) volume mount will not
  receive ConfigMap updates.

* Text data is exposed as files using the UTF-8 character encoding. For other character encodings, use `binaryData`.

----- UNIT 11 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cinder > Cinder volume configuration example
Type: code_block
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-cinder
spec:
  containers:
  - image: k8s.gcr.io/test-webserver
    name: test-cinder-container
    volumeMounts:
    - mountPath: /test-cinder
      name: test-volume
  volumes:
  - name: test-volume
    # This OpenStack volume must already exist.
    cinder:
      volumeID: "<volume id>"
      fsType: ext4
```
>>>

----- UNIT 12 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > scaleIO (deprecated)
Type: paragraph
Context before:
Note:
You must have an existing ScaleIO cluster already setup and
running with the volumes created before you can use them.
UNIT TEXT:
<<<
The following example is a Pod configuration with ScaleIO:
>>>
Context after:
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

----- UNIT 13 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: paragraph
UNIT TEXT:
<<<
A `local` volume represents a mounted local storage device such as a disk,
partition or directory.
>>>
Context after:
Local volumes can only be used as a statically created PersistentVolume. Dynamic
provisioning is not supported.

----- UNIT 14 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins
Type: paragraph
Context before:
Previously, all volume plugins were "in-tree". The "in-tree" plugins were built, linked, compiled,
and shipped with the core Kubernetes binaries. This meant that adding a new storage system to
Kubernetes (a volume plugin) required checking code into the core Kubernetes code repository.
UNIT TEXT:
<<<
Both CSI and FlexVolume allow volume plugins to be developed independent of
the Kubernetes code base, and deployed (installed) on Kubernetes clusters as
extensions.
>>>
Context after:
For storage vendors looking to create an out-of-tree volume plugin, please refer
to the [volume plugin FAQ](https://github.com/kubernetes/community/blob/master/sig-storage/volume-plugin-faq.md).

----- UNIT 15 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cinder > OpenStack CSI migration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.18" state="beta"]]
UNIT TEXT:
<<<
The `CSIMigration` feature for Cinder, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `cinder.csi.openstack.org` Container
Storage Interface (CSI) Driver. In order to use this feature, the [Openstack Cinder CSI
Driver](https://github.com/kubernetes/cloud-provider-openstack/blob/master/docs/using-cinder-csi-plugin.md)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationOpenStack`
beta features must be enabled.
>>>

----- UNIT 16 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk > GCE persistent disk configuration example
Type: code_block
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-pd
spec:
  containers:
  - image: k8s.gcr.io/test-webserver
    name: test-container
    volumeMounts:
    - mountPath: /test-pd
      name: test-volume
  volumes:
  - name: test-volume
    # This GCE PD must already exist.
    gcePersistentDisk:
      pdName: my-data-disk
      fsType: ext4
```
>>>

----- UNIT 17 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > CSI ephemeral volumes
Type: paragraph
Context before:
You can directly configure CSI volumes within the Pod
specification. Volumes specified in this way are ephemeral and do not
persist across pod restarts. See [Ephemeral
Volumes](/docs/concepts/storage/ephemeral-volumes/#csi-ephemeral-volume)
for more information.
UNIT TEXT:
<<<
For more information on how to develop a CSI driver, refer to the
[kubernetes-csi documentation](https://kubernetes-csi.github.io/docs/)
>>>

----- UNIT 18 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > storageOS
Type: paragraph
Context before:
Caution:
You must run the StorageOS container on each node that wants to
access StorageOS volumes or that will contribute storage capacity to the pool.
For installation instructions, consult the
[StorageOS documentation](https://docs.storageos.com).
UNIT TEXT:
<<<
The following example is a Pod configuration with StorageOS:
>>>
Context after:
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

----- UNIT 19 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > scaleIO (deprecated)
Type: code_block
Context before:
The following example is a Pod configuration with ScaleIO:
UNIT TEXT:
<<<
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
>>>
Context after:
For further details, see the [ScaleIO](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/scaleio) examples.

----- UNIT 20 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi
Type: paragraph
Context before:
* through a reference to a [PersistentVolumeClaim](#persistentvolumeclaim)
* with a [generic ephemeral volume](/docs/concepts/storage/ephemeral-volumes/#generic-ephemeral-volume)
(alpha feature)
* with a [CSI ephemeral volume](/docs/concepts/storage/ephemeral-volumes/#csi-ephemeral-volume)
if the driver supports that (beta feature)
UNIT TEXT:
<<<
The following fields are available to storage administrators to configure a CSI
persistent volume:
>>>
Context after:
* `driver`: A string value that specifies the name of the volume driver to use.
  This value must correspond to the value returned in the `GetPluginInfoResponse`
  by the CSI driver as defined in the [CSI spec](https://github.com/container-storage-interface/spec/blob/master/spec.md#getplugininfo).
  It is used by Kubernetes to identify which CSI driver to call out to, and by
  CSI driver components to identify which PV objects belong to the CSI driver.
* `volumeHandle`: A string value that uniquely identifies the volume. This value
  must correspond to the value returned in the `volume.id` fie

----- UNIT 21 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore > AWS EBS configuration example
Type: code_block
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: test-ebs
spec:
  containers:
  - image: k8s.gcr.io/test-webserver
    name: test-container
    volumeMounts:
    - mountPath: /test-ebs
      name: test-volume
  volumes:
  - name: test-volume
    # This AWS EBS volume must already exist.
    awsElasticBlockStore:
      volumeID: "<volume id>"
      fsType: ext4
```
>>>

----- UNIT 22 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > emptyDir
Type: list
Context before:
Some uses for an `emptyDir` are:
UNIT TEXT:
<<<
* scratch space, such as for a disk-based merge sort
* checkpointing a long computation for recovery from crashes
* holding files that a content-manager container fetches while a webserver
  container serves the data
>>>
Context after:
Depending on your environment, `emptyDir` volumes are stored on whatever medium that backs the
node such as disk or SSD, or network storage. However, if you set the `emptyDir.medium` field
to `"Memory"`, Kubernetes mounts a tmpfs (RAM-backed filesystem) for you instead.
While tmpfs is very fast, be aware that unlike disks, tmpfs is cleared on
node reboot and any files you write count against your container's
memory limit.

----- UNIT 23 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation
Type: list
Context before:
Three separate components cooperate to implement the automation around service accounts:
UNIT TEXT:
<<<
- A `ServiceAccount` admission controller
- A Token controller
- A `ServiceAccount` controller
>>>

----- UNIT 24 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > Migrating to CSI drivers from in-tree plugins
Type: paragraph
Context before:
The operations and features that are supported include:
provisioning/delete, attach/detach, mount/unmount and resizing of volumes.
UNIT TEXT:
<<<
In-tree plugins that support `CSIMigration` and have a corresponding CSI driver implemented
are listed in [Types of Volumes](#volume-types).
>>>

----- UNIT 25 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume
Type: paragraph
Context before:
A `vsphereVolume` is used to mount a vSphere VMDK volume into your Pod. The contents
of a volume are preserved when it is unmounted. It supports both VMFS and VSAN datastore.
UNIT TEXT:
<<<
Note:
You must create vSphere VMDK volume using one of the following methods before using with a Pod.
>>>

----- UNIT 26 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins
Type: paragraph
UNIT TEXT:
<<<
The out-of-tree volume plugins include
Container Storage Interface (CSI)
and FlexVolume. These plugins enable storage vendors to create custom storage plugins
without adding their plugin source code to the Kubernetes repository.
>>>
Context after:
Previously, all volume plugins were "in-tree". The "in-tree" plugins were built, linked, compiled,
and shipped with the core Kubernetes binaries. This meant that adding a new storage system to
Kubernetes (a volume plugin) required checking code into the core Kubernetes code repository.

----- UNIT 27 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > azureFile > azureFile CSI migration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.15" state="alpha"]]
UNIT TEXT:
<<<
The `CSIMigration` feature for `azureFile`, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `file.csi.azure.com` Container
Storage Interface (CSI) Driver. In order to use this feature, the [Azure File CSI
Driver](https://github.com/kubernetes-sigs/azurefile-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationAzureFile`
alpha features must be enabled.
>>>

----- UNIT 28 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cephfs
Type: paragraph
Context before:
A `cephfs` volume allows an existing CephFS volume to be
mounted into your Pod. Unlike `emptyDir`, which is erased when a pod is
removed, the contents of a `cephfs` volume are preserved and the volume is merely
unmounted. This means that a `cephfs` volume can be pre-populated with data, and
that data can be shared between pods. The `cephfs` volume can be mounted by multiple
writers simultaneously.
UNIT TEXT:
<<<
Note:
You must have your own Ceph server running with the share exported before you can use it.
>>>
Context after:
See the [CephFS example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/volumes/cephfs/) for more details.

----- UNIT 29 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: paragraph
Context before:
An external static provisioner can be run separately for improved management of
the local volume lifecycle. Note that this provisioner does not support dynamic
provisioning yet. For an example on how to run an external local provisioner,
see the [local volume provisioner user
guide](https://github.com/kubernetes-sigs/sig-storage-local-static-provisioner).
UNIT TEXT:
<<<
Note:
The local PersistentVolume requires manual cleanup and deletion by the
user if the external static provisioner is not used to manage the volume
lifecycle.
>>>

----- UNIT 30 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > configMap
Type: code_block
Context before:
When referencing a ConfigMap, you provide the name of the ConfigMap in the
volume. You can customize the path to use for a specific
entry in the ConfigMap. The following configuration shows how to mount
the `log-config` ConfigMap onto a Pod called `configmap-pod`:
UNIT TEXT:
<<<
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
>>>
Context after:
The `log-config` ConfigMap is mounted as a volume, and all contents stored in
its `log_level` entry are mounted into the Pod at path `/etc/config/log_level`.
Note that this path is derived from the volume's `mountPath` and the `path`
keyed with `log_level`.

----- UNIT 31 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > CSI ephemeral volumes
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.16" state="beta"]]
UNIT TEXT:
<<<
You can directly configure CSI volumes within the Pod
specification. Volumes specified in this way are ephemeral and do not
persist across pod restarts. See [Ephemeral
Volumes](/docs/concepts/storage/ephemeral-volumes/#csi-ephemeral-volume)
for more information.
>>>
Context after:
For more information on how to develop a CSI driver, refer to the
[kubernetes-csi documentation](https://kubernetes-csi.github.io/docs/)

----- UNIT 32 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi
Type: paragraph
Context before:
Note:
CSI drivers may not be compatible across all Kubernetes releases.
Please check the specific CSI driver's documentation for supported
deployments steps for each Kubernetes release and a compatibility matrix.
UNIT TEXT:
<<<
Once a CSI compatible volume driver is deployed on a Kubernetes cluster, users
may use the `csi` volume type to attach or mount the volumes exposed by the
CSI driver.
>>>
Context after:
A `csi` volume can be used in a Pod in three different ways:

----- UNIT 33 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: code_block
Context before:
The following example shows a PersistentVolume using a `local` volume and
`nodeAffinity`:
UNIT TEXT:
<<<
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
>>>
Context after:
You must set a PersistentVolume `nodeAffinity` when using `local` volumes.
The Kubernetes scheduler uses the PersistentVolume `nodeAffinity` to schedule
these Pods to the correct node.

----- UNIT 34 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > CSI ephemeral volumes
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.16" state="beta"]]
>>>
Context after:
You can directly configure CSI volumes within the Pod
specification. Volumes specified in this way are ephemeral and do not
persist across pod restarts. See [Ephemeral
Volumes](/docs/concepts/storage/ephemeral-volumes/#csi-ephemeral-volume)
for more information.

----- UNIT 35 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > nfs
Type: paragraph
Context before:
An `nfs` volume allows an existing NFS (Network File System) share to be
mounted into a Pod. Unlike `emptyDir`, which is erased when a Pod is
removed, the contents of an `nfs` volume are preserved and the volume is merely
unmounted. This means that an NFS volume can be pre-populated with data, and
that data can be shared between pods. NFS can be mounted by multiple
writers simultaneously.
UNIT TEXT:
<<<
Note:
You must have your own NFS server running with the share exported before you can use it.
>>>
Context after:
See the [NFS example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/nfs) for more details.

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > User accounts versus service accounts
Type: paragraph
UNIT TEXT:
<<<
Kubernetes distinguishes between the concept of a user account and a service account
for a number of reasons:
>>>
Context after:
- User accounts are for humans. Service accounts are for processes, which run
  in pods.
- User accounts are intended to be global. Names must be unique across all
  namespaces of a cluster. Service accounts are namespaced.
- Typically, a cluster's user accounts might be synced from a corporate
  database, where new user account creation requires special privileges and is
  tied to complex business processes. Service account creation is intended to be
  more lightweight, allowing cluster users to create service accounts for
  specific tasks by following the principle of least privilege.
- Audi

----- UNIT 38 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > storageOS
Type: code_block
Context before:
The following example is a Pod configuration with StorageOS:
UNIT TEXT:
<<<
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
>>>
Context after:
For more information about StorageOS, dynamic provisioning, and PersistentVolumeClaims, see the
[StorageOS examples](https://github.com/kubernetes/examples/blob/master/volumes/storageos).

----- UNIT 39 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > portworxVolume
Type: paragraph
UNIT TEXT:
<<<
A `portworxVolume` is an elastic block storage layer that runs hyperconverged with
Kubernetes. [Portworx](https://portworx.com/use-case/kubernetes-storage/) fingerprints storage
in a server, tiers based on capabilities, and aggregates capacity across multiple servers.
Portworx runs in-guest in virtual machines or on bare metal Linux nodes.
>>>
Context after:
A `portworxVolume` can be dynamically created through Kubernetes or it can also
be pre-provisioned and referenced inside a Pod.
Here is an example Pod referencing a pre-provisioned Portworx volume:

----- UNIT 40 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > rbd
Type: paragraph
UNIT TEXT:
<<<
An `rbd` volume allows a
[Rados Block Device](https://ceph.com/docs/master/rbd/rbd/) (RBD) volume to mount into your
Pod. Unlike `emptyDir`, which is erased when a pod is removed, the contents of
an `rbd` volume are preserved and the volume is unmounted. This
means that a RBD volume can be pre-populated with data, and that data can
be shared between pods.
>>>
Context after:
Note:
You must have a Ceph installation running before you can use RBD.

Now answer with 40 JSON lines, n = 1..40.