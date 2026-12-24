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
{"batch": "batch_059", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_059". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Volumes > Types of Volumes > glusterfs
Type: paragraph
Context before:
A `glusterfs` volume allows a [Glusterfs](https://www.gluster.org) (an open
source networked filesystem) volume to be mounted into your Pod. Unlike
`emptyDir`, which is erased when a Pod is removed, the contents of a
`glusterfs` volume are preserved and the volume is merely unmounted. This
means that a glusterfs volume can be pre-populated with data, and that data can
be shared between pods. GlusterFS can be mounted by multiple writers
simultaneously.
UNIT TEXT:
<<<
Note:
You must have your own GlusterFS installation running before you can use it.
>>>
Context after:
See the [GlusterFS example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/volumes/glusterfs) for more details.

----- UNIT 2 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > nfs
Type: paragraph
UNIT TEXT:
<<<
An `nfs` volume allows an existing NFS (Network File System) share to be
mounted into a Pod. Unlike `emptyDir`, which is erased when a Pod is
removed, the contents of an `nfs` volume are preserved and the volume is merely
unmounted. This means that an NFS volume can be pre-populated with data, and
that data can be shared between pods. NFS can be mounted by multiple
writers simultaneously.
>>>
Context after:
Note:
You must have your own NFS server running with the share exported before you can use it.

----- UNIT 3 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > Creating a VMDK volume
Type: code_block
Context before:
First ssh into ESX, then use the following command to create a VMDK:
UNIT TEXT:
<<<
```shell
vmkfstools -c 2G /vmfs/volumes/DatastoreName/volumes/myDisk.vmdk
```
>>>
Context after:
Use the following command to create a VMDK:

----- UNIT 4 -----
Page: concepts/storage/volumes.md
Section: Volumes > Using subPath
Type: code_block
Context before:
The PHP application's code and assets map to the volume's `html` folder and
the MySQL database is stored in the volume's `mysql` folder. For example:
UNIT TEXT:
<<<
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
>>>

----- UNIT 5 -----
Page: concepts/storage/volumes.md
Section: Volumes > Mount propagation > Configuration
Type: paragraph
Context before:
Before mount propagation can work properly on some deployments (CoreOS,
RedHat/Centos, Ubuntu) mount share must be configured correctly in
Docker as shown below.
UNIT TEXT:
<<<
Edit your Docker's `systemd` service file. Set `MountFlags` as follows:
>>>
Context after:
```shell
MountFlags=shared
```

----- UNIT 6 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > storageOS
Type: paragraph
Context before:
StorageOS runs as a container within your Kubernetes environment, making local
or attached storage accessible from any node within the Kubernetes cluster.
Data can be replicated to protect against node failure. Thin provisioning and
compression can improve utilization and reduce cost.
UNIT TEXT:
<<<
At its core, StorageOS provides block storage to containers, accessible from a file system.
>>>
Context after:
The StorageOS Container requires 64-bit Linux and has no additional dependencies.
A free developer license is available.

----- UNIT 7 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > rbd
Type: paragraph
Context before:
Note:
You must have a Ceph installation running before you can use RBD.
UNIT TEXT:
<<<
A feature of RBD is that it can be mounted as read-only by multiple consumers
simultaneously. This means that you can pre-populate a volume with your dataset
and then serve it in parallel from as many pods as you need. Unfortunately,
RBD volumes can only be mounted by a single consumer in read-write mode.
Simultaneous writers are not allowed.
>>>
Context after:
See the [RBD example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/volumes/rbd)
for more details.

----- UNIT 8 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > ServiceAccount controller
Type: paragraph
UNIT TEXT:
<<<
A ServiceAccount controller manages the ServiceAccounts inside namespaces, and
ensures a ServiceAccount named "default" exists in every active namespace.
>>>

----- UNIT 9 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi
Type: paragraph
Context before:
Please read the [CSI design proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/storage/container-storage-interface.md) for more information.
UNIT TEXT:
<<<
Note:
Support for CSI spec versions 0.2 and 0.3 are deprecated in Kubernetes
v1.13 and will be removed in a future release.
>>>
Context after:
Note:
CSI drivers may not be compatible across all Kubernetes releases.
Please check the specific CSI driver's documentation for supported
deployments steps for each Kubernetes release and a compatibility matrix.

----- UNIT 10 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: paragraph
Context before:
Compared to `hostPath` volumes, `local` volumes are used in a durable and
portable manner without manually scheduling pods to nodes. The system is aware
of the volume's node constraints by looking at the node affinity on the PersistentVolume.
UNIT TEXT:
<<<
However, `local` volumes are subject to the availability of the underlying
node and are not suitable for all applications. If a node becomes unhealthy,
then the `local` volume becomes inaccessible by the pod. The pod using this volume
is unable to run. Applications using `local` volumes must be able to tolerate this
reduced availability, as well as potential data loss, depending on the
durability characteristics of the underlying disk.
>>>
Context after:
The following example shows a PersistentVolume using a `local` volume and
`nodeAffinity`:

----- UNIT 11 -----
Page: concepts/storage/volumes.md
Section: Volumes > Using subPath > Using subPath with expanded environment variables
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.17" state="stable"]]
UNIT TEXT:
<<<
Use the `subPathExpr` field to construct `subPath` directory names from
downward API environment variables.
The `subPath` and `subPathExpr` properties are mutually exclusive.
>>>
Context after:
In this example, a `Pod` uses `subPathExpr` to create a directory `pod1` within
the `hostPath` volume `/var/log/pods`.
The `hostPath` volume takes the `Pod` name from the `downwardAPI`.
The host directory `/var/log/pods/pod1` is mounted at `/logs` in the container.

----- UNIT 12 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > secret
Type: paragraph
Context before:
Note:
You must create a Secret in the Kubernetes API before you can use it.
UNIT TEXT:
<<<
Note:
A container using a Secret as a [`subPath`](#using-subpath) volume mount will not
receive Secret updates.
>>>
Context after:
For more details, see [Configuring Secrets](/docs/concepts/configuration/secret/).

----- UNIT 13 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > hostPath
Type: list
Context before:
Watch out when using this type of volume, because:
UNIT TEXT:
<<<
* Pods with identical configuration (such as created from a PodTemplate) may
  behave differently on different nodes due to different files on the nodes
* The files or directories created on the underlying hosts are only writable by root. You
  either need to run your process as root in a
  [privileged Container](/docs/tasks/configure-pod-container/security-context/) or modify the file
  permissions on the host to be able to write to a `hostPath` volume
>>>

----- UNIT 14 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > Token Controller
Type: list
Context before:
TokenController runs as part of `kube-controller-manager`. It acts asynchronously. It:
UNIT TEXT:
<<<
- watches ServiceAccount creation and creates a corresponding
  ServiceAccount token Secret to allow API access.
- watches ServiceAccount deletion and deletes all corresponding ServiceAccount
  token Secrets.
- watches ServiceAccount token Secret addition, and ensures the referenced
  ServiceAccount exists, and adds a token to the Secret if needed.
- watches Secret deletion and removes a reference from the corresponding
  ServiceAccount if needed.
>>>
Context after:
You must pass a service account private key file to the token controller in
the `kube-controller-manager` using the `--service-account-private-key-file`
flag. The private key is used to sign generated service account tokens.
Similarly, you must pass the corresponding public key to the `kube-apiserver`
using the `--service-account-key-file` flag. The public key will be used to
verify the tokens during authentication.

----- UNIT 15 -----
Page: concepts/storage/volumes.md
Section: Volumes > Mount propagation > Configuration
Type: code_block
Context before:
Edit your Docker's `systemd` service file. Set `MountFlags` as follows:
UNIT TEXT:
<<<
```shell
MountFlags=shared
```
>>>
Context after:
Or, remove `MountFlags=slave` if present. Then restart the Docker daemon:

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > rbd
Type: paragraph
Context before:
A feature of RBD is that it can be mounted as read-only by multiple consumers
simultaneously. This means that you can pre-populate a volume with your dataset
and then serve it in parallel from as many pods as you need. Unfortunately,
RBD volumes can only be mounted by a single consumer in read-write mode.
Simultaneous writers are not allowed.
UNIT TEXT:
<<<
See the [RBD example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/volumes/rbd)
for more details.
>>>

----- UNIT 18 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cinder
Type: paragraph
Context before:
Note:
Kubernetes must be configured with the OpenStack cloud provider.
UNIT TEXT:
<<<
The `cinder` volume type is used to mount the OpenStack Cinder volume into your pod.
>>>

----- UNIT 19 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > emptyDir
Type: paragraph
Context before:
An `emptyDir` volume is first created when a Pod is assigned to a node, and
exists as long as that Pod is running on that node. As the name says, the
`emptyDir` volume is initially empty. All containers in the Pod can read and write the same
files in the `emptyDir` volume, though that volume can be mounted at the same
or different paths in each container. When a Pod is removed from a node for
any reason, the data in the `emptyDir` is deleted permanently.
UNIT TEXT:
<<<
Note:
A container crashing does *not* remove a Pod from a node. The data in an `emptyDir` volume
is safe across container crashes.
>>>
Context after:
Some uses for an `emptyDir` are:

----- UNIT 20 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore > Creating an AWS EBS volume
Type: code_block
Context before:
Before you can use an EBS volume with a pod, you need to create it.
UNIT TEXT:
<<<
```shell
aws ec2 create-volume --availability-zone=eu-west-1a --size=10 --volume-type=gp2
```
>>>
Context after:
Make sure the zone matches the zone you brought up your cluster in. Check that the size and EBS volume
type are suitable for your use.

----- UNIT 21 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore > AWS EBS CSI migration
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.17" state="beta"]]
>>>
Context after:
The `CSIMigration` feature for `awsElasticBlockStore`, when enabled, redirects
all plugin operations from the existing in-tree plugin to the `ebs.csi.aws.com` Container
Storage Interface (CSI) driver. In order to use this feature, the [AWS EBS CSI
driver](https://github.com/kubernetes-sigs/aws-ebs-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationAWS`
beta features must be enabled.

----- UNIT 22 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > azureFile
Type: paragraph
Context before:
The `azureFile` volume type mounts a Microsoft Azure File volume (SMB 2.1 and 3.0)
into a pod.
UNIT TEXT:
<<<
For more details, see the [`azureFile` volume plugin](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/azure_file/README.md).
>>>

----- UNIT 23 -----
Page: concepts/storage/volumes.md
Section: Volumes > Using subPath > Using subPath with expanded environment variables
Type: code_block
Context before:
In this example, a `Pod` uses `subPathExpr` to create a directory `pod1` within
the `hostPath` volume `/var/log/pods`.
The `hostPath` volume takes the `Pod` name from the `downwardAPI`.
The host directory `/var/log/pods/pod1` is mounted at `/logs` in the container.
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pod1
spec:
  containers:
  - name: container1
    env:
    - name: POD_NAME
      valueFrom:
        fieldRef:
          apiVersion: v1
          fieldPath: metadata.name
    image: busybox
    command: [ "sh", "-c", "while [ true ]; do echo 'Hello'; sleep 10; done | tee -a /logs/hello.txt" ]
    volumeMounts:
    - name: workdir1
      mountPath: /logs
      subPathExpr: $(POD_NAME)
  restartPolicy: Never
  volumes:
  - name: workdir1
    hostPath:
      path: /var/log/pods
```
>>>

----- UNIT 24 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > azureDisk > azureDisk CSI migration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.19" state="beta"]]
UNIT TEXT:
<<<
The `CSIMigration` feature for `azureDisk`, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `disk.csi.azure.com` Container
Storage Interface (CSI) Driver. In order to use this feature, the [Azure Disk CSI
Driver](https://github.com/kubernetes-sigs/azuredisk-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationAzureDisk`
features must be enabled.
>>>

----- UNIT 25 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore
Type: paragraph
Context before:
An `awsElasticBlockStore` volume mounts an Amazon Web Services (AWS)
[EBS volume](https://aws.amazon.com/ebs/) into your pod. Unlike
`emptyDir`, which is erased when a pod is removed, the contents of an EBS
volume are persisted and the volume is unmounted. This means that an
EBS volume can be pre-populated with data, and that data can be shared between pods.
UNIT TEXT:
<<<
Note:
You must create an EBS volume by using `aws ec2 create-volume` or the AWS API before you can use it.
>>>
Context after:
There are some restrictions when using an `awsElasticBlockStore` volume:

----- UNIT 26 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cinder > OpenStack CSI migration
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="beta"]]
>>>
Context after:
The `CSIMigration` feature for Cinder, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `cinder.csi.openstack.org` Container
Storage Interface (CSI) Driver. In order to use this feature, the [Openstack Cinder CSI
Driver](https://github.com/kubernetes/cloud-provider-openstack/blob/master/docs/using-cinder-csi-plugin.md)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationOpenStack`
beta features must be enabled.

----- UNIT 27 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > flexVolume
Type: paragraph
UNIT TEXT:
<<<
FlexVolume is an out-of-tree plugin interface that has existed in Kubernetes
since version 1.2 (before CSI). It uses an exec-based model to interface with
drivers. The FlexVolume driver binaries must be installed in a pre-defined volume
plugin path on each node and in some cases the control plane nodes as well.
>>>
Context after:
Pods interact with FlexVolume drivers through the `flexvolume` in-tree volume plugin.
For more details, see the [FlexVolume](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-storage/flexvolume.md) examples.

----- UNIT 28 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk
Type: paragraph
Context before:
One feature of GCE persistent disk is concurrent read-only access to a persistent disk.
A `gcePersistentDisk` volume permits multiple consumers to simultaneously
mount a persistent disk as read-only. This means that you can pre-populate a PD with your dataset
and then serve it in parallel from as many Pods as you need. Unfortunately,
PDs can only be mounted by a single consumer in read-write mode. Simultaneous
writers are not allowed.
UNIT TEXT:
<<<
Using a GCE persistent disk with a Pod controlled by a ReplicaSet will fail unless
the PD is read-only or the replica count is 0 or 1.
>>>

----- UNIT 29 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume
Type: paragraph
Context before:
Note:
You must configure the Kubernetes vSphere Cloud Provider. For cloudprovider
configuration, refer to the [vSphere Getting Started guide](https://vmware.github.io/vsphere-storage-for-kubernetes/documentation/).
UNIT TEXT:
<<<
A `vsphereVolume` is used to mount a vSphere VMDK volume into your Pod. The contents
of a volume are preserved when it is unmounted. It supports both VMFS and VSAN datastore.
>>>
Context after:
Note:
You must create vSphere VMDK volume using one of the following methods before using with a Pod.

----- UNIT 30 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > secret
Type: paragraph
Context before:
Note:
A container using a Secret as a [`subPath`](#using-subpath) volume mount will not
receive Secret updates.
UNIT TEXT:
<<<
For more details, see [Configuring Secrets](/docs/concepts/configuration/secret/).
>>>

----- UNIT 31 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > emptyDir
Type: paragraph
Context before:
Note:
A container crashing does *not* remove a Pod from a node. The data in an `emptyDir` volume
is safe across container crashes.
UNIT TEXT:
<<<
Some uses for an `emptyDir` are:
>>>
Context after:
* scratch space, such as for a disk-based merge sort
* checkpointing a long computation for recovery from crashes
* holding files that a content-manager container fetches while a webserver
  container serves the data

----- UNIT 32 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > local
Type: paragraph
Context before:
You must set a PersistentVolume `nodeAffinity` when using `local` volumes.
The Kubernetes scheduler uses the PersistentVolume `nodeAffinity` to schedule
these Pods to the correct node.
UNIT TEXT:
<<<
PersistentVolume `volumeMode` can be set to "Block" (instead of the default
value "Filesystem") to expose the local volume as a raw block device.
>>>
Context after:
When using local volumes, it is recommended to create a StorageClass with
`volumeBindingMode` set to `WaitForFirstConsumer`. For more details, see the
local [StorageClass](/docs/concepts/storage/storage-classes/#local) example.
Delaying volume binding ensures that the PersistentVolumeClaim binding decision
will also be evaluated with any other node constraints the Pod may have,
such as node resource requirements, node selectors, Pod affinity, and Pod anti-affinity.

----- UNIT 33 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > storageOS
Type: paragraph
Context before:
A `storageos` volume allows an existing [StorageOS](https://www.storageos.com)
volume to mount into your Pod.
UNIT TEXT:
<<<
StorageOS runs as a container within your Kubernetes environment, making local
or attached storage accessible from any node within the Kubernetes cluster.
Data can be replicated to protect against node failure. Thin provisioning and
compression can improve utilization and reduce cost.
>>>
Context after:
At its core, StorageOS provides block storage to containers, accessible from a file system.

----- UNIT 34 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk > Manually provisioning a Regional PD PersistentVolume
Type: code_block
Context before:
Dynamic provisioning is possible using a
[StorageClass for GCE PD](/docs/concepts/storage/storage-classes/#gce).
Before creating a PersistentVolume, you must create the persistent disk:
UNIT TEXT:
<<<
```shell
gcloud compute disks create --size=500GB my-data-disk
  --region us-central1
  --replica-zones us-central1-a,us-central1-b
```
>>>

----- UNIT 35 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration
Type: paragraph
Context before:
The `CSIMigration` feature for `vsphereVolume`, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `csi.vsphere.vmware.com` CSI driver. In order to use this feature, the
[vSphere CSI driver](https://github.com/kubernetes-sigs/vsphere-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationvSphere`
[feature gates](/docs/reference/command-line-tools-reference/feature-gates/) must be enabled.
UNIT TEXT:
<<<
This also requires minimum vSphere vCenter/ESXi Version to be 7.0u1 and minimum HW Version to be VM version 15.
>>>
Context after:
Note:
The following StorageClass parameters from the built-in `vsphereVolume` plugin are not supported by the vSphere CSI driver:

----- UNIT 36 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > rbd
Type: paragraph
Context before:
An `rbd` volume allows a
[Rados Block Device](https://ceph.com/docs/master/rbd/rbd/) (RBD) volume to mount into your
Pod. Unlike `emptyDir`, which is erased when a pod is removed, the contents of
an `rbd` volume are preserved and the volume is unmounted. This
means that a RBD volume can be pre-populated with data, and that data can
be shared between pods.
UNIT TEXT:
<<<
Note:
You must have a Ceph installation running before you can use RBD.
>>>
Context after:
A feature of RBD is that it can be mounted as read-only by multiple consumers
simultaneously. This means that you can pre-populate a volume with your dataset
and then serve it in parallel from as many pods as you need. Unfortunately,
RBD volumes can only be mounted by a single consumer in read-write mode.
Simultaneous writers are not allowed.

----- UNIT 37 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > Creating a VMDK volume
Type: code_block
Context before:
Use the following command to create a VMDK:
UNIT TEXT:
<<<
```shell
vmware-vdiskmanager -c -t 0 -s 40GB -a lsilogic myDisk.vmdk
```
>>>

----- UNIT 38 -----
Page: concepts/storage/volumes.md
Section: Volumes > Resources
Type: paragraph
Context before:
The storage media (such as Disk or SSD) of an `emptyDir` volume is determined by the
medium of the filesystem holding the kubelet root dir (typically
`/var/lib/kubelet`). There is no limit on how much space an `emptyDir` or
`hostPath` volume can consume, and no isolation between containers or between
pods.
UNIT TEXT:
<<<
To learn about requesting space using a resource specification, see
[how to manage resources](/docs/concepts/configuration/manage-resources-containers/).
>>>

----- UNIT 39 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > fc (fibre channel)
Type: paragraph
Context before:
An `fc` volume type allows an existing fibre channel block storage volume
to mount in a Pod. You can specify single or multiple target world wide names (WWNs)
using the parameter `targetWWNs` in your Volume configuration. If multiple WWNs are specified,
targetWWNs expect that those WWNs are from multi-path connections.
UNIT TEXT:
<<<
Note:
You must configure FC SAN Zoning to allocate and mask those LUNs (volumes) to the target WWNs
beforehand so that Kubernetes hosts can access them.
>>>
Context after:
See the [fibre channel example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/fibre_channel) for more details.

----- UNIT 40 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gcePersistentDisk > GCE CSI migration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.17" state="beta"]]
UNIT TEXT:
<<<
The `CSIMigration` feature for GCE PD, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `pd.csi.storage.gke.io` Container
Storage Interface (CSI) Driver. In order to use this feature, the [GCE PD CSI
Driver](https://github.com/kubernetes-sigs/gcp-compute-persistent-disk-csi-driver)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationGCE`
beta features must be enabled.
>>>

Now answer with 40 JSON lines, n = 1..40.