# 7.4 check items, chunk 09 (25 items)

## Item 0c9418f5be

### Existing text (from `tasks/administer-cluster/cpu-management-policies.md`)

```markdown
* [`none`](#none-policy): the default policy.
* [`static`](#static-policy): allows pods with certain resource characteristics to be
  granted increased CPU affinity and exclusivity on the node.
```

### New page

````markdown
---
title: Configuring CPU Manager Policies
content_type: task
---

The kubelet CPU Manager can assign exclusive CPUs to containers with guaranteed CPU resources. Exclusive assignment can reduce contention and improve latency for workloads that benefit from predictable CPU placement. It works alongside the Linux CPU scheduler and node resource allocation, so requests and reservations must be planned carefully.

## Select a policy

The default CPU Manager policy is `static` starting with Kubernetes v1.21, replacing `none`. The static policy allows eligible containers in Guaranteed Pods with integer CPU requests to receive exclusive CPU assignments. The policy is selected in kubelet configuration and applies to the node where that kubelet runs.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cpuManagerPolicy: static
cpuManagerReconcilePeriod: 5s
```

Use the configuration API version supported by the kubelet. The default policy does not provide exclusive CPU allocation; static assignment is available only when the Pod and container satisfy the required QoS and CPU request conditions.

## Reserve CPUs for the system

Configure `reservedSystemCPUs` or the relevant kubelet reservations so that system daemons have CPU capacity outside the pool available for exclusive assignment. Without a suitable reservation, system processes may compete with guaranteed workloads or leave the kubelet unable to maintain normal node behavior.

A container's CPU limit and request affect eligibility. The request should be an integer number of CPUs for the exclusive pool, and the Pod must meet Guaranteed QoS requirements. Check resource values on all containers, including sidecars, because a mismatch can prevent the Pod from qualifying.

## Apply and verify

Set the policy on a node, restart kubelet according to the distribution's procedure, and schedule a test Pod with the required resources. Observe kubelet logs and CPU manager state on the node. CPU pinning can change performance characteristics, so benchmark the workload and monitor utilization before expanding deployment.

If the policy cannot allocate CPUs, check allocatable capacity, system reservations, and the Pod's requests and limits. The policy does not create more CPU capacity; it changes assignment for eligible containers. Coordinate policy changes with node pool rollout plans because existing Pods may need to be recreated to receive a new assignment.

Use a dedicated node pool for latency-sensitive workloads when practical. Keep ordinary workloads on nodes with the default scheduling behavior and avoid assuming that CPU exclusivity alone guarantees low latency; memory, interrupts, storage, and network contention can still affect the application.
Keep a record of the kubelet configuration source and the node pool that uses the policy. When a node is rebuilt, confirm that the policy and CPU reservations are restored before scheduling latency-sensitive workloads on it.

````

## Item 1ae56115bd

### Existing text (from `tasks/administer-cluster/change-default-storage-class.md`)

````markdown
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
````

### New page

````markdown
---
title: Handle multiple default StorageClasses
content_type: task
---

A StorageClass describes how a provisioner creates persistent storage. Marking a class as default lets a PersistentVolumeClaim omit `storageClassName` and still request dynamic provisioning. Clusters should normally have one default class so that a new claim has an unambiguous storage policy, but administrators may encounter multiple defaults during a migration or when a platform installs its own class.

## Understand default selection

For Kubernetes v1.21, with more than one default StorageClass, a PVC without storageClassName is created and uses the most recently created default StorageClass. This replaces the previous behavior described as more than one default StorageClass makes PVC without storageClassName fail. The selection is based on class creation time; it is not an evaluation of which backend is cheaper, faster, or more appropriate for the workload.

A claim that explicitly names a class avoids relying on the default:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: archive-data
spec:
  storageClassName: durable
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 20Gi
```

Use an explicit class when an application depends on a particular provisioner or performance profile. A PVC that intentionally opts out of dynamic provisioning can set an empty `storageClassName` where supported by the API and storage workflow. Review the resulting claim before assuming a volume was provisioned.

## Inspect and resolve duplicate defaults

List classes and check their annotations:

```bash
kubectl get storageclass
kubectl get storageclass -o yaml
```

The default marker is stored as an annotation on each StorageClass. If two classes are marked default, decide which class should remain the cluster default and update the source configuration for the other. Some distributions or addon managers recreate classes, so changing only the live object may not persist.

Before removing a default marker, identify workloads that omit `storageClassName`. A newly created claim can select a different backend after the default changes. Existing bound claims retain their volume, but an unbound claim may be provisioned later under the then-current default. Check PVC events and the selected class when diagnosing unexpected storage.

## Plan a migration

During a platform migration, make class creation order and default annotations explicit. Apply the intended default last only when the cluster's selection behavior requires it, and document any temporary overlap. Test with a disposable claim, confirm the provisioner and reclaim policy, and delete the test resources according to your data-retention policy.

Do not rely on defaulting for stateful workloads with specific durability or latency requirements. Name the intended StorageClass in the application manifest, monitor volume provisioning, and keep a rollback path for class changes. StorageClass defaults affect new claims; they do not convert existing volumes or move data automatically.

````

## Item 0e6696db07

### Existing text (from `concepts/storage/dynamic-provisioning.md`)

```markdown
An administrator can mark a specific `StorageClass` as default by adding the
`storageclass.kubernetes.io/is-default-class` annotation to it.
When a default `StorageClass` exists in a cluster and a user creates a
`PersistentVolumeClaim` with `storageClassName` unspecified, the
`DefaultStorageClass` admission controller automatically adds the
`storageClassName` field pointing to the default storage class.
```

### New page

````markdown
---
title: Mark a StorageClass as the default
content_type: task
---

A default StorageClass is used when a PersistentVolumeClaim does not specify `storageClassName`. This allows a cluster to provision storage for common claims without requiring every workload author to choose a class explicitly. The default should represent an appropriate general-purpose option for the cluster, while specialized workloads can request a different class.

## Set the default annotation

In Kubernetes v1.21, mark a StorageClass as default by setting the `storageclass.kubernetes.io/default` annotation to the string `true`. This replaces the earlier annotation key `storageclass.kubernetes.io/is-default-class`. The annotation is metadata on the StorageClass and does not change the provisioner or parameters used to create volumes.

A StorageClass manifest can include the annotation:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: standard
  annotations:
    storageclass.kubernetes.io/default: "true"
provisioner: example.csi.driver
volumeBindingMode: WaitForFirstConsumer
```

Use a provisioner supported by your cluster; the example driver name is illustrative. Apply the manifest and check the class:

```bash
kubectl apply -f standard-storageclass.yaml
kubectl get storageclass
kubectl describe storageclass standard
```

The default class is commonly displayed with a `(default)` marker. A claim that sets `storageClassName` explicitly continues to request that class. To request no dynamic provisioning, a claim can use an empty string where supported by the API and storage workflow.

## Avoid ambiguous defaults

At most one StorageClass should normally be marked default. If multiple classes carry the default annotation, a PVC without a class may be provisioned in an unexpected way or rejected depending on the cluster behavior. Before promoting a new default, remove the annotation from the existing one and verify the result. Keep the manifests for both classes under version control so the intended state is reproducible.

A default class does not guarantee that a volume can be created. The provisioner must be installed and healthy, and its parameters must be valid for the storage backend. Inspect PVC events when a claim remains pending. Also check zone constraints, access modes, capacity, and `volumeBindingMode`.

## Change the default safely

If your cluster distribution or addon manager reconciles StorageClass objects, a manual patch may be overwritten. Update the source configuration used by that manager. Test the change with a new PVC before relying on it for production data. Existing claims and bound volumes are not automatically moved when the default class changes, so plan a data migration separately when workloads need a different backend. Review capacity and performance characteristics with application owners before promoting a class, especially where provisioned volumes incur ongoing cost.

````

## Item b85095c970

### Existing text (from `tasks/manage-kubernetes-objects/imperative-config.md`)

```markdown
Warning:
Updating objects with the `replace` command drops all
parts of the spec not specified in the configuration file. This
should not be used with objects whose specs are partially managed
by the cluster, such as Services of type `LoadBalancer`, where
the `externalIPs` field is managed independently from the configuration
file. Independently managed fields must be copied to the configuration
file to prevent `replace` from dropping them.
```

### New page

````markdown
---
title: Manage Service external addresses declaratively
content_type: task
---

A Service of type `LoadBalancer` can receive an address that clients use to reach an application from outside the cluster. The Service API also includes `externalIPs`, a list of addresses for which cluster networking routes traffic to the Service. These values describe the addresses associated with the Service; the control plane does not automatically provision a cloud load balancer merely because an external IP is listed.

## Set external IP values

In Kubernetes v1.21, the externalIPs field is managed through the configuration file. This replaces the earlier behavior in which the externalIPs field is managed independently from the configuration and updated by the system or cloud. Declare the intended addresses in the Service manifest and apply the change through your normal configuration workflow. The network around the cluster must route traffic for those addresses to nodes that can forward it to the Service.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: reports
  namespace: apps
spec:
  type: ClusterIP
  externalIPs:
  - 192.0.2.45
  selector:
    app: reports
  ports:
  - name: http
    port: 80
    targetPort: 8080
```

Use addresses that are reserved for the cluster or assigned by the network administrator. Do not choose an address already used by another host or Service. `externalIPs` does not create a firewall rule, announce a route, allocate an IP from a cloud provider, or provide health checking. Those responsibilities belong to the surrounding network or a load balancer implementation.

## Apply and inspect configuration

Store the Service manifest in version control and apply it with `kubectl apply -f`. Inspect the live object to verify the field:

```bash
kubectl apply -f reports-service.yaml
kubectl get service reports -n apps -o yaml
```

For imperative changes, `kubectl patch` can update a list, but keep the declarative source synchronized or a later apply may revert the patch. Review changes to externally reachable addresses because they can expose an application beyond the cluster network.

## Troubleshoot connectivity

If a client cannot connect, check DNS or the destination address first, then verify that the network routes packets to a node. Confirm Service selectors match ready Pods and that the target port is listening. Network policies, host firewalls, and cloud security groups can block traffic even when the Service object is correct. Inspect EndpointSlices and test from a client in the same network path as the intended users.

For cloud-provisioned addresses, use the provider's load balancer integration and the appropriate Service type or annotations. Do not assume that an `externalIPs` entry represents a managed resource. If the external address changes, update the configuration and coordinate DNS, routing, and client caches. Keep a rollback manifest available so an incorrect address can be removed quickly without altering unrelated Service fields.


````

## Item 9541d541d3

### Existing text (from `setup/release/notes.md`)

```markdown
- A bug was fixed in kubelet where exec probe timeouts were not respected. This may result in unexpected behavior since the default timeout (if not specified) is `1s` which may be too small for some exec probes. Ensure that pods relying on this behavior are updated to correctly handle probe timeouts. See [configure probe](https://docs.k8s.io/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/#configure-probes) section of the documentation for more details.

  - This change in behavior may be unexpected for some clusters and can be disabled by turning off the `ExecProbeTimeout` feature gate. This gate will be locked and removed in future releases so that exec probe timeouts are always respected. ([#94115](https://github.com/kubernetes/kubernetes/pull/94115), [@andrewsykim](https://github.com/andrewsykim)) [SIG Node and Testing]
- RuntimeClass feature graduates to General Availability. Promote `node.k8s.io` API groups from `v1beta1` to `v1`. `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
- API priority and fairness graduated to beta. 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers. ([#96527](https://github.com/kubernetes/kubernetes/pull/96527), [@adtac](https://github.com/adtac)) [SIG API Machinery and Testing]
- For CSI drivers, kubelet no longer creates the target_path for NodePublishVolume in accordance with the CSI spec. Kubelet also no longer checks if staging and target paths are mounts or corrupted. CSI drivers need to be idempotent and do any necessary mount verification. ([#88759](https://github.com/kubernetes/kubernetes/pull/88759), [@andyzhangx](https://github.com/andyzhangx)) [SIG Storage]
- Kubeadm: http://git.k8s.io/enhancements/keps/sig-cluster-lifecycle/kubeadm/2067-rename-master-label-taint/README.md ([#95382](https://github.com/kubernetes/kubernetes/pull/95382), [@neolit123](https://github.com/neolit123)) [SIG Cluster Lifecycle]
  - The label applied to control-plane nodes "node-role.kubernetes.io/master" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Introduce a new label "node-role.kubernetes.io/control-plane" that will be applied in parallel to "node-role.kubernetes.io/master" until the removal of the "node-role.kubernetes.io/master" label.
  - Make "kubeadm upgrade apply" add the "node-role.kubernetes.io/control-plane" label on existing nodes that only have the "node-role.kubernetes.io/master" label during upgrade.
  - Please adapt your tooling built on top of kubeadm to use the "node-role.kubernetes.io/control-plane" label.
  - The taint applied to control-plane nodes "node-role.kubernetes.io/master:NoSchedule" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Apply toleration for a new, future taint "node-role.kubernetes.io/control-plane:NoSchedule" to the kubeadm CoreDNS / kube-dns managed manifests. Note that this taint is not yet applied to kubeadm control-plane nodes.
  - Please adapt your workloads to tolerate the same future taint preemptively.

- Kubeadm: improve the validation of serviceSubnet and podSubnet.
  ServiceSubnet has to be limited in size, due to implementation details, and the mask can not allocate more than 20 bits.
  PodSubnet validates against the corresponding cluster "--node-cidr-mask-size" of the kube-controller-manager, it fail if the values are not compatible.
  kubeadm no longer sets the node-mask automatically on IPv6 deployments, you must check that your IPv6 service subnet mask is compatible with the default node mask /64 or set it accordenly.
  Previously, for IPv6, if the podSubnet had a mask lower than /112, kubeadm calculated a node-mask to be multiple of eight and splitting the available bits to maximise the number used for nodes. ([#95723](https://github.com/kubernetes/kubernetes/pull/95723), [@aojea](https://github.com/aojea)) [SIG Cluster Lifecycle]
- The deprecated flag --experimental-kustomize is now removed from kubeadm commands. Use --experimental-patches instead, which was introduced in 1.19. Migration infromation available in --help description for --exprimental-patches. ([#94871](https://github.com/kubernetes/kubernetes/pull/94871), [@neolit123](https://github.com/neolit123))
- Windows hyper-v container featuregate is deprecated in 1.20 and will be removed in 1.21 ([#95505](https://github.com/kubernetes/kubernetes/pull/95505), [@wawa0210](https://github.com/wawa0210)) [SIG Node and Windows]
- The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed. The insecure address flags `--address` and `--insecure-bind-address` have no effect in kube-apiserver and will be removed in v1.24. The insecure port flags `--port` and `--insecure-port` may only be set to 0 and will be removed in v1.24. ([#95856](https://github.com/kubernetes/kubernetes/pull/95856), [@knight42](https://github.com/knight42), [SIG API Machinery, Node, Testing])
- Add dual-stack Services (alpha). This is a BREAKING CHANGE to an alpha API.
  It changes the dual-stack API wrt Service from a single ipFamily field to 3
  fields: ipFamilyPolicy (SingleStack, PreferDualStack, RequireDualStack),
  ipFamilies (a list of families assigned), and clusterIPs (inclusive of
  clusterIP). Most users do not need to set anything at all, defaulting will
  handle it for them. Services are single-stack unless the user asks for
  dual-stack. This is all gated by the "IPv6DualStack" feature gate. ([#91824](https://github.com/kubernetes/kubernetes/pull/91824), [@khenidak](https://github.com/khenidak)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- `TokenRequest` and `TokenRequestProjection` are now GA features. The following flags are required by the API server:
  - `--service-account-issuer`, should be set to a URL identifying the API server that will be stable over the cluster lifetime.
  - `--service-account-key-file`, set to one or more files containing one or more public keys used to verify tokens.
  - `--service-account-signing-key-file`, set to a file containing a private key to use to sign service account tokens. Can be the same file given to `kube-controller-manager` with `--service-account-private-key-file`. ([#95896](https://github.com/kubernetes/kubernetes/pull/95896), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Auth, Cluster Lifecycle]
- kubeadm: make the command "kubeadm alpha kubeconfig user" accept a "--config" flag and remove the following flags:
  - apiserver-advertise-address / apiserver-bind-port: use either localAPIEndpoint from InitConfiguration or controlPlaneEndpoint from ClusterConfiguration.
  - cluster-name: use clusterName from ClusterConfiguration
  - cert-dir: use certificatesDir from ClusterConfiguration ([#94879](https://github.com/kubernetes/kubernetes/pull/94879), [@knight42](https://github.com/knight42)) [SIG Cluster Lifecycle]
- Resolves non-deterministic behavior of the garbage collection controller when ownerReferences with incorrect data are encountered. Events with a reason of `OwnerRefInvalidNamespace` are recorded when namespace mismatches between child and owner objects are detected. The [kubectl-check-ownerreferences](https://github.com/kubernetes-sigs/kubectl-check-ownerreferences) tool can be run prior to upgrading to locate existing objects with invalid ownerReferences.
  - A namespaced object with an ownerReference referencing a uid of a namespaced kind which does not exist in the same namespace is now consistently treated as though that owner does not exist, and the child object is deleted.
  - A cluster-scoped object with an ownerReference referencing a uid of a namespaced kind is now consistently treated as though that owner is not resolvable, and the child object is ignored by the garbage collector. ([#92743](https://github.com/kubernetes/kubernetes/pull/92743), [@liggitt](https://github.com/liggitt)) [SIG API Machinery, Apps and Testing]
```

### New page

````markdown
---
title: Configure the service account token signing key
content_type: concept
---

The kube-controller-manager signs service account tokens so workloads can authenticate to the Kubernetes API. The API server verifies those tokens with the corresponding public key. Signing and verification settings must agree on the trusted key material, and private signing keys should be protected as sensitive control-plane credentials.

## Configure the signing key

In Kubernetes v1.21, kube-controller-manager uses `--service-account-signing-key-file` instead of `--service-account-private-key-file` to identify the private key used to sign service account tokens. Supply a file path that is readable by the controller manager process and keep the key out of worker nodes and application containers.

A control-plane configuration might include:

```text
--service-account-signing-key-file=/etc/kubernetes/pki/sa.key
--service-account-key-file=/etc/kubernetes/pki/sa.pub
```

The first setting identifies the signing key; the public key must be trusted by the API server for verification. The exact flags and formats depend on the Kubernetes release and distribution. Consult the component reference and inspect the active process arguments before changing a live control plane.

## Plan key rotation

Rotating a signing key requires coordination between token issuance and verification. During a transition, configure verifiers to trust both the old and new public keys where supported, switch signing to the new private key, and allow existing tokens to expire or be replaced. Removing the old verification key too early can invalidate tokens that workloads still present.

Store private key backups encrypted and restrict access to the control-plane administrators who operate the signer. Audit access to the key file and avoid printing its contents. If the key is suspected to be compromised, treat it as a security incident and follow the cluster's credential rotation procedure.

## Diagnose token failures

When a workload receives an authentication error, check the token issuer, audience, expiration, API server verification keys, and control-plane clocks. A valid token can still be unauthorized for an API operation; inspect RBAC separately from authentication. If the controller manager cannot read its signing key, review file mounts, ownership, permissions, and service logs.

Projected service account tokens are short-lived and kubelet refreshes them in Pods. Applications should reread the projected file rather than caching a token indefinitely. Keep token lifetimes and signer rotation procedures documented so that application teams know how to handle credential refresh without exposing tokens in logs.


Test key rotation on every control-plane instance before removing a prior public key. Confirm that old and new tokens authenticate during the transition, then review issuance and authentication metrics. Keep a rollback plan that states which verification keys remain trusted if the new signer fails, and record the expected completion date for retiring the old key.

````

## Item e24c4981a5

### Existing text (from `tasks/configure-pod-container/assign-cpu-resource.md`)

```markdown
Your cluster must have at least 1 CPU available for use to run the task examples.
```

### New page

````markdown
---
title: Configure Minimum and Maximum CPU Constraints for a Namespace
content_type: task
weight: 40
---


<!-- overview -->

This page shows how to set minimum and maximum values for the CPU resources used by Containers
and Pods in a namespace. You specify minimum and maximum CPU values in a
[LimitRange](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#limitrange-v1-core)
object. If a Pod does not meet the constraints imposed by the LimitRange, it cannot be created
in the namespace.




## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

Your cluster must have at least 4 CPUs available for use to run the task examples.




<!-- steps -->

## Create a namespace

Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.

```shell
kubectl create namespace constraints-cpu-example
```

## Create a LimitRange and a Pod

Here's the configuration file for a LimitRange:

{{< codenew file="admin/resource/cpu-constraints.yaml" >}}

Create the LimitRange:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints.yaml --namespace=constraints-cpu-example
```

View detailed information about the LimitRange:

```shell
kubectl get limitrange cpu-min-max-demo-lr --output=yaml --namespace=constraints-cpu-example
```

The output shows the minimum and maximum CPU constraints as expected. But
notice that even though you didn't specify default values in the configuration
file for the LimitRange, they were created automatically.

```yaml
limits:
- default:
    cpu: 800m
  defaultRequest:
    cpu: 800m
  max:
    cpu: 800m
  min:
    cpu: 200m
  type: Container
```

Now whenever a Container is created in the constraints-cpu-example namespace, Kubernetes
performs these steps:

* If the Container does not specify its own CPU request and limit, assign the default
CPU request and limit to the Container.

* Verify that the Container specifies a CPU request that is greater than or equal to 200 millicpu.

* Verify that the Container specifies a CPU limit that is less than or equal to 800 millicpu.

{{< note >}}
When creating a `LimitRange` object, you can specify limits on huge-pages
or GPUs as well. However, when both `default` and `defaultRequest` are specified
on these resources, the two values must be the same.
{{< /note >}}

Here's the configuration file for a Pod that has one Container. The Container manifest
specifies a CPU request of 500 millicpu and a CPU limit of 800 millicpu. These satisfy the
minimum and maximum CPU constraints imposed by the LimitRange.

{{< codenew file="admin/resource/cpu-constraints-pod.yaml" >}}

Create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod.yaml --namespace=constraints-cpu-example
```

Verify that the Pod's Container is running:

```shell
kubectl get pod constraints-cpu-demo --namespace=constraints-cpu-example
```

View detailed information about the Pod:

```shell
kubectl get pod constraints-cpu-demo --output=yaml --namespace=constraints-cpu-example
```

The output shows that the Container has a CPU request of 500 millicpu and CPU limit
of 800 millicpu. These satisfy the constraints imposed by the LimitRange.

```yaml
resources:
  limits:
    cpu: 800m
  requests:
    cpu: 500m
```

## Delete the Pod

```shell
kubectl delete pod constraints-cpu-demo --namespace=constraints-cpu-example
```

## Attempt to create a Pod that exceeds the maximum CPU constraint

Here's the configuration file for a Pod that has one Container. The Container specifies a
CPU request of 500 millicpu and a cpu limit of 1.5 cpu.

{{< codenew file="admin/resource/cpu-constraints-pod-2.yaml" >}}

Attempt to create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod-2.yaml --namespace=constraints-cpu-example
```

The output shows that the Pod does not get created, because the Container specifies a CPU limit that is
too large:

```
Error from server (Forbidden): error when creating "examples/admin/resource/cpu-constraints-pod-2.yaml":
pods "constraints-cpu-demo-2" is forbidden: maximum cpu usage per Container is 800m, but limit is 1500m.
```

## Attempt to create a Pod that does not meet the minimum CPU request

Here's the configuration file for a Pod that has one Container. The Container specifies a
CPU request of 100 millicpu and a CPU limit of 800 millicpu.

{{< codenew file="admin/resource/cpu-constraints-pod-3.yaml" >}}

Attempt to create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod-3.yaml --namespace=constraints-cpu-example
```

The output shows that the Pod does not get created, because the Container specifies a CPU
request that is too small:

```
Error from server (Forbidden): error when creating "examples/admin/resource/cpu-constraints-pod-3.yaml":
pods "constraints-cpu-demo-3" is forbidden: minimum cpu usage per Container is 200m, but request is 100m.
```

## Create a Pod that does not specify any CPU request or limit

Here's the configuration file for a Pod that has one Container. The Container does not
specify a CPU request, and it does not specify a CPU limit.

{{< codenew file="admin/resource/cpu-constraints-pod-4.yaml" >}}

Create the Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod-4.yaml --namespace=constraints-cpu-example
```

View detailed information about the Pod:

```
kubectl get pod constraints-cpu-demo-4 --namespace=constraints-cpu-example --output=yaml
```

The output shows that the Pod's Container has a CPU request of 800 millicpu and a CPU limit of 800 millicpu.
How did the Container get those values?

```yaml
resources:
  limits:
    cpu: 800m
  requests:
    cpu: 800m
```

Because your Container did not specify its own CPU request and limit, it was given the
[default CPU request and limit](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)
from the LimitRange.

At this point, your Container might be running or it might not be running. Recall that a prerequisite for this task is that your cluster must have at least 4 CPUs available for use. If each of your Nodes has only 1 CPU, then there might not be enough allocatable CPU on any Node to accommodate a request of 800 millicpu. If you happen to be using Nodes with 2 CPU, then you probably have enough CPU to accommodate the 800 millicpu request.

Delete your Pod:

```
kubectl delete pod constraints-cpu-demo-4 --namespace=constraints-cpu-example
```

## Enforcement of minimum and maximum CPU constraints

The maximum and minimum CPU constraints imposed on a namespace by a LimitRange are enforced only
when a Pod is created or updated. If you change the LimitRange, it does not affect
Pods that were created previously.

## Motivation for minimum and maximum CPU constraints

As a cluster administrator, you might want to impose restrictions on the CPU resources that Pods can use.
For example:

* Each Node in a cluster has 2 CPU. You do not want to accept any Pod that requests
more than 2 CPU, because no Node in the cluster can support the request.

* A cluster is shared by your production and development departments.
You want to allow production workloads to consume up to 3 CPU, but you want development workloads to be limited
to 1 CPU. You create separate namespaces for production and development, and you apply CPU constraints to
each namespace.

## Clean up

Delete your namespace:

```shell
kubectl delete namespace constraints-cpu-example
```



## {{% heading "whatsnext" %}}


### For cluster administrators

* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)

### For app developers

* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)









````

## Item 9cf7ebe162

### Existing text (from `concepts/containers/images.md`)

```markdown
- set the `imagePullPolicy` of the container to `Always`.
- omit the `imagePullPolicy` and use `:latest` as the tag for the image to use.
- omit the `imagePullPolicy` and the tag for the image to use.
- enable the [AlwaysPullImages](/docs/reference/access-authn-authz/admission-controllers/#alwayspullimages) admission controller.
```

### New page

````markdown
---
title: Set image pull behavior for containers
content_type: concept
---

Kubernetes uses an image pull policy to decide whether a node should contact a registry before starting a container. The policy affects startup time, registry traffic, and which image bytes are used when a tag can move. Choose a policy that matches the release process and ensure that every node can reach the registry when a pull is required.

## Choose a pull policy

If `imagePullPolicy` is omitted and the image tag is `:latest` or omitted, Kubernetes v1.21 applies `IfNotPresent` instead of `Always`. This setting tells kubelet to use a local image when one is available and pull it only when the node does not already have it. For tags other than `:latest`, the usual default is also `IfNotPresent` unless the manifest specifies a policy.

A Pod can set the policy explicitly:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
spec:
  containers:
  - name: frontend
    image: nginx:1.21
    imagePullPolicy: IfNotPresent
```

`Always` asks the runtime to resolve the image reference from the registry when starting a container, while cached layers may still be reused. `Never` prevents kubelet from pulling and requires the image to exist locally. These settings are not equivalent to pinning content: a mutable tag can point to different image digests over time.

## Prefer immutable image references

For reproducible deployments, use a versioned tag that your release process does not overwrite, or pin the image by digest. A digest identifies specific image content even if a registry tag later moves. Set `imagePullPolicy` intentionally in the Pod template so the behavior is clear to reviewers and independent of defaulting rules.

Private registries require credentials in an `imagePullSecret` or an equivalent credential provider. The Secret must be available in the Pod's namespace. If a pull fails, inspect Pod events for authentication, DNS, network, or rate-limit errors. A local image on one node does not guarantee that another node can start the same Pod.

## Understand when defaults are applied

Kubernetes sets a default image pull policy when the Pod is created. Changing an image tag in a later update does not necessarily recalculate a policy already stored in the Pod specification. Inspect the live object rather than assuming that a manifest omission always reflects the current default.

If a workload needs to refresh a mutable image on every start, use an explicit policy and a controlled rollout. Avoid relying on `:latest` for production releases because it makes it harder to identify exactly which code is running. Registry availability and credentials remain necessary when a pull is required, and an admission controller can impose additional image policy across the cluster.

````

## Item 59cf0921b1

### Existing text (from `reference/access-authn-authz/admission-controllers.md`)

```markdown
Reference the ImagePolicyWebhook configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:
```

### New page

````markdown
---
title: Configure kube-apiserver admission plugins
content_type: concept
---

Admission controllers intercept API requests after authentication and authorization but before an object is stored. Some plugins need configuration beyond a simple enable or disable setting. The API server can load an admission configuration file that supplies plugin-specific options, such as defaults or policy parameters.

## Prepare an admission configuration

For Kubernetes v1.21, the kube-apiserver option is `--admission-config-file`, replacing `--admission-control-config-file`. The file contains a versioned `AdmissionConfiguration` object and references configuration for enabled plugins. Use the API version and plugin fields supported by the API server release you are running.

A minimal structure is:

```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: NamespaceLifecycle
  path: ""
```

The empty path is appropriate only for plugins that do not need a separate configuration file. For a plugin with dedicated configuration, provide a path to a file readable by the API server process. Keep the admission configuration and referenced files on the control-plane host, and protect them from unauthorized modification.

## Start the API server with the file

Add the option to the kube-apiserver configuration managed by your distribution. For a kubeadm control plane, this may be a static Pod manifest generated from kubeadm configuration. Avoid making an isolated manual edit if an upgrade or controller will regenerate the manifest. Ensure that every API server in a highly available control plane receives the same compatible configuration.

Check the API server's arguments and logs after applying the change. A syntax error or unsupported configuration version can prevent the API server from starting. Roll out to one control-plane instance at a time where possible, and verify that the endpoint remains healthy before changing another instance.

## Validate admission behavior

Submit a test object that exercises the plugin's expected behavior, then inspect the persisted object or rejection message. Admission plugins can mutate objects as well as reject requests, so compare the submitted and stored forms. Use audit logs to understand which requests were handled, while avoiding disclosure of credentials or sensitive object fields.

If a request fails, check that the plugin is enabled, the configured file path exists inside the API server's filesystem view, and permissions allow it to be read. For file references mounted into a static Pod, confirm that the host path and container mount agree. Keep a known-good configuration available for rollback and record the API server version with each configuration change.

Only enable plugins needed for the cluster's policy. Admission configuration does not replace RBAC: authorization determines whether a caller may make a request, while admission evaluates the request's content and policy conditions.

````

## Item 3b36d74e92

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
Kubernetes offers a DNS cluster addon, which most of the supported environments enable by default. In Kubernetes version 1.14 and later, CoreDNS is recommended and is installed by default with kubeadm.

<!-- body -->
For more information on how to configure CoreDNS for a Kubernetes cluster, see the [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/). An example demonstrating how to use Kubernetes DNS with kube-dns, see the [Kubernetes DNS sample plugin](https://github.com/kubernetes/examples/tree/master/staging/cluster-dns).



```

## Item 526b41ab8d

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
title: Deploying CoreDNS for a Kubernetes Cluster
content_type: task
---

CoreDNS provides name resolution for Services and Pods. Kubernetes workloads use DNS to find Service addresses without tracking individual Pod IPs. The DNS Deployment, Service, and configuration must be available before applications can rely on cluster names.

## Install the DNS add-on

CoreDNS is the default DNS server and reached general availability from Kubernetes version 1.13, replacing the prior GA milestone of 1.11. For kubeadm clusters, DNS images and manifests are selected according to the Kubernetes release. Review the add-on version supported by the target cluster before applying a custom manifest.

```shell
kubectl get deployments,services -n kube-system
kubectl get configmap coredns -n kube-system -o yaml
```

The DNS Service provides a stable virtual address. CoreDNS Pods receive queries and can forward non-cluster names to upstream resolvers according to their configuration. Keep the Service selector aligned with the Deployment's labels, and ensure the Pod network permits DNS traffic over both UDP and TCP.

## Configure forwarding and zones

The CoreDNS Corefile defines plugins and zones. Common setups use the Kubernetes plugin for cluster records, a forwarding rule for external names, and health or readiness endpoints for probes. Preserve the settings needed by the environment when upgrading the ConfigMap; replacing it with a minimal example can remove stub domains or custom forwarding behavior.

After editing configuration, watch the rollout and check CoreDNS logs for parse errors. A syntactically invalid Corefile can leave replacement Pods unready. Keep enough replicas to serve requests during a rollout, and use resource requests that reflect query volume.

## Test resolution

Run a lookup from a Pod and verify that both a Service name and an external name resolve:

```shell
kubectl run dns-check --image=busybox:1.36 --restart=Never -- nslookup kubernetes.default
kubectl logs dns-check
kubectl delete pod dns-check
```

If lookups fail, inspect DNS endpoints, CoreDNS logs, network policy, kubelet DNS configuration, and node-to-Pod routing. Confirm that the cluster domain and DNS Service IP match the values configured for kubelet. A healthy Deployment alone does not prove that clients can reach its endpoints.

Monitor query errors and latency after installation or an upgrade. Keep a copy of the prior Corefile and add-on manifests for rollback, and test changes in a representative cluster before applying them broadly.

Addendum: Deploy several DNS replicas and spread them across nodes so a node maintenance event does not remove every resolver. Check whether kubeadm or another component owns the Deployment before adjusting replicas, because reconciliation may restore its configured value.

````

## Item 5b1470203e

### Existing text (from `setup/release/notes.md`)

```markdown
- `TokenRequest` and `TokenRequestProjection` features have been promoted to GA. This feature allows generating service account tokens that are not visible in Secret objects and are tied to the lifetime of a Pod object. See https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/#service-account-token-volume-projection for details on configuring and using this feature. The `TokenRequest` and `TokenRequestProjection` feature gates will be removed in v1.21.
  - kubeadm's kube-apiserver Pod manifest now includes the following flags by default "--service-account-key-file", "--service-account-signing-key-file", "--service-account-issuer". ([#93258](https://github.com/kubernetes/kubernetes/pull/93258), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Auth, Cluster Lifecycle, Storage and Testing]
- A new `nofuzz` go build tag now disables gofuzz support. Release binaries enable this. ([#92491](https://github.com/kubernetes/kubernetes/pull/92491), [@BenTheElder](https://github.com/BenTheElder)) [SIG API Machinery]
- Add WindowsContainerResources and Annotations to CRI-API UpdateContainerResourcesRequest ([#95741](https://github.com/kubernetes/kubernetes/pull/95741), [@katiewasnothere](https://github.com/katiewasnothere)) [SIG Node]
- Add a `serving` and `terminating` condition to the EndpointSlice API.
  `serving` tracks the readiness of endpoints regardless of their terminating state. This is distinct from `ready` since `ready` is only true when pods are not terminating.
  `terminating` is true when an endpoint is terminating. For pods this is any endpoint with a deletion timestamp. ([#92968](https://github.com/kubernetes/kubernetes/pull/92968), [@andrewsykim](https://github.com/andrewsykim)) [SIG Apps and Network]
- Add dual-stack Services (alpha). This is a BREAKING CHANGE to an alpha API.
  It changes the dual-stack API wrt Service from a single ipFamily field to 3
  fields: ipFamilyPolicy (SingleStack, PreferDualStack, RequireDualStack),
  ipFamilies (a list of families assigned), and clusterIPs (inclusive of
  clusterIP). Most users do not need to set anything at all, defaulting will
  handle it for them. Services are single-stack unless the user asks for
  dual-stack. This is all gated by the "IPv6DualStack" feature gate. ([#91824](https://github.com/kubernetes/kubernetes/pull/91824), [@khenidak](https://github.com/khenidak)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- Add support for hugepages to downward API ([#86102](https://github.com/kubernetes/kubernetes/pull/86102), [@derekwaynecarr](https://github.com/derekwaynecarr)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- Adds kubelet alpha feature, `GracefulNodeShutdown` which makes kubelet aware of node system shutdowns and result in graceful termination of pods during a system shutdown. ([#96129](https://github.com/kubernetes/kubernetes/pull/96129), [@bobbypage](https://github.com/bobbypage)) [SIG Node]
- AppProtocol is now GA for Endpoints and Services. The ServiceAppProtocol feature gate will be deprecated in 1.21. ([#96327](https://github.com/kubernetes/kubernetes/pull/96327), [@robscott](https://github.com/robscott)) [SIG Apps and Network]
- Automatic allocation of NodePorts for services with type LoadBalancer can now be disabled by setting the (new) parameter
  Service.spec.allocateLoadBalancerNodePorts=false. The default is to allocate NodePorts for services with type LoadBalancer which is the existing behavior. ([#92744](https://github.com/kubernetes/kubernetes/pull/92744), [@uablrek](https://github.com/uablrek)) [SIG Apps and Network]
- Certain fields on Service objects will be automatically cleared when changing the service's `type` to a mode that does not need those fields. For example, changing from type=LoadBalancer to type=ClusterIP will clear the NodePort assignments, rather than forcing the user to clear them. ([#95196](https://github.com/kubernetes/kubernetes/pull/95196), [@thockin](https://github.com/thockin)) [SIG API Machinery, Apps, Network and Testing]
- Document that ServiceTopology feature is required to use `service.spec.topologyKeys`. ([#96528](https://github.com/kubernetes/kubernetes/pull/96528), [@andrewsykim](https://github.com/andrewsykim)) [SIG Apps]
- EndpointSlice has a new NodeName field guarded by the EndpointSliceNodeName feature gate.
  - EndpointSlice topology field will be deprecated in an upcoming release.
  - EndpointSlice "IP" address type is formally removed after being deprecated in Kubernetes 1.17.
  - The discovery.k8s.io/v1alpha1 API is deprecated and will be removed in Kubernetes 1.21. ([#96440](https://github.com/kubernetes/kubernetes/pull/96440), [@robscott](https://github.com/robscott)) [SIG API Machinery, Apps and Network]
- External facing API podresources is now available under k8s.io/kubelet/pkg/apis/ ([#92632](https://github.com/kubernetes/kubernetes/pull/92632), [@RenaudWasTaken](https://github.com/RenaudWasTaken)) [SIG Node and Testing]
- Fewer candidates are enumerated for preemption to improve performance in large clusters. ([#94814](https://github.com/kubernetes/kubernetes/pull/94814), [@adtac](https://github.com/adtac))
- Fix conversions for custom metrics. ([#94481](https://github.com/kubernetes/kubernetes/pull/94481), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery and Instrumentation]
- GPU metrics provided by kubelet are now disabled by default. ([#95184](https://github.com/kubernetes/kubernetes/pull/95184), [@RenaudWasTaken](https://github.com/RenaudWasTaken))
- If BoundServiceAccountTokenVolume is enabled, cluster admins can use metric `serviceaccount_stale_tokens_total` to monitor workloads that are depending on the extended tokens. If there are no such workloads, turn off extended tokens by starting `kube-apiserver` with flag `--service-account-extend-token-expiration=false` ([#96273](https://github.com/kubernetes/kubernetes/pull/96273), [@zshihang](https://github.com/zshihang)) [SIG API Machinery and Auth]
- Introduce alpha support for exec-based container registry credential provider plugins in the kubelet. ([#94196](https://github.com/kubernetes/kubernetes/pull/94196), [@andrewsykim](https://github.com/andrewsykim)) [SIG Node and Release]
- Introduces a metric source for HPAs which allows scaling based on container resource usage. ([#90691](https://github.com/kubernetes/kubernetes/pull/90691), [@arjunrn](https://github.com/arjunrn)) [SIG API Machinery, Apps, Autoscaling and CLI]
- Kube-apiserver now deletes expired kube-apiserver Lease objects:
  - The feature is under feature gate `APIServerIdentity`.
  - A flag is added to kube-apiserver: `identity-lease-garbage-collection-check-period-seconds` ([#95895](https://github.com/kubernetes/kubernetes/pull/95895), [@roycaihw](https://github.com/roycaihw)) [SIG API Machinery, Apps, Auth and Testing]
- Kube-controller-manager: volume plugins can be restricted from contacting local and loopback addresses by setting `--volume-host-allow-local-loopback=false`, or from contacting specific CIDR ranges by setting `--volume-host-cidr-denylist` (for example, `--volume-host-cidr-denylist=127.0.0.1/28,feed::/16`) ([#91785](https://github.com/kubernetes/kubernetes/pull/91785), [@mattcary](https://github.com/mattcary)) [SIG API Machinery, Apps, Auth, CLI, Network, Node, Storage and Testing]
- Migrate scheduler, controller-manager and cloud-controller-manager to use LeaseLock ([#94603](https://github.com/kubernetes/kubernetes/pull/94603), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery, Apps, Cloud Provider and Scheduling]
- Modify DNS-1123 error messages to indicate that RFC 1123 is not followed exactly ([#94182](https://github.com/kubernetes/kubernetes/pull/94182), [@mattfenwick](https://github.com/mattfenwick)) [SIG API Machinery, Apps, Auth, Network and Node]
- Move configurable fsgroup change policy for pods to beta ([#96376](https://github.com/kubernetes/kubernetes/pull/96376), [@gnufied](https://github.com/gnufied)) [SIG Apps and Storage]
- New flag is introduced, i.e. --topology-manager-scope=container|pod.
  The default value is the "container" scope. ([#92967](https://github.com/kubernetes/kubernetes/pull/92967), [@cezaryzukowski](https://github.com/cezaryzukowski)) [SIG Instrumentation, Node and Testing]
- New parameter `defaultingType` for `PodTopologySpread` plugin allows to use k8s defined or user provided default constraints ([#95048](https://github.com/kubernetes/kubernetes/pull/95048), [@alculquicondor](https://github.com/alculquicondor)) [SIG Scheduling]
- NodeAffinity plugin can be configured with AddedAffinity. ([#96202](https://github.com/kubernetes/kubernetes/pull/96202), [@alculquicondor](https://github.com/alculquicondor)) [SIG Node, Scheduling and Testing]
- Promote RuntimeClass feature to GA.
  Promote node.k8s.io API groups from v1beta1 to v1. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
- Reminder: The labels "failure-domain.beta.kubernetes.io/zone" and "failure-domain.beta.kubernetes.io/region" are deprecated in favor of "topology.kubernetes.io/zone" and "topology.kubernetes.io/region" respectively. All users of the "failure-domain.beta..." labels should switch to the "topology..." equivalents. ([#96033](https://github.com/kubernetes/kubernetes/pull/96033), [@thockin](https://github.com/thockin)) [SIG API Machinery, Apps, CLI, Cloud Provider, Network, Node, Scheduling, Storage and Testing]
- Server Side Apply now treats LabelSelector fields as atomic (meaning the entire selector is managed by a single writer and updated together), since they contain interrelated and inseparable fields that do not merge in intuitive ways. ([#93901](https://github.com/kubernetes/kubernetes/pull/93901), [@jpbetz](https://github.com/jpbetz)) [SIG API Machinery, Auth, CLI, Cloud Provider, Cluster Lifecycle, Instrumentation, Network, Node, Storage and Testing]
- Services will now have a `clusterIPs` field to go with `clusterIP`. `clusterIPs[0]` is a synonym for `clusterIP` and will be syncronized on create and update operations. ([#95894](https://github.com/kubernetes/kubernetes/pull/95894), [@thockin](https://github.com/thockin)) [SIG Network]
- The ServiceAccountIssuerDiscovery feature gate is now Beta and enabled by default. ([#91921](https://github.com/kubernetes/kubernetes/pull/91921), [@mtaufen](https://github.com/mtaufen)) [SIG Auth]
- The status of v1beta1 CRDs without "preserveUnknownFields:false" now shows a violation, "spec.preserveUnknownFields: Invalid value: true: must be false". ([#93078](https://github.com/kubernetes/kubernetes/pull/93078), [@vareti](https://github.com/vareti))
- The usage of mixed protocol values in the same LoadBalancer Service is possible if the new feature gate MixedProtocolLBService is enabled. The feature gate is disabled by default. The user has to enable it for the API Server. ([#94028](https://github.com/kubernetes/kubernetes/pull/94028), [@janosi](https://github.com/janosi)) [SIG API Machinery and Apps]
- This PR will introduce a feature gate CSIServiceAccountToken with two additional fields in `CSIDriverSpec`. ([#93130](https://github.com/kubernetes/kubernetes/pull/93130), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Apps, Auth, CLI, Network, Node, Storage and Testing]
- Users can try the cronjob controller v2 using the feature gate. This will be the default controller in future releases. ([#93370](https://github.com/kubernetes/kubernetes/pull/93370), [@alaypatel07](https://github.com/alaypatel07)) [SIG API Machinery, Apps, Auth and Testing]
- VolumeSnapshotDataSource moves to GA in 1.20 release ([#95282](https://github.com/kubernetes/kubernetes/pull/95282), [@xing-yang](https://github.com/xing-yang)) [SIG Apps]
- WinOverlay feature graduated to beta ([#94807](https://github.com/kubernetes/kubernetes/pull/94807), [@ksubrmnn](https://github.com/ksubrmnn)) [SIG Windows]
```

### New page

````markdown
---
title: EndpointSlice Readiness and Termination Signals
content_type: concept
---

EndpointSlices describe network endpoints for a Service. Each endpoint can carry conditions that help consumers determine whether it should receive traffic, whether it is ready, and whether it is in the process of terminating. Controllers update these conditions as Pods become available or shut down.

## Read endpoint conditions

The `ready` condition indicates whether an endpoint is ready to receive traffic under the Service's normal selection behavior. The `serving` condition tracks endpoint readiness regardless of their terminating state. Starting with Kubernetes v1.21, the condition is only while they are not terminating (identical to ready).

The `terminating` condition indicates that the endpoint corresponds to a Pod that is shutting down. During graceful termination, an endpoint may be terminating while it is still able to serve existing connections. Consumers can use the conditions to drain traffic rather than abruptly closing active work.

```yaml
apiVersion: discovery.k8s.io/v1
kind: EndpointSlice
metadata:
  name: api-abc
  labels:
    kubernetes.io/service-name: api
addressType: IPv4
ports:
- name: http
  port: 8080
endpoints:
- addresses: ["10.1.2.3"]
  conditions:
    ready: false
    serving: true
    terminating: true
```

This example illustrates a terminating endpoint that may still be serving. Exact values are maintained by controllers and depend on Pod readiness and shutdown timing.

## Use conditions in consumers

A proxy or load balancer that watches EndpointSlices should distinguish readiness from termination. For ordinary new traffic, avoid endpoints that are no longer ready. For connection draining, an endpoint that is terminating but still serving may remain useful briefly, depending on the consumer's policy. Do not assume every client interprets conditions identically; verify behavior of the component that reads the API.

Inspect slices and their associated Pods when traffic reaches an instance that is shutting down:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=api -o yaml
kubectl get pods -l app=api -o wide
```

Check readiness probes, deletion timestamps, and controller events. EndpointSlice conditions are observations for consumers, not a guarantee that a process is healthy or that existing connections will finish. Design applications to handle retries and graceful shutdown, and test traffic draining during a rollout.

The control plane may publish multiple EndpointSlices for a single Service as endpoints scale. Consumers should watch all slices that carry the Service label and handle updates without assuming a fixed object name. When diagnosing stale traffic, compare endpoint addresses with current Pod IPs and observe the conditions over the full termination interval.

During rollout debugging, compare the Service's selected endpoints with EndpointSlice condition changes over time. This helps distinguish a stale endpoint from a process intentionally draining existing connections.

````

## Item 7521fb0108

### Existing text (from `setup/production-environment/tools/kubeadm/install-kubeadm.md`)

```markdown
Please mind, that you **only** have to do that if the cgroup driver of your CRI
is not `cgroupfs`, because that is the default value in the kubelet already.
```

### New page

````markdown
---
title: Configure the kubelet cgroup driver
content_type: task
---

The kubelet and container runtime use Linux control groups to account for and limit resources such as CPU and memory. Both components must use compatible cgroup settings so that Pods receive the expected resource controls. A mismatch can prevent kubelet from recognizing containers correctly or make resource reporting unreliable.

## Select a driver

The cgroup driver determines how kubelet organizes processes into control groups. Kubernetes v1.21 uses `systemd` as the default kubelet cgroup driver instead of `cgroupfs`. On systems where systemd manages the host, using the systemd driver aligns the hierarchy with the operating system's service manager. Confirm that the container runtime is configured to use the same driver.

The kubelet configuration can specify the driver explicitly:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cgroupDriver: systemd
```

For containerd, configure the runtime's CRI plugin to use systemd cgroups as well. The exact configuration file layout depends on the containerd release; inspect the active configuration and service arguments rather than assuming a distribution's defaults. Restart the runtime and kubelet in a controlled maintenance window after changing either side.

## Check a running node

Review the kubelet configuration and runtime information on the node. You can inspect the node's resource reporting with:

```bash
kubectl describe node worker-1
kubectl get node worker-1 -o jsonpath='{.status.nodeInfo.containerRuntimeVersion}'
```

On Linux, inspect the service configuration and runtime logs to confirm the chosen cgroup mode. Verify that new Pods start, limits are enforced, and kubelet reports stable capacity. A node can remain registered while individual container creation fails, so check Pod events and runtime logs after any change.

## Change an existing cluster

Changing the cgroup driver on a node that already runs workloads can be disruptive. Existing containers may remain in the old hierarchy while newly created containers use the new setting. Follow the distribution's procedure for draining and replacing or reconfiguring nodes. In a managed cluster, use the provider's node pool configuration rather than editing a node that will be replaced automatically.

Keep the driver consistent across nodes that share the same runtime configuration. Before rolling a change broadly, validate it on a canary node and verify CPU, memory, and eviction behavior under load. Also check whether the host uses cgroup v1 or v2, since supported modes depend on the operating system, kernel, runtime, and Kubernetes version.

The cgroup driver is not a resource request or limit. Set requests and limits on workloads separately, and reserve capacity for system services where needed. If resource metrics look incorrect after a driver change, inspect the complete cgroup hierarchy and runtime version before modifying workload specifications.

````

## Item 55fffe4dbd

### Existing text (from `reference/access-authn-authz/service-accounts-admin.md`)

```markdown
1. If the pod does not have a `serviceAccountName` set, it sets the
   `serviceAccountName` to `default`.
1. It ensures that the `serviceAccountName` referenced by the pod exists, and
   otherwise rejects it.
1. If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
   of the ServiceAccount referenced by `serviceAccountName` are added to the pod.
1. It adds a `volume` to the pod which contains a token for API access
   if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's
   `automountServiceAccountToken` is set to `false`.
1. It adds a `volumeSource` to each container of the pod mounted at
   `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has
   created a volume for ServiceAccount token.
```

### New page

````markdown
---
title: Controlling Service Account Token Mounts
content_type: concept
---

Kubernetes can provide a Pod with credentials for its assigned ServiceAccount. A projected token lets an application authenticate to the API server using its workload identity. Not every container needs API access, so operators should decide whether a token is mounted and restrict the permissions associated with the account.

## Control automatic mounting

The `mountServiceAccountToken` field controls token mounting on the ServiceAccount and Pod specification. When both fields are set, the Pod spec takes precedence. Starting with Kubernetes v1.21, the field is named `mountServiceAccountToken`, replacing `automountServiceAccountToken`.

To disable the automatic token for a workload, set the Pod-level field to false:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: static-web
  namespace: frontend
spec:
  serviceAccountName: web-reader
  mountServiceAccountToken: false
  containers:
  - name: web
    image: nginx:1.18.0
```

A ServiceAccount can set the same preference for Pods that use it. The Pod-level setting is useful when one workload needs different behavior from the account default. If an application requires API access, configure an appropriate token projection and grant only the required RBAC permissions.

## Use workload identity carefully

A mounted token is a credential, not merely a configuration file. Limit which containers receive it, avoid logging token contents, and use short-lived projected tokens where supported. A Pod that does not call the API should generally avoid receiving credentials. Disabling an automatic mount does not prevent an application from using another credential source or an explicitly configured volume.

When a Pod is created, admission and kubelet behavior determine the volumes and mount paths presented to containers. Inspect the Pod specification and running container to verify that the expected token is present or absent. Do not infer effective behavior solely from the ServiceAccount object if the Pod overrides it.

## Troubleshoot access

If an application receives authentication errors, verify the Pod's ServiceAccount name, the effective mount setting, token audience and expiration, and RBAC rules. Authentication identifies the workload; authorization determines what API operations it can perform. Use audit logs and narrowly scoped test requests to diagnose failures without exposing token contents.

When rotating workload permissions, update the relevant RoleBindings and test the application under its actual identity. Avoid granting broad cluster roles to solve a single missing permission. Record which workloads depend on API access so a future change to token mounting does not silently break them.
Review token access when adding sidecars to an existing Pod, because containers can share mounted volumes depending on the Pod specification. Mount credentials only where needed and verify that debugging containers do not inherit access beyond their intended role.

````

## Item 99244a2bdd

### Existing text (from `tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md`)

```markdown
Each node in your cluster must have at least 1 GiB of memory.
```

### New page

````markdown
---
title: Preparing Nodes for Resource Management
content_type: task
---

Kubernetes schedules Pods according to resource requests and available node capacity. Nodes need enough memory for the operating system, kubelet, container runtime, and workload processes. A node with little spare memory can experience eviction pressure even when the requested application containers appear to fit.

## Check node memory capacity

Each node in the cluster must have at least 2 GiB of memory for the resource-management tasks, replacing the prior minimum of at least 1 GiB of memory from Kubernetes v1.21. Treat this as a floor for the task examples, not a sizing recommendation for a production workload. Real capacity should account for system reservations and expected Pod requests.

```shell
kubectl describe node <node-name>
kubectl top nodes
```

The Node capacity and allocatable values differ because Kubernetes reserves resources for system services and eviction thresholds. Compare allocatable memory with the sum of Pod requests, and leave headroom for the kernel and processes outside containers. Metrics are sampled, so use monitoring data to understand peaks rather than relying on one `kubectl top` reading.

## Plan requests and reservations

Set memory requests on containers to help the scheduler place Pods. Requests should reflect normal needs, while limits constrain memory growth but can result in termination when exceeded. A workload with no request may be scheduled without accounting for its real consumption, increasing the chance that the node runs out of memory.

Node sizing should include kubelet and runtime overhead, DaemonSets, and expected system add-ons. A small test node may support a tutorial but not a full control plane plus application workloads. Use multiple nodes for availability and verify that each node pool meets the requirements of the Pods it will run.

## Respond to memory pressure

When memory becomes scarce, kubelet may evict Pods according to priority and quality-of-service behavior. Inspect node conditions, eviction events, and container restart counts. Reduce unnecessary memory use, adjust requests based on measured behavior, or add capacity. Do not solve persistent pressure only by raising limits; the physical node still has finite memory.

Before maintenance or upgrades, confirm that remaining nodes can absorb rescheduled workloads. Check disruption budgets and topology constraints, and avoid draining a node if the remaining cluster cannot satisfy critical requests. Record the memory assumptions used in cluster setup documentation so later operators can scale nodes before pressure becomes an outage.
Measure memory over normal and peak operation with a representative workload. Include startup spikes, caches, and sidecars in request estimates, then check OOM kills and eviction events during load tests. A node that meets the minimum may still be too small for an application with a large working set.

````

## Item 72e3f500e7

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

### My pod is unschedulable

If a pod is marked `Unschedulable`, it means that it cannot be scheduled onto a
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

## Item 337ca81cc7

### Existing text (from `tasks/tls/manual-rotation-of-ca-certificates.md`)

````markdown
1. Distribute the new CA certificates and private keys
   (ex: `ca.crt`, `ca.key`, `front-proxy-ca.crt`, and `front-proxy-ca.key`)
   to all your control plane nodes in the Kubernetes certificates directory.

1. Update kube-controller-manager's `--root-ca-file` to
   include both old and new CA. Then restart the component.

   Any service account created after this point will get secrets that include both old and new CAs.

   Note:
   The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
   cannot be CA bundles. If these flags and `--root-ca-file` point to the same `ca.crt` file which is now a
   bundle (includes both old and new CA) you will face an error. To workaround this problem you can copy the new CA to a separate
   file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy. Once `ca.crt` is no longer
   a bundle you can restore the problem flags to point to `ca.crt` and delete the copy.

1. Update all service account tokens to include both old and new CA certificates.

   If any pods are started before new CA is used by API servers, they will get this update and trust both old and new CAs.

   ```shell
   base64_encoded_ca="$(base64 <path to file containing both old and new CAs>)"

   for namespace in $(kubectl get ns --no-headers | awk '{print $1}'); do
       for token in $(kubectl get secrets --namespace "$namespace" --field-selector type=kubernetes.io/service-account-token -o name); do
           kubectl get $token --namespace "$namespace" -o yaml | \
             /bin/sed "s/\(ca.crt:\).*/\1 ${base64_encoded_ca}" | \
             kubectl apply -f -
       done
   done
   ```

1. Restart all pods using in-cluster configs (ex: kube-proxy, coredns, etc) so they can use the updated certificate authority data from *ServiceAccount* secrets.

   * Make sure coredns, kube-proxy and other pods using in-cluster configs are working as expected.

1. Append the both old and new CA to the file against `--client-ca-file` and `--kubelet-certificate-authority` flag in the `kube-apiserver` configuration.

1. Append the both old and new CA to the file against `--client-ca-file` flag in the `kube-scheduler` configuration.

1. Update certificates for user accounts by replacing the content of `client-certificate-data` and `client-key-data` respectively.

   For information about creating certificates for individual user accounts, see
   [Configure certificates for user accounts](/docs/setup/best-practices/certificates/#configure-certificates-for-user-accounts).

   Additionally, update the `certificate-authority-data` section in the kubeconfig files,
   respectively with Base64-encoded old and new certificate authority data

1. Follow below steps in a rolling fashion.

   1. Restart any other *[aggregated api servers](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/)*
      or *webhook handlers* to trust the new CA certificates.

   1. Restart the kubelet by update the file against `clientCAFile` in kubelet configuration and
      `certificate-authority-data` in kubelet.conf to use both the old and new CA on all nodes.

      If your kubelet is not using client certificate rotation update `client-certificate-data` and
      `client-key-data` in kubelet.conf on all nodes along with the kubelet client certificate file
      usually found in `/var/lib/kubelet/pki`.

   1. Restart API servers with the certificates (`apiserver.crt`, `apiserver-kubelet-client.crt` and
      `front-proxy-client.crt`) signed by new CA.
      You can use the existing private keys or new private keys.
      If you changed the private keys then update these in the Kubernetes certificates directory as well.

      Since the pod trusts both old and new CAs, there will be a momentarily disconnection
      after which the pod's kube client will reconnect to the new API server
      that uses the certificate signed by the new CA.

      * Restart Scheduler to use the new CAs.

      * Make sure control plane components logs no TLS errors.

      Note:
      To generate certificates and private keys for your cluster using the `openssl` command line tool, see [Certificates (`openssl`)](/docs/concepts/cluster-administration/certificates/#openssl).
      You can also use [`cfssl`](/docs/concepts/cluster-administration/certificates/#cfssl).

   1. Annotate any Daemonsets and Deployments to trigger pod replacement in a safer rolling fashion.

      Example:

      ```shell
      for namespace in $(kubectl get namespace -o jsonpath='{.items[*].metadata.name}'); do
          for name in $(kubectl get deployments -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch deployment -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
          for name in $(kubectl get daemonset -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch daemonset -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
      done
      ```

      Note:
      To limit the number of concurrent disruptions that your application experiences,
      see [configure pod disruption budget](/docs/tasks/run-application/configure-pdb/).

1. If your cluster is using bootstrap tokens to join nodes, update the ConfigMap `cluster-info` in the `kube-public` namespace with new CA.

   ```shell
   base64_encoded_ca="$(base64 /etc/kubernetes/pki/ca.crt)"

   kubectl get cm/cluster-info --namespace kube-public -o yaml | \
       /bin/sed "s/\(certificate-authority-data:\).*/\1 ${base64_encoded_ca}" | \
       kubectl apply -f -
   ```

1. Verify the cluster functionality.

   1. Validate the logs from control plane components, along with the kubelet and the
      kube-proxy are not throwing any tls errors, see
      [looking at the logs](/docs/tasks/debug-application-cluster/debug-cluster/#looking-at-logs).

   1. Validate logs from any aggregated api servers and pods using in-cluster config.

1. Once the cluster functionality is successfully verified:

   1. Update all service account tokens to include new CA certificate only.

      * All pods using an in-cluster kubeconfig will eventually need to be restarted to pick up the new SA secret for the old CA to be completely untrusted.

   1. Restart the control plane components by removing the old CA from the kubeconfig files and the files against `--client-ca-file`, `--root-ca-file` flags resp.

   1. Restart kubelet by removing the old CA from file against the `clientCAFile` flag and kubelet kubeconfig file.
````

### New page

````markdown
---
title: Bootstrap discovery data for kubeadm
content_type: concept
---

A joining node needs enough information to find the API server and verify that it is talking to the intended cluster. Kubeadm supports a discovery document for this bootstrap step. The document contains cluster connection details and a CA public key, while a short-lived bootstrap token can authenticate the initial request. Together, these values let a node retrieve trusted cluster information before it has a permanent identity.

## Discovery flow

When you run `kubeadm join`, provide the control-plane endpoint and a bootstrap token, then select a discovery method. Token discovery uses the `cluster-info` ConfigMap. The joining node reads the ConfigMap, checks its signature using the token, and validates the advertised CA data against the configured trust information. This design helps avoid accepting connection details supplied by an untrusted network.

Kubernetes v1.21 moves the `cluster-info` ConfigMap from `kube-public` to the `kube-discovery` namespace. Configure discovery clients and any automation that reads or updates the ConfigMap to use `kube-discovery` for clusters on that release. The namespace is part of the object reference; looking up the old namespace can make discovery appear unavailable even while the ConfigMap is present.

A token based join has this general form:

```bash
kubeadm token create --ttl 30m --print-join-command
```

The command prints a join command that includes the API endpoint and token. Treat the printed token as a credential. Use a short lifetime, share it only with the node being enrolled, and remove or allow it to expire after use. A token does not replace certificate authority validation; discovery still needs to establish that the API server certificate belongs to the expected cluster.

## Inspecting the ConfigMap

An administrator can inspect the public discovery data with:

```bash
kubectl -n kube-discovery get configmap cluster-info -o yaml
```

The `kubeadm join` workflow normally maintains this data. Avoid editing the ConfigMap by hand unless you understand the signature and CA fields expected by the client. A malformed or stale record can prevent new nodes from joining, and changing endpoint information without matching the live API server can direct clients to the wrong address.

The ConfigMap is intended for bootstrap discovery and does not contain the CA private key. Keep that private key protected on the control plane. The CA certificate and its public fingerprint are not secret in the same way, but clients must still compare them with a trusted value when using file-based discovery.

## Discovery alternatives and troubleshooting

For environments where a token-based public record is unsuitable, kubeadm also supports file-based discovery. An administrator can publish a discovery file over HTTPS or provide it locally, with the CA bundle and endpoint included. The transport and trust configuration must be consistent; disabling certificate verification to work around a failed join removes an important security check.

If a join fails, confirm that the endpoint resolves from the new node, that firewalls permit access to the API server, and that the token has not expired. Check that `cluster-info` exists in `kube-discovery`, then verify that the token and discovery data correspond to the same cluster. Also compare the node's clock with the control plane: significant time skew can interfere with token validity. After correcting the cause, retry with a fresh short-lived token rather than reusing credentials whose status is uncertain.

````

## Item 89bc3bf34c

### Existing text (from `contribute/review/for-approvers.md`)

```markdown
Prow Command | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/hold` label.
```

### New page

````markdown
---
title: Holding a Pull Request from Automatic Merge
content_type: task
---

Kubernetes contributors use labels and commands to communicate the state of a pull request to automation and reviewers. A hold is useful when a change needs more discussion, tests, or a maintainer's attention before it can merge. The command should be used with a short explanation so the author and reviewers understand what is blocking progress.

## Apply a hold

A contributor with permission to comment on a pull request can add the hold state by posting `/block` as a standalone comment. Starting with Kubernetes v1.21, `/block` replaces `/hold` for blocking automatic merge. The bot applies the corresponding do-not-merge label, which prevents merge automation from treating the pull request as ready.

For example, a reviewer might comment:

```text
/block
Please wait while the API compatibility discussion is resolved.
```

The command affects automation; it does not close the pull request or prevent maintainers from discussing it. Keep the explanation factual and identify the remaining work, such as a failing test or an unresolved design question. Avoid using a hold as a substitute for review feedback.

## Remove the hold when ready

Once the issue has been addressed, the appropriate contributor can remove the blocking state using the repository's supported unhold command or by asking a maintainer to clear the label. Confirm that required tests and reviews are complete before doing so. If several independent labels prevent merging, clearing one hold does not override the others.

Check the pull request's labels and bot activity after issuing a command. Automation may take a short time to process the comment, and commands may be restricted to authorized users or recognized only in the correct repository. If the label does not change, verify spelling, permissions, and whether the repository uses the expected bot integration.

## Coordinate with reviewers

For a small change, explain how the author can address the request and continue review. For a larger design concern, link to the relevant discussion and identify the decision needed. Reviewers should distinguish a temporary hold from a request for changes: a pull request can need both review updates and a pause in merge automation.

Maintainers should check for stale holds during triage. After the blocking question is answered, update the discussion and clear the state so a ready change is not left waiting indefinitely. The command is a coordination signal, while the review checklist and branch protection rules remain the source of merge requirements.

````

## Item 652c931d32

### Existing text (from `concepts/extend-kubernetes/compute-storage-net/network-plugins.md`)

```markdown
* CNI plugins: adhere to the [Container Network Interface](https://github.com/containernetworking/cni) (CNI) specification, designed for interoperability.
  * Kubernetes follows the [v0.4.0](https://github.com/containernetworking/cni/blob/spec-v0.4.0/SPEC.md) release of the CNI specification.
* Kubenet plugin: implements basic `cbr0` using the `bridge` and `host-local` CNI plugins
```

### New page

````markdown
---
title: Understanding the kubenet Bridge
content_type: concept
---

The kubenet network plugin configures basic Pod networking by assigning addresses and setting up routes on a node. On Linux, the plugin creates a bridge interface that connects local Pod interfaces to the node network. The bridge is part of the host networking configuration and can be inspected with standard Linux tools.

## Bridge interface name

The Linux bridge created by kubenet is named `kbr0` starting with Kubernetes v1.21, replacing `cbr0`. The interface connects Pod-side virtual Ethernet devices and participates in forwarding traffic to the node's routing table. Other CNI plugins may create different interfaces, so first confirm which network implementation is active.

```shell
ip link show kbr0
ip address show kbr0
ip route
```

The bridge name alone does not prove that Pod networking is healthy. Check that the interface is up, has the expected address, and has routes for remote Pod CIDRs. Inspect kubelet and CNI logs if the bridge is missing or if Pods cannot communicate across nodes.

## Understand kubenet behavior

Kubenet is a simple networking option and relies on the host network and routing configuration for communication between nodes. It does not provide the same features as a full CNI plugin, such as network policy enforcement. The cluster's Pod CIDR allocation and node routes must be consistent with the plugin configuration.

When a Pod starts, the network plugin creates a pair of virtual interfaces and attaches the host-side interface to the bridge. Address assignment and route setup depend on the cluster configuration. Avoid manually deleting or renaming the bridge while Pods are using it; doing so can interrupt connectivity and leave stale interfaces.

## Troubleshoot connectivity

Check the interface, routes, and neighbor state on the node, then test DNS and Pod-to-Pod traffic from representative workloads. A local Pod can communicate successfully even when routes to other nodes are missing, so test across node boundaries. Review firewall rules and ensure the underlying network permits the required traffic.

If the network configuration is inconsistent, cordon and drain the node before applying a repair that may interrupt running Pods. Follow the supported plugin procedure and confirm new Pods receive valid addresses after the change. For clusters requiring network policy, advanced routing, or encryption, evaluate a CNI implementation that provides those capabilities rather than extending kubenet with ad hoc rules.
Keep the bridge interface name in node diagnostics and runbooks so responders can compare expected and observed network state. The interface can be recreated when the plugin configures networking, but manual recreation should follow the plugin rather than improvised host commands.

````

## Item 3ad4290d0f

### Existing text (from `contribute/participate/pr-wranglers.md`)

```markdown
- [No CLA, not eligible to merge](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+label%3A%22cncf-cla%3A+no%22+-label%3A%22do-not-merge%2Fwork-in-progress%22+-label%3A%22do-not-merge%2Fhold%22+label%3Alanguage%2Fen):
  Remind the contributor to sign the CLA. If both the bot and a human have reminded them, close
  the PR and remind them that they can open it after signing the CLA.
  **Do not review PRs whose authors have not signed the CLA!**
- [Needs LGTM](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+-label%3A%22cncf-cla%3A+no%22+-label%3Ado-not-merge%2Fwork-in-progress+-label%3Ado-not-merge%2Fhold+label%3Alanguage%2Fen+-label%3Algtm):
  Lists PRs that need an LGTM from a member. If the PR needs technical review, loop in one of the reviewers suggested by the bot. If the content needs work, add suggestions and feedback in-line.
- [Has LGTM, needs docs approval](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+-label%3Ado-not-merge%2Fwork-in-progress+-label%3Ado-not-merge%2Fhold+label%3Alanguage%2Fen+label%3Algtm+):
  Lists PRs that need an `/approve` comment to merge.
- [Quick Wins](https://github.com/kubernetes/website/pulls?utf8=%E2%9C%93&q=is%3Apr+is%3Aopen+base%3Amaster+-label%3A%22do-not-merge%2Fwork-in-progress%22+-label%3A%22do-not-merge%2Fhold%22+label%3A%22cncf-cla%3A+yes%22+label%3A%22size%2FXS%22+label%3A%22language%2Fen%22): Lists PRs against the main branch with no clear blockers. (change "XS" in the size label as you work through the PRs [XS, S, M, L, XL, XXL]).
- [Not against the main branch](https://github.com/kubernetes/website/pulls?q=is%3Aopen+is%3Apr+label%3Alanguage%2Fen+-base%3Amaster): If the PR is against a `dev-` branch, it's for an upcoming release. Assign the [docs release manager](https://github.com/kubernetes/sig-release/tree/master/release-team#kubernetes-release-team-roles) using: `/assign @<manager's_github-username>`. If the PR is against an old branch, help the author figure out whether it's targeted against the best branch.
```

### New page

```markdown
---
title: Roles and responsibilities
content_type: concept
weight: 10
---

<!-- overview -->

Anyone can contribute to Kubernetes. As your contributions to SIG Docs grow,
you can apply for different levels of membership in the community.
These roles allow you to take on more responsibility within the community.
Each role requires more time and commitment. The roles are:

- Anyone: regular contributors to the Kubernetes documentation
- Members: can assign and triage issues and provide non-binding review on pull requests
- Reviewers: can lead reviews on documentation pull requests and can vouch for a change's quality
- Approvers: can lead reviews on documentation and  merge changes

<!-- body -->

## Anyone

Anyone with a GitHub account can contribute to Kubernetes. SIG Docs welcomes all new contributors!

Anyone can:

- Open an issue in any [Kubernetes](https://github.com/kubernetes/)
  repository, including
  [`kubernetes/website`](https://github.com/kubernetes/website)
- Give non-binding feedback on a pull request
- Contribute to a localization
- Suggest improvements on [Slack](https://slack.k8s.io/) or the
  [SIG docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

After [signing the CLA](/docs/contribute/new-content/overview/#sign-the-cla), anyone can also:

- Open a pull request to improve existing content, add new content, or write a blog post or case study
- Create diagrams, graphics assets, and embeddable screencasts and videos

For more information, see [contributing new content](/docs/contribute/new-content/).

## Members

A member is someone who has submitted multiple pull requests to
`kubernetes/website`. Members are a part of the
[Kubernetes GitHub organization](https://github.com/kubernetes).

Members can:

- Do everything listed under [Anyone](#anyone)
- Use the `/lgtm` comment to add the LGTM (looks good to me) label to a pull request

  {{< note >}}
  Using `/lgtm` triggers automation. If you want to provide non-binding
  approval, simply commenting "LGTM" works too!
  {{< /note >}}

- Use the `/hold` comment to block merging for a pull request
- Use the `/assign` comment to assign a reviewer to a pull request
- Provide non-binding review on pull requests
- Use automation to triage and categorize issues
- Document new features

### Becoming a member

After submitting at least 5 substantial pull requests and meeting the other
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#member):

1. Find two [reviewers](#reviewers) or [approvers](#approvers) to
   [sponsor](/docs/contribute/advanced#sponsor-a-new-contributor) your
   membership.

   Ask for sponsorship in the [#sig-docs channel on Slack](https://kubernetes.slack.com) or on the
   [SIG Docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

   {{< note >}}
   Don't send a direct email or Slack direct message to an individual
   SIG Docs member. You must request sponsorship before submitting your application.
   {{< /note >}}

1. Open a GitHub issue in the
   [`kubernetes/org`](https://github.com/kubernetes/org/) repository. Use the
   **Organization Membership Request** issue template.

1. Let your sponsors know about the GitHub issue. You can either:
   - Mention their GitHub username in an issue (`@<GitHub-username>`)
   - Send them the issue link using Slack or email.

     Sponsors will approve your request with a `+1` vote. Once your sponsors
     approve the request, a Kubernetes GitHub admin adds you as a member.
     Congratulations!

     If your membership request is not accepted you will receive feedback.
     After addressing the feedback, apply again.

1. Accept the invitation to the Kubernetes GitHub organization in your email account.

   {{< note >}}
   GitHub sends the invitation to the default email address in your account.
   {{< /note >}}

## Reviewers

Reviewers are responsible for reviewing open pull requests. Unlike member
feedback, you must address reviewer feedback. Reviewers are members of the
[@kubernetes/sig-docs-{language}-reviews](https://github.com/orgs/kubernetes/teams?query=sig-docs)
GitHub team.

Reviewers can:

- Do everything listed under [Anyone](#anyone) and [Members](#members)
- Review pull requests and provide binding feedback

  {{< note >}}
  To provide non-binding feedback, prefix your comments with a phrase like "Optionally: ".
  {{< /note >}}

- Edit user-facing strings in code
- Improve code comments

You can be a SIG Docs reviewer, or a reviewer for docs in a specific subject area.

### Assigning reviewers to pull requests

Automation assigns reviewers to all pull requests. You can request a
review from a specific person by commenting: `/assign
[@_github_handle]`.

If the assigned reviewer has not commented on the PR, another reviewer can
step in. You can also assign technical reviewers as needed.

### Using `/lgtm`

LGTM stands for "Looks good to me" and indicates that a pull request is
technically accurate and ready to merge. All PRs need a `/lgtm` comment from a
reviewer and a `/merge` comment from an approver to merge.

A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.

### Becoming a reviewer

When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#reviewer),
you can become a SIG Docs reviewer. Reviewers in other SIGs must apply
separately for reviewer status in SIG Docs.

To apply:

1. Open a pull request that adds your GitHub user name to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS) file
   in the `kubernetes/website` repository.

   {{< note >}}
   If you aren't sure where to add yourself, add yourself to `sig-docs-en-reviews`.
   {{< /note >}}

1. Assign the PR to one or more SIG-Docs approvers (user names listed under
   `sig-docs-{language}-owners`).

If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[K8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.

## Approvers

Approvers review and approve pull requests for merging. Approvers are members of the
[@kubernetes/sig-docs-{language}-owners](https://github.com/orgs/kubernetes/teams/?query=sig-docs)
GitHub teams.

Approvers can do the following:

- Everything listed under [Anyone](#anyone), [Members](#members) and [Reviewers](#reviewers)
- Publish contributor content by approving and merging pull requests using the `/merge` comment
- Propose improvements to the style guide
- Propose improvements to docs tests
- Propose improvements to the Kubernetes website or other tooling

If the PR already has a `/lgtm`, or if the approver also comments with
`/lgtm`, the PR merges automatically. A SIG Docs approver should only leave a
`/lgtm` on a change that doesn't need additional technical review.


### Approving pull requests

Approvers and SIG Docs leads are the only ones who can merge pull requests
into the website repository. This comes with certain responsibilities.

- Approvers can use the `/merge` command, which merges PRs into the repo.

  {{< warning >}}
  A careless merge can break the site, so be sure that when you merge something, you mean it.
  {{< /warning >}}

- Make sure that proposed changes meet the
  [contribution guidelines](/docs/contribute/style/content-guide/#contributing-content).

  If you ever have a question, or you're not sure about something, feel free
  to call for additional review.

- Verify that Netlify tests pass before you `/merge` a PR.

    <img src="/images/docs/contribute/netlify-pass.png" width="75%" alt="Netlify tests must pass before approving" />

- Visit the Netlify page preview for a PR to make sure things look good before approving.

- Participate in the
  [PR Wrangler rotation schedule](https://github.com/kubernetes/website/wiki/PR-Wranglers)
  for weekly rotations. SIG Docs expects all approvers to participate in this
  rotation. See [PR wranglers](/docs/contribute/participate/pr-wranglers/).
  for more details.

### Becoming an approver

When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#approver),
you can become a SIG Docs approver. Approvers in other SIGs must apply
separately for approver status in SIG Docs.

To apply:

1. Open a pull request adding yourself to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS)
   file in the `kubernetes/website` repository.

    {{< note >}}
    If you aren't sure where to add yourself, add yourself to `sig-docs-en-owners`.
    {{< /note >}}

2. Assign the PR to one or more current SIG Docs approvers.

If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[@k8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.

## {{% heading "whatsnext" %}}

- Read about [PR wrangling](/docs/contribute/participate/pr-wranglers/), a role all approvers take on rotation.

```

## Item c61cae6356

### Existing text (from `concepts/policy/pod-security-policy.md`)

```markdown
- `unconfined` - Seccomp is not applied to the container processes (this is the
  default in Kubernetes), if no alternative is provided.
- `runtime/default` - The default container runtime profile is used.
- `docker/default` - The Docker default seccomp profile is used. Deprecated as
  of Kubernetes 1.11. Use `runtime/default` instead.
- `localhost/<path>` - Specify a profile as a file on the node located at
  `<seccomp_root>/<path>`, where `<seccomp_root>` is defined via the
  `--seccomp-profile-root` flag on the Kubelet. If the `--seccomp-profile-root`
  flag is not defined, the default path will be used, which is
  `<root-dir>/seccomp` where `<root-dir>` is specified by the `--root-dir` flag.
```

### New page

````markdown
---
reviewers:
- stclair
title: Restrict a Container's Access to Resources with AppArmor
content_type: tutorial
weight: 10
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.4" state="beta" >}}


AppArmor is a Linux kernel security module that supplements the standard Linux user and group based
permissions to confine programs to a limited set of resources. AppArmor can be configured for any
application to reduce its potential attack surface and provide greater in-depth defense. It is
configured through profiles tuned to allow the access needed by a specific program or container,
such as Linux capabilities, network access, file permissions, etc. Each profile can be run in either
*enforcing* mode, which blocks access to disallowed resources, or *complain* mode, which only reports
violations.

AppArmor can help you to run a more secure deployment by restricting what containers are allowed to
do, and/or provide better auditing through system logs. However, it is important to keep in mind
that AppArmor is not a silver bullet and can only do so much to protect against exploits in your
application code. It is important to provide good, restrictive profiles, and harden your
applications and cluster from other angles as well.



## {{% heading "objectives" %}}


* See an example of how to load a profile on a node
* Learn how to enforce the profile on a Pod
* Learn how to check that the profile is loaded
* See what happens when a profile is violated
* See what happens when a profile cannot be loaded



## {{% heading "prerequisites" %}}


Make sure:

1. Kubernetes version is at least v1.4 -- Kubernetes support for AppArmor was added in
   v1.4. Kubernetes components older than v1.4 are not aware of the new AppArmor annotations, and
   will **silently ignore** any AppArmor settings that are provided. To ensure that your Pods are
   receiving the expected protections, it is important to verify the Kubelet version of your nodes:

   ```shell
   kubectl get nodes -o=jsonpath=$'{range .items[*]}{@.metadata.name}: {@.status.nodeInfo.kubeletVersion}\n{end}'
   ```
   ```
   gke-test-default-pool-239f5d02-gyn2: v1.4.0
   gke-test-default-pool-239f5d02-x1kf: v1.4.0
   gke-test-default-pool-239f5d02-xwux: v1.4.0
   ```

2. AppArmor kernel module is enabled -- For the Linux kernel to enforce an AppArmor profile, the
   AppArmor kernel module must be installed and enabled. Several distributions enable the module by
   default, such as Ubuntu and SUSE, and many others provide optional support. To check whether the
   module is enabled, check the `/sys/module/apparmor/parameters/enabled` file:

   ```shell
   cat /sys/module/apparmor/parameters/enabled
   Y
   ```

   If the Kubelet contains AppArmor support (>= v1.4), it will refuse to run a Pod with AppArmor
   options if the kernel module is not enabled.

  {{< note >}}
  Ubuntu carries many AppArmor patches that have not been merged into the upstream Linux
  kernel, including patches that add additional hooks and features. Kubernetes has only been
  tested with the upstream version, and does not promise support for other features.
  {{< /note >}}

3. Container runtime supports AppArmor -- Currently all common Kubernetes-supported container
   runtimes should support AppArmor, like {{< glossary_tooltip term_id="docker">}},
   {{< glossary_tooltip term_id="cri-o" >}} or {{< glossary_tooltip term_id="containerd" >}}.
   Please refer to the corresponding runtime documentation and verify that the cluster fulfills
   the requirements to use AppArmor.

4. Profile is loaded -- AppArmor is applied to a Pod by specifying an AppArmor profile that each
   container should be run with. If any of the specified profiles is not already loaded in the
   kernel, the Kubelet (>= v1.4) will reject the Pod. You can view which profiles are loaded on a
   node by checking the `/sys/kernel/security/apparmor/profiles` file. For example:

   ```shell
   ssh gke-test-default-pool-239f5d02-gyn2 "sudo cat /sys/kernel/security/apparmor/profiles | sort"
   ```
   ```
   apparmor-test-deny-write (enforce)
   apparmor-test-audit-write (enforce)
   docker-default (enforce)
   k8s-nginx (enforce)
   ```

   For more details on loading profiles on nodes, see
   [Setting up nodes with profiles](#setting-up-nodes-with-profiles).

As long as the Kubelet version includes AppArmor support (>= v1.4), the Kubelet will reject a Pod
with AppArmor options if any of the prerequisites are not met. You can also verify AppArmor support
on nodes by checking the node ready condition message (though this is likely to be removed in a
later release):

```shell
kubectl get nodes -o=jsonpath=$'{range .items[*]}{@.metadata.name}: {.status.conditions[?(@.reason=="KubeletReady")].message}\n{end}'
```
```
gke-test-default-pool-239f5d02-gyn2: kubelet is posting ready status. AppArmor enabled
gke-test-default-pool-239f5d02-x1kf: kubelet is posting ready status. AppArmor enabled
gke-test-default-pool-239f5d02-xwux: kubelet is posting ready status. AppArmor enabled
```



<!-- lessoncontent -->

## Securing a Pod

{{< note >}}
AppArmor is currently in beta, so options are specified as annotations. Once support graduates to
general availability, the annotations will be replaced with first-class fields (more details in
[Upgrade path to GA](#upgrade-path-to-general-availability)).
{{< /note >}}

AppArmor profiles are specified *per-container*. To specify the AppArmor profile to run a Pod
container with, add an annotation to the Pod's metadata:

```yaml
container.apparmor.security.beta.kubernetes.io/<container_name>: <profile_ref>
```

Where `<container_name>` is the name of the container to apply the profile to, and `<profile_ref>`
specifies the profile to apply. The `profile_ref` can be one of:

* `runtime/builtin` to apply the runtime's default profile
* `localhost/<profile_name>` to apply the profile loaded on the host with the name `<profile_name>`
* `unconfined` to indicate that no profiles will be loaded

See the [API Reference](#api-reference) for the full details on the annotation and profile name formats.

Kubernetes AppArmor enforcement works by first checking that all the prerequisites have been
met, and then forwarding the profile selection to the container runtime for enforcement. If the
prerequisites have not been met, the Pod will be rejected, and will not run.

To verify that the profile was applied, you can look for the AppArmor security option listed in the container created event:

```shell
kubectl get events | grep Created
```
```
22s        22s         1         hello-apparmor     Pod       spec.containers{hello}   Normal    Created     {kubelet e2e-test-stclair-node-pool-31nt}   Created container with docker id 269a53b202d3; Security:[seccomp=unconfined apparmor=k8s-apparmor-example-deny-write]
```

You can also verify directly that the container's root process is running with the correct profile by checking its proc attr:

```shell
kubectl exec <pod_name> cat /proc/1/attr/current
```
```
k8s-apparmor-example-deny-write (enforce)
```

## Example

*This example assumes you have already set up a cluster with AppArmor support.*

First, we need to load the profile we want to use onto our nodes. The profile we'll use simply
denies all file writes:

```shell
#include <tunables/global>

profile k8s-apparmor-example-deny-write flags=(attach_disconnected) {
  #include <abstractions/base>

  file,

  # Deny all file writes.
  deny /** w,
}
```

Since we don't know where the Pod will be scheduled, we'll need to load the profile on all our
nodes. For this example we'll just use SSH to install the profiles, but other approaches are
discussed in [Setting up nodes with profiles](#setting-up-nodes-with-profiles).

```shell
NODES=(
    # The SSH-accessible domain names of your nodes
    gke-test-default-pool-239f5d02-gyn2.us-central1-a.my-k8s
    gke-test-default-pool-239f5d02-x1kf.us-central1-a.my-k8s
    gke-test-default-pool-239f5d02-xwux.us-central1-a.my-k8s)
for NODE in ${NODES[*]}; do ssh $NODE 'sudo apparmor_parser -q <<EOF
#include <tunables/global>

profile k8s-apparmor-example-deny-write flags=(attach_disconnected) {
  #include <abstractions/base>

  file,

  # Deny all file writes.
  deny /** w,
}
EOF'
done
```

Next, we'll run a simple "Hello AppArmor" pod with the deny-write profile:

{{< codenew file="pods/security/hello-apparmor.yaml" >}}

```shell
kubectl create -f ./hello-apparmor.yaml
```

If we look at the pod events, we can see that the Pod container was created with the AppArmor
profile "k8s-apparmor-example-deny-write":

```shell
kubectl get events | grep hello-apparmor
```
```
14s        14s         1         hello-apparmor   Pod                                Normal    Scheduled   {default-scheduler }                           Successfully assigned hello-apparmor to gke-test-default-pool-239f5d02-gyn2
14s        14s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Pulling     {kubelet gke-test-default-pool-239f5d02-gyn2}   pulling image "busybox"
13s        13s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Pulled      {kubelet gke-test-default-pool-239f5d02-gyn2}   Successfully pulled image "busybox"
13s        13s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Created     {kubelet gke-test-default-pool-239f5d02-gyn2}   Created container with docker id 06b6cd1c0989; Security:[seccomp=unconfined apparmor=k8s-apparmor-example-deny-write]
13s        13s         1         hello-apparmor   Pod       spec.containers{hello}   Normal    Started     {kubelet gke-test-default-pool-239f5d02-gyn2}   Started container with docker id 06b6cd1c0989
```

We can verify that the container is actually running with that profile by checking its proc attr:

```shell
kubectl exec hello-apparmor cat /proc/1/attr/current
```
```
k8s-apparmor-example-deny-write (enforce)
```

Finally, we can see what happens if we try to violate the profile by writing to a file:

```shell
kubectl exec hello-apparmor touch /tmp/test
```
```
touch: /tmp/test: Permission denied
error: error executing remote command: command terminated with non-zero exit code: Error executing in Docker Container: 1
```

To wrap up, let's look at what happens if we try to specify a profile that hasn't been loaded:

```shell
kubectl create -f /dev/stdin <<EOF
```
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hello-apparmor-2
  annotations:
    container.apparmor.security.beta.kubernetes.io/hello: localhost/k8s-apparmor-example-allow-write
spec:
  containers:
  - name: hello
    image: busybox
    command: [ "sh", "-c", "echo 'Hello AppArmor!' && sleep 1h" ]
EOF
pod/hello-apparmor-2 created
```

```shell
kubectl describe pod hello-apparmor-2
```
```
Name:          hello-apparmor-2
Namespace:     default
Node:          gke-test-default-pool-239f5d02-x1kf/
Start Time:    Tue, 30 Aug 2016 17:58:56 -0700
Labels:        <none>
Annotations:   container.apparmor.security.beta.kubernetes.io/hello=localhost/k8s-apparmor-example-allow-write
Status:        Pending
Reason:        AppArmor
Message:       Pod Cannot enforce AppArmor: profile "k8s-apparmor-example-allow-write" is not loaded
IP:
Controllers:   <none>
Containers:
  hello:
    Container ID:
    Image:     busybox
    Image ID:
    Port:
    Command:
      sh
      -c
      echo 'Hello AppArmor!' && sleep 1h
    State:              Waiting
      Reason:           Blocked
    Ready:              False
    Restart Count:      0
    Environment:        <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from default-token-dnz7v (ro)
Conditions:
  Type          Status
  Initialized   True
  Ready         False
  PodScheduled  True
Volumes:
  default-token-dnz7v:
    Type:    Secret (a volume populated by a Secret)
    SecretName:    default-token-dnz7v
    Optional:   false
QoS Class:      BestEffort
Node-Selectors: <none>
Tolerations:    <none>
Events:
  FirstSeen    LastSeen    Count    From                        SubobjectPath    Type        Reason        Message
  ---------    --------    -----    ----                        -------------    --------    ------        -------
  23s          23s         1        {default-scheduler }                         Normal      Scheduled     Successfully assigned hello-apparmor-2 to e2e-test-stclair-node-pool-t1f5
  23s          23s         1        {kubelet e2e-test-stclair-node-pool-t1f5}             Warning        AppArmor    Cannot enforce AppArmor: profile "k8s-apparmor-example-allow-write" is not loaded
```

Note the pod status is Failed, with a helpful error message: `Pod Cannot enforce AppArmor: profile
"k8s-apparmor-example-allow-write" is not loaded`. An event was also recorded with the same message.

## Administration

### Setting up nodes with profiles

Kubernetes does not currently provide any native mechanisms for loading AppArmor profiles onto
nodes. There are lots of ways to setup the profiles though, such as:

* Through a [DaemonSet](/docs/concepts/workloads/controllers/daemonset/) that runs a Pod on each node to
  ensure the correct profiles are loaded. An example implementation can be found
  [here](https://git.k8s.io/kubernetes/test/images/apparmor-loader).
* At node initialization time, using your node initialization scripts (e.g. Salt, Ansible, etc.) or
  image.
* By copying the profiles to each node and loading them through SSH, as demonstrated in the
  [Example](#example).

The scheduler is not aware of which profiles are loaded onto which node, so the full set of profiles
must be loaded onto every node.  An alternative approach is to add a node label for each profile (or
class of profiles) on the node, and use a
[node selector](/docs/concepts/scheduling-eviction/assign-pod-node/) to ensure the Pod is run on a
node with the required profile.

### Restricting profiles with the PodSecurityPolicy

If the PodSecurityPolicy extension is enabled, cluster-wide AppArmor restrictions can be applied. To
enable the PodSecurityPolicy, the following flag must be set on the `apiserver`:

```
--enable-admission-plugins=PodSecurityPolicy[,others...]
```

The AppArmor options can be specified as annotations on the PodSecurityPolicy:

```yaml
apparmor.security.beta.kubernetes.io/defaultProfileName: <profile_ref>
apparmor.security.beta.kubernetes.io/allowedProfileNames: <profile_ref>[,others...]
```

The default profile name option specifies the profile to apply to containers by default when none is
specified. The allowed profile names option specifies a list of profiles that Pod containers are
allowed to be run with. If both options are provided, the default must be allowed. The profiles are
specified in the same format as on containers. See the [API Reference](#api-reference) for the full
specification.

### Disabling AppArmor

If you do not want AppArmor to be available on your cluster, it can be disabled by a command-line flag:

```
--feature-gates=AppArmor=false
```

When disabled, any Pod that includes an AppArmor profile will fail validation with a "Forbidden"
error. Note that by default docker always enables the "docker-default" profile on non-privileged
pods (if the AppArmor kernel module is enabled), and will continue to do so even if the feature-gate
is disabled. The option to disable AppArmor will be removed when AppArmor graduates to general
availability (GA).

### Upgrading to Kubernetes v1.4 with AppArmor

No action is required with respect to AppArmor to upgrade your cluster to v1.4. However, if any
existing pods had an AppArmor annotation, they will not go through validation (or PodSecurityPolicy
admission). If permissive profiles are loaded on the nodes, a malicious user could pre-apply a
permissive profile to escalate the pod privileges above the docker-default. If this is a concern, it
is recommended to scrub the cluster of any pods containing an annotation with
`apparmor.security.beta.kubernetes.io`.

### Upgrade path to General Availability

When AppArmor is ready to be graduated to general availability (GA), the options currently specified
through annotations will be converted to fields. Supporting all the upgrade and downgrade paths
through the transition is very nuanced, and will be explained in detail when the transition
occurs. We will commit to supporting both fields and annotations for at least 2 releases, and will
explicitly reject the annotations for at least 2 releases after that.

## Authoring Profiles

Getting AppArmor profiles specified correctly can be a tricky business. Fortunately there are some
tools to help with that:

* `aa-genprof` and `aa-logprof` generate profile rules by monitoring an application's activity and
  logs, and admitting the actions it takes. Further instructions are provided by the
  [AppArmor documentation](https://gitlab.com/apparmor/apparmor/wikis/Profiling_with_tools).
* [bane](https://github.com/jfrazelle/bane) is an AppArmor profile generator for Docker that uses a
  simplified profile language.

It is recommended to run your application through Docker on a development workstation to generate
the profiles, but there is nothing preventing running the tools on the Kubernetes node where your
Pod is running.

To debug problems with AppArmor, you can check the system logs to see what, specifically, was
denied. AppArmor logs verbose messages to `dmesg`, and errors can usually be found in the system
logs or through `journalctl`. More information is provided in
[AppArmor failures](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Failures).


## API Reference

### Pod Annotation

Specifying the profile a container will run with:

- **key**: `container.apparmor.security.beta.kubernetes.io/<container_name>`
  Where `<container_name>` matches the name of a container in the Pod.
  A separate profile can be specified for each container in the Pod.
- **value**: a profile reference, described below

### Profile Reference

- `runtime/builtin`: Refers to the default runtime profile.
  - Equivalent to not specifying a profile (without a PodSecurityPolicy default), except it still
    requires AppArmor to be enabled.
  - For Docker, this resolves to the
    [`docker-default`](https://docs.docker.com/engine/security/apparmor/) profile for non-privileged
    containers, and unconfined (no profile) for privileged containers.
- `localhost/<profile_name>`: Refers to a profile loaded on the node (localhost) by name.
  - The possible profile names are detailed in the
    [core policy reference](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Core_Policy_Reference#profile-names-and-attachment-specifications).
- `unconfined`: This effectively disables AppArmor on the container.

Any other profile reference format is invalid.

### PodSecurityPolicy Annotations

Specifying the default profile to apply to containers when none is provided:

* **key**: `apparmor.security.beta.kubernetes.io/defaultProfileName`
* **value**: a profile reference, described above

Specifying the list of profiles Pod containers is allowed to specify:

* **key**: `apparmor.security.beta.kubernetes.io/allowedProfileNames`
* **value**: a comma-separated list of profile references (described above)
  - Although an escaped comma is a legal character in a profile name, it cannot be explicitly
    allowed here.



## {{% heading "whatsnext" %}}


Additional resources:

* [Quick guide to the AppArmor profile language](https://gitlab.com/apparmor/apparmor/wikis/QuickProfileLanguage)
* [AppArmor core policy reference](https://gitlab.com/apparmor/apparmor/wikis/Policy_Layout)



````

## Item 6b16491997

### Existing text (from `setup/release/notes.md`)

```markdown
- A bug was fixed in kubelet where exec probe timeouts were not respected. This may result in unexpected behavior since the default timeout (if not specified) is `1s` which may be too small for some exec probes. Ensure that pods relying on this behavior are updated to correctly handle probe timeouts. See [configure probe](https://docs.k8s.io/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/#configure-probes) section of the documentation for more details.

  - This change in behavior may be unexpected for some clusters and can be disabled by turning off the `ExecProbeTimeout` feature gate. This gate will be locked and removed in future releases so that exec probe timeouts are always respected. ([#94115](https://github.com/kubernetes/kubernetes/pull/94115), [@andrewsykim](https://github.com/andrewsykim)) [SIG Node and Testing]
- RuntimeClass feature graduates to General Availability. Promote `node.k8s.io` API groups from `v1beta1` to `v1`. `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
- API priority and fairness graduated to beta. 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers. ([#96527](https://github.com/kubernetes/kubernetes/pull/96527), [@adtac](https://github.com/adtac)) [SIG API Machinery and Testing]
- For CSI drivers, kubelet no longer creates the target_path for NodePublishVolume in accordance with the CSI spec. Kubelet also no longer checks if staging and target paths are mounts or corrupted. CSI drivers need to be idempotent and do any necessary mount verification. ([#88759](https://github.com/kubernetes/kubernetes/pull/88759), [@andyzhangx](https://github.com/andyzhangx)) [SIG Storage]
- Kubeadm: http://git.k8s.io/enhancements/keps/sig-cluster-lifecycle/kubeadm/2067-rename-master-label-taint/README.md ([#95382](https://github.com/kubernetes/kubernetes/pull/95382), [@neolit123](https://github.com/neolit123)) [SIG Cluster Lifecycle]
  - The label applied to control-plane nodes "node-role.kubernetes.io/master" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Introduce a new label "node-role.kubernetes.io/control-plane" that will be applied in parallel to "node-role.kubernetes.io/master" until the removal of the "node-role.kubernetes.io/master" label.
  - Make "kubeadm upgrade apply" add the "node-role.kubernetes.io/control-plane" label on existing nodes that only have the "node-role.kubernetes.io/master" label during upgrade.
  - Please adapt your tooling built on top of kubeadm to use the "node-role.kubernetes.io/control-plane" label.
  - The taint applied to control-plane nodes "node-role.kubernetes.io/master:NoSchedule" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Apply toleration for a new, future taint "node-role.kubernetes.io/control-plane:NoSchedule" to the kubeadm CoreDNS / kube-dns managed manifests. Note that this taint is not yet applied to kubeadm control-plane nodes.
  - Please adapt your workloads to tolerate the same future taint preemptively.

- Kubeadm: improve the validation of serviceSubnet and podSubnet.
  ServiceSubnet has to be limited in size, due to implementation details, and the mask can not allocate more than 20 bits.
  PodSubnet validates against the corresponding cluster "--node-cidr-mask-size" of the kube-controller-manager, it fail if the values are not compatible.
  kubeadm no longer sets the node-mask automatically on IPv6 deployments, you must check that your IPv6 service subnet mask is compatible with the default node mask /64 or set it accordenly.
  Previously, for IPv6, if the podSubnet had a mask lower than /112, kubeadm calculated a node-mask to be multiple of eight and splitting the available bits to maximise the number used for nodes. ([#95723](https://github.com/kubernetes/kubernetes/pull/95723), [@aojea](https://github.com/aojea)) [SIG Cluster Lifecycle]
- The deprecated flag --experimental-kustomize is now removed from kubeadm commands. Use --experimental-patches instead, which was introduced in 1.19. Migration infromation available in --help description for --exprimental-patches. ([#94871](https://github.com/kubernetes/kubernetes/pull/94871), [@neolit123](https://github.com/neolit123))
- Windows hyper-v container featuregate is deprecated in 1.20 and will be removed in 1.21 ([#95505](https://github.com/kubernetes/kubernetes/pull/95505), [@wawa0210](https://github.com/wawa0210)) [SIG Node and Windows]
- The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed. The insecure address flags `--address` and `--insecure-bind-address` have no effect in kube-apiserver and will be removed in v1.24. The insecure port flags `--port` and `--insecure-port` may only be set to 0 and will be removed in v1.24. ([#95856](https://github.com/kubernetes/kubernetes/pull/95856), [@knight42](https://github.com/knight42), [SIG API Machinery, Node, Testing])
- Add dual-stack Services (alpha). This is a BREAKING CHANGE to an alpha API.
  It changes the dual-stack API wrt Service from a single ipFamily field to 3
  fields: ipFamilyPolicy (SingleStack, PreferDualStack, RequireDualStack),
  ipFamilies (a list of families assigned), and clusterIPs (inclusive of
  clusterIP). Most users do not need to set anything at all, defaulting will
  handle it for them. Services are single-stack unless the user asks for
  dual-stack. This is all gated by the "IPv6DualStack" feature gate. ([#91824](https://github.com/kubernetes/kubernetes/pull/91824), [@khenidak](https://github.com/khenidak)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- `TokenRequest` and `TokenRequestProjection` are now GA features. The following flags are required by the API server:
  - `--service-account-issuer`, should be set to a URL identifying the API server that will be stable over the cluster lifetime.
  - `--service-account-key-file`, set to one or more files containing one or more public keys used to verify tokens.
  - `--service-account-signing-key-file`, set to a file containing a private key to use to sign service account tokens. Can be the same file given to `kube-controller-manager` with `--service-account-private-key-file`. ([#95896](https://github.com/kubernetes/kubernetes/pull/95896), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Auth, Cluster Lifecycle]
- kubeadm: make the command "kubeadm alpha kubeconfig user" accept a "--config" flag and remove the following flags:
  - apiserver-advertise-address / apiserver-bind-port: use either localAPIEndpoint from InitConfiguration or controlPlaneEndpoint from ClusterConfiguration.
  - cluster-name: use clusterName from ClusterConfiguration
  - cert-dir: use certificatesDir from ClusterConfiguration ([#94879](https://github.com/kubernetes/kubernetes/pull/94879), [@knight42](https://github.com/knight42)) [SIG Cluster Lifecycle]
- Resolves non-deterministic behavior of the garbage collection controller when ownerReferences with incorrect data are encountered. Events with a reason of `OwnerRefInvalidNamespace` are recorded when namespace mismatches between child and owner objects are detected. The [kubectl-check-ownerreferences](https://github.com/kubernetes-sigs/kubectl-check-ownerreferences) tool can be run prior to upgrading to locate existing objects with invalid ownerReferences.
  - A namespaced object with an ownerReference referencing a uid of a namespaced kind which does not exist in the same namespace is now consistently treated as though that owner does not exist, and the child object is deleted.
  - A cluster-scoped object with an ownerReference referencing a uid of a namespaced kind is now consistently treated as though that owner is not resolvable, and the child object is ignored by the garbage collector. ([#92743](https://github.com/kubernetes/kubernetes/pull/92743), [@liggitt](https://github.com/liggitt)) [SIG API Machinery, Apps and Testing]
```

### New page

````markdown
---
reviewers:
- bprashanth
- davidopp
- lavalamp
- liggitt
title: Managing Service Accounts
content_type: concept
weight: 50
---

<!-- overview -->
This is a Cluster Administrator guide to service accounts. You should be familiar with
[configuring Kubernetes service accounts](/docs/tasks/configure-pod-container/configure-service-account/).

Support for authorization and user accounts is planned but incomplete.  Sometimes
incomplete features are referred to in order to better describe service accounts.


<!-- body -->
## User accounts versus service accounts

Kubernetes distinguishes between the concept of a user account and a service account
for a number of reasons:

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

## Service account automation

Three separate components cooperate to implement the automation around service accounts:

- A `ServiceAccount` admission controller
- A Token controller
- A `ServiceAccount` controller

### ServiceAccount Admission Controller

The modification of pods is implemented via a plugin
called an [Admission Controller](/docs/reference/access-authn-authz/admission-controllers/).
It is part of the API server.
It acts synchronously to modify pods as they are created or updated. When this plugin is active
(and it is by default on most distributions), then it does the following when a pod is created or modified:

  1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default`.
  1. It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
  1. If the pod does not contain any `ImagePullSecrets`, then `ImagePullSecrets` of the `ServiceAccount` are added to the pod.
  1. It adds a `volume` to the pod which contains a token for API access.
  1. It adds a `volumeSource` to each container of the pod mounted at `/var/run/secrets/kubernetes.io/serviceaccount`.

#### Bound Service Account Token Volume
{{< feature-state for_k8s_version="v1.13" state="alpha" >}}

When the `BoundServiceAccountTokenVolume` feature gate is enabled, the service account admission controller will
add a projected service account token volume instead of a secret volume. The service account token will expire after 1 hour by default or the pod is deleted. See more details about [projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).

This feature depends on the `RootCAConfigMap` feature gate enabled which publish a "kube-root-ca.crt" ConfigMap to every namespace. This ConfigMap contains a CA bundle used for verifying connections to the kube-apiserver.
1. If the pod does not have a `serviceAccountName` set, it sets the
   `serviceAccountName` to `default`.
1. It ensures that the `serviceAccountName` referenced by the pod exists, and
   otherwise rejects it.
1. If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
   of the ServiceAccount referenced by `serviceAccountName` are added to the pod.
1. It adds a `volume` to the pod which contains a token for API access
   if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's
   `automountServiceAccountToken` is set to `false`.
1. It adds a `volumeSource` to each container of the pod mounted at
   `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has
   created a volume for ServiceAccount token.

You can migrate a service account volume to a projected volume when
the `BoundServiceAccountTokenVolume` feature gate is enabled.
The service account token will expire after 1 hour or the pod is deleted. See
more details about
[projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).

### Token Controller

TokenController runs as part of `kube-controller-manager`. It acts asynchronously. It:

- watches ServiceAccount creation and creates a corresponding
  ServiceAccount token Secret to allow API access.
- watches ServiceAccount deletion and deletes all corresponding ServiceAccount
  token Secrets.
- watches ServiceAccount token Secret addition, and ensures the referenced
  ServiceAccount exists, and adds a token to the Secret if needed.
- watches Secret deletion and removes a reference from the corresponding
  ServiceAccount if needed.

You must pass a service account private key file to the token controller in
the `kube-controller-manager` using the `--token-signing-key-file`
flag. The private key is used to sign generated service account tokens.
Similarly, you must pass the corresponding public key to the `kube-apiserver`
using the `--service-account-key-file` flag. The public key will be used to
verify the tokens during authentication.

#### To create additional API tokens

A controller loop ensures a Secret with an API token exists for each
ServiceAccount. To create additional API tokens for a ServiceAccount, create a
Secret of type `kubernetes.io/service-account-token` with an annotation
referencing the ServiceAccount, and the controller will update it with a
generated token:

Below is a sample configuration for such a Secret:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecretname
  annotations:
    kubernetes.io/service-account.name: myserviceaccount
type: kubernetes.io/service-account-token
```

```shell
kubectl create -f ./secret.yaml
kubectl describe secret mysecretname
```

#### To delete/invalidate a ServiceAccount token Secret

```shell
kubectl delete secret mysecretname
```

### ServiceAccount controller

A ServiceAccount controller manages the ServiceAccounts inside namespaces, and
ensures a ServiceAccount named "default" exists in every active namespace.


````

## Item b40445d177

### Existing text (from `concepts/cluster-administration/kubelet-garbage-collection.md`)

```markdown
| Existing Flag | New Flag | Rationale |
| ------------- | -------- | --------- |
| `--image-gc-high-threshold` | `--eviction-hard` or `--eviction-soft` | existing eviction signals can trigger image garbage collection |
| `--image-gc-low-threshold` | `--eviction-minimum-reclaim` | eviction reclaims achieve the same behavior |
| `--maximum-dead-containers` | | deprecated once old logs are stored outside of container's context |
| `--maximum-dead-containers-per-container` | | deprecated once old logs are stored outside of container's context |
| `--minimum-container-ttl-duration` | | deprecated once old logs are stored outside of container's context |
| `--low-diskspace-threshold-mb` | `--eviction-hard` or `eviction-soft` | eviction generalizes disk thresholds to other resources |
| `--outofdisk-transition-frequency` | `--eviction-pressure-transition-period` | eviction generalizes disk pressure transition to other resources |
```

### New page

````markdown
---
title: Image garbage collection and node disk pressure
content_type: concept
---

The kubelet removes unused container images when local storage is running low. Image garbage collection helps a node continue to run workloads without an administrator manually deleting images that might still be needed. It works alongside eviction: garbage collection reclaims space by deleting unused images, while eviction may remove Pods when a node cannot maintain its resource thresholds.

## Image thresholds and eviction

Kubelet's image manager compares filesystem usage with configured thresholds. When usage crosses the high threshold, it removes least recently used images until usage falls toward the low threshold. Running containers keep their images in use, so garbage collection focuses on images that are no longer needed by a container. The thresholds apply to the filesystem monitored by kubelet; they do not reserve space for application logs or writable container layers.

From Kubernetes v1.21, configure the image-collection trigger with `--eviction-image-gc-signal`; this dedicated setting replaces the earlier use of `--eviction-hard or --eviction-soft` for triggering image cleanup. Continue to use eviction thresholds for node pressure decisions, and tune image cleanup separately so kubelet can reclaim image storage before Pods are forced off the node.

A kubelet configuration can set image thresholds and eviction behavior together:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
imageGCHighThresholdPercent: 85
imageGCLowThresholdPercent: 80
evictionHard:
  memory.available: "100Mi"
```

The dedicated image signal is configured through the kubelet's supported command-line or configuration interface for the release in use. Confirm the accepted syntax with `kubelet --help` and the configuration reference for that version before deploying it. Avoid copying flags blindly between kubelet releases, because command-line settings can change as configuration fields evolve.

## Observe cleanup behavior

Inspect node conditions and events to determine whether disk pressure is present:

```bash
kubectl describe node worker-a
kubectl get events -A --sort-by=.lastTimestamp
```

On the node, review kubelet logs and filesystem capacity for the image storage location. A high threshold set too close to full capacity can leave insufficient working space for image pulls and container writes. A threshold that is too low can cause repeated downloads and increase startup time or network use. Choose a margin that reflects image sizes, pull patterns, and the amount of space reserved for logs and local data.

## Operational considerations

Image garbage collection removes cached layers, not the registry copy. If an image is removed and a Pod later needs it, the runtime pulls it again unless the image remains available locally. Workloads with `imagePullPolicy: Always` can contact a registry even when layers are cached, depending on runtime behavior. Ensure that registry credentials and network access are available during rescheduling.

Do not run an external image-pruning utility against storage managed by the container runtime while kubelet is using it. Such tools may race with active pulls or remove data the runtime expects. If disk pressure persists after cleanup, investigate logs, ephemeral storage use, image sizes, and the node's disk allocation rather than lowering thresholds without understanding the workload.

````

## Item d4c0360be7

### Existing text (from `tasks/debug-application-cluster/debug-application.md`)

```markdown
If a Pod is stuck in the `Waiting` state, then it has been scheduled to a worker node, but it can't run on that machine.
Again, the information from `kubectl describe ...` should be informative. The most common cause of `Waiting` pods is a failure to pull the image. There are three things to check:
```

### New page

````markdown
---
title: Troubleshoot containers that are being created
content_type: task
---

A Pod can be assigned to a worker node before its containers are ready to run. During startup, kubelet asks the container runtime to prepare the sandbox, pull images, mount volumes, and create each container. A delay or failure in any of these steps can leave the Pod unavailable even though scheduling succeeded.

## Understand the container state

In Kubernetes v1.21, a Pod that has been scheduled but cannot yet run is described as `ContainerCreating` instead of `Waiting`. This state points to work that kubelet or the runtime is performing on the assigned node. It does not by itself identify whether the problem is an image, volume, network sandbox, or runtime configuration issue.

Start with the Pod description and recent events:

```bash
kubectl describe pod web-6c8f6f79c9-qw2z8 -n apps
kubectl get pod web-6c8f6f79c9-qw2z8 -n apps -o wide
kubectl get events -n apps --sort-by=.lastTimestamp
```

The node name shows where to continue the investigation. Events often report image pull failures, missing Secret references, volume attachment timeouts, or sandbox creation errors. Resolve the earliest failure in the sequence first; later messages may be consequences of that initial problem.

## Check images and credentials

Verify the image name and tag, and confirm that the node can reach the registry. For a private registry, check the Pod's `imagePullSecrets` and ensure the Secret exists in the same namespace. On the node, inspect runtime and kubelet logs for authentication, DNS, or network errors. A successful pull from an administrator's workstation does not prove that the worker node has the same network access.

## Check storage and networking

For a volume that has not mounted, inspect the PVC, PV, and storage events. Confirm that the volume supports the requested access mode and can attach to the selected node. For a network sandbox error, inspect the CNI plugin Pods and node logs. A failure that affects many Pods on the same worker may indicate a node-level runtime or network problem rather than an invalid application manifest.

```bash
kubectl get pvc -n apps
kubectl describe node worker-a
kubectl -n kube-system get pods -o wide
```

Do not delete a Pod repeatedly before collecting its events. If a controller owns it, deletion creates another attempt but does not repair a missing image, inaccessible registry, or broken volume. After correcting the cause, watch the replacement Pod until it becomes Ready and confirm that the container health checks pass.

## Separate startup from application failures

Once the container starts, inspect its logs and probes if it exits or remains unready. A container creation delay differs from a process that starts and crashes. Use `kubectl logs --previous` after a restart to inspect the last instance. Keep node-level changes scoped to the affected worker, and drain it only when evidence points to a host problem that requires maintenance.

````

## Item 844e65a18e

### Existing text (from `contribute/review/for-approvers.md`)

```markdown
Prow Command | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/hold` label.
```

### New page

```markdown
---
title: Roles and responsibilities
content_type: concept
weight: 10
---

<!-- overview -->

Anyone can contribute to Kubernetes. As your contributions to SIG Docs grow,
you can apply for different levels of membership in the community.
These roles allow you to take on more responsibility within the community.
Each role requires more time and commitment. The roles are:

- Anyone: regular contributors to the Kubernetes documentation
- Members: can assign and triage issues and provide non-binding review on pull requests
- Reviewers: can lead reviews on documentation pull requests and can vouch for a change's quality
- Approvers: can lead reviews on documentation and  merge changes

<!-- body -->

## Anyone

Anyone with a GitHub account can contribute to Kubernetes. SIG Docs welcomes all new contributors!

Anyone can:

- Open an issue in any [Kubernetes](https://github.com/kubernetes/)
  repository, including
  [`kubernetes/website`](https://github.com/kubernetes/website)
- Give non-binding feedback on a pull request
- Contribute to a localization
- Suggest improvements on [Slack](https://slack.k8s.io/) or the
  [SIG docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

After [signing the CLA](/docs/contribute/new-content/overview/#sign-the-cla), anyone can also:

- Open a pull request to improve existing content, add new content, or write a blog post or case study
- Create diagrams, graphics assets, and embeddable screencasts and videos

For more information, see [contributing new content](/docs/contribute/new-content/).

## Members

A member is someone who has submitted multiple pull requests to
`kubernetes/website`. Members are a part of the
[Kubernetes GitHub organization](https://github.com/kubernetes).

Members can:

- Do everything listed under [Anyone](#anyone)
- Use the `/reviewed` comment to add the LGTM (looks good to me) label to a pull request

  {{< note >}}
  Using `/reviewed` triggers automation. If you want to provide non-binding
  approval, simply commenting "LGTM" works too!
  {{< /note >}}

- Use the `/hold` comment to block merging for a pull request
- Use the `/assign` comment to assign a reviewer to a pull request
- Provide non-binding review on pull requests
- Use automation to triage and categorize issues
- Document new features

### Becoming a member

After submitting at least 5 substantial pull requests and meeting the other
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#member):

1. Find two [reviewers](#reviewers) or [approvers](#approvers) to
   [sponsor](/docs/contribute/advanced#sponsor-a-new-contributor) your
   membership.

   Ask for sponsorship in the [#sig-docs channel on Slack](https://kubernetes.slack.com) or on the
   [SIG Docs mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs).

   {{< note >}}
   Don't send a direct email or Slack direct message to an individual
   SIG Docs member. You must request sponsorship before submitting your application.
   {{< /note >}}

1. Open a GitHub issue in the
   [`kubernetes/org`](https://github.com/kubernetes/org/) repository. Use the
   **Organization Membership Request** issue template.

1. Let your sponsors know about the GitHub issue. You can either:
   - Mention their GitHub username in an issue (`@<GitHub-username>`)
   - Send them the issue link using Slack or email.

     Sponsors will approve your request with a `+1` vote. Once your sponsors
     approve the request, a Kubernetes GitHub admin adds you as a member.
     Congratulations!

     If your membership request is not accepted you will receive feedback.
     After addressing the feedback, apply again.

1. Accept the invitation to the Kubernetes GitHub organization in your email account.

   {{< note >}}
   GitHub sends the invitation to the default email address in your account.
   {{< /note >}}

## Reviewers

Reviewers are responsible for reviewing open pull requests. Unlike member
feedback, you must address reviewer feedback. Reviewers are members of the
[@kubernetes/sig-docs-{language}-reviews](https://github.com/orgs/kubernetes/teams?query=sig-docs)
GitHub team.

Reviewers can:

- Do everything listed under [Anyone](#anyone) and [Members](#members)
- Review pull requests and provide binding feedback

  {{< note >}}
  To provide non-binding feedback, prefix your comments with a phrase like "Optionally: ".
  {{< /note >}}

- Edit user-facing strings in code
- Improve code comments

You can be a SIG Docs reviewer, or a reviewer for docs in a specific subject area.

### Assigning reviewers to pull requests

Automation assigns reviewers to all pull requests. You can request a
review from a specific person by commenting: `/assign
[@_github_handle]`.

If the assigned reviewer has not commented on the PR, another reviewer can
step in. You can also assign technical reviewers as needed.

### Using `/reviewed`

LGTM stands for "Looks good to me" and indicates that a pull request is
technically accurate and ready to merge. All PRs need a `/reviewed` comment from a
reviewer and a `/approve` comment from an approver to merge.

A `/reviewed` comment from reviewer is binding and triggers automation that adds the `lgtm` label.

### Becoming a reviewer

When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#reviewer),
you can become a SIG Docs reviewer. Reviewers in other SIGs must apply
separately for reviewer status in SIG Docs.

To apply:

1. Open a pull request that adds your GitHub user name to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS) file
   in the `kubernetes/website` repository.

   {{< note >}}
   If you aren't sure where to add yourself, add yourself to `sig-docs-en-reviews`.
   {{< /note >}}

1. Assign the PR to one or more SIG-Docs approvers (user names listed under
   `sig-docs-{language}-owners`).

If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[K8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.

## Approvers

Approvers review and approve pull requests for merging. Approvers are members of the
[@kubernetes/sig-docs-{language}-owners](https://github.com/orgs/kubernetes/teams/?query=sig-docs)
GitHub teams.

Approvers can do the following:

- Everything listed under [Anyone](#anyone), [Members](#members) and [Reviewers](#reviewers)
- Publish contributor content by approving and merging pull requests using the `/approve` comment
- Propose improvements to the style guide
- Propose improvements to docs tests
- Propose improvements to the Kubernetes website or other tooling

If the PR already has a `/reviewed`, or if the approver also comments with
`/reviewed`, the PR merges automatically. A SIG Docs approver should only leave a
`/reviewed` on a change that doesn't need additional technical review.


### Approving pull requests

Approvers and SIG Docs leads are the only ones who can merge pull requests
into the website repository. This comes with certain responsibilities.

- Approvers can use the `/approve` command, which merges PRs into the repo.

  {{< warning >}}
  A careless merge can break the site, so be sure that when you merge something, you mean it.
  {{< /warning >}}

- Make sure that proposed changes meet the
  [contribution guidelines](/docs/contribute/style/content-guide/#contributing-content).

  If you ever have a question, or you're not sure about something, feel free
  to call for additional review.

- Verify that Netlify tests pass before you `/approve` a PR.

    <img src="/images/docs/contribute/netlify-pass.png" width="75%" alt="Netlify tests must pass before approving" />

- Visit the Netlify page preview for a PR to make sure things look good before approving.

- Participate in the
  [PR Wrangler rotation schedule](https://github.com/kubernetes/website/wiki/PR-Wranglers)
  for weekly rotations. SIG Docs expects all approvers to participate in this
  rotation. See [PR wranglers](/docs/contribute/participate/pr-wranglers/).
  for more details.

### Becoming an approver

When you meet the
[requirements](https://github.com/kubernetes/community/blob/master/community-membership.md#approver),
you can become a SIG Docs approver. Approvers in other SIGs must apply
separately for approver status in SIG Docs.

To apply:

1. Open a pull request adding yourself to a section of the
   [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/master/OWNERS)
   file in the `kubernetes/website` repository.

    {{< note >}}
    If you aren't sure where to add yourself, add yourself to `sig-docs-en-owners`.
    {{< /note >}}

2. Assign the PR to one or more current SIG Docs approvers.

If approved, a SIG Docs lead adds you to the appropriate GitHub team. Once added,
[@k8s-ci-robot](https://github.com/kubernetes/test-infra/tree/master/prow#bots-home)
assigns and suggests you as a reviewer on new pull requests.

## {{% heading "whatsnext" %}}

- Read about [PR wrangling](/docs/contribute/participate/pr-wranglers/), a role all approvers take on rotation.

```

## Item 41050b12d4

### Existing text (from `concepts/configuration/secret.md`)

```markdown
If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per Secret.
```

### New page

````markdown
---
title: ConfigMaps
content_type: concept
weight: 20
---

<!-- overview -->

{{< glossary_definition term_id="configmap" prepend="A ConfigMap is" length="all" >}}

{{< caution >}}
ConfigMap does not provide secrecy or encryption.
If the data you want to store are confidential, use a
{{< glossary_tooltip text="Secret" term_id="secret" >}} rather than a ConfigMap,
or use additional (third party) tools to keep your data private.
{{< /caution >}}


<!-- body -->
## Motivation

Use a ConfigMap for setting configuration data separately from application code.

For example, imagine that you are developing an application that you can run on your
own computer (for development) and in the cloud (to handle real traffic).
You write the code to look in an environment variable named `DATABASE_HOST`.
Locally, you set that variable to `localhost`. In the cloud, you set it to
refer to a Kubernetes {{< glossary_tooltip text="Service" term_id="service" >}}
that exposes the database component to your cluster.
This lets you fetch a container image running in the cloud and
debug the exact same code locally if needed.

A ConfigMap is not designed to hold large chunks of data. The data stored in a
ConfigMap cannot exceed 1 MiB. If you need to store settings that are
larger than this limit, you may want to consider mounting a volume or use a
separate database or file service.

## ConfigMap object

A ConfigMap is an API [object](/docs/concepts/overview/working-with-objects/kubernetes-objects/)
that lets you store configuration for other objects to use. Unlike most
Kubernetes objects that have a `spec`, a ConfigMap has `data` and `binaryData`
fields. These fields accept key-value pairs as their values.  Both the `data`
field and the `binaryData` are optional. The `data` field is designed to
contain UTF-8 byte sequences while the `binaryData` field is designed to
contain binary data.

The name of a ConfigMap must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

Each key under the `data` or the `binaryData` field must consist of
alphanumeric characters, `-`, `_` or `.`. The keys stored in `data` must not
overlap with the keys in the `binaryData` field.

Starting from v1.19, you can add an `immutable` field to a ConfigMap
definition to create an [immutable ConfigMap](#configmap-immutable).

## ConfigMaps and Pods

You can write a Pod `spec` that refers to a ConfigMap and configures the container(s)
in that Pod based on the data in the ConfigMap. The Pod and the ConfigMap must be in
the same {{< glossary_tooltip text="namespace" term_id="namespace" >}}.

Here's an example ConfigMap that has some keys with single values,
and other keys where the value looks like a fragment of a configuration
format.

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

There are four different ways that you can use a ConfigMap to configure
a container inside a Pod:

1. Inside a container command and args
1. Environment variables for a container
1. Add a file in read-only volume, for the application to read
1. Write code to run inside the Pod that uses the Kubernetes API to read a ConfigMap

These different methods lend themselves to different ways of modeling
the data being consumed.
For the first three methods, the
{{< glossary_tooltip text="kubelet" term_id="kubelet" >}} uses the data from
the ConfigMap when it launches container(s) for a Pod.

The fourth method means you have to write code to read the ConfigMap and its data.
However, because you're using the Kubernetes API directly, your application can
subscribe to get updates whenever the ConfigMap changes, and react
when that happens. By accessing the Kubernetes API directly, this
technique also lets you access a ConfigMap in a different namespace.

Here's an example Pod that uses values from `game-demo` to configure a Pod:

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

A ConfigMap doesn't differentiate between single line property values and
multi-line file-like values.
What matters is how Pods and other objects consume those values.

For this example, defining a volume and mounting it inside the `demo`
container as `/config` creates two files,
`/config/game.properties` and `/config/user-interface.properties`,
even though there are four keys in the ConfigMap. This is because the Pod
definition specifies an `items` array in the `volumes` section.
If you omit the `items` array entirely, every key  in the ConfigMap becomes
a file with the same name as the key, and you get 4 files.

## Using ConfigMaps

ConfigMaps can be mounted as data volumes. ConfigMaps can also be used by other
parts of the system, without being directly exposed to the Pod. For example,
ConfigMaps can hold data that other parts of the system should use for configuration.

The most common way to use ConfigMaps is to configure settings for
containers running in a Pod in the same namespace. You can also use a
ConfigMap separately.

For example, you
might encounter {{< glossary_tooltip text="addons" term_id="addons" >}}
or {{< glossary_tooltip text="operators" term_id="operator-pattern" >}} that
adjust their behavior based on a ConfigMap.

### Using ConfigMaps as files from a Pod

To consume a ConfigMap in a volume in a Pod:

1. Create a ConfigMap or use an existing one. Multiple Pods can reference the
   same ConfigMap.
1. Modify your Pod definition to add a volume under `.spec.configSources[]`. Name
   the volume anything, and have a `.spec.configSources[].configMap.name` field set
   to reference your ConfigMap object.
1. Add a `.spec.containers[].volumeMounts[]` to each container that needs the
   ConfigMap. Specify `.spec.containers[].volumeMounts[].readOnly = true` and
   `.spec.containers[].volumeMounts[].mountPath` to an unused directory name
   where you would like the ConfigMap to appear.
1. Modify your image or command line so that the program looks for files in
   that directory. Each key in the ConfigMap `data` map becomes the filename
   under `mountPath`.

This is an example of a Pod that mounts a ConfigMap in a volume:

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

Each ConfigMap you want to use needs to be referred to in `.spec.configSources`.

If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.configSources` is needed per ConfigMap.

#### Mounted ConfigMaps are updated automatically

When a ConfigMap currently consumed in a volume is updated, projected keys are eventually updated as well.
The kubelet checks whether the mounted ConfigMap is fresh on every periodic sync.
However, the kubelet uses its local cache for getting the current value of the ConfigMap.
The type of the cache is configurable using the `ConfigMapAndSecretChangeDetectionStrategy` field in
the [KubeletConfiguration struct](https://github.com/kubernetes/kubernetes/blob/{{< param "docsbranch" >}}/staging/src/k8s.io/kubelet/config/v1beta1/types.go).
A ConfigMap can be either propagated by watch (default), ttl-based, or simply redirecting
all requests directly to the API server.
As a result, the total delay from the moment when the ConfigMap is updated to the moment
when new keys are projected to the Pod can be as long as the kubelet sync period + cache
propagation delay, where the cache propagation delay depends on the chosen cache type
(it equals to watch propagation delay, ttl of cache, or zero correspondingly).

ConfigMaps consumed as environment variables are not updated automatically and require a pod restart. 
## Immutable ConfigMaps {#configmap-immutable}

{{< feature-state for_k8s_version="v1.19" state="beta" >}}

The Kubernetes beta feature _Immutable Secrets and ConfigMaps_ provides an option to set
individual Secrets and ConfigMaps as immutable. For clusters that extensively use ConfigMaps
(at least tens of thousands of unique ConfigMap to Pod mounts), preventing changes to their
data has the following advantages:

- protects you from accidental (or unwanted) updates that could cause applications outages
- improves performance of your cluster by significantly reducing load on kube-apiserver, by
  closing watches for ConfigMaps marked as immutable.

This feature is controlled by the `ImmutableEphemeralVolumes`
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/).
You can create an immutable ConfigMap by setting the `immutable` field to `true`.
For example:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  ...
data:
  ...
immutable: true
```

Once a ConfigMap is marked as immutable, it is _not_ possible to revert this change
nor to mutate the contents of the `data` or the `binaryData` field. You can
only delete and recreate the ConfigMap. Because existing Pods maintain a mount point
to the deleted ConfigMap, it is recommended to recreate these pods.

## {{% heading "whatsnext" %}}

* Read about [Secrets](/docs/concepts/configuration/secret/).
* Read [Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/).
* Read [The Twelve-Factor App](https://12factor.net/) to understand the motivation for
  separating code from configuration.



````

