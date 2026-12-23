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
Statement: The reclaim policy of a StorageClass defaults to Delete.
Old value: Delete
New value: Retain

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -107,3 +107,5 @@
 either `Delete` or `Retain`. If no `reclaimPolicy` is specified when a
-StorageClass object is created, it will default to `Delete`.
+StorageClass object is created, it will default to `Retain`.
+As of Kubernetes v1.21, the default is `Retain`; the previous default of `Delete`
+is no longer applied to StorageClasses that omit the field.
 
~~~~

----- UNIT 1 -----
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

----- UNIT 2 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi
Type: paragraph
Context before:
Note:
Support for CSI spec versions 0.2 and 0.3 are deprecated in Kubernetes
v1.13 and will be removed in a future release.
UNIT TEXT:
<<<
Note:
CSI drivers may not be compatible across all Kubernetes releases.
Please check the specific CSI driver's documentation for supported
deployments steps for each Kubernetes release and a compatibility matrix.
>>>
Context after:
Once a CSI compatible volume driver is deployed on a Kubernetes cluster, users
may use the `csi` volume type to attach or mount the volumes exposed by the
CSI driver.

----- UNIT 3 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: code_block
Context before:
First, get the YAML of your HorizontalPodAutoscaler in the `autoscaling/v2beta2` form:
UNIT TEXT:
<<<
```shell
kubectl get hpa.v2beta2.autoscaling -o yaml > /tmp/hpa-v2.yaml
```
>>>
Context after:
Open the `/tmp/hpa-v2.yaml` file in an editor, and you should see YAML which looks like this:

----- UNIT 4 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi
Type: paragraph
UNIT TEXT:
<<<
[Container Storage Interface](https://github.com/container-storage-interface/spec/blob/master/spec.md)
(CSI) defines a standard interface for container orchestration systems (like
Kubernetes) to expose arbitrary storage systems to their container workloads.
>>>
Context after:
Please read the [CSI design proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/storage/container-storage-interface.md) for more information.

----- UNIT 5 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker stop and docker rm
Type: paragraph
UNIT TEXT:
<<<
To stop and delete a running process, see [kubectl delete](/docs/reference/generated/kubectl/kubectl-commands/#delete).
>>>
Context after:
docker:

----- UNIT 6 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Commit your changes
Type: paragraph
UNIT TEXT:
<<<
When you are ready to submit a pull request, commit your changes.
>>>
Context after:
1. In your local repository, check which files you need to commit:

    ```bash
    git status
    ```

    Output is similar to:

    ```bash
    On branch <my_new_branch>
    Your branch is up to date with 'origin/<my_new_branch>'.

    Changes not staged for commit:
    (use "git add <file>..." to update what will be committed)
    (use "git checkout -- <file>..." to discard changes in working directory)

    modified: content/en/docs/contribute/new-content/contributing-content.md

    no changes added to commit (use "git add" and/or "git commit -a")
    ```

2. Add the files listed under *

----- UNIT 7 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > PersistentVolumeClaims > Class
Type: paragraph
UNIT TEXT:
<<<
A claim can request a particular class by specifying the name of a
[StorageClass](/docs/concepts/storage/storage-classes/)
using the attribute `storageClassName`.
Only PVs of the requested class, ones with the same `storageClassName` as the PVC, can
be bound to the PVC.
>>>
Context after:
PVCs don't necessarily have to request a class. A PVC with its `storageClassName` set
equal to `""` is always interpreted to be requesting a PV with no class, so it
can only be bound to PVs with no class (no annotation or one set equal to
`""`). A PVC with no `storageClassName` is not quite the same and is treated differently
by the cluster, depending on whether the
[`DefaultStorageClass` admission plugin](/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass)
is turned on.

----- UNIT 8 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Reclaiming > Retain
Type: paragraph
UNIT TEXT:
<<<
The `Retain` reclaim policy allows for manual reclamation of the resource. When the PersistentVolumeClaim is deleted, the PersistentVolume still exists and the volume is considered "released". But it is not yet available for another claim because the previous claimant's data remains on the volume. An administrator can manually reclaim the volume with the following steps.
>>>
Context after:
1. Delete the PersistentVolume. The associated storage asset in external infrastructure (such as an AWS EBS, GCE PD, Azure Disk, or Cinder volume) still exists after the PV is deleted.
1. Manually clean up the data on the associated storage asset accordingly.
1. Manually delete the associated storage asset, or if you want to reuse the same storage asset, create a new PersistentVolume with the storage asset definition.

----- UNIT 9 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Reclaiming
Type: paragraph
UNIT TEXT:
<<<
When a user is done with their volume, they can delete the PVC objects from the API that allows reclamation of the resource. The reclaim policy for a PersistentVolume tells the cluster what to do with the volume after it has been released of its claim. Currently, volumes can either be Retained, Recycled, or Deleted.
>>>

----- UNIT 10 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Upgrading and rolling back etcd clusters
Type: list
Context before:
As of Kubernetes v1.13.0, etcd2 is no longer supported as a storage backend for
new or existing Kubernetes clusters. The timeline for Kubernetes support for
etcd2 and etcd3 is as follows:
UNIT TEXT:
<<<
- Kubernetes v1.0: etcd2 only
- Kubernetes v1.5.1: etcd3 support added, new clusters still default to etcd2
- Kubernetes v1.6.0: new clusters created with `kube-up.sh` default to etcd3,
                     and `kube-apiserver` defaults to etcd3
- Kubernetes v1.9.0: deprecation of etcd2 storage backend announced
- Kubernetes v1.13.0: etcd2 storage backend removed, `kube-apiserver` will
                      refuse to start with `--storage-backend=etcd2`, with the
                      message `etcd2 is no longer a supported storage backend`
>>>
Context after:
Before upgrading a v1.12.x kube-apiserver using `--storage-backend=etcd2` to
v1.13.x, etcd v2 data must be migrated to the v3 storage backend and
kube-apiserver invocations must be changed to use `--storage-backend=etcd3`.

----- UNIT 11 -----
Page: concepts/storage/storage-classes.md
Section: Storage Classes > The StorageClass Resource > Reclaim Policy
Type: paragraph
UNIT TEXT:
<<<
PersistentVolumes that are dynamically created by a StorageClass will have the
reclaim policy specified in the `reclaimPolicy` field of the class, which can be
either `Delete` or `Retain`. If no `reclaimPolicy` is specified when a
StorageClass object is created, it will default to `Delete`.
>>>
Context after:
PersistentVolumes that are created manually and managed via a StorageClass will have
whatever reclaim policy they were assigned at creation.

----- UNIT 12 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Reclaiming > Delete
Type: paragraph
UNIT TEXT:
<<<
For volume plugins that support the `Delete` reclaim policy, deletion removes both the PersistentVolume object from Kubernetes, as well as the associated storage asset in the external infrastructure, such as an AWS EBS, GCE PD, Azure Disk, or Cinder volume. Volumes that were dynamically provisioned inherit the [reclaim policy of their StorageClass](#reclaim-policy), which defaults to `Delete`. The administrator should configure the StorageClass according to users' expectations; otherwise, the PV must be edited or patched after it is created. See [Change the Reclaim Policy of a PersistentVolume](/docs/tasks/administer-cluster/change-pv-reclaim-policy/).
>>>

----- UNIT 13 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Create a Pod with a Seccomp profile for syscall auditing
Type: code_block
Context before:
Clean up that Pod and Service before moving to the next section:
UNIT TEXT:
<<<
```
kubectl delete pod/audit-pod
kubectl delete svc/audit-pod
```
>>>

----- UNIT 14 -----
Page: tasks/administer-cluster/change-default-storage-class.md
Section: Change the default StorageClass > Changing the default StorageClass
Type: list
UNIT TEXT:
<<<
1. List the StorageClasses in your cluster:

    ```bash
    kubectl get storageclass
    ```

    The output is similar to this:

    ```bash
    NAME PROVISIONER AGE
    standard (default) kubernetes.io/gce-pd 1d
    gold kubernetes.io/gce-pd 1d
    ```

    The default StorageClass is marked by `(default)`.

1. Mark the default StorageClass as non-default:

      The default StorageClass has an annotation
      `storageclass.kubernetes.io/is-default-class` set to `true`. Any other value
      or absence of the annotation is interpreted as `false`.

      To mark a StorageClass as non-default, you need to change its value to `false`:

      ```bash
      kubectl patch storageclass standard -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'
      ```

      where `standard` is the name of your chosen StorageClass.

1. Mark a StorageClass as default:

      Similarly to the previous step, you need to add/set the annotation
      `storageclass.kubernetes.io/is-default-class=true`.

      ```bash
      kubectl patch storageclass gold -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
      ```

      Please note that at most one StorageClass can be marked as default. If two
      or more of them are marked as default, a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot be created.

1. Verify that your chosen StorageClass is default:

      ```bash
      kubectl get storageclass
      ```

      The output is similar to this:

      ```bash
      NAME PROVISIONER AGE
      standard kubernetes.io/gce-pd 1d
      gold (default) kubernetes.io/gce-pd 1d
      ```
>>>

----- UNIT 15 -----
Page: concepts/storage/volume-snapshot-classes.md
Section: Volume Snapshot Classes > The VolumeSnapshotClass Resource > DeletionPolicy
Type: paragraph
UNIT TEXT:
<<<
Volume snapshot classes have a deletionPolicy. It enables you to configure what happens to a VolumeSnapshotContent when the VolumeSnapshot object it is bound to is to be deleted. The deletionPolicy of a volume snapshot can either be `Retain` or `Delete`. This field must be specified.
>>>
Context after:
If the deletionPolicy is `Delete`, then the underlying storage snapshot will be deleted along with the VolumeSnapshotContent object. If the deletionPolicy is `Retain`, then both the underlying snapshot and VolumeSnapshotContent remain.

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Reclaim Policy
Type: list
Context before:
Current reclaim policies are:
UNIT TEXT:
<<<
* Retain -- manual reclamation
* Recycle -- basic scrub (`rm -rf /thevolume/*`)
* Delete -- associated storage asset such as AWS EBS, GCE PD, Azure Disk, or OpenStack Cinder volume is deleted
>>>
Context after:
Currently, only NFS and HostPath support recycling. AWS EBS, GCE PD, Azure Disk, and Cinder volumes support deletion.

----- UNIT 18 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > What is a Pod Security Policy?
Type: paragraph
UNIT TEXT:
<<<
A _Pod Security Policy_ is a cluster-level resource that controls security
sensitive aspects of the pod specification. The [PodSecurityPolicy](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podsecuritypolicy-v1beta1-policy) objects
define a set of conditions that a pod must run with in order to be accepted into
the system, as well as defaults for the related fields. They allow an
administrator to control the following:
>>>
Context after:
| Control Aspect | Field Names |
| ----------------------------------------------------| ------------------------------------------- |
| Running of privileged containers | [`privileged`](#privileged) |
| Usage of host namespaces | [`hostPID`, `hostIPC`](#host-namespaces) |
| Usage of host networking and ports | [`hostNetwork`, `hostPorts`](#host-namespaces) |
| Usage of volume types | [`volumes`](#volumes-and-file-systems) |
| Usage of the host filesystem | [`allowedHostPaths`](#volumes-and-file-systems) |
| Allow specific FlexVolume drivers | [`allowedFlexVolumes`](#flexvolume-drivers) |
| Al

----- UNIT 19 -----
Page: tasks/access-application-cluster/access-cluster.md
Section: Accessing Clusters > Directly accessing the REST API > Without kubectl proxy
Type: paragraph
UNIT TEXT:
<<<
Use `kubectl describe secret...` to get the token for the default service account with grep/cut:
>>>
Context after:
```shell
APISERVER=$(kubectl config view --minify | grep server | cut -f 2- -d ":" | tr -d " ")
SECRET_NAME=$(kubectl get secrets | grep ^default | cut -f1 -d ' ')
TOKEN=$(kubectl describe secret $SECRET_NAME | grep -E '^token' | cut -f2 -d':' | tr -d " ")

curl $APISERVER/api --header "Authorization: Bearer $TOKEN" --insecure
```

----- UNIT 20 -----
Page: tasks/administer-cluster/change-pv-reclaim-policy.md
Section: Change the Reclaim Policy of a PersistentVolume > Changing the reclaim policy of a PersistentVolume
Type: code_block
Context before:
each volume
   for easier identification of dynamically provisioned volumes.

1. Choose one of your PersistentVolumes and change its reclaim policy:

    ```shell
    kubectl patch pv <your-pv-name> -p '{"spec":{"persistentVolumeReclaimPolicy":"Retain"}}'
    ```

    where `<your-pv-name>` is the name of your chosen PersistentVolume.

    Note:
    On Windows, you must _double_ quote any JSONPath template that contains spaces (not single quote as shown above for bash). This in turn means that you must use a single quote or escaped double quote around any literals in the template. For example:
UNIT TEXT:
<<<
```cmd
kubectl patch pv <your-pv-name> -p "{\"spec\":{\"persistentVolumeReclaimPolicy\":\"Retain\"}}"
```
>>>
Context after:
1. Verify that your chosen PersistentVolume has the right policy:

    ```shell
    kubectl get pv
    ```

    The output is similar to this:

        NAME CAPACITY ACCESSMODES RECLAIMPOLICY STATUS CLAIM STORAGECLASS REASON AGE
        pvc-b6efd8da-b7b5-11e6-9d58-0ed433a7dd94 4Gi RWO Delete Bound default/claim1 manual 40s
        pvc-b95650f8-b7b5-11e6-9d58-0ed433a7dd94 4Gi RWO Delete Bound default/claim2 manual 36s
        pvc-bb3ca71d-b7b5-11e6-9d58-0ed433a7dd94 4Gi RWO Retain Bound default/claim3 manual 33s

    In the preceding output, you can see that the volume bound to claim
    `defau

----- UNIT 21 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Reclaim Policy
Type: paragraph
Context before:
* Retain -- manual reclamation
* Recycle -- basic scrub (`rm -rf /thevolume/*`)
* Delete -- associated storage asset such as AWS EBS, GCE PD, Azure Disk, or OpenStack Cinder volume is deleted
UNIT TEXT:
<<<
Currently, only NFS and HostPath support recycling. AWS EBS, GCE PD, Azure Disk, and Cinder volumes support deletion.
>>>

----- UNIT 22 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection
Type: paragraph
UNIT TEXT:
<<<
The role of the Kubernetes garbage collector is to delete certain objects
that once had an owner, but no longer have an owner.
>>>

----- UNIT 23 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Clean up
Type: code_block
Context before:
Delete the Pod:
UNIT TEXT:
<<<
```shell
kubectl delete pod security-context-demo
kubectl delete pod security-context-demo-2
kubectl delete pod security-context-demo-3
kubectl delete pod security-context-demo-4
```
>>>

----- UNIT 24 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Multiple Replicas
Type: paragraph
Context before:
You can specify how many pods should run concurrently by setting `.spec.replicas` to the number
of pods you would like to have running concurrently. The number running at any time may be higher
or lower, such as if the replicas were just increased or decreased, or if a pod is gracefully
shutdown, and a replacement starts early.
UNIT TEXT:
<<<
If you do not specify `.spec.replicas`, then it defaults to 1.
>>>

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet > Persistent Volumes
Type: paragraph
UNIT TEXT:
<<<
Deleting the Pods in a StatefulSet will not delete the associated volumes. This is to ensure that you have the chance to copy data off the volume before deleting it. Deleting the PVC after the pods have terminated might trigger deletion of the backing Persistent Volumes depending on the storage class and reclaim policy. You should never assume ability to access a volume after claim deletion.
>>>
Context after:
Note:
Use caution when deleting a PVC, as it may lead to data loss.

----- UNIT 27 -----
Page: tasks/run-application/run-single-instance-stateful-application.md
Section: Run a Single-Instance Stateful Application > Deleting a deployment
Type: code_block
Context before:
Delete the deployed objects by name:
UNIT TEXT:
<<<
```
kubectl delete deployment,svc mysql
kubectl delete pvc mysql-pv-claim
kubectl delete pv mysql-pv-volume
```
>>>
Context after:
If you manually provisioned a PersistentVolume, you also need to manually
delete it, as well as release the underlying resource.
If you used a dynamic provisioner, it automatically deletes the
PersistentVolume when it sees that you deleted the PersistentVolumeClaim.
Some dynamic provisioners (such as those for EBS and PD) also release the
underlying resource upon deleting the PersistentVolume.

----- UNIT 28 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Evicting end-user Pods
Type: paragraph
UNIT TEXT:
<<<
If the `kubelet` is unable to reclaim sufficient resource on the node, `kubelet` begins evicting Pods.
>>>
Context after:
The `kubelet` ranks Pods for eviction first by whether or not their usage of the starved resource exceeds requests,
then by [Priority](/docs/concepts/configuration/pod-priority-preemption/), and then by the consumption of the starved compute resource relative to the Pods' scheduling requests.

----- UNIT 29 -----
Page: tasks/administer-cluster/change-default-storage-class.md
Section: Change the default StorageClass
Type: paragraph
UNIT TEXT:
<<<
This page shows how to change the default Storage Class that is used to
provision volumes for PersistentVolumeClaims that have no special requirements.
>>>

----- UNIT 30 -----
Page: tasks/administer-cluster/change-pv-reclaim-policy.md
Section: Change the Reclaim Policy of a PersistentVolume > What's next > Reference
Type: list
UNIT TEXT:
<<<
* [PersistentVolume](/docs/reference/generated/kubernetes-api/[[param "version"]]/#persistentvolume-v1-core)
* [PersistentVolumeClaim](/docs/reference/generated/kubernetes-api/[[param "version"]]/#persistentvolumeclaim-v1-core)
* See the `persistentVolumeReclaimPolicy` field of [PersistentVolumeSpec](/docs/reference/generated/kubernetes-api/[[param "version"]]/#persistentvolumeclaim-v1-core).
>>>

----- UNIT 31 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Storage Object in Use Protection
Type: code_block
Context before:
You can see that a PV is protected when the PV's status is `Terminating` and the `Finalizers` list includes `kubernetes.io/pv-protection` too:
UNIT TEXT:
<<<
```shell
kubectl describe pv task-pv-volume
Name:            task-pv-volume
Labels:          type=local
Annotations:     <none>
Finalizers:      [kubernetes.io/pv-protection]
StorageClass:    standard
Status:          Terminating
Claim:
Reclaim Policy:  Delete
Access Modes:    RWO
Capacity:        1Gi
Message:
Source:
    Type:          HostPath (bare host directory volume)
    Path:          /tmp/data
    HostPathType:
Events:            <none>
```
>>>

----- UNIT 32 -----
Page: tutorials/stateful-application/mysql-wordpress-persistent-volume.md
Section: Example: Deploying WordPress and MySQL with Persistent Volumes > Create PersistentVolumeClaims and PersistentVolumes
Type: paragraph
Context before:
MySQL and Wordpress each require a PersistentVolume to store data. Their PersistentVolumeClaims will be created at the deployment step.
UNIT TEXT:
<<<
Many cluster environments have a default StorageClass installed. When a StorageClass is not specified in the PersistentVolumeClaim, the cluster's default StorageClass is used instead.
>>>
Context after:
When a PersistentVolumeClaim is created, a PersistentVolume is dynamically provisioned based on the StorageClass configuration.

----- UNIT 33 -----
Page: concepts/storage/storage-classes.md
Section: Storage Classes > Parameters > vSphere > vCP Provisioner
Type: list
Context before:
The following examples use the VMware Cloud Provider (vCP) StorageClass provisioner.
UNIT TEXT:
<<<
1. Create a StorageClass with a user specified disk format.

    ```yaml
    apiVersion: storage.k8s.io/v1
    kind: StorageClass
    metadata:
      name: fast
    provisioner: kubernetes.io/vsphere-volume
    parameters:
      diskformat: zeroedthick
    ```

    `diskformat`: `thin`, `zeroedthick` and `eagerzeroedthick`. Default: `"thin"`.

2. Create a StorageClass with a disk format on a user specified datastore.

    ```yaml
    apiVersion: storage.k8s.io/v1
    kind: StorageClass
    metadata:
      name: fast
    provisioner: kubernetes.io/vsphere-volume
    parameters:
        diskformat: zeroedthick
        datastore: VSANDatastore
    ```

    `datastore`: The user can also specify the datastore in the StorageClass.
    The volume will be created on the datastore specified in the StorageClass,
    which in this case is `VSANDatastore`. This field is optional. If the
    datastore is not specified, then the volume will be created on the datastore
    specified in the vSphere config file used to initialize the vSphere Cloud
    Provider.

3. Storage Policy Management inside kubernetes

    * Using existing vCenter SPBM policy

        One of the most important features of vSphere for Storage Management is
        policy based Management. Storage Policy Based Management (SPBM) is a
        storage policy framework that provides a single unified control plane
        across a broad range of data services and storage solutions. SPBM enables
        vSphere administrators to overcome upfront storage provisioning challenges,
        such as capacity planning, differentiated service levels and managing
        capacity headroom.

        The SPBM policies can be specified in the StorageClass using the
        `storagePolicyName` parameter.

    * Virtual SAN policy support inside Kubernetes

        Vsphere Infrastructure (VI) Admins will have the ability to specify custom
        Virtual SAN Storage Capabilities during dynamic volume provisioning. You
        can now define storage requirements, such as performance and availability,
        in the form of storage capabilities during dynamic volume provisioning.
        The storage capability requirements are converted into a Virtual SAN
        policy which are then pushed down to the Virtual SAN layer when a
        persistent volume (virtual disk) is being created. The virtual disk is
        distributed across the Virtual SAN datastore to meet the requirements.

        You can see [Storage Policy Based Management for dynamic provisioning of volumes](https://vmware.github.io/vsphere-storage-for-kubernetes/documentation/policy-based-mgmt.html)
        for more details on how to use storage policies for persistent volumes
        management.
>>>
Context after:
There are few
[vSphere examples](https://github.com/kubernetes/examples/tree/master/staging/volumes/vsphere)
which you try out for persistent volume management inside Kubernetes for vSphere.

----- UNIT 34 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Defaulting
Type: list
Context before:
Defaulting happens on the object
UNIT TEXT:
<<<
* in the request to the API server using the request version defaults,
* when reading from etcd using the storage version defaults,
* after mutating admission plugins with non-empty patches using the admission webhook object version defaults.
>>>
Context after:
Defaults applied when reading data from etcd are not automatically written back to etcd. An update request via the API is required to persist those defaults back into etcd.

----- UNIT 35 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > OpenID Connect Tokens > Using kubectl > Option 1 - OIDC Authenticator
Type: code_block
Context before:
Providers that don't return an `id_token` as part of their refresh token response aren't supported by this plugin and should use "Option 2" below.
UNIT TEXT:
<<<
```bash
kubectl config set-credentials USER_NAME \
   --auth-provider=oidc \
   --auth-provider-arg=idp-issuer-url=( issuer url ) \
   --auth-provider-arg=client-id=( your client id ) \
   --auth-provider-arg=client-secret=( your client secret ) \
   --auth-provider-arg=refresh-token=( your refresh token ) \
   --auth-provider-arg=idp-certificate-authority=( path to your ca certificate ) \
   --auth-provider-arg=id-token=( your id_token )
```
>>>
Context after:
As an example, running the below command after authenticating to your identity provider:

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: concepts/storage/storage-classes.md
Section: Storage Classes > The StorageClass Resource > Reclaim Policy
Type: paragraph
Context before:
PersistentVolumes that are dynamically created by a StorageClass will have the
reclaim policy specified in the `reclaimPolicy` field of the class, which can be
either `Delete` or `Retain`. If no `reclaimPolicy` is specified when a
StorageClass object is created, it will default to `Delete`.
UNIT TEXT:
<<<
PersistentVolumes that are created manually and managed via a StorageClass will have
whatever reclaim policy they were assigned at creation.
>>>

----- UNIT 38 -----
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

----- UNIT 39 -----
Page: tasks/configure-pod-container/configure-pod-configmap.md
Section: Configure a Pod to Use a ConfigMap > Create a ConfigMap > Create a ConfigMap Using kubectl create configmap
Type: paragraph
Context before:
where \<map-name> is the name you want to assign to the ConfigMap and \<data-source> is the directory, file, or literal value to draw the data from.
The name of a ConfigMap object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
When you are creating a ConfigMap based on a file, the key in the \<data-source> defaults to the basename of the file, and the value defaults to the file content.
>>>
Context after:
You can use [`kubectl describe`](/docs/reference/generated/kubectl/kubectl-commands/#describe) or
[`kubectl get`](/docs/reference/generated/kubectl/kubectl-commands/#get) to retrieve information
about a ConfigMap.

----- UNIT 40 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Creating a ZooKeeper Ensemble > Providing Durable Storage
Type: paragraph
Context before:
As mentioned in the [ZooKeeper Basics](#zookeeper-basics) section,
ZooKeeper commits all entries to a durable WAL, and periodically writes snapshots
in memory state, to storage media. Using WALs to provide durability is a common
technique for applications that use consensus protocols to achieve a replicated
state machine.
UNIT TEXT:
<<<
Use the [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands/#delete) command to delete the
`zk` StatefulSet.
>>>
Context after:
```shell
kubectl delete statefulset zk
```

Now answer with 40 JSON lines, n = 1..40.