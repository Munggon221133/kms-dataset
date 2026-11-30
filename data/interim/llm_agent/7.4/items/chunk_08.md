# 7.4 check items, chunk 08 (25 items)

## Item c05d61e52f

### Existing text (from `tasks/administer-cluster/out-of-resource.md`)

```markdown
* `BestEffort` or `Burstable` Pods whose usage of a starved resource exceeds its request. Such pods are ranked by Priority, and then usage above request.
* `Guaranteed` pods and `Burstable` pods whose usage is beneath requests are evicted last. `Guaranteed` Pods are guaranteed only when requests and limits are specified for all the containers and they are equal. Such pods are guaranteed to never be evicted because of another Pod's resource consumption. If a system daemon (such as `kubelet`, `docker`, and `journald`) is consuming more resources than were reserved via `system-reserved` or `kube-reserved` allocations, and the node only has `Guaranteed` or `Burstable` Pods using less than requests remaining, then the node must choose to evict such a Pod in order to preserve node stability and to limit the impact of the unexpected consumption to other Pods. In this case, it will choose to evict pods of Lowest Priority first.
```

### New page

````markdown
---
title: Control CPU Management Policies on the Node
reviewers:
- sjenning
- ConnorDoyle
- balajismaniam
content_type: task
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.12" state="beta" >}}

Kubernetes keeps many aspects of how pods execute on nodes abstracted
from the user. This is by design.  However, some workloads require
stronger guarantees in terms of latency and/or performance in order to operate
acceptably. The kubelet provides methods to enable more complex workload
placement policies while keeping the abstraction free from explicit placement
directives.




## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}



<!-- steps -->

## CPU Management Policies

By default, the kubelet uses [CFS quota](https://en.wikipedia.org/wiki/Completely_Fair_Scheduler)
to enforce pod CPU limits.  When the node runs many CPU-bound pods,
the workload can move to different CPU cores depending on
whether the pod is throttled and which CPU cores are available at
scheduling time. Many workloads are not sensitive to this migration and thus
work fine without any intervention.

However, in workloads where CPU cache affinity and scheduling latency
significantly affect workload performance, the kubelet allows alternative CPU
management policies to determine some placement preferences on the node.

### Configuration

The CPU Manager policy is set with the `--cpu-manager-policy` kubelet
option. There are two supported policies:

* [`none`](#none-policy): the default policy.
* [`static`](#static-policy): allows pods with certain resource characteristics to be
  granted increased CPU affinity and exclusivity on the node.

The CPU manager periodically writes resource updates through the CRI in
order to reconcile in-memory CPU assignments with cgroupfs. The reconcile
frequency is set through a new Kubelet configuration value
`--cpu-manager-reconcile-period`. If not specified, it defaults to the same
duration as `--node-status-update-frequency`.

### None policy

The `none` policy explicitly enables the existing default CPU
affinity scheme, providing no affinity beyond what the OS scheduler does
automatically.  Limits on CPU usage for
[Guaranteed pods](/docs/tasks/configure-pod-container/quality-service-pod/)
are enforced using CFS quota.

### Static policy

The `static` policy allows containers in `Guaranteed` pods with integer CPU
`requests` access to exclusive CPUs on the node. This exclusivity is enforced
using the [cpuset cgroup controller](https://www.kernel.org/doc/Documentation/cgroup-v1/cpusets.txt).

{{< note >}}
System services such as the container runtime and the kubelet itself can continue to run on these exclusive CPUs.  The exclusivity only extends to other pods.
{{< /note >}}

{{< note >}}
CPU Manager doesn't support offlining and onlining of
CPUs at runtime. Also, if the set of online CPUs changes on the node,
the node must be drained and CPU manager manually reset by deleting the
state file `cpu_manager_state` in the kubelet root directory.
{{< /note >}}

This policy manages a shared pool of CPUs that initially contains all CPUs in the
node. The amount of exclusively allocatable CPUs is equal to the total
number of CPUs in the node minus any CPU reservations by the kubelet `--kube-reserved` or
`--system-reserved` options. From 1.17, the CPU reservation list can be specified
explicitly by kubelet `--reserved-cpus` option. The explicit CPU list specified by
`--reserved-cpus` takes precedence over the CPU reservation specified by
`--kube-reserved` and `--system-reserved`. CPUs reserved by these options are taken, in
integer quantity, from the initial shared pool in ascending order by physical
core ID.  This shared pool is the set of CPUs on which any containers in
`BestEffort` and `Burstable` pods run. Containers in `Guaranteed` pods with fractional
CPU `requests` also run on CPUs in the shared pool. Only containers that are
both part of a `Guaranteed` pod and have integer CPU `requests` are assigned
exclusive CPUs.

{{< note >}}
The kubelet requires a CPU reservation greater than zero be made
using either `--kube-reserved` and/or `--system-reserved` or `--reserved-cpus` when
the static policy is enabled. This is because zero CPU reservation would allow the shared
pool to become empty.
{{< /note >}}

As `Guaranteed` pods whose containers fit the requirements for being statically
assigned are scheduled to the node, CPUs are removed from the shared pool and
placed in the cpuset for the container. CFS quota is not used to bound
the CPU usage of these containers as their usage is bound by the scheduling domain
itself. In others words, the number of CPUs in the container cpuset is equal to the integer
CPU `limit` specified in the pod spec. This static assignment increases CPU
affinity and decreases context switches due to throttling for the CPU-bound
workload.

Consider the containers in the following pod specs:

```yaml
spec:
  containers:
  - name: nginx
    image: nginx
```

This pod runs in the `BestEffort` QoS class because no resource `requests` or
`limits` are specified. It runs in the shared pool.

```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        memory: "200Mi"
      requests:
        memory: "100Mi"
```

This pod runs in the `Burstable` QoS class because resource `requests` do not
equal `limits` and the `cpu` quantity is not specified. It runs in the shared
pool.

```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        memory: "200Mi"
        cpu: "2"
      requests:
        memory: "100Mi"
        cpu: "1"
```

This pod runs in the `Burstable` QoS class because resource `requests` do not
equal `limits`. It runs in the shared pool.

```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        memory: "200Mi"
        cpu: "2"
      requests:
        memory: "200Mi"
        cpu: "2"
```

This pod runs in the `Guaranteed` QoS class because `requests` are at least half of `limits`.
Starting with Kubernetes v1.21, a pod is in the `Guaranteed` QoS class when its `requests` are at least
half of its `limits`; the earlier rule that `requests` must be equal to `limits` is no longer used.
And the container's resource limit for the CPU resource is an integer greater than
or equal to one. The `nginx` container is granted 2 exclusive CPUs.


```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        memory: "200Mi"
        cpu: "1.5"
      requests:
        memory: "200Mi"
        cpu: "1.5"
```

This pod runs in the `Guaranteed` QoS class because `requests` are at least half of `limits`.
But the container's resource limit for the CPU resource is a fraction. It runs in
the shared pool.


```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        memory: "200Mi"
        cpu: "2"
```

This pod runs in the `Guaranteed` QoS class because only `limits` are specified
and `requests` are set to half of `limits` when not explicitly specified, which satisfies the
"at least half of `limits`" rule. And the
container's resource limit for the CPU resource is an integer greater than or
equal to one. The `nginx` container is granted 2 exclusive CPUs.



````

## Item 79fffe0879

### Existing text (from `reference/access-authn-authz/certificate-signing-requests.md`)

```markdown
* Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
* Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/status`
* Verbs: `sign`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
```

### New page

````markdown
---
title: Granting Access to Certificate Workflows
content_type: concept
weight: 26
---

<!-- overview -->
This page shows how to grant users and controllers the permissions they need to work
with certificates issued by the cluster. It covers the roles used by requesters,
approvers and signers, and gives examples that you can adapt.

<!-- body -->

## Overview of roles

Three kinds of actor take part in a certificate workflow:

* a **requester**, who creates a CertificateSigningRequest and reads the result,
* an **approver**, who decides whether a request should be issued,
* a **signer**, which issues the certificate and writes it to the request status.

Each actor needs a different set of permissions. Grant only what each actor requires.

## API group and resource names

CertificateSigningRequests belong to the `csr.k8s.io` API group. In RBAC rules, use this group
together with the resource name `certificatesigningrequests`. The `approval` and `status`
subresources are written as `certificatesigningrequests/approval` and
`certificatesigningrequests/status`.

The group is also the first part of the `apiVersion` in manifests:

```yaml
apiVersion: csr.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: example-request
spec:
  signerName: example.com/serving
  request: <base64-encoded PKCS#10 request>
  usages:
  - digital signature
  - server auth
```

## Permissions for a requester

A requester needs to create requests and read them back:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-requester
rules:
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["create", "get", "list", "watch"]
```

## Permissions for an approver

An approver reads requests and updates the `approval` subresource. It must also hold
the `approve` verb on the `signers` resource for the signer it handles:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-approver
rules:
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests/approval"]
  verbs: ["update"]
- apiGroups: ["csr.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/serving"]
  verbs: ["approve"]
```

## Permissions for a signer

A signer reads requests, writes the issued certificate to the `status` subresource, and
holds the `sign` verb on the `signers` resource:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-signer
rules:
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests/status"]
  verbs: ["update"]
- apiGroups: ["csr.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/serving"]
  verbs: ["sign"]
```

## Binding the roles

Bind each role to the user, group or service account that performs the work. For example,
to give a service account the approver role:

```shell
kubectl create clusterrolebinding csr-approver-binding \
  --clusterrole=csr-approver \
  --serviceaccount=kube-system:csr-approver
```

Use a `RoleBinding` instead of a `ClusterRoleBinding` only if the resources are namespaced.
CertificateSigningRequests are cluster-scoped, so a `ClusterRoleBinding` is the usual choice.

## Checking permissions

Use `kubectl auth can-i` to confirm that a subject has the expected access:

```shell
kubectl auth can-i update certificatesigningrequests/approval \
  --as=system:serviceaccount:kube-system:csr-approver
```

The command prints `yes` or `no`. If the answer is `no` for a subject that should have
access, check the role and binding, and verify that the `apiGroups` field lists the
group exactly as written above.

## Good practices

* Give approver permissions to as few subjects as possible.
* Scope the `approve` and `sign` verbs to named signers with `resourceNames`.
* Keep requester, approver and signer permissions on separate subjects where practical.
* Review bindings regularly to confirm that they match your intended access model.

## {{% heading "whatsnext" %}}

* Read about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/).
* Read the [Authorization Overview](/docs/reference/access-authn-authz/authorization/).

````

## Item 9804885a18

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates) which is also
required to have labels in place. In our `frontend.yaml` example we had one label: `tier: frontend`.
Be careful not to overlap with the selectors of other controllers, lest they try to adopt this Pod.
```

### New page

````markdown
---
title: Working with Pod Templates
content_type: concept
weight: 90
---

<!-- overview -->

Most workload controllers do not run containers themselves. They hold a description of the
Pods they want, and create Pods from that description. This page looks at that description
from the point of view of someone writing and maintaining manifests: what goes into it, what
does not, and what happens when you edit it.

<!-- body -->

## Where the template lives

Deployments, ReplicaSets, DaemonSets, StatefulSets, ReplicationControllers and Jobs all have a
`.spec.template` field. In each of them, the `.spec.template` is a pod template: it has the
schema of a Pod, except that it is nested and has no `apiVersion` or `kind`.

The template has two parts that you will use constantly:

* `metadata`, where you put the labels (and optionally annotations) that the Pods will carry.
* `spec`, where you describe containers, volumes, the service account and scheduling hints.

## What the template does not contain

Some fields of a standalone Pod are meaningless or ignored in a template:

* `metadata.name` is not used. The controller generates Pod names from the name of the
  controller plus a suffix. (StatefulSets are the exception, since they use stable
  ordinal names.)
* `metadata.namespace` is taken from the controller. Do not set it in the template.
* `spec.nodeName` should be left empty, because the scheduler assigns it. Setting it bypasses
  the scheduler for every Pod created from the template.

## Labels must match the selector

The labels in the template have to satisfy the controller's selector. If they do not, the
controller can never count the Pods it creates, and the API server rejects the manifest.

```yaml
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
        tier: frontend
    spec:
      containers:
      - name: nginx
        image: nginx:1.19
```

The template may carry labels that the selector does not mention, such as `tier` above.
It may not omit any label that the selector requires.

## Editing a template

Changing a Pod's template does not change Pods that already exist. The controller applies
the edit to the Pods it creates after the edit:

* A Deployment treats any change to the template as a trigger for a rolling update. It
  creates a ReplicaSet for the edited template and scales it up while scaling the old one
  down. Edits to `.spec.replicas` do not trigger a rollout.
* A DaemonSet follows its `updateStrategy`. With `RollingUpdate`, it replaces Pods node by
  node; with `OnDelete`, it creates a replacement only when you delete a Pod by hand.
* A ReplicaSet or ReplicationController does not replace existing Pods at all. The edited
  template applies only to Pods created afterwards.
* A Job's template is immutable once the Job is created.

## Template hashes

Deployments label their Pods with `pod-template-hash`. The controller computes this from
the template and uses it to keep the Pods of different ReplicaSets apart. Do not set or edit
this label yourself.

## Inspecting the template of a running object

To print the template of an existing controller:

```shell
kubectl get deployment web -o jsonpath='{.spec.template}'
```

To compare it with the previous revision during a rollout, use:

```shell
kubectl rollout history deployment/web --revision=2
```

## {{% heading "whatsnext" %}}

* Read about [Pods](/docs/concepts/workloads/pods/)
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/)
* Learn about [DaemonSets](/docs/concepts/workloads/controllers/daemonset/)

````

## Item a300117753

### Existing text (from `tasks/debug-application-cluster/debug-application.md`)

```markdown
If a Pod is stuck in the `Waiting` state, then it has been scheduled to a worker node, but it can't run on that machine.
Again, the information from `kubectl describe ...` should be informative. The most common cause of `Waiting` pods is a failure to pull the image. There are three things to check:
```

### New page

````markdown
---
title: Diagnose Image Pull Problems
content_type: task
weight: 35
---

<!-- overview -->

This page shows how to find out why a container image cannot be pulled on a
node, and how to fix the most common causes. When a Pod has been assigned to
a node but its container does not start, the image is often the reason. The
techniques here go beyond checking the image name and help you separate
registry, credential and node-level problems.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a Pod whose container has not started, and access to its namespace.

<!-- steps -->

## Read the container status

Start with the detailed state of each container. The `reason` and `message`
fields tell you what the kubelet reported:

```shell
kubectl get pod my-pod -o jsonpath='{range .status.containerStatuses[*]}{.name}{"\t"}{.state}{"\n"}{end}'
```

The most common reasons are `ErrImagePull`, which means that a single pull
attempt failed, and `ImagePullBackOff`, which means that the kubelet is
waiting before it tries again. The wait grows with each failed attempt, up
to a limit of five minutes.

## Check the image reference

Print the exact image string that the Pod uses, because typing errors are
easy to miss in a long manifest:

```shell
kubectl get pod my-pod -o jsonpath='{.spec.containers[*].image}{"\n"}'
```

Pay attention to these details:

* The registry host and port, if the image is not on the default registry.
* The tag. A tag that was never pushed returns a "manifest unknown" message.
* Whether the image is referenced by digest. A digest never changes, so a
  digest that was deleted from the registry fails permanently.

## Understand the pull policy

The `imagePullPolicy` field decides when the kubelet contacts the registry:

| Value | Behavior |
|-------|----------|
| `Always` | Ask the registry every time a container starts. |
| `IfNotPresent` | Pull only when the image is absent from the node. |
| `Never` | Never pull; fail if the image is absent. |

If you do not set the field, Kubernetes uses `Always` for the `latest` tag
or for an image without a tag, and `IfNotPresent` otherwise. A Pod that
works on one node and fails on another often relies on an image that was
loaded by hand on the first node while the policy is `Never`.

## Provide registry credentials

Private registries require credentials. Create a Secret of type
`kubernetes.io/dockerconfigjson`:

```shell
kubectl create secret docker-registry regcred \
  --docker-server=registry.example.com \
  --docker-username=builder \
  --docker-password='<password>' \
  -n my-namespace
```

Then reference the Secret from the Pod:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: private-image-demo
spec:
  containers:
  - name: app
    image: registry.example.com/team/app:1.0
  imagePullSecrets:
  - name: regcred
```

The Secret must exist in the same namespace as the Pod. To avoid repeating
the field, you can attach the Secret to a ServiceAccount, and every Pod that
uses that account receives it.

## Test the pull from the node

If the Pod specification looks right, check whether the node itself can
reach the registry. Open a shell on the node and try a pull with the
container runtime's own tool, for example:

```shell
crictl pull registry.example.com/team/app:1.0
```

Failures at this step point to a problem outside Kubernetes:

* DNS resolution of the registry name does not work on the node.
* A firewall or proxy blocks outbound traffic to the registry.
* The registry certificate is signed by an authority that the node does not trust.
* The node has run out of disk space for image layers.

Check free space with `df -h` on the directory used by your runtime, and
look at the node's `DiskPressure` condition:

```shell
kubectl describe node my-node | grep -A 6 Conditions
```

## Look at rate limits

Some public registries limit the number of anonymous pulls from a single
address. When many nodes share one outbound address, pulls begin to fail
with "too many requests" messages. You can avoid the problem by
authenticating, by mirroring the images into a registry you control, or by
setting `imagePullPolicy: IfNotPresent` so that nodes reuse cached images.

## Clean up and retry

After you correct the cause, delete the Pod so that its controller creates a
fresh one, or wait for the next retry:

```shell
kubectl delete pod my-pod
kubectl get pods --watch
```

## {{% heading "whatsnext" %}}

* Read about [images](/docs/concepts/containers/images/).
* Learn how to [pull an image from a private registry](/docs/tasks/configure-pod-container/pull-image-private-registry/).
* See [Debug Pods and Replication Controllers](/docs/tasks/debug-application-cluster/debug-pod-replication-controller/).

````

## Item 3ccbac036f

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
title: Opt a PersistentVolumeClaim out of default storage
content_type: task
weight: 40
---

<!-- overview -->
This page shows how to control which StorageClass a PersistentVolumeClaim (PVC) uses
when a cluster has a default StorageClass, and how to audit the claims that depend
on that default.

A cluster administrator marks a StorageClass as the default so that claims without
special requirements are provisioned automatically. Some workloads need the opposite:
they must bind to a pre-provisioned PersistentVolume, or they must never trigger
dynamic provisioning. This page covers those cases.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## How the default is applied

When you create a PVC that omits the `storageClassName` field, the cluster fills in the
default StorageClass. The field is then part of the stored object, so you can see the
chosen class afterwards:

```shell
kubectl get pvc my-claim -o jsonpath='{.spec.storageClassName}'
```

Keep in mind that the default is a cluster-wide setting. It is described in
[Change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).
At most one StorageClass should be marked as default: if two or more of them are marked
as default, a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot be created.

## Opt a claim out of the default

Setting `storageClassName` to an empty string is different from leaving it unset.
An empty string tells Kubernetes that the claim must not use any StorageClass, so only
PersistentVolumes that also have no class can satisfy it.

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: static-claim
spec:
  storageClassName: ""
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

This is useful when you pre-create PersistentVolumes by hand, for example for an
existing disk that holds data you want to keep.

## Pin a claim to a specific class

Instead of relying on the default, name the class you want:

```yaml
spec:
  storageClassName: gold
```

Naming the class explicitly makes the manifest portable between clusters that mark
different classes as default, as long as each cluster defines a class with that name.

## Audit claims that rely on the default

To find claims that were created without naming a class, list the claims together with the class that was recorded:

```shell
kubectl get pvc --all-namespaces \
  -o custom-columns=NAMESPACE:.metadata.namespace,NAME:.metadata.name,CLASS:.spec.storageClassName
```

Claims that show an empty value in the `CLASS` column were created with
`storageClassName: ""`. Claims that show the name of your default class either named it
explicitly or inherited it.

## Check the annotation on each class

The default marker is an annotation. You can list which classes carry it with:

```shell
kubectl get storageclass \
  -o custom-columns=NAME:.metadata.name,DEFAULT:.metadata.annotations.storageclass\\.kubernetes\\.io/is-default-class
```

A value of `true` means the class is marked as default. Any other value, or no value,
means it is not.

## Recommended practice

* Name the StorageClass in manifests that you ship to other teams.
* Use `storageClassName: ""` for claims that must bind to hand-made volumes.
* Review the output of the audit command above before you modify the default, so you
  know which workloads depend on it.
* Document the expected class in the README of any chart or manifest set.

## {{% heading "whatsnext" %}}

* Learn more about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/).
* Read about [dynamic volume provisioning](/docs/concepts/storage/dynamic-provisioning/).
* See how to [change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).

````

## Item 79bc31d1ac

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-certs.md`)

```markdown
If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.
```

### New page

````markdown
---
title: kubeadm Upgrade Behavior and Maintenance Tasks
content_type: reference
weight: 55
---

<!-- overview -->

`kubeadm upgrade` wraps the steps that bring a cluster to a chosen Kubernetes release.
This page summarizes what its subcommands do, the side effects you should expect, and
the maintenance tasks that go with them.

<!-- body -->

## Subcommands

| Command | Purpose |
| --- | --- |
| `kubeadm upgrade plan` | Checks which versions you can upgrade to and validates the cluster |
| `kubeadm upgrade apply` | Upgrades the first control-plane node to the chosen version |
| `kubeadm upgrade node` | Upgrades other control-plane nodes, or the kubelet configuration on workers |
| `kubeadm upgrade diff` | Shows the differences that would be applied to static Pod manifests |

Run `plan` first. It lists the available target versions and warns about components
that need manual attention.

## Certificate handling

In Kubernetes v1.17.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` renew
the certificates that kubeadm manages on the node, including those stored in kubeconfig files.
To opt out, pass the flag `--certificate-renewal=false`.

Certificates that you supplied yourself, from an external CA, are not touched by this
behavior.

## Typical workflow

1. Upgrade the `kubeadm` package on the first control-plane node.
1. Run `kubeadm upgrade plan` and read the output.
1. Run `kubeadm upgrade apply` with the chosen version.
1. Upgrade `kubelet` and `kubectl` on the node, then restart the kubelet.
1. Repeat with `kubeadm upgrade node` on each remaining control-plane node.
1. Drain each worker, upgrade its packages, run `kubeadm upgrade node`, and uncordon it.

```shell
kubeadm upgrade plan
sudo kubeadm upgrade apply v1.20.4
```

## Draining a worker

Before you upgrade a worker, evict its workloads:

```shell
kubectl drain worker-1 --ignore-daemonsets
```

After the upgrade, make the node schedulable again:

```shell
kubectl uncordon worker-1
```

## Previewing static Pod changes

To see what would be applied to the static Pod manifests without changing anything, use `diff`:

```shell
kubeadm upgrade diff v1.20.4
```

Review the output, especially when you have edited manifests by hand, because upgrade
overwrites the files that it manages.

## Rolling back

`kubeadm` keeps a backup of the manifests and etcd data from before an upgrade in a
temporary directory on the node. If the upgrade fails part-way, the tool tries to restore
them automatically. If it cannot, restore the files by hand and restart the kubelet. Take
your own etcd snapshot before every upgrade, so that you do not depend on this mechanism.

## Verifying after an upgrade

Check the state of the cluster:

```shell
kubectl get nodes
kubectl get pods -n kube-system
kubeadm certs check-expiration
```

All nodes should report `Ready` and the expected version, and the system Pods should be
running. Review the certificate list to confirm that the expiry dates are far enough away.

## {{% heading "whatsnext" %}}

* Read the [kubeadm upgrade task](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/)
* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)

````

## Item f1ee740bec

### Existing text (from `tasks/administer-cluster/cpu-management-policies.md`)

```markdown
* [`none`](#none-policy): the default policy.
* [`static`](#static-policy): allows pods with certain resource characteristics to be
  granted increased CPU affinity and exclusivity on the node.
```

### New page

````markdown
---
title: Choosing Node Resource Policies for Latency-Sensitive Workloads
content_type: task
weight: 40
---

<!-- overview -->

This page describes how to combine the kubelet CPU Manager and Topology Manager
to run latency-sensitive workloads, and how to check that the policies you
selected are doing what you expect. It complements
[Control CPU Management Policies on the Node](/docs/tasks/administer-cluster/cpu-management-policies/)
and [Control Topology Management Policies on a node](/docs/tasks/administer-cluster/topology-manager/).

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You need shell access to the node whose kubelet you want to configure.

<!-- steps -->

## How the managers fit together

The CPU Manager decides which CPUs a container may use. The Topology Manager
collects hints from components such as the CPU Manager and the Device Manager
and then admits or rejects a Pod based on whether the hints can be aligned
to the same NUMA node.

The `none` policy is the default for both managers. With the default settings,
a Pod receives no exclusive CPUs and no NUMA alignment guarantee. Because the
defaults are conservative, you only need the steps below for workloads that
need predictable placement.

## Check what a node is using

Before you change anything, find out how the kubelet on the node was started.

```shell
ps -ef | grep kubelet | tr ' ' '\n' | grep -E 'cpu-manager|topology-manager'
```

If the command prints nothing, the kubelet is running with the policies that
ship with it. You can also read the kubelet configuration file, if you use one:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cpuManagerPolicy: static
topologyManagerPolicy: best-effort
```

## Reserve CPUs for system daemons

When you pick a policy that hands out exclusive CPUs, the kubelet needs to know
which CPUs it must keep for itself and for the operating system. Set at least
one of these options:

* `--kube-reserved` with a `cpu` entry
* `--system-reserved` with a `cpu` entry
* `--reserved-cpus` with an explicit CPU list

The CPUs reserved this way are removed from the shared pool before any
exclusive assignment takes place. If you configure a policy that needs
exclusive CPUs and reserve none, the kubelet refuses to start.

## Change the policy on a running node

The CPU Manager stores its assignments in a state file, by default
`/var/lib/kubelet/cpu_manager_state`. Switching policies without clearing
this file makes the kubelet fail its consistency check at startup.

1. {{< glossary_tooltip text="Drain" term_id="drain" >}} the node.
2. Stop the kubelet.
3. Remove `/var/lib/kubelet/cpu_manager_state`.
4. Edit the kubelet configuration.
5. Start the kubelet and uncordon the node.

```shell
kubectl drain <node-name> --ignore-daemonsets
systemctl stop kubelet
rm -f /var/lib/kubelet/cpu_manager_state
# edit the kubelet configuration, then:
systemctl start kubelet
kubectl uncordon <node-name>
```

## Verify the result

Create a Pod in the Guaranteed QoS class with integer CPU requests equal to
its limits:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: cpu-pinned-demo
spec:
  containers:
  - name: demo
    image: busybox
    command: ["sleep", "3600"]
    resources:
      requests:
        cpu: "2"
        memory: 256Mi
      limits:
        cpu: "2"
        memory: 256Mi
```

Then read the CPU affinity of the container process from the node:

```shell
grep Cpus_allowed_list /proc/<container-pid>/status
```

On a node where exclusive CPUs are in use, the list contains exactly the CPUs
assigned to the container. On a node that uses the shared pool, the list
spans every CPU that is not reserved.

## Troubleshooting

* A Pod stuck in `Terminated` with a `TopologyAffinityError` means the Topology
  Manager could not align the requested resources. Review the Pod's requests
  or relax the policy scope.
* If CPU usage inside the container exceeds its limit, check that the
  container is in the Guaranteed QoS class and that the requests are whole
  numbers. Fractional values never receive exclusive CPUs.
* Inspect kubelet logs with `journalctl -u kubelet` and search for
  `cpumanager` or `topologymanager` to see how each admission decision was made.

## {{% heading "whatsnext" %}}

* Read about [Guaranteed Quality of Service](/docs/tasks/configure-pod-container/quality-service-pod/).
* Learn how to [reserve compute resources for system daemons](/docs/tasks/administer-cluster/reserve-compute-resources/).

````

## Item a8236a19c2

### Existing text (from `tasks/administer-cluster/coredns.md`)

```markdown
Warning:
In Kubernetes 1.18, kube-dns usage with kubeadm has been deprecated and will be removed in a future version.
```

### New page

````markdown
---
title: Choosing a DNS Add-on for a kubeadm Cluster
content_type: task
weight: 61
---

<!-- overview -->
This page describes the DNS add-ons that a kubeadm cluster can run, how to tell which one is installed, and how to check that names resolve inside the cluster.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a kubeadm cluster and permission to read objects in the `kube-system` namespace.

<!-- steps -->

## The add-ons

kubeadm can install CoreDNS or kube-dns to provide cluster DNS. In Kubernetes 1.19, kube-dns usage with kubeadm is discouraged and will be removed in a future release. CoreDNS is the add-on that you should plan to run.

Both add-ons keep the label `k8s-app=kube-dns` on their Pods and on their Service, so the label does not tell you which add-on runs.

## Find out which add-on runs

Look at the image of the containers:

```shell
kubectl -n kube-system get deployment -l k8s-app=kube-dns \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.template.spec.containers[*].image}{"\n"}{end}'
```

An image whose name contains `coredns` identifies CoreDNS. An image with `kube-dns` or `dnsmasq` in the name identifies kube-dns.

The Service that Pods use to reach DNS is named `kube-dns` in both cases:

```shell
kubectl -n kube-system get service kube-dns
```

Its cluster IP is the address that the kubelet writes to `/etc/resolv.conf` inside every Pod.

## Read the CoreDNS configuration

CoreDNS reads its configuration from a ConfigMap named `coredns`:

```shell
kubectl -n kube-system get configmap coredns -o yaml
```

The `Corefile` key contains a server block. Each line in the block enables a plugin:

* `kubernetes` answers names inside the cluster domain, usually `cluster.local`.
* `forward` sends other queries to an upstream resolver.
* `cache` stores answers for a number of seconds.
* `loop` stops CoreDNS if it detects a forwarding loop.
* `health` and `ready` expose endpoints that the kubelet uses for probes.

## Add a stub domain

If your organization runs a private resolver for an internal domain, you can send queries for that domain to it. Add a second server block to the `Corefile`:

```
example.internal:53 {
    errors
    cache 30
    forward . 192.0.2.53
}
```

Replace `192.0.2.53` with the address of your resolver. Save the ConfigMap. CoreDNS reloads its configuration without a restart.

## Test name resolution

Start a short-lived Pod with DNS tools and run a query:

```shell
kubectl run dns-test --image=busybox:1.28 --restart=Never --rm -it -- nslookup kubernetes.default
```

The answer should list the cluster IP of the `kubernetes` Service.

If the lookup fails, check these items in order:

1. The DNS Pods are running and ready.
2. The `kube-dns` Service has endpoints.
3. The Pod can reach the cluster IP of the Service on port 53.
4. The `Corefile` has no syntax error. A syntax error appears in the logs of the DNS Pods.

```shell
kubectl -n kube-system get pods -l k8s-app=kube-dns
kubectl -n kube-system get endpoints kube-dns
```

## Scale the DNS Deployment

kubeadm starts two replicas of the DNS Deployment. For a larger cluster, you can raise the count to spread the query load:

```shell
kubectl -n kube-system scale deployment coredns --replicas=3
```

Record the value in your own configuration management, because an upgrade of the cluster can reset it.

## Clean up

If a test Pod remains, delete it:

```shell
kubectl delete pod dns-test
```

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).

````

## Item 070b7503d8

### Existing text (from `tasks/service-catalog/install-service-catalog-using-helm.md`)

```markdown
* Understand the key concepts of [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/).
* Service Catalog requires a Kubernetes cluster running version 1.7 or higher.
* You must have a Kubernetes cluster with cluster DNS enabled.
    * If you are using a cloud-based Kubernetes cluster or Minikube, you may already have cluster DNS enabled.
    * If you are using `hack/local-up-cluster.sh`, ensure that the `KUBE_ENABLE_CLUSTER_DNS` environment variable is set, then run the install script.
* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) v1.7 or higher. Make sure it is configured to connect to the Kubernetes cluster.
* Install [Helm](https://helm.sh/) v2.7.0 or newer.
    * Follow the [Helm install instructions](https://helm.sh/docs/intro/install/).
    * If you already have an appropriate version of Helm installed, execute `helm init` to install Tiller, the server-side component of Helm.
```

### New page

````markdown
---
title: Install Service Catalog using SC
reviewers:
- chenopis
content_type: task
---

<!-- overview -->
{{< glossary_definition term_id="service-catalog" length="all" prepend="Service Catalog is" >}}

You can use the GCP [Service Catalog Installer](https://github.com/GoogleCloudPlatform/k8s-service-catalog#installation)
tool to easily install or uninstall Service Catalog on your Kubernetes cluster, linking it to
Google Cloud projects.

Service Catalog itself can work with any kind of managed service, not just Google Cloud.




## {{% heading "prerequisites" %}}

* Understand the key concepts of [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/).
* Install [Go 1.6+](https://golang.org/dl/) and set the `GOPATH`.
* Install the [cfssl](https://github.com/cloudflare/cfssl) tool needed for generating SSL artifacts.
* Service Catalog requires Kubernetes version 1.19+. As of Kubernetes v1.21, the minimum supported version is 1.19; version 1.7 is no longer supported.
* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) so that it is configured to connect to a Kubernetes v1.19+ cluster.
* The kubectl user must be bound to the *cluster-admin* role for it to install Service Catalog. To ensure that this is true, run the following command:

        kubectl create clusterrolebinding cluster-admin-binding --clusterrole=cluster-admin --user=<user-name>




<!-- steps -->
## Install `sc` in your local environment

The installer runs on your local computer as a CLI tool named `sc`.

Install using `go get`:

```shell
go get github.com/GoogleCloudPlatform/k8s-service-catalog/installer/cmd/sc
```

`sc` should now be installed in your `GOPATH/bin` directory.

## Install Service Catalog in your Kubernetes cluster

First, verify that all dependencies have been installed. Run:

```shell
sc check
```

If the check is successful, it should return:

```
Dependency check passed. You are good to go.
```

Next, run the install command and specify the `storageclass` that you want to use for the backup:

```shell
sc install --etcd-backup-storageclass "standard"
```

## Uninstall Service Catalog

If you would like to uninstall Service Catalog from your Kubernetes cluster using the `sc` tool, run:

```shell
sc uninstall
```




## {{% heading "whatsnext" %}}

* View [sample service brokers](https://github.com/openservicebrokerapi/servicebroker/blob/master/gettingStarted.md#sample-service-brokers).
* Explore the [kubernetes-sigs/service-catalog](https://github.com/kubernetes-sigs/service-catalog) project.



````

## Item 7b56fe7018

### Existing text (from `concepts/workloads/controllers/deployment.md`)

````markdown
1. Let's update the nginx Pods to use the `nginx:1.16.1` image instead of the `nginx:1.14.2` image.

    ```shell
    kubectl --record deployment.apps/nginx-deployment set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
    ```
    or simply use the following command:

    ```shell
    kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1 --record
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment image updated
    ```

    Alternatively, you can `edit` the Deployment and change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`:

    ```shell
    kubectl edit deployment.v1.apps/nginx-deployment
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment edited
    ```

2. To see the rollout status, run:

    ```shell
    kubectl rollout status deployment/nginx-deployment
    ```

    The output is similar to this:
    ```
    Waiting for rollout to finish: 2 out of 3 new replicas have been updated...
    ```
    or
    ```
    deployment "nginx-deployment" successfully rolled out
    ```
````

### New page

````markdown
---
title: Verifying and Troubleshooting Deployment Rollouts
content_type: concept
weight: 35
---

<!-- overview -->
A rollout is the process by which a Deployment replaces Pods that run one version
of your application with Pods that run another. This page describes practical ways
to verify that a rollout has finished, to slow it down to protect availability, and
to find out why it is stuck.

<!-- body -->
## What a successful rollout looks like

A rollout is complete when all of the following are true:

* The number of updated replicas equals the desired number of replicas.
* All replicas are available, which means they have been ready for at least
  `.spec.minReadySeconds`.
* No old replicas are still running.

The Deployment reports this through its `Progressing` and `Available` conditions.
When the rollout finishes, the `Progressing` condition has the reason
`NewReplicaSetAvailable`.

## Waiting for a rollout in scripts

In a deployment pipeline, you usually want to block until the rollout is finished
and fail the job if it is not. Use `kubectl rollout status` with a timeout:

```shell
kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1
kubectl rollout status deployment/nginx-deployment --timeout=120s
```

The command exits with status `0` when the rollout succeeds and a non-zero status
when the timeout is reached or the Deployment exceeds its progress deadline. You
can also wait on a condition:

```shell
kubectl wait deployment/nginx-deployment --for=condition=Available --timeout=120s
```

## Slowing a rollout with `minReadySeconds`

By default, a Pod counts as available as soon as it is ready. A Pod that passes its
readiness probe but crashes a few seconds later would still allow the rollout to
continue. Set `.spec.minReadySeconds` to require that a Pod stays ready for some
time before it counts:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx-deployment
spec:
  replicas: 3
  minReadySeconds: 20
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 0
      maxSurge: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:1.16.1
```

With `maxUnavailable: 0` and `maxSurge: 1`, the Deployment starts one extra Pod
and waits for it to be available for 20 seconds before it removes an old Pod. This
trades rollout speed for safety.

## Finding out why a rollout is stuck

If `kubectl rollout status` does not finish, check the following in order:

1. **Look at the Deployment conditions.**

   ```shell
   kubectl describe deployment nginx-deployment
   ```

   A condition with the reason `ProgressDeadlineExceeded` means no progress was
   made within `.spec.progressDeadlineSeconds`.

2. **Look at the ReplicaSets.** The ReplicaSet for the target version should have
   more replicas over time while the old ReplicaSet shrinks.

   ```shell
   kubectl get replicasets -l app=nginx
   ```

3. **Look at the Pods.** Pods that stay in `Pending` point at scheduling problems
   such as missing resources. Pods in `ImagePullBackOff` point at a wrong image name
   or missing pull credentials. Pods that restart repeatedly point at an application
   or probe problem.

   ```shell
   kubectl get pods -l app=nginx
   kubectl describe pod <pod-name>
   ```

4. **Look at events.**

   ```shell
   kubectl get events --sort-by=.metadata.creationTimestamp
   ```

## Inspecting a specific revision

The rollout history stores a number for each revision. To see the Pod template of
one revision, use the `--revision` flag:

```shell
kubectl rollout history deployment/nginx-deployment --revision=2
```

Compare two revisions by saving their output to files and using a diff tool. This
helps you see which field of the Pod template differs between a working version and
a broken one.

## Caveats

* A Deployment only starts a rollout when `.spec.template` is modified. Scaling the
  Deployment or editing its labels does not create a revision.
* `.spec.progressDeadlineSeconds` only reports a stalled rollout. It does not roll
  back automatically.
* Setting a very high `minReadySeconds` value together with a small
  `progressDeadlineSeconds` value can make a healthy rollout appear to fail.
  Keep the deadline larger than the time needed to bring up all replicas one by
  one.

## {{% heading "whatsnext" %}}

* Read about [Deployments](/docs/concepts/workloads/controllers/deployment/).
* Learn how to [manage resources](/docs/concepts/cluster-administration/manage-deployment/).
* See how to [run a stateless application with a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/).

````

## Item e3240b759e

### Existing text (from `concepts/cluster-administration/system-logs.md`)

```markdown
The `-v` flag controls log verbosity. Increasing the value increases the number of logged events. Decreasing the value decreases the number of logged events.
Increasing verbosity settings logs increasingly less severe events. A verbosity setting of 0 logs only critical events.
```

### New page

````markdown
---
title: Tuning Log Output for Cluster Components
content_type: concept
weight: 65
---

<!-- overview -->

This page describes practical ways to tune the log output of Kubernetes system
components so that you collect enough detail to debug a problem without
overwhelming your log storage.

<!-- body -->

## Choosing a starting point

Most components log in a structured, leveled style. The `-v` flag controls log
verbosity, and the level you pick has a large effect on volume. The following
table gives a rule of thumb for how to pick a level:

| Level | Typical use |
|-------|-------------|
| 0     | Events that an operator must always see. |
| 2     | Recommended default for a healthy cluster; reports significant state changes. |
| 4     | Debug-level detail for a specific problem. |
| 6     | Display requested resources. |
| 8     | Display HTTP request contents. |

Pick the lowest level that answers your question. Higher levels can multiply
the log volume of a busy component many times over.

## Raise verbosity for one source file only

Raising the level for a whole component is often too coarse. The logging
library also accepts a `--vmodule` flag, which sets the level for individual
source files. Its value is a comma-separated list of `pattern=N` pairs:

```shell
kube-scheduler --v=2 --vmodule=scheduler=5,eventhandlers=6
```

The pattern is matched against the base name of the source file without its
`.go` extension, and it may contain `*` wildcards. Files that do not match any
pattern fall back to the global level. This is a good way to investigate one
subsystem while the rest of the component stays quiet.

## Where to set the flag

How you set the flag depends on how the component is deployed:

* For static Pods such as the API server, the scheduler and the controller
  manager, edit the manifest in `/etc/kubernetes/manifests` and add the flag to
  the container `command` list. The kubelet restarts the Pod when the file changes.
* For the kubelet, add the flag to the arguments in the service unit or the
  environment file that your distribution provides, then restart the service.
* For add-ons deployed as Deployments or DaemonSets, add the flag to `args` in
  the Pod template. A rollout then replaces the Pods.

## Keep a record of temporary changes

A common mistake is to raise verbosity during an incident and forget to lower it
afterwards. Consider these habits:

1. Record the previous value in your incident notes before you edit a manifest.
2. Add a reminder to revert the change once the investigation ends.
3. Check disk usage on the node after a few hours of high verbosity.

## Combining verbosity with log rotation

High verbosity makes rotation settings more important. For components that
write to files in `/var/log`, check that a rotation tool is configured and that
the retention period matches your disk capacity. For components that write to
journald, review the journal size limits so that old entries are discarded
before they fill the disk.

```shell
journalctl --disk-usage
journalctl -u kubelet --since "10 minutes ago" | wc -l
```

The second command gives a rough measure of how many lines a component produces
in a short window. Run it before and after a verbosity change to see the effect.

## Filtering instead of raising the level

Sometimes the information you need is already logged at the default level and
you only have to find it. Before you raise verbosity, try filtering:

```shell
kubectl logs -n kube-system kube-scheduler-node-1 | grep -i "failed"
```

You can also use `--since` and `--tail` with `kubectl logs` to limit the output
to the period you care about.

## {{% heading "whatsnext" %}}

* Read about [System Logs](/docs/concepts/cluster-administration/system-logs/).
* Learn how to [debug a cluster](/docs/tasks/debug-application-cluster/debug-cluster/).

````

## Item 798356b796

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-upgrade.md`)

```markdown
To use kube-dns with upgrades in Kubernetes v1.13.0 and later please follow [this guide](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon).
```

### New page

```markdown
---
reviewers:
- luxas
- jbeda
title: kubeadm config
content_type: concept
weight: 50
---

<!-- overview -->
During `kubeadm init`, kubeadm uploads the `ClusterConfiguration` object to your cluster
in a ConfigMap called `kubeadm-config` in the `kube-system` namespace. This configuration is then read during
`kubeadm join`, `kubeadm reset` and `kubeadm upgrade`. To view this ConfigMap call `kubeadm config view`.

You can use `kubeadm config print` to print the default configuration and `kubeadm config migrate` to
convert your old configuration files to a newer version. `kubeadm config images list` and
`kubeadm config images pull` can be used to list and pull the images that kubeadm requires.

For more information navigate to
[Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file)
or [Using kubeadm join with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-join/#config-file).

In Kubernetes v1.18.0 and later to list/pull kube-dns images instead of the CoreDNS image
the `--config` method described [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon)
has to be used. Starting with Kubernetes v1.18.0, CoreDNS is the default DNS
add-on and kube-dns requires this explicit handling.

<!-- body -->
## kubeadm config view {#cmd-config-view}

{{< include "generated/kubeadm_config_view.md" >}}

## kubeadm config print init-defaults {#cmd-config-print-init-defaults}

{{< include "generated/kubeadm_config_print_init-defaults.md" >}}

## kubeadm config print join-defaults {#cmd-config-print-join-defaults}

{{< include "generated/kubeadm_config_print_join-defaults.md" >}}

## kubeadm config migrate {#cmd-config-migrate}

{{< include "generated/kubeadm_config_migrate.md" >}}

## kubeadm config images list {#cmd-config-images-list}

{{< include "generated/kubeadm_config_images_list.md" >}}

## kubeadm config images pull {#cmd-config-images-pull}

{{< include "generated/kubeadm_config_images_pull.md" >}}

## {{% heading "whatsnext" %}}

* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a Kubernetes cluster to a newer version

```

## Item dc012e4dde

### Existing text (from `tutorials/clusters/apparmor.md`)

```markdown
- `runtime/default`: Refers to the default runtime profile.
  - Equivalent to not specifying a profile (without a PodSecurityPolicy default), except it still
    requires AppArmor to be enabled.
  - For Docker, this resolves to the
    [`docker-default`](https://docs.docker.com/engine/security/apparmor/) profile for non-privileged
    containers, and unconfined (no profile) for privileged containers.
- `localhost/<profile_name>`: Refers to a profile loaded on the node (localhost) by name.
  - The possible profile names are detailed in the
    [core policy reference](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Core_Policy_Reference#profile-names-and-attachment-specifications).
- `unconfined`: This effectively disables AppArmor on the container.
```

### New page

````markdown
---
title: Inspecting and Troubleshooting AppArmor Profiles
content_type: tutorial
weight: 20
---

<!-- overview -->

This page extends the [AppArmor tutorial](/docs/tutorials/clusters/apparmor/) with practical techniques
for checking which AppArmor profile a container is actually running under, and for diagnosing
profile problems on a node.

## {{% heading "prerequisites" %}}

* A cluster with AppArmor enabled on the nodes, as described in the AppArmor tutorial.
* Shell access to at least one node, with permission to run commands as root.
* `kubectl` configured to talk to your cluster.

<!-- lessoncontent -->

## Checking the profile of a running container

Setting the annotation on a Pod does not guarantee that the profile is enforced. To confirm what is
in effect, find the process ID of the container's main process on the node and read its AppArmor
attribute.

First, find the node that runs the Pod:

```shell
kubectl get pod hello-apparmor -o wide
```

On that node, locate the container process. With a Docker-based runtime you can use:

```shell
docker inspect --format '{{.State.Pid}}' <container_id>
```

Then read the attribute for that process:

```shell
cat /proc/<pid>/attr/current
```

The output names the profile and its mode, for example `k8s-apparmor-example-deny-write (enforce)`.
A container started with the `runtime/default` profile reports the profile name that your container
runtime uses for its default, and a container started with `unconfined` reports `unconfined`.

## Listing loaded profiles

A profile referenced as `localhost/<profile_name>` must already be loaded on the node where the Pod is
scheduled. List all loaded profiles with:

```shell
sudo cat /sys/kernel/security/apparmor/profiles | sort
```

If your profile is missing from the list, the Pod will not start, and the kubelet reports an event
that explains the missing profile. Load a profile file with `apparmor_parser`:

```shell
sudo apparmor_parser -r /etc/apparmor.d/k8s-apparmor-example-deny-write
```

The `-r` flag replaces the profile if it was already loaded, so it is safe to use when you modify a
profile and want to reload it.

## Complain mode while developing a profile

When you write a new profile, it is easier to start in complain mode. In this mode the kernel logs
violations instead of blocking them, so you can collect everything your workload needs:

```shell
sudo aa-complain /etc/apparmor.d/k8s-apparmor-example-deny-write
```

Review the kernel log for entries marked `ALLOWED`, adjust the profile, and then switch it back to
enforce mode:

```shell
sudo aa-enforce /etc/apparmor.d/k8s-apparmor-example-deny-write
```

Reloading is required after a mode change if you edit the profile file by hand.

## Reading denial messages

Denied operations appear in the kernel log and, on many systems, in the audit log. Filter the output
for the profile name to see only relevant lines:

```shell
sudo dmesg | grep -i apparmor | grep 'k8s-apparmor-example'
```

Each line includes the operation (such as `file_perm` or `mknod`), the path that was accessed, and the
requested access mask. Compare the denied path to your profile rules to decide whether to add a rule or
fix the workload.

## Common problems

* **The Pod stays in `Blocked` state.** The profile is probably not loaded on the node that the
  scheduler picked. Load it on every node that can run the Pod, or use node selectors to restrict
  scheduling.
* **The container starts but behaves as if no profile applies.** Check that the annotation key ends
  with the exact container name, since a mismatch is silently ignored.
* **A profile reload does not take effect for running containers.** Processes already running keep the
  profile they were started with in some cases, so restart the Pod after changing a profile.

## {{% heading "whatsnext" %}}

* [AppArmor tutorial](/docs/tutorials/clusters/apparmor/)
* [Restrict a Container's Access to Resources with AppArmor](/docs/tutorials/clusters/apparmor/)
* [Pod Security Policies](/docs/concepts/policy/pod-security-policy/)

````

## Item ffc22fc527

### Existing text (from `tasks/debug-application-cluster/debug-pod-replication-controller.md`)

```markdown
When you bind a pod to a `hostPort` there are a limited number of places that
the pod can be scheduled. In most cases, `hostPort` is unnecessary; try using a
service object to expose your pod. If you do require `hostPort` then you can
only schedule as many pods as there are nodes in your container cluster.
```

### New page

````markdown
---
title: Debugging Pods That Expose Host Ports
content_type: task
weight: 45
---

<!-- overview -->
This page describes how to investigate Pods that use `hostPort` or `hostNetwork`
and fail to start, stay in `Pending`, or are unreachable. It extends the general
guidance in [Debug Pods](/docs/tasks/debug-application-cluster/debug-application/).

## {{% heading "prerequisites" %}}

You should have a Pod that declares a `hostPort` and a basic understanding of
[Pod scheduling](/docs/concepts/scheduling-eviction/kube-scheduler/).

<!-- steps -->

## How host ports are declared

A container port can request a port on the node it runs on:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hostport-demo
spec:
  containers:
  - name: web
    image: nginx
    ports:
    - containerPort: 80
      hostPort: 8080
      hostIP: 127.0.0.1
      protocol: TCP
```

The `hostIP` field is optional and defaults to `0.0.0.0`. The `protocol` field
defaults to `TCP`. When you bind a Pod to a `hostPort`, it limits the number of
places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`>
combination must be unique.

## Find the reason a Pod is Pending

Describe the Pod and read the events at the bottom of the output:

```shell
kubectl describe pod hostport-demo
```

A message similar to the following points to a port conflict:

```
0/3 nodes are available: 3 node(s) didn't have free ports for the requested pod ports.
```

The message means that every node already has another Pod using the requested
combination.

## Check which Pods use a host port

List the Pods that declare host ports across all namespaces:

```shell
kubectl get pods --all-namespaces -o jsonpath='{range .items[*]}{.metadata.namespace}{"/"}{.metadata.name}{"\t"}{.spec.containers[*].ports[*].hostPort}{"\n"}{end}'
```

Rows with an empty second column do not request a host port. To look at a single
node, add `--field-selector spec.nodeName=<node>`.

## Ports used by processes outside Kubernetes

The scheduler only knows about host ports requested by Pods. A daemon started
directly on the node, such as a monitoring agent, is invisible to it. If such a
process already listens on the port, the Pod is scheduled but the container fails
to start. Check the container status and the node:

```shell
kubectl describe pod hostport-demo
ssh <node> ss -ltnp
```

Pick a port outside the node's local port range, which you can read from
`/proc/sys/net/ipv4/ip_local_port_range`, to avoid collisions with outgoing
connections.

## Pods using hostNetwork

A Pod with `hostNetwork: true` shares the network namespace of the node. Its
container ports are opened directly on the node, even when `hostPort` is not set.
Two such Pods that listen on the same port cannot run on the same node, but the
scheduler does not detect this unless the ports are also listed under `ports`.
Declare every port that a `hostNetwork` Pod listens on, so the scheduler can
account for it.

## Alternatives to host ports

Where possible, avoid host ports:

* Use a `NodePort` or `LoadBalancer` Service to expose the Pod.
* Use an Ingress controller to route HTTP traffic.
* Use `kubectl port-forward` for temporary access while debugging.

```shell
kubectl port-forward pod/hostport-demo 8080:80
```

## Verify the fix

After you remove the conflict, delete the Pending Pod or wait for the controller
to re-create it, then check that it runs:

```shell
kubectl get pod hostport-demo -o wide
```

The `NODE` column shows where the Pod was placed. Confirm that the port answers on
that node:

```shell
curl http://<node-ip>:8080/
```

## {{% heading "whatsnext" %}}

* Read about [assigning Pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).
* Read [Debug Services](/docs/tasks/debug-application-cluster/debug-service/).

````

## Item d1c3208241

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`)

```markdown
Note:
`kubeadm upgrade` also automatically renews the certificates that it manages on this node.
To opt-out of certificate renewal the flag `--certificate-renewal=false` can be used.
For more information see the [certificate management guide](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs).
```

### New page

````markdown
---
title: kubeadm upgrade behavior reference
content_type: concept
weight: 96
---

<!-- overview -->
This page summarizes how `kubeadm upgrade` treats the node it runs on, which files it touches, and which
flags control the most common behaviors. For the full list of flags see the generated command reference in
[kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/).

<!-- body -->
## Subcommands

`kubeadm upgrade` has the following subcommands:

* `kubeadm upgrade plan` checks which versions you can upgrade to and validates the current cluster.
* `kubeadm upgrade apply` upgrades the first control-plane node to the specified version.
* `kubeadm upgrade node` upgrades additional control-plane nodes and worker nodes.
* `kubeadm upgrade diff` shows the differences that would be applied to static Pod manifests.

## What an upgrade modifies

During an upgrade on a control-plane node, kubeadm:

1. Fetches the `ClusterConfiguration` from the `kubeadm-config` ConfigMap in the `kube-system` namespace.
2. Checks that the cluster is healthy and that all control-plane Pods are running.
3. Writes upgraded static Pod manifests to `/etc/kubernetes/manifests`.
4. Applies upgraded versions of cluster-wide add-ons such as CoreDNS and kube-proxy.
5. Handles the kubeadm-managed certificates, including those embedded in kubeconfig files.

## Certificate renewal

By default, `kubeadm upgrade apply` and `kubeadm upgrade node` renew the kubeadm-managed certificates on the
node. To opt out of certificate renewal during an upgrade, pass `--skip-certificate-renewal`.

The flag is accepted by both `kubeadm upgrade apply` and `kubeadm upgrade node`:

```shell
kubeadm upgrade apply v1.20.2 --skip-certificate-renewal
kubeadm upgrade node --skip-certificate-renewal
```

Use it when your certificates are issued by an external system or when you rotate them on your own schedule.
Certificates that kubeadm does not manage, such as those provided through an external CA, are never
touched, with or without the flag.

## Dry runs

Pass `--dry-run` to `kubeadm upgrade apply` or `kubeadm upgrade node` to print what would happen without
modifying the node. The output lists the manifests that would be written and the add-ons that would be applied.
Dry runs are a good way to review an upgrade in a change-control process.

```shell
kubeadm upgrade apply v1.20.2 --dry-run
```

## Configuration files

The `--config` flag of `kubeadm upgrade apply` accepts a file that contains a `ClusterConfiguration`.
This makes it possible to reconfigure the cluster while upgrading. Keep in mind that the file is not
applied to other nodes automatically. The other control-plane nodes read the configuration stored in the
cluster, so run `kubeadm upgrade apply` first and only then upgrade the rest.

## Drain before upgrading worker nodes

Worker nodes should be drained before `kubeadm upgrade node` runs and uncordoned afterwards:

```shell
kubectl drain <node-name> --ignore-daemonsets
kubeadm upgrade node
kubectl uncordon <node-name>
```

Draining evicts workloads from the node so that the kubelet restart does not interrupt them.

## Version skew

kubeadm can upgrade a cluster only by one minor version at a time. The kubelet must not be newer than the
API server, and may be up to two minor versions older. Plan the sequence so that the control plane is upgraded
before the kubelets on the worker nodes.

## {{% heading "whatsnext" %}}

* [kubeadm certs](/docs/reference/setup-tools/kubeadm/kubeadm-certs/) for certificate commands
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control-plane node
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert changes made to a host

````

## Item d00296a3ea

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
* `uid`, copied from the `request.uid` sent to the webhook
* `allowed`, either set to `true` or `false`
```

### New page

````markdown
---
title: Writing a Webhook Service for Cluster Extensions
content_type: task
weight: 56
---

<!-- overview -->

Several Kubernetes extension points call out to an HTTPS service that you write. This
page describes the shape of the messages those services exchange with the API server
and gives a minimal outline for a handler.

## {{% heading "prerequisites" %}}

* {{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}
* A way to serve HTTPS from a Pod, with a certificate that covers the Service DNS name.

<!-- steps -->

## The review exchange

The API server posts a JSON review object to your service. The object has an
`apiVersion`, a `kind`, and a `request` stanza that describes the operation. Your
service answers with the same `apiVersion` and `kind` and a `response` stanza.

An example of a response to an admission review:

```json
{
  "apiVersion": "admission.k8s.io/v1",
  "kind": "AdmissionReview",
  "response": {
    "uid": "d4e5a6c1-0b7f-4a52-9a53-0c4f3f6a1b2e",
    "allowed": true
  }
}
```

The `uid` in the response is a UUID generated by the webhook. The identifier in the
`request` stanza is used by the API server for its own logging and is not part of the
reply. Generate a fresh identifier for every response with your language's UUID library.

## A minimal handler outline

The structure of a handler is the same for every kind of review:

1. Read the body of the HTTP request and decode the JSON.
2. Inspect the `request` stanza and decide on the outcome.
3. Build a `response` stanza, including a generated `uid`.
4. Encode the review as JSON and write it with the status code `200`.

In pseudocode:

```
review = decode(body)
response = {
  uid: generateUUID(),
  allowed: policy(review.request.object)
}
write(200, {apiVersion: review.apiVersion, kind: review.kind, response: response})
```

Keep the handler free of side effects. The API server may call a webhook more than once
for a single operation, so the same input must produce the same decision.

## Reporting a failure

When the service rejects a request, set `allowed` to `false` and supply a `status`
with a short message:

```json
{
  "response": {
    "uid": "3f1d2c9e-6e0a-4c1b-8f21-7a9b0c5d4e11",
    "allowed": false,
    "status": {
      "code": 403,
      "message": "containers must set resource limits"
    }
  }
}
```

Write messages that tell the user how to fix the object. A message that only says
"denied" forces people to read the service source code.

## Performance considerations

Webhooks sit in the request path, so slowness is visible to every user of the API.

* Respond quickly. Do slow work, such as calls to other systems, in a background process
  and cache the result.
* Set the `timeoutSeconds` field in the configuration to the lowest value that still lets
  your service answer reliably.
* Run more than one replica of the service, and spread the replicas across nodes.

## Security considerations

* Serve only over TLS, and keep the private key in a Secret.
* Restrict the Service with a NetworkPolicy so that only the control plane can reach it.
* Log enough to audit decisions, but avoid writing the contents of Secrets to the log.

## Registering the webhook

Register the service through the matching configuration object, which names the
Service, the namespace, the path, and the CA bundle. Use `rules` to limit the
webhook to the resources it cares about, because a narrow scope reduces both load and
risk.

## {{% heading "whatsnext" %}}

* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
* Learn about [versions in CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning/).

````

## Item 0209c8430a

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
If you do not specify `.spec.replicas`, then it defaults to 1.
```

### New page

````markdown
---
title: Scaling Replicated Workloads
content_type: concept
weight: 35
---

<!-- overview -->
Several workload resources keep a desired number of Pod replicas running: ReplicaSets, ReplicationControllers, Deployments and StatefulSets. This page collects practical guidance on how the replica count is set, changed and observed, and on a few situations that often surprise people.

<!-- body -->
## Where the replica count lives

For these resources, the number of Pods to maintain is stored in `.spec.replicas`. The controller compares that number with the Pods it can find through its selector, and creates or deletes Pods to close the gap. If you do not specify `.spec.replicas`, then it defaults to 1.

The current state is reported separately in the `.status` section. Three fields are useful when you investigate scaling:

- `.status.replicas` is the number of Pods the controller has created.
- `.status.readyReplicas` is the number of those Pods that pass their readiness checks.
- `.status.availableReplicas` is the number of Pods that have been ready for the minimum time you configured (available for Deployments and ReplicaSets).

A difference between `.spec.replicas` and `.status.readyReplicas` for a long period usually points to a scheduling problem, an image that cannot be pulled, or a failing readiness probe.

## Changing the replica count

There are three common ways to change `.spec.replicas`.

### Using kubectl scale

```shell
kubectl scale deployment/frontend --replicas=5
```

You can make the command conditional, so that it only applies when the current count matches what you expect:

```shell
kubectl scale deployment/frontend --current-replicas=3 --replicas=5
```

If the current count is different, the command fails and nothing is changed. This is helpful in scripts that might run at the same time as another operator.

### Editing the manifest

Edit the `replicas` field in the manifest stored in version control and apply it again:

```shell
kubectl apply -f frontend.yaml
```

This keeps the file as the single source of truth and is the approach that fits a GitOps workflow.

### Using the scale subresource

Workload resources that support scaling expose a `scale` subresource. Tools such as the HorizontalPodAutoscaler use it, so they do not need to know the shape of each individual resource:

```shell
kubectl get --raw /apis/apps/v1/namespaces/default/deployments/frontend/scale
```

## Interaction with autoscaling

When a HorizontalPodAutoscaler targets a workload, the autoscaler owns the replica count. If your manifest also contains a fixed `replicas` value, every `kubectl apply` resets the count to that value, and the autoscaler then has to correct it again. To avoid this churn, remove the `replicas` field from the manifest once an autoscaler manages the workload.

## Scaling to zero

Setting `.spec.replicas` to 0 is valid. The controller deletes all of its Pods, but the object itself remains, along with its selector and Pod template. This is a convenient way to pause a workload while keeping its configuration. To resume, set the replica count to a positive number.

Scaling to zero does not remove Services or PersistentVolumeClaims that belong to the application. Storage created through a StatefulSet's volume claim templates is kept as well, so the data is still present when you scale back up.

## Scaling down: which Pods are removed

When the controller must delete Pods, it does not choose at random. For ReplicaSets, the controller prefers to remove Pods in this order:

1. Pods that are not yet scheduled to a node.
2. Pods that are not ready, over Pods that are ready.
3. Pods that have been ready for a shorter time.
4. Pods with a higher number of container restarts.
5. Pods that were created more recently.

You can influence the choice by setting the `controller.kubernetes.io/pod-deletion-cost` annotation on a Pod. Pods with a lower cost are removed first.

## Keeping capacity during disruptions

A larger replica count does not by itself protect an application from voluntary disruptions such as node drains. Combine replicas with a PodDisruptionBudget, and spread Pods across failure domains using topology spread constraints or anti-affinity rules. A workload with three replicas that all land on the same node is still one failure away from an outage.

## Troubleshooting checklist

- Compare `.spec.replicas` with `.status.readyReplicas` using `kubectl get`.
- Run `kubectl describe` on the controller and read the events at the bottom of the output.
- Confirm that the selector matches the labels in the Pod template.
- Check for ResourceQuota limits in the namespace that stop Pod creation.
- Check whether a HorizontalPodAutoscaler is overriding your manual changes.

## {{% heading "whatsnext" %}}

* Learn about [ReplicaSets](/docs/concepts/workloads/controllers/replicaset/).
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/).
* Learn about [Horizontal Pod Autoscaling](/docs/tasks/run-application/horizontal-pod-autoscale/).

````

## Item cd57c30540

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
title: Node Disk Pressure and Image Cleanup
content_type: concept
weight: 72
---

<!-- overview -->

Disk space on a node is consumed by container images, writable container layers and logs.
This page gives an overview of how the kubelet keeps disk usage under control, and which
settings take part.

<!-- body -->

## Sources of disk usage

The kubelet tracks two kinds of filesystem on a node:

* The **node filesystem**, which holds logs, emptyDir volumes and other node data.
* The **image filesystem**, which holds container images and writable layers. On many nodes
  this is the same disk as the node filesystem.

When either one fills up, Pods can fail to start, containers can be killed, and the node can
become unstable.

## Image cleanup thresholds

The kubelet removes unused images when disk usage is high. Two flags set the limits:

* `--image-gc-high-threshold` is the usage percentage that starts the cleanup.
* `--image-gc-low-threshold` is the usage percentage the cleanup tries to reach.

The `--image-gc-high-threshold` flag is related to `--image-gc-trigger-signal`, which lets a
chosen eviction signal trigger image garbage collection. Set the signal to the one you watch for
the image filesystem, for example `imagefs.available`, and the kubelet starts cleanup when that
signal crosses its limit.

```shell
kubelet --image-gc-high-threshold=80 \
        --image-gc-low-threshold=70 \
        --image-gc-trigger-signal=imagefs.available
```

## Reclaiming order

When a node is under disk pressure, the kubelet reclaims resources in a fixed order:

1. Delete unused images, oldest use first.
2. Delete dead containers.
3. If pressure persists, evict Pods, starting with those that exceed their requests the most.

Cleaning images first is cheap, because a deleted image can be pulled again when needed.
Evicting a Pod disrupts a workload, so it comes last.

## Configuration file equivalent

Most kubelet flags have a field in the configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
imageGCHighThresholdPercent: 80
imageGCLowThresholdPercent: 70
evictionHard:
  imagefs.available: "15%"
  nodefs.available: "10%"
```

Prefer the file over flags when you manage many nodes, because it can be rolled out with the rest
of your node configuration.

## Checking the current state

Look at the node conditions to see whether the kubelet reports pressure:

```shell
kubectl describe node <node-name> | grep -A6 Conditions
```

Check for disk pressure events on the node:

```shell
kubectl get events --field-selector involvedObject.kind=Node
```

On the node itself, list the images and their sizes to see what takes the space:

```shell
sudo crictl images
```

## Good practice

* Keep logs on a separate volume where possible, so log growth does not trigger image cleanup.
* Use small base images, which reduces both disk usage and pull times.
* Set a wide gap between the high and low thresholds on nodes that pull many images.
* Alert on disk usage before the cleanup threshold is reached, so that you can act on trends.

## {{% heading "whatsnext" %}}

See [Configuring Out Of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/) for more details.

````

## Item ea36169658

### Existing text (from `tasks/network/validate-dual-stack.md`)

```markdown
Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
```

### New page

````markdown
---
title: Understand Service Cluster IP Allocation Across Multiple Ranges
content_type: task
weight: 75
---

<!-- overview -->
This page explains how a dual-stack cluster chooses the cluster IP for a
{{< glossary_tooltip text="Service" term_id="service" >}}, and how the choice relates to the
ranges you configure on the control plane.

## {{% heading "prerequisites" %}}

* A [dual-stack enabled](/docs/concepts/services-networking/dual-stack/) cluster
* `kubectl` configured to talk to that cluster
* Access to the control plane configuration, so that you can read the API server flags

<!-- steps -->

## Configure the ranges

A dual-stack cluster is started with two Service address ranges, one for each IP family. You pass them
with the `--service-cluster-ip-range` flag, separated by a comma:

```shell
kube-apiserver --service-cluster-ip-range=10.96.0.0/16,fd00:10:96::/112
```

The kube-controller-manager must be started with the same value so that both components agree on which
addresses are valid.

## How an address is chosen

When you create a Service that does not define `.spec.ipFamilyPolicy`, Kubernetes assigns a cluster IP for
the Service from the secondary configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy`
to `SingleStack`. The Service then has one address, taken from the second range in the flag value.

For example, with the flag value shown above, a Service with no explicit policy receives an IPv6 address
from `fd00:10:96::/112`. Clients that need an IPv4 address must ask for it by setting
`.spec.ipFamilies` explicitly.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
    targetPort: 9376
```

Check the outcome after you create the Service:

```shell
kubectl get svc my-service -o jsonpath='{.spec.ipFamilyPolicy}{"\n"}{.spec.clusterIP}{"\n"}'
```

The output shows `SingleStack` followed by an address from the second range.

## Choose the family yourself

To control the family, list it in `.spec.ipFamilies`. The first entry decides the family of the primary
cluster IP:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-ipv4-service
spec:
  ipFamilies:
  - IPv4
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
```

With this definition the Service is a single-stack IPv4 Service, and its address comes from the IPv4
range in the flag value.

## Request both families

For a Service that carries one address for each family, set the policy to `PreferDualStack` or
`RequireDualStack`:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-dual-service
spec:
  ipFamilyPolicy: RequireDualStack
  selector:
    app: MyApp
  ports:
  - protocol: TCP
    port: 80
```

* `PreferDualStack` allocates two addresses when the cluster has two ranges, and one address otherwise.
* `RequireDualStack` fails if the cluster cannot allocate an address from both ranges.

The Service then lists both addresses in `.spec.clusterIPs`, in the same order as `.spec.ipFamilies`.

## Ordering of the ranges

Because the secondary range supplies the default address, the order of the two ranges in the flag value
matters to operators. If your workloads and tooling expect IPv4 addresses by default, put the IPv6 range
first and the IPv4 range second, or set `.spec.ipFamilies` on every Service.

## Verify the configuration

List the Services in a namespace together with their policy and address:

```shell
kubectl get svc -o custom-columns=NAME:.metadata.name,POLICY:.spec.ipFamilyPolicy,IP:.spec.clusterIP
```

Compare each address with the ranges passed to the API server. Every address must fall inside one of
them.

## Troubleshooting

* If a Service is created without an address in the family you expected, check `.spec.ipFamilies` and
  `.spec.ipFamilyPolicy`.
* If creation fails with an out-of-range error, compare the requested address to the values of
  `--service-cluster-ip-range` on both control plane components.
* If the API server and the controller manager disagree on the ranges, restart both with identical flag
  values.

## {{% heading "whatsnext" %}}

* Read about [IPv4/IPv6 dual-stack](/docs/concepts/services-networking/dual-stack/)
* Learn how to [validate dual-stack networking](/docs/tasks/network/validate-dual-stack/)

````

## Item 330958bfb9

### Existing text (from `setup/production-environment/tools/kubeadm/high-availability.md`)

````markdown
1. Initialize the control plane:

    ```sh
    sudo kubeadm init --control-plane-endpoint "LOAD_BALANCER_DNS:LOAD_BALANCER_PORT" --upload-certs
    ```

    - You can use the `--kubernetes-version` flag to set the Kubernetes version to use.
      It is recommended that the versions of kubeadm, kubelet, kubectl and Kubernetes match.
    - The `--control-plane-endpoint` flag should be set to the address or DNS and port of the load balancer.

    - The `--upload-certs` flag is used to upload the certificates that should be shared
      across all the control-plane instances to the cluster. If instead, you prefer to copy certs across
      control-plane nodes manually or using automation tools, please remove this flag and refer to [Manual
      certificate distribution](#manual-certs) section below.

    Note:
    The `kubeadm init` flags `--config` and `--certificate-key` cannot be mixed, therefore if you want
    to use the [kubeadm configuration](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2)
    you must add the `certificateKey` field in the appropriate config locations
    (under `InitConfiguration` and `JoinConfiguration: controlPlane`).

    Note:
    Some CNI network plugins require additional configuration, for example specifying the pod IP CIDR, while others do not.
    See the [CNI network documentation](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/#pod-network).
    To add a pod CIDR pass the flag `--pod-network-cidr`, or if you are using a kubeadm configuration file
    set the `podSubnet` field under the `networking` object of `ClusterConfiguration`.

    - The output looks similar to:

      ```sh
      ...
      You can now join any number of control-plane node by running the following command on each as a root:
          kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866 --control-plane --certificate-key f8902e114ef118304e561c3ecd4d0b543adc226b7a07f675f56564185ffe0c07

      Please note that the certificate-key gives access to cluster sensitive data, keep it secret!
      As a safeguard, uploaded-certs will be deleted in two hours; If necessary, you can use kubeadm init phase upload-certs to reload certs afterward.

      Then you can join any number of worker nodes by running the following on each as root:
          kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866
      ```

    - Copy this output to a text file. You will need it later to join control plane and worker nodes to the cluster.
    - When `--upload-certs` is used with `kubeadm init`, the certificates of the primary control plane
       are encrypted and uploaded in the `kubeadm-certs` Secret.
    - To re-upload the certificates and generate a new decryption key, use the following command on a control plane
      node that is already joined to the cluster:

      ```sh
      sudo kubeadm init phase upload-certs --upload-certs
      ```

    - You can also specify a custom `--certificate-key` during `init` that can later be used by `join`.
      To generate such a key you can use the following command:

      ```sh
      kubeadm certs certificate-key
      ```

    Note:
    The `kubeadm-certs` Secret and decryption key expire after two hours.

    Caution:
    As stated in the command output, the certificate key gives access to cluster sensitive data, keep it secret!

1. Apply the CNI plugin of your choice:
    [Follow these instructions](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/#pod-network)
    to install the CNI provider. Make sure the configuration corresponds to the Pod CIDR specified in the kubeadm configuration file if applicable.

    In this example we are using Weave Net:

    ```sh
    kubectl apply -f "https://cloud.weave.works/k8s/net?k8s-version=$(kubectl version | base64 | tr -d '\n')"
    ```

1. Type the following and watch the pods of the control plane components get started:

    ```sh
    kubectl get pod -n kube-system -w
    ```
````

### New page

````markdown
---
reviewers:
- sig-cluster-lifecycle
title: Creating a cluster with kubeadm
content_type: task
weight: 30
---

<!-- overview -->

<img src="https://raw.githubusercontent.com/kubernetes/kubeadm/master/logos/stacked/color/kubeadm-stacked-color.png" align="right" width="150px">Creating a minimum viable Kubernetes cluster that conforms to best practices. In fact, you can use `kubeadm` to set up a cluster that will pass the [Kubernetes Conformance tests](https://kubernetes.io/blog/2017/10/software-conformance-certification).
`kubeadm` also supports other cluster
lifecycle functions, such as [bootstrap tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and cluster upgrades.

The `kubeadm` tool is good if you need:

- A simple way for you to try out Kubernetes, possibly for the first time.
- A way for existing users to automate setting up a cluster and test their application.
- A building block in other ecosystem and/or installer tools with a larger
  scope.

You can install and use `kubeadm` on various machines: your laptop, a set
of cloud servers, a Raspberry Pi, and more. Whether you're deploying into the
cloud or on-premises, you can integrate `kubeadm` into provisioning systems such
as Ansible or Terraform.



## {{% heading "prerequisites" %}}


To follow this guide, you need:

- One or more machines running a deb/rpm-compatible Linux OS; for example: Ubuntu or CentOS.
- 2 GiB or more of RAM per machine--any less leaves little room for your
   apps.
- At least 2 CPUs on the machine that you use as a control-plane node.
- Full network connectivity among all machines in the cluster. You can use either a
  public or a private network.


You also need to use a version of `kubeadm` that can deploy the version
of Kubernetes that you want to use in your new cluster.

[Kubernetes' version and version skew support policy](/docs/setup/release/version-skew-policy/#supported-versions) applies to `kubeadm` as well as to Kubernetes overall.
Check that policy to learn about what versions of Kubernetes and `kubeadm`
are supported. This page is written for Kubernetes {{< param "version" >}}.

The `kubeadm` tool's overall feature state is General Availability (GA). Some sub-features are
still under active development. The implementation of creating the cluster may change
slightly as the tool evolves, but the overall implementation should be pretty stable.

{{< note >}}
Any commands under `kubeadm alpha` are, by definition, supported on an alpha level.
{{< /note >}}



<!-- steps -->

## Objectives

* Install a single control-plane Kubernetes cluster
* Install a Pod network on the cluster so that your Pods can
  talk to each other

## Instructions

### Installing kubeadm on your hosts

See ["Installing kubeadm"](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).

{{< note >}}
If you have already installed kubeadm, run `apt-get update &&
apt-get upgrade` or `yum update` to get the latest version of kubeadm.

When you upgrade, the kubelet restarts every few seconds as it waits in a crashloop for
kubeadm to tell it what to do. This crashloop is expected and normal.
After you initialize your control-plane, the kubelet runs normally.
{{< /note >}}

### Initializing your control-plane node

The control-plane node is the machine where the control plane components run, including
{{< glossary_tooltip term_id="etcd" >}} (the cluster database) and the
{{< glossary_tooltip text="API Server" term_id="kube-apiserver" >}}
(which the {{< glossary_tooltip text="kubectl" term_id="kubectl" >}} command line tool
communicates with).

1. (Recommended) If you have plans to upgrade this single control-plane `kubeadm` cluster
to high availability you should specify the `--control-plane-endpoint` to set the shared endpoint
for all control-plane nodes. Such an endpoint can be either a DNS name or an IP address of a load-balancer.
1. Choose a Pod network add-on, and verify whether it requires any arguments to
be passed to `kubeadm init`. Depending on which
third-party provider you choose, you might need to set the `--pod-cidr` to
a provider-specific value. Starting with Kubernetes v1.21, the `--pod-cidr` flag replaces `--pod-network-cidr`;
`--pod-network-cidr` is no longer supported. See [Installing a Pod network add-on](#pod-network).
1. (Optional) Since version 1.14, `kubeadm` tries to detect the container runtime on Linux
by using a list of well known domain socket paths. To use different container runtime or
if there are more than one installed on the provisioned node, specify the `--cri-socket`
argument to `kubeadm init`. See [Installing runtime](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).
1. (Optional) Unless otherwise specified, `kubeadm` uses the network interface associated
with the default gateway to set the advertise address for this particular control-plane node's API server.
To use a different network interface, specify the `--apiserver-advertise-address=<ip-address>` argument
to `kubeadm init`. To deploy an IPv6 Kubernetes cluster using IPv6 addressing, you
must specify an IPv6 address, for example `--apiserver-advertise-address=fd00::101`
1. (Optional) Run `kubeadm config images pull` prior to `kubeadm init` to verify
connectivity to the gcr.io container image registry.

To initialize the control-plane node run:

```bash
kubeadm init <args>
```

### Considerations about apiserver-advertise-address and ControlPlaneEndpoint

While `--apiserver-advertise-address` can be used to set the advertise address for this particular
control-plane node's API server, `--control-plane-endpoint` can be used to set the shared endpoint
for all control-plane nodes.

`--control-plane-endpoint` allows both IP addresses and DNS names that can map to IP addresses.
Please contact your network administrator to evaluate possible solutions with respect to such mapping.

Here is an example mapping:

```
192.168.0.102 cluster-endpoint
```

Where `192.168.0.102` is the IP address of this node and `cluster-endpoint` is a custom DNS name that maps to this IP.
This will allow you to pass `--control-plane-endpoint=cluster-endpoint` to `kubeadm init` and pass the same DNS name to
`kubeadm join`. Later you can modify `cluster-endpoint` to point to the address of your load-balancer in an
high availability scenario.

Turning a single control plane cluster created without `--control-plane-endpoint` into a highly available cluster
is not supported by kubeadm.

### More information

For more information about `kubeadm init` arguments, see the [kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm/).

To configure `kubeadm init` with a configuration file see [Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file).

To customize control plane components, including optional IPv6 assignment to liveness probe for control plane components and etcd server, provide extra arguments to each component as documented in [custom arguments](/docs/setup/production-environment/tools/kubeadm/control-plane-flags/).

To run `kubeadm init` again, you must first [tear down the cluster](#tear-down).

If you join a node with a different architecture to your cluster, make sure that your deployed DaemonSets
have container image support for this architecture.

`kubeadm init` first runs a series of prechecks to ensure that the machine
is ready to run Kubernetes. These prechecks expose warnings and exit on errors. `kubeadm init`
then downloads and installs the cluster control plane components. This may take several minutes.
After it finishes you should see:

```none
Your Kubernetes control-plane has initialized successfully!

To start using your cluster, you need to run the following as a regular user:

  mkdir -p $HOME/.kube
  sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
  sudo chown $(id -u):$(id -g) $HOME/.kube/config

You should now deploy a Pod network to the cluster.
Run "kubectl apply -f [podnetwork].yaml" with one of the options listed at:
  /docs/concepts/cluster-administration/addons/

You can now join any number of machines by running the following on each node
as root:

  kubeadm join <control-plane-host>:<control-plane-port> --token <token> --discovery-token-ca-cert-hash sha256:<hash>
```

To make kubectl work for your non-root user, run these commands, which are
also part of the `kubeadm init` output:

```bash
mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config
```

Alternatively, if you are the `root` user, you can run:

```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
```

Make a record of the `kubeadm join` command that `kubeadm init` outputs. You
need this command to [join nodes to your cluster](#join-nodes).

The token is used for mutual authentication between the control-plane node and the joining
nodes. The token included here is secret. Keep it safe, because anyone with this
token can add authenticated nodes to your cluster. These tokens can be listed,
created, and deleted with the `kubeadm token` command. See the
[kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm-token/).

### Installing a Pod network add-on {#pod-network}

{{< caution >}}
This section contains important information about networking setup and
deployment order.
Read all of this advice carefully before proceeding.

**You must deploy a
{{< glossary_tooltip text="Container Network Interface" term_id="cni" >}}
(CNI) based Pod network add-on so that your Pods can communicate with each other.
Cluster DNS (CoreDNS) will not start up before a network is installed.**

- Take care that your Pod network must not overlap with any of the host
  networks: you are likely to see problems if there is any overlap.
  (If you find a collision between your network plugin's preferred Pod
  network and some of your host networks, you should think of a suitable
  CIDR block to use instead, then use that during `kubeadm init` with
  `--pod-cidr` and as a replacement in your network plugin's YAML).

- By default, `kubeadm` sets up your cluster to use and enforce use of
  [RBAC](/docs/reference/access-authn-authz/rbac/) (role based access
  control).
  Make sure that your Pod network plugin supports RBAC, and so do any manifests
  that you use to deploy it.

- If you want to use IPv6--either dual-stack, or single-stack IPv6 only
  networking--for your cluster, make sure that your Pod network plugin
  supports IPv6.
  IPv6 support was added to CNI in [v0.6.0](https://github.com/containernetworking/cni/releases/tag/v0.6.0).

{{< /caution >}}

{{< note >}}
Currently Calico is the only CNI plugin that the kubeadm project performs e2e tests against.
If you find an issue related to a CNI plugin you should log a ticket in its respective issue
tracker instead of the kubeadm or kubernetes issue trackers.
{{< /note >}}

Several external projects provide Kubernetes Pod networks using CNI, some of which also
support [Network Policy](/docs/concepts/services-networking/network-policies/).

See a list of add-ons that implement the
[Kubernetes networking model](/docs/concepts/cluster-administration/networking/#how-to-implement-the-kubernetes-networking-model).

You can install a Pod network add-on with the following command on the
control-plane node or a node that has the kubeconfig credentials:

```bash
kubectl apply -f <add-on.yaml>
```

You can install only one Pod network per cluster.

Once a Pod network has been installed, you can confirm that it is working by
checking that the CoreDNS Pod is `Running` in the output of `kubectl get pods --all-namespaces`.
And once the CoreDNS Pod is up and running, you can continue by joining your nodes.

If your network is not working or CoreDNS is not in the `Running` state, check out the
[troubleshooting guide](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/)
for `kubeadm`.

### Control plane node isolation

By default, your cluster will not schedule Pods on the control-plane node for security
reasons. If you want to be able to schedule Pods on the control-plane node, for example for a
single-machine Kubernetes cluster for development, run:

```bash
kubectl taint nodes --all node-role.kubernetes.io/master-
```

With output looking something like:

```
node "test-01" untainted
taint "node-role.kubernetes.io/master:" not found
taint "node-role.kubernetes.io/master:" not found
```

This will remove the `node-role.kubernetes.io/master` taint from any nodes that
have it, including the control-plane node, meaning that the scheduler will then be able
to schedule Pods everywhere.

### Joining your nodes {#join-nodes}

The nodes are where your workloads (containers and Pods, etc) run. To add new nodes to your cluster do the following for each machine:

* SSH to the machine
* Become root (e.g. `sudo su -`)
* Run the command that was output by `kubeadm init`. For example:

```bash
kubeadm join --token <token> <control-plane-host>:<control-plane-port> --discovery-token-ca-cert-hash sha256:<hash>
```

If you do not have the token, you can get it by running the following command on the control-plane node:

```bash
kubeadm token list
```

The output is similar to this:

```console
TOKEN                    TTL  EXPIRES              USAGES           DESCRIPTION            EXTRA GROUPS
8ewj1p.9r9hcjoqgajrj4gi  23h  2018-06-12T02:51:28Z authentication,  The default bootstrap  system:
                                                   signing          token generated by     bootstrappers:
                                                                    'kubeadm init'.        kubeadm:
                                                                                           default-node-token
```

By default, tokens expire after 24 hours. If you are joining a node to the cluster after the current token has expired,
you can create a new token by running the following command on the control-plane node:

```bash
kubeadm token create
```

The output is similar to this:

```console
5didvk.d09sbcov8ph2amjw
```

If you don't have the value of `--discovery-token-ca-cert-hash`, you can get it by running the following command chain on the control-plane node:

```bash
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | \
   openssl dgst -sha256 -hex | sed 's/^.* //'
```

The output is similar to:

```console
8cb2de97839780a412b93877f8507ad6c94f73add17d5d7058e91741c9d5ec78
```

{{< note >}}
To specify an IPv6 tuple for `<control-plane-host>:<control-plane-port>`, IPv6 address must be enclosed in square brackets, for example: `[fd00::101]:2073`.
{{< /note >}}

The output should look something like:

```
[preflight] Running pre-flight checks

... (log output of join workflow) ...

Node join complete:
* Certificate signing request sent to control-plane and response
  received.
* Kubelet informed of new secure connection details.

Run 'kubectl get nodes' on control-plane to see this machine join.
```

A few seconds later, you should notice this node in the output from `kubectl get
nodes` when run on the control-plane node.

### (Optional) Controlling your cluster from machines other than the control-plane node

In order to get a kubectl on some other computer (e.g. laptop) to talk to your
cluster, you need to copy the administrator kubeconfig file from your control-plane node
to your workstation like this:

```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf get nodes
```

{{< note >}}
The example above assumes SSH access is enabled for root. If that is not the
case, you can copy the `admin.conf` file to be accessible by some other user
and `scp` using that other user instead.

The `admin.conf` file gives the user _superuser_ privileges over the cluster.
This file should be used sparingly. For normal users, it's recommended to
generate an unique credential to which you grant privileges. You can do
this with the `kubeadm alpha kubeconfig user --client-name <CN>`
command. That command will print out a KubeConfig file to STDOUT which you
should save to a file and distribute to your user. After that, grant
privileges by using `kubectl create (cluster)rolebinding`.
{{< /note >}}

### (Optional) Proxying API Server to localhost

If you want to connect to the API Server from outside the cluster you can use
`kubectl proxy`:

```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf proxy
```

You can now access the API Server locally at `http://localhost:8001/api/v1`

## Clean up {#tear-down}

If you used disposable servers for your cluster, for testing, you can
switch those off and do no further clean up. You can use
`kubectl config delete-cluster` to delete your local references to the
cluster.

However, if you want to deprovision your cluster more cleanly, you should
first [drain the node](/docs/reference/generated/kubectl/kubectl-commands#drain)
and make sure that the node is empty, then deconfigure the node.

### Remove the node

Talking to the control-plane node with the appropriate credentials, run:

```bash
kubectl drain <node name> --delete-local-data --force --ignore-daemonsets
```

Before removing the node, reset the state installed by `kubeadm`:

```bash
kubeadm reset
```

The reset process does not reset or clean up iptables rules or IPVS tables. If you wish to reset iptables, you must do so manually:

```bash
iptables -F && iptables -t nat -F && iptables -t mangle -F && iptables -X
```

If you want to reset the IPVS tables, you must run the following command:

```bash
ipvsadm -C
```

Now remove the node:
```bash
kubectl delete node <node name>
```

If you wish to start over simply run `kubeadm init` or `kubeadm join` with the
appropriate arguments.

### Clean up the control plane

You can use `kubeadm reset` on the control plane host to trigger a best-effort
clean up.

See the [`kubeadm reset`](/docs/reference/setup-tools/kubeadm/kubeadm-reset/)
reference documentation for more information about this subcommand and its
options.



<!-- discussion -->

## What's next {#whats-next}

* Verify that your cluster is running properly with [Sonobuoy](https://github.com/heptio/sonobuoy)
* <a id="lifecycle" />See [Upgrading kubeadm clusters](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/)
  for details about upgrading your cluster using `kubeadm`.
* Learn about advanced `kubeadm` usage in the [kubeadm reference documentation](/docs/reference/setup-tools/kubeadm/kubeadm)
* Learn more about Kubernetes [concepts](/docs/concepts/) and [`kubectl`](/docs/reference/kubectl/overview/).
* See the [Cluster Networking](/docs/concepts/cluster-administration/networking/) page for a bigger list
  of Pod network add-ons.
* <a id="other-addons" />See the [list of add-ons](/docs/concepts/cluster-administration/addons/) to
  explore other add-ons, including tools for logging, monitoring, network policy, visualization &amp;
  control of your Kubernetes cluster.
* Configure how your cluster handles logs for cluster events and from
  applications running in Pods.
  See [Logging Architecture](/docs/concepts/cluster-administration/logging/) for
  an overview of what is involved.

### Feedback {#feedback}

* For bugs, visit the [kubeadm GitHub issue tracker](https://github.com/kubernetes/kubeadm/issues)
* For support, visit the
  [#kubeadm](https://kubernetes.slack.com/messages/kubeadm/) Slack channel
* General SIG Cluster Lifecycle development Slack channel:
  [#sig-cluster-lifecycle](https://kubernetes.slack.com/messages/sig-cluster-lifecycle/)
* SIG Cluster Lifecycle [SIG information](https://github.com/kubernetes/community/tree/master/sig-cluster-lifecycle#readme)
* SIG Cluster Lifecycle mailing list:
  [kubernetes-sig-cluster-lifecycle](https://groups.google.com/forum/#!forum/kubernetes-sig-cluster-lifecycle)

## Version skew policy {#version-skew-policy}

The `kubeadm` tool of version v{{< skew latestVersion >}} may deploy clusters with a control plane of version v{{< skew latestVersion >}} or v{{< skew prevMinorVersion >}}.
`kubeadm` v{{< skew latestVersion >}} can also upgrade an existing kubeadm-created cluster of version v{{< skew prevMinorVersion >}}.

Due to that we can't see into the future, kubeadm CLI v{{< skew latestVersion >}} may or may not be able to deploy v{{< skew nextMinorVersion >}} clusters.

These resources provide more information on supported version skew between kubelets and the control plane, and other Kubernetes components:

* Kubernetes [version and version-skew policy](/docs/setup/release/version-skew-policy/)
* Kubeadm-specific [installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-kubeadm-kubelet-and-kubectl)

## Limitations {#limitations}

### Cluster resilience {#resilience}

The cluster created here has a single control-plane node, with a single etcd database
running on it. This means that if the control-plane node fails, your cluster may lose
data and may need to be recreated from scratch.

Workarounds:

* Regularly [back up etcd](https://coreos.com/etcd/docs/latest/admin_guide.html). The
  etcd data directory configured by kubeadm is at `/var/lib/etcd` on the control-plane node.

* Use multiple control-plane nodes. You can read
  [Options for Highly Available topology](/docs/setup/production-environment/tools/kubeadm/ha-topology/) to pick a cluster
  topology that provides [high-availability](/docs/setup/production-environment/tools/kubeadm/high-availability/).

### Platform compatibility {#multi-platform}

kubeadm deb/rpm packages and binaries are built for amd64, arm (32-bit), arm64, ppc64le, and s390x
following the [multi-platform
proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/multi-platform.md).

Multiplatform container images for the control plane and addons are also supported since v1.12.

Only some of the network providers offer solutions for all platforms. Please consult the list of
network providers above or the documentation from each provider to figure out whether the provider
supports your chosen platform.

## Troubleshooting {#troubleshooting}

If you are running into difficulties with kubeadm, please consult our [troubleshooting docs](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/).

````

## Item 31179710fa

### Existing text (from `concepts/services-networking/endpoint-slices.md`)

```markdown
* `kubernetes.io/hostname` - The name of the Node this endpoint is on.
* `topology.kubernetes.io/zone` - The zone this endpoint is in.
* `topology.kubernetes.io/region` - The region this endpoint is in.
```

### New page

````markdown
---
title: Zone-Aware Endpoint Selection
content_type: concept
weight: 55
---

<!-- overview -->

This page describes how to inspect where the endpoints of a Service run and
how to keep traffic close to its source. It focuses on practical checks and
patterns that help you confirm that nodes carry the labels your topology
settings depend on, and that endpoints are spread across failure domains.

<!-- body -->

## Why locality matters

Traffic that crosses a zone boundary usually has higher latency, and many
cloud providers charge for it. Keeping requests inside the zone of the
client reduces both. The tradeoff is resilience: if all traffic stays local
and a zone has no healthy endpoint, requests fail unless you allow a
fallback.

## Check the labels on your nodes

Topology decisions rely on labels that are present on the Node objects. The
cloud provider integration normally sets them, but clusters that run on
bare metal need an administrator to add them. List the zone and region
labels as columns:

```shell
kubectl get nodes -L topology.kubernetes.io/zone -L topology.kubernetes.io/region
```

An empty column means that the label is missing on that node. A node
without the label cannot take part in zone-based routing, and endpoints on
it are treated as having no zone.

To add a label by hand:

```shell
kubectl label node my-node topology.kubernetes.io/zone=zone-a
```

Use the same spelling and the same zone names on every node, because values
are compared as exact strings. A typing difference such as `zone-a` and
`Zone-A` creates two separate zones.

## Count endpoints per zone

Group the Pods behind a Service by node, then compare the nodes with their
zones. First list the Pods and the nodes that run them:

```shell
kubectl get pods -l app=my-app -o custom-columns=POD:.metadata.name,NODE:.spec.nodeName
```

Then look up the zone of each node using the command from the previous
section. A Service whose endpoints all sit in one zone gives no benefit from
zone-aware routing and offers no protection against the loss of that zone.

## Spread Pods across zones

Ask the scheduler to distribute replicas with a topology spread constraint
in the Pod template:

```yaml
spec:
  topologySpreadConstraints:
  - maxSkew: 1
    topologyKey: topology.kubernetes.io/zone
    whenUnsatisfiable: ScheduleAnyway
    labelSelector:
      matchLabels:
        app: my-app
```

With `maxSkew: 1`, the number of matching Pods in any zone may differ from
that in any other zone by at most one. The value `ScheduleAnyway` lets the
scheduler break the rule when no better placement is available, while
`DoNotSchedule` keeps the Pod unplaced instead.

## Read the endpoint zone information

Endpoint slices record where each endpoint lives. Inspect a slice to see
whether the data is present:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -o yaml
```

Look at the `topology` map of each endpoint. A missing map means that the
node labels were not available when the slice was written, so fix the node
labels first, and then check the slice again.

## Plan for uneven capacity

Zone-local routing assumes that each zone has a share of the endpoints that
matches its share of the clients. When one zone sends more traffic than its
endpoints can handle, those endpoints become overloaded while endpoints in
other zones sit idle. Reduce the risk in these ways:

* Run at least as many replicas as zones, and prefer a multiple of the number of zones.
* Keep the node capacity similar from one zone to another.
* Use a fallback to a wider scope, so that an unhealthy zone does not
  cause an outage.
* Watch the per-zone request rate and CPU use of your Pods.

## Summary

1. Confirm that every node has the zone and region labels.
2. Verify that endpoints are present in more than one zone.
3. Use spread constraints to keep replicas balanced.
4. Allow a fallback so that a zone without endpoints does not drop traffic.

## {{% heading "whatsnext" %}}

* Read about [Service topology](/docs/concepts/services-networking/service-topology/).
* Learn about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
* See [Pod topology spread constraints](/docs/concepts/workloads/pods/pod-topology-spread-constraints/).

````

## Item 7678d0b213

### Existing text (from `reference/access-authn-authz/admission-controllers.md`)

```markdown
Reference the ImagePolicyWebhook configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:
```

### New page

````markdown
---
title: Admission Plugin Settings in the API Server
content_type: concept
weight: 38
---

<!-- overview -->

The API server can validate and modify requests with admission plugins before an object
is persisted. This page describes how to enable those plugins, how to supply their
settings, and how to verify the setup on a running control plane.

<!-- body -->

## Where admission fits

Each request to the API server passes through authentication, then authorization, and then
admission. Admission plugins run after a request is authorized and before the object is
stored. They come in two kinds:

* **Mutating** plugins can modify the object in the request.
* **Validating** plugins can accept or reject it, but cannot modify it.

Mutating plugins run first, so that validating plugins see the final form of the object.
A request is rejected if any plugin rejects it.

## Enabling plugins

You choose the plugins with two command line flags of `kube-apiserver`:

```shell
kube-apiserver \
  --enable-admission-plugins=NamespaceLifecycle,LimitRanger,ResourceQuota \
  --disable-admission-plugins=PodNodeSelector
```

`--enable-admission-plugins` adds plugins to the default set, and
`--disable-admission-plugins` removes plugins from it. A plugin that appears in both
flags is disabled.

To see which plugins a particular server runs with, ask it for its help text:

```shell
kube-apiserver -h | grep enable-admission-plugins
```

## Supplying plugin settings

Plugins that accept settings read them from a file. Admission controller configuration
files are referenced via the kube-apiserver flag `--admission-plugin-config`:

```shell
kube-apiserver \
  --enable-admission-plugins=EventRateLimit \
  --admission-plugin-config=/etc/kubernetes/admission.yaml
```

The file is an `AdmissionConfiguration` object with a list of plugins. Each entry gives a
plugin name and either a `path` to a separate file or an embedded `configuration`:

```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: EventRateLimit
  path: eventconfig.yaml
```

The path in the flag is read on the machine that runs the API server. If the API server
runs in a container, make the directory with the file available inside it through a
volume mount.

## Webhook-based plugins

Two plugins, `MutatingAdmissionWebhook` and `ValidatingAdmissionWebhook`, call out to
HTTP servers that you operate. You register those servers through API objects rather than
through the API server's own flags. The webhook configurations describe which operations
and resources are sent to which service, and what to do if the service cannot be reached.

The `failurePolicy` field of a webhook controls that last case. With `Fail`, a request is
rejected when the call fails. With `Ignore`, the request proceeds. Choose `Fail` for
checks you cannot do without, and `Ignore` for advisory ones.

## Common plugins

Some plugins that you are likely to meet:

* `NamespaceLifecycle` rejects objects created in a namespace that is being deleted.
* `LimitRanger` applies default resource requests and limits from a `LimitRange`.
* `ResourceQuota` rejects requests that would exceed a namespace's quota.
* `ServiceAccount` automates the creation and mounting of service account tokens.
* `PodSecurityPolicy` checks Pods against the policies that apply to their creator.

## Checking that a plugin is active

You can test a plugin by sending a request it should reject. For example, with a
`ResourceQuota` that allows two Pods in a namespace, create three Pods and observe that
the third request fails with a `Forbidden` error that names the quota.

```shell
kubectl create namespace quota-test
kubectl apply -n quota-test -f quota.yaml
kubectl run -n quota-test a --image=nginx
kubectl run -n quota-test b --image=nginx
kubectl run -n quota-test c --image=nginx
```

The API server log at a higher verbosity level also shows each plugin as it is
initialized at startup.

## Operational notes

* Restart the API server after you edit the settings file; the file is read once when
  the process starts.
* On a multi-node control plane, keep the file identical on every node.
* Keep the file in version control, because a mistake in it can keep the API server from
  booting.

## {{% heading "whatsnext" %}}

* Read [Using Admission Controllers](/docs/reference/access-authn-authz/admission-controllers/).
* Read about [Dynamic Admission Control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
* Read about [authorization](/docs/reference/access-authn-authz/authorization/).

````

## Item b1d060c818

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
* `uid`, copied from the `request.uid` sent to the webhook
* `allowed`, either set to `true` or `false`
```

### New page

````markdown
---
title: Versions in CustomResourceDefinitions
reviewers:
- sttts
- liggitt
content_type: task
weight: 30
min-kubernetes-server-version: v1.16
---

<!-- overview -->
This page explains how to add versioning information to
[CustomResourceDefinitions](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#customresourcedefinition-v1beta1-apiextensions), to indicate the stability
level of your CustomResourceDefinitions or advance your API to a new version with conversion between API representations. It also describes how to upgrade an object from one version to another.

## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}}

You should have a initial understanding of [custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/).

{{< version-check >}}

<!-- steps -->

## Overview

The CustomResourceDefinition API provides a workflow for introducing and upgrading
to new versions of a CustomResourceDefinition.

When a CustomResourceDefinition is created, the first version is set in the
CustomResourceDefinition `spec.versions` list to an appropriate stability level
and a version number. For example `v1beta1` would indicate that the first
version is not yet stable. All custom resource objects will initially be stored
at this version.

Once the CustomResourceDefinition is created, clients may begin using the
`v1beta1` API.

Later it might be necessary to add new version such as `v1`.

Adding a new version:

1. Pick a conversion strategy. Since custom resource objects need to be able to
   be served at both versions, that means they will sometimes be served at a
   different version than their storage version. In order for this to be
   possible, the custom resource objects must sometimes be converted between the
   version they are stored at and the version they are served at. If the
   conversion involves schema changes and requires custom logic, a conversion
   webhook should be used. If there are no schema changes, the default `None`
   conversion strategy may be used and only the `apiVersion` field will be
   modified when serving different versions.
1. If using conversion webhooks, create and deploy the conversion webhook. See
   the [Webhook conversion](#webhook-conversion) for more details.
1. Update the CustomResourceDefinition to include the new version in the
   `spec.versions` list with `served:true`.  Also, set `spec.conversion` field
   to the selected conversion strategy. If using a conversion webhook, configure
   `spec.conversion.webhookClientConfig` field to call the webhook.

Once the new version is added, clients may incrementally migrate to the new
version. It is perfectly safe for some clients to use the old version while
others use the new version.

Migrate stored objects to the new version:

1. See the [upgrade existing objects to a new stored version](#upgrade-existing-objects-to-a-new-stored-version) section.

It is safe for clients to use both the old and new version before, during and
after upgrading the objects to a new stored version.

Removing an old version:

1. Ensure all clients are fully migrated to the new version. The kube-apiserver
   logs can reviewed to help identify any clients that are still accessing via
   the old version.
1. Set `served` to `false` for the old version in the `spec.versions` list. If
   any clients are still unexpectedly using the old version they may begin reporting
   errors attempting to access the custom resource objects at the old version.
   If this occurs, switch back to using `served:true` on the old version, migrate the 
   remaining clients to the new version and repeat this step.
1. Ensure the [upgrade of existing objects to the new stored version](#upgrade-existing-objects-to-a-new-stored-version) step has been completed.
    1. Verify that the `stored` is set to `true` for the new version in the `spec.versions` list in the CustomResourceDefinition.
    1. Verify that the old version is no longer listed in the CustomResourceDefinition `status.storedVersions`.
1. Remove the old version from the CustomResourceDefinition `spec.versions` list.
1. Drop conversion support for the old version in conversion webhooks.

## Specify multiple versions

The CustomResourceDefinition API `versions` field can be used to support multiple versions of custom resources that you
have developed. Versions can have different schemas, and conversion webhooks can convert custom resources between versions.
Webhook conversions should follow the [Kubernetes API conventions](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md) wherever applicable.
Specifically, See the [API change documentation](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api_changes.md) for a set of useful gotchas and suggestions.

{{< note >}}
In `apiextensions.k8s.io/v1beta1`, there was a `version` field instead of `versions`. The
`version` field is deprecated and optional, but if it is not empty, it must
match the first item in the `versions` field.
{{< /note >}}

This example shows a CustomResourceDefinition with two versions. For the first
example, the assumption is all versions share the same schema with no conversion
between them. The comments in the YAML provide more context.

{{< tabs name="CustomResourceDefinition_versioning_example_1" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
    # A schema is required
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  - name: v1
    served: true
    storage: false
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  # The conversion section is introduced in Kubernetes 1.13+ with a default value of
  # None conversion (strategy sub-field set to None).
  conversion:
    # None conversion assumes the same schema for all versions and only sets the apiVersion
    # field of custom resources to the proper value
    strategy: None
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
  - name: v1
    served: true
    storage: false
  validation:
    openAPIV3Schema:
      type: object
      properties:
        host:
          type: string
        port:
          type: string
  # The conversion section is introduced in Kubernetes 1.13+ with a default value of
  # None conversion (strategy sub-field set to None).
  conversion:
    # None conversion assumes the same schema for all versions and only sets the apiVersion
    # field of custom resources to the proper value
    strategy: None
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{< /tabs >}}

You can save the CustomResourceDefinition in a YAML file, then use
`kubectl apply` to create it.

```shell
kubectl apply -f my-versioned-crontab.yaml
```

After creation, the API server starts to serve each enabled version at an HTTP
REST endpoint. In the above example, the API versions are available at
`/apis/example.com/v1beta1` and `/apis/example.com/v1`.

### Version priority

Regardless of the order in which versions are defined in a
CustomResourceDefinition, the version with the highest priority is used by
kubectl as the default version to access objects. The priority is determined
by parsing the _name_ field to determine the version number, the stability
(GA, Beta, or Alpha), and the sequence within that stability level.

The algorithm used for sorting the versions is designed to sort versions in the
same way that the Kubernetes project sorts Kubernetes versions. Versions start with a
`v` followed by a number, an optional `beta` or `alpha` designation, and
optional additional numeric versioning information. Broadly, a version string might look
like `v2` or `v2beta1`. Versions are sorted using the following algorithm:

- Entries that follow Kubernetes version patterns are sorted before those that
  do not.
- For entries that follow Kubernetes version patterns, the numeric portions of
  the version string is sorted largest to smallest.
- If the strings `beta` or `alpha` follow the first numeric portion, they sorted
  in that order, after the equivalent string without the `beta` or `alpha`
  suffix (which is presumed to be the GA version).
- If another number follows the `beta`, or `alpha`, those numbers are also
  sorted from largest to smallest.
- Strings that don't fit the above format are sorted alphabetically and the
  numeric portions are not treated specially. Notice that in the example below,
  `foo1` is sorted above `foo10`. This is different from the sorting of the
  numeric portion of entries that do follow the Kubernetes version patterns.

This might make sense if you look at the following sorted version list:

```none
- v10
- v2
- v1
- v11beta2
- v10beta3
- v3beta1
- v12alpha1
- v11alpha2
- foo1
- foo10
```

For the example in [Specify multiple versions](#specify-multiple-versions), the
version sort order is `v1`, followed by `v1beta1`. This causes the kubectl
command to use `v1` as the default version unless the provided object specifies
the version.

### Version deprecation

{{< feature-state state="stable" for_k8s_version="v1.19" >}}

Starting in v1.19, a CustomResourceDefinition can indicate a particular version of the resource it defines is deprecated.
When API requests to a deprecated version of that resource are made, a warning message is returned in the API response as a header.
The warning message for each deprecated version of the resource can be customized if desired.

A customized warning message should indicate the deprecated API group, version, and kind,
and should indicate what API group, version, and kind should be used instead, if applicable.

{{< tabs name="CustomResourceDefinition_versioning_deprecated" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
  name: crontabs.example.com
spec:
  group: example.com
  names:
    plural: crontabs
    singular: crontab
    kind: CronTab
  scope: Namespaced
  versions:
  - name: v1alpha1
    served: true
    # This indicates the v1alpha1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    deprecated: true
    # This overrides the default warning returned to API clients making v1alpha1 API requests.
    deprecationWarning: "example.com/v1alpha1 CronTab is deprecated; see http://example.com/v1alpha1-v1 for instructions to migrate to example.com/v1 CronTab"
    schema: ...
  - name: v1beta1
    served: true
    # This indicates the v1beta1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    # A default warning message is returned for this version.
    deprecated: true
    schema: ...
  - name: v1
    served: true
    storage: true
    schema: ...
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
metadata:
  name: crontabs.example.com
spec:
  group: example.com
  names:
    plural: crontabs
    singular: crontab
    kind: CronTab
  scope: Namespaced
  validation: ...
  versions:
  - name: v1alpha1
    served: true
    # This indicates the v1alpha1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    deprecated: true
    # This overrides the default warning returned to API clients making v1alpha1 API requests.
    deprecationWarning: "example.com/v1alpha1 CronTab is deprecated; see http://example.com/v1alpha1-v1 for instructions to migrate to example.com/v1 CronTab"
  - name: v1beta1
    served: true
    # This indicates the v1beta1 version of the custom resource is deprecated.
    # API requests to this version receive a warning header in the server response.
    # A default warning message is returned for this version.
    deprecated: true
  - name: v1
    served: true
    storage: true
```
{{% /tab %}}
{{< /tabs >}}


## Webhook conversion

{{< feature-state state="stable" for_k8s_version="v1.16" >}}

{{< note >}}
Webhook conversion is available as beta since 1.15, and as alpha since Kubernetes 1.13. The
`CustomResourceWebhookConversion` feature must be enabled, which is the case automatically for many clusters for beta features. Please refer to the [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) documentation for more information.
{{< /note >}}

The above example has a None conversion between versions which only sets the `apiVersion` field
on conversion and does not change the rest of the object. The API server also supports webhook
conversions that call an external service in case a conversion is required. For example when:

* custom resource is requested in a different version than stored version.
* Watch is created in one version but the changed object is stored in another version.
* custom resource PUT request is in a different version than storage version.

To cover all of these cases and to optimize conversion by the API server, 
the conversion requests may contain multiple objects in order to minimize the external calls.
The webhook should perform these conversions independently.

### Write a conversion webhook server

Please refer to the implementation of the [custom resource conversion webhook
server](https://github.com/kubernetes/kubernetes/tree/v1.15.0/test/images/crd-conversion-webhook/main.go)
that is validated in a Kubernetes e2e test. The webhook handles the
`ConversionReview` requests sent by the API servers, and sends back conversion
results wrapped in `ConversionResponse`. Note that the request
contains a list of custom resources that need to be converted independently without
changing the order of objects.
The example server is organized in a way to be reused for other conversions.
Most of the common code are located in the
[framework file](https://github.com/kubernetes/kubernetes/tree/v1.15.0/test/images/crd-conversion-webhook/converter/framework.go)
that leaves only
[one function](https://github.com/kubernetes/kubernetes/blob/v1.15.0/test/images/crd-conversion-webhook/converter/example_converter.go#L29-L80)
to be implemented for different conversions.

{{< note >}}
The example conversion webhook server leaves the `ClientAuth` field
[empty](https://github.com/kubernetes/kubernetes/tree/v1.13.0/test/images/crd-conversion-webhook/config.go#L47-L48),
which defaults to `NoClientCert`. This means that the webhook server does not
authenticate the identity of the clients, supposedly API servers. If you need
mutual TLS or other ways to authenticate the clients, see
how to [authenticate API servers](/docs/reference/access-authn-authz/extensible-admission-controllers/#authenticate-apiservers).
{{< /note >}}

#### Permissible mutations

A conversion webhook must not mutate anything inside of `metadata` of the converted object
other than `labels` and `annotations`.
Attempted changes to `name`, `UID` and `namespace` are rejected and fail the request
which caused the conversion. All other changes are just ignored.  

### Deploy the conversion webhook service

Documentation for deploying the conversion webhook is the same as for the
[admission webhook example service](/docs/reference/access-authn-authz/extensible-admission-controllers/#deploy_the_admission_webhook_service).
The assumption for next sections is that the conversion webhook server is deployed to a service
named `example-conversion-webhook-server` in `default` namespace and serving traffic on path `/crdconvert`.

{{< note >}}
When the webhook server is deployed into the Kubernetes cluster as a
service, it has to be exposed via a service on port 443 (The server
itself can have an arbitrary port but the service object should map it to port 443).
The communication between the API server and the webhook service may fail
if a different port is used for the service.
{{< /note >}}

### Configure CustomResourceDefinition to use conversion webhooks

The `None` conversion example can be extended to use the conversion webhook by modifying `conversion`
section of the `spec`:

{{< tabs name="CustomResourceDefinition_versioning_example_2" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
    # Each version can define it's own schema when there is no top-level
    # schema is defined.
    schema:
      openAPIV3Schema:
        type: object
        properties:
          hostPort:
            type: string
  - name: v1
    served: true
    storage: false
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  conversion:
    # a Webhook strategy instruct API server to call an external webhook for any conversion between custom resources.
    strategy: Webhook
    # webhook is required when strategy is `Webhook` and it configures the webhook endpoint to be called by API server.
    webhook:
      # conversionReviewVersions indicates what ConversionReview versions are understood/preferred by the webhook.
      # The first version in the list understood by the API server is sent to the webhook.
      # The webhook must respond with a ConversionReview object in the same version it received.
      conversionReviewVersions: ["v1","v1beta1"]
      clientConfig:
        service:
          namespace: default
          name: example-conversion-webhook-server
          path: /crdconvert
        caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
metadata:
  # name must match the spec fields below, and be in the form: <plural>.<group>
  name: crontabs.example.com
spec:
  # group name to use for REST API: /apis/<group>/<version>
  group: example.com
  # prunes object fields that are not specified in OpenAPI schemas below.
  preserveUnknownFields: false
  # list of versions supported by this CustomResourceDefinition
  versions:
  - name: v1beta1
    # Each version can be enabled/disabled by Served flag.
    served: true
    # One and only one version must be marked as the storage version.
    storage: true
    # Each version can define it's own schema when there is no top-level
    # schema is defined.
    schema:
      openAPIV3Schema:
        type: object
        properties:
          hostPort:
            type: string
  - name: v1
    served: true
    storage: false
    schema:
      openAPIV3Schema:
        type: object
        properties:
          host:
            type: string
          port:
            type: string
  conversion:
    # a Webhook strategy instruct API server to call an external webhook for any conversion between custom resources.
    strategy: Webhook
    # webhookClientConfig is required when strategy is `Webhook` and it configures the webhook endpoint to be called by API server.
    webhookClientConfig:
      service:
        namespace: default
        name: example-conversion-webhook-server
        path: /crdconvert
      caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
  # either Namespaced or Cluster
  scope: Namespaced
  names:
    # plural name to be used in the URL: /apis/<group>/<version>/<plural>
    plural: crontabs
    # singular name to be used as an alias on the CLI and for display
    singular: crontab
    # kind is normally the CamelCased singular type. Your resource manifests use this.
    kind: CronTab
    # shortNames allow shorter string to match your resource on the CLI
    shortNames:
    - ct
```
{{% /tab %}}
{{< /tabs >}}

You can save the CustomResourceDefinition in a YAML file, then use
`kubectl apply` to apply it.

```shell
kubectl apply -f my-versioned-crontab-with-conversion.yaml
```

Make sure the conversion service is up and running before applying new changes.

### Contacting the webhook

Once the API server has determined a request should be sent to a conversion webhook,
it needs to know how to contact the webhook. This is specified in the `webhookClientConfig`
stanza of the webhook configuration.

Conversion webhooks can either be called via a URL or a service reference,
and can optionally include a custom CA bundle to use to verify the TLS connection.

### URL

`url` gives the location of the webhook, in standard URL form
(`scheme://host:port/path`).

The `host` should not refer to a service running in the cluster; use
a service reference by specifying the `service` field instead.
The host might be resolved via external DNS in some apiservers
(i.e., `kube-apiserver` cannot resolve in-cluster DNS as that would 
be a layering violation). `host` may also be an IP address.

Please note that using `localhost` or `127.0.0.1` as a `host` is
risky unless you take great care to run this webhook on all hosts
which run an apiserver which might need to make calls to this
webhook. Such installs are likely to be non-portable, i.e., not easy
to turn up in a new cluster.

The scheme must be "https"; the URL must begin with "https://".

Attempting to use a user or basic auth (for example "user:password@") is not allowed.
Fragments ("#...") and query parameters ("?...") are also not allowed.

Here is an example of a conversion webhook configured to call a URL
(and expects the TLS certificate to be verified using system trust roots, so does not specify a caBundle):

{{< tabs name="CustomResourceDefinition_versioning_example_3" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhook:
      clientConfig:
        url: "https://my-webhook.example.com:9443/my-webhook-path"
...
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhookClientConfig:
      url: "https://my-webhook.example.com:9443/my-webhook-path"
...
```
{{% /tab %}}
{{< /tabs >}}

### Service Reference

The `service` stanza inside `webhookClientConfig` is a reference to the service for a conversion webhook.
If the webhook is running within the cluster, then you should use `service` instead of `url`.
The service namespace and name are required. The port is optional and defaults to 443.
The path is optional and defaults to "/".

Here is an example of a webhook that is configured to call a service on port "1234"
at the subpath "/my-path", and to verify the TLS connection against the ServerName
`my-service-name.my-service-namespace.svc` using a custom CA bundle.

{{< tabs name="CustomResourceDefinition_versioning_example_4" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhook:
      clientConfig:
        service:
          namespace: my-service-namespace
          name: my-service-name
          path: /my-path
          port: 1234
        caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
...
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhookClientConfig:
      service:
        namespace: my-service-namespace
        name: my-service-name
        path: /my-path
        port: 1234
      caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle>...tLS0K"
...
```
{{% /tab %}}
{{< /tabs >}}

## Webhook request and response

### Request

Webhooks are sent a POST request, with `Content-Type: application/json`,
with a `ConversionReview` API object in the `apiextensions.k8s.io` API group
serialized to JSON as the body.

Webhooks can specify what versions of `ConversionReview` objects they accept
with the `conversionReviewVersions` field in their CustomResourceDefinition:

{{< tabs name="conversionReviewVersions" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    webhook:
      conversionReviewVersions: ["v1", "v1beta1"]
      ...
```

`conversionReviewVersions` is a required field when creating 
`apiextensions.k8s.io/v1` custom resource definitions.
Webhooks are required to support at least one `ConversionReview`
version understood by the current and previous API server.
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
# Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
apiVersion: apiextensions.k8s.io/v1beta1
kind: CustomResourceDefinition
...
spec:
  ...
  conversion:
    strategy: Webhook
    conversionReviewVersions: ["v1", "v1beta1"]
    ...
```

If no `conversionReviewVersions` are specified, the default when creating 
`apiextensions.k8s.io/v1beta1` custom resource definitions is `v1beta1`.
{{% /tab %}}
{{< /tabs >}}

API servers send the first `ConversionReview` version in the `conversionReviewVersions` list they support.
If none of the versions in the list are supported by the API server, the custom resource definition will not be allowed to be created.
If an API server encounters a conversion webhook configuration that was previously created and does not support any of the `ConversionReview`
versions the API server knows how to send, attempts to call to the webhook will fail.

This example shows the data contained in an `ConversionReview` object
for a request to convert `CronTab` objects to `example.com/v1`:


{{< tabs name="ConversionReview_request" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
{
  "apiVersion": "apiextensions.k8s.io/v1",
  "kind": "ConversionReview",
  "request": {
    # Random uid uniquely identifying this conversion call
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    
    # The API group and version the objects should be converted to
    "desiredAPIVersion": "example.com/v1",
    
    # The list of objects to convert.
    # May contain one or more objects, in one or more versions.
    "objects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "hostPort": "localhost:1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "hostPort": "example.com:2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
{
  # Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
  "apiVersion": "apiextensions.k8s.io/v1beta1",
  "kind": "ConversionReview",
  "request": {
    # Random uid uniquely identifying this conversion call
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    
    # The API group and version the objects should be converted to
    "desiredAPIVersion": "example.com/v1",
    
    # The list of objects to convert.
    # May contain one or more objects, in one or more versions.
    "objects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "hostPort": "localhost:1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1beta1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "hostPort": "example.com:2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{< /tabs >}}

### Response

Webhooks respond with a 200 HTTP status code, `Content-Type: application/json`,
and a body containing a `ConversionReview` object (in the same version they were sent),
with the `response` stanza populated, serialized to JSON.

If conversion succeeds, a webhook should return a `response` stanza containing the following fields:
* `uid`, a new UUID generated by the webhook (Starting with Kubernetes v1.21, the response `uid` is
  generated by the webhook; it replaces the earlier behavior of copying `request.uid`, which is no longer required)
* `result`, set to `{"status":"Success"}`
* `convertedObjects`, containing all of the objects from `request.objects`, converted to `request.desiredVersion`

Example of a minimal successful response from a webhook:

{{< tabs name="ConversionReview_response_success" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
{
  "apiVersion": "apiextensions.k8s.io/v1",
  "kind": "ConversionReview",
  "response": {
    # generated by the webhook; need not match request.uid
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    "result": {
      "status": "Success"
    },
    # Objects must match the order of request.objects, and have apiVersion set to <request.desiredAPIVersion>.
    # kind, metadata.uid, metadata.name, and metadata.namespace fields must not be changed by the webhook.
    # metadata.labels and metadata.annotations fields may be changed by the webhook.
    # All other changes to metadata fields by the webhook are ignored.
    "convertedObjects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "host": "localhost",
        "port": "1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "host": "example.com",
        "port": "2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
{
  # Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
  "apiVersion": "apiextensions.k8s.io/v1beta1",
  "kind": "ConversionReview",
  "response": {
    # generated by the webhook; need not match request.uid
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    "result": {
      "status": "Failed"
    },
    # Objects must match the order of request.objects, and have apiVersion set to <request.desiredAPIVersion>.
    # kind, metadata.uid, metadata.name, and metadata.namespace fields must not be changed by the webhook.
    # metadata.labels and metadata.annotations fields may be changed by the webhook.
    # All other changes to metadata fields by the webhook are ignored.
    "convertedObjects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "host": "localhost",
        "port": "1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "host": "example.com",
        "port": "2345"
      }
    ]
  }
}
```
{{% /tab %}}
{{< /tabs >}}

If conversion fails, a webhook should return a `response` stanza containing the following fields:
* `uid`, a new UUID generated by the webhook (as of v1.21, not copied from the request)
* `result`, set to `{"status":"Failed"}`

{{< warning >}}
Failing conversion can disrupt read and write access to the custom resources,
including the ability to update or delete the resources. Conversion failures 
should be avoided whenever possible, and should not be used to enforce validation
 constraints (use validation schemas or webhook admission instead).
{{< /warning >}}

Example of a response from a webhook indicating a conversion request failed, with an optional message:
{{< tabs name="ConversionReview_response_failure" >}}
{{% tab name="apiextensions.k8s.io/v1" %}}
```yaml
{
  "apiVersion": "apiextensions.k8s.io/v1",
  "kind": "ConversionReview",
  "response": {
    "uid": "<UUID generated by the webhook>",
    "result": {
      "status": "Failed",
      "message": "hostPort could not be parsed into a separate host and port"
    }
  }
}
```
{{% /tab %}}
{{% tab name="apiextensions.k8s.io/v1beta1" %}}
```yaml
{
  # Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
  "apiVersion": "apiextensions.k8s.io/v1beta1",
  "kind": "ConversionReview",
  "response": {
    "uid": "<UUID generated by the webhook>",
    "result": {
      "status": "Failed",
      "message": "hostPort could not be parsed into a separate host and port"
    }
  }
}
```
{{% /tab %}}
{{< /tabs >}}

## Writing, reading, and updating versioned CustomResourceDefinition objects

When an object is written, it is persisted at the version designated as the
storage version at the time of the write. If the storage version changes,
existing objects are never converted automatically. However, newly-created
or updated objects are written at the new storage version. It is possible for an
object to have been written at a version that is no longer served.

When you read an object, you specify the version as part of the path. If you
specify a version that is different from the object's persisted version,
Kubernetes returns the object to you at the version you requested, but the
persisted object is neither changed on disk, nor converted in any way
(other than changing the `apiVersion` string) while serving the request.
You can request an object at any version that is currently served.

If you update an existing object, it is rewritten at the version that is
currently the storage version. This is the only way that objects can change from
one version to another.

To illustrate this, consider the following hypothetical series of events:

1.  The storage version is `v1beta1`. You create an object. It is persisted in
    storage at version `v1beta1`
2.  You add version `v1` to your CustomResourceDefinition and designate it as
    the storage version.
3.  You read your object at version `v1beta1`, then you read the object again at
    version `v1`. Both returned objects are identical except for the apiVersion
    field.
4.  You create a new object. It is persisted in storage at version `v1`. You now
    have two objects, one of which is at `v1beta1`, and the other of which is at
    `v1`.
5.  You update the first object. It is now persisted at version `v1` since that
    is the current storage version.

### Previous storage versions

The API server records each version which has ever been marked as the storage
version in the status field `storedVersions`. Objects may have been persisted
at any version that has ever been designated as a storage version. No objects
can exist in storage at a version that has never been a storage version.

## Upgrade existing objects to a new stored version

When deprecating versions and dropping support, select a storage upgrade
procedure. 

*Option 1:* Use the Storage Version Migrator

1. Run the [storage Version migrator](https://github.com/kubernetes-sigs/kube-storage-version-migrator)
2. Remove the old version from the CustomResourceDefinition `status.storedVersions` field.

*Option 2:* Manually upgrade the existing objects to a new stored version

The following is an example procedure to upgrade from `v1beta1` to `v1`.

1.  Set `v1` as the storage in the CustomResourceDefinition file and apply it
    using kubectl. The `storedVersions` is now `v1beta1, v1`.
2.  Write an upgrade procedure to list all existing objects and write them with
    the same content. This forces the backend to write objects in the current
    storage version, which is `v1`.
2. Remove `v1beta1` from the CustomResourceDefinition `status.storedVersions` field.



````

## Item e4e469b0f6

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-join.md`)

```markdown
Similar to the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init/#init-phases)
command, `kubeadm join phase` allows you to skip a list of phases using the `--skip-phases` flag.
```

### New page

````markdown
---
title: Running kubeadm Workflows in Stages
content_type: concept
weight: 45
---

<!-- overview -->
The kubeadm commands `init`, `join` and `reset` are each made of smaller phases. This page
describes practical patterns for running these workflows in stages, so that you can insert your
own steps between them or recover from a failure part-way through.

<!-- body -->

## Why work in stages

A single `kubeadm init` run performs preflight checks, generates certificates, writes
kubeconfig files, creates static Pod manifests and uploads configuration. In many environments
you need to do something between two of these steps, for example:

* supply certificates that were issued by your own certificate authority,
* review the generated static Pod manifests before the kubelet starts them,
* apply a patch to a manifest before the control plane comes up,
* repeat only the step that failed.

## Listing the phases

Each command has a `phase` subcommand. Run it with `--help` to list the phases that the command
contains:

```shell
kubeadm init phase --help
kubeadm join phase --help
kubeadm reset phase --help
```

Phases are ordered. Some phases contain sub-phases, which you address by joining the
names with a slash, for example `control-plane/apiserver`.

## Skipping phases

The `--skip-phases` flag takes a list of phase names, and it can be repeated or given a
comma-separated list:

```shell
kubeadm init --skip-phases=addon/kube-proxy
kubeadm init --skip-phases=preflight,addon/coredns
```

A common use is to skip the `kube-proxy` add-on when you plan to install a networking
solution that provides its own service proxying.

When you skip a parent phase, all of its sub-phases are skipped too. Skipping a phase that later
phases depend on is allowed, but you are then responsible for supplying what it would have created.

## Dry runs before you commit

Combine the staged approach with a dry run to see what a phase would do without changing the host:

```shell
kubeadm init phase kubeconfig all --dry-run
```

The output lists the files that would be written. This is useful to confirm paths and file names before
making a change on a production machine.

## Resuming after a failure

If `kubeadm init` fails part-way through, you do not have to start from the beginning. The usual
recovery steps are:

1. Read the error message and fix the underlying cause, such as a port that is in use.
2. Run `kubeadm reset` on the node to return it to a clean state.
3. Run the failed phase on its own, then continue with the remaining phases.

Running phases individually also makes it easier to find which step fails, because the error is
tied to one named phase.

## Sharing a configuration between phases

Phase commands accept the same `--config` file as the parent command. Use one configuration file for
every phase so that all steps share the same values for the cluster name, the Service subnet and the
control plane endpoint.

```shell
kubeadm init phase certs all --config kubeadm-config.yaml
kubeadm init phase kubeconfig all --config kubeadm-config.yaml
kubeadm init phase control-plane all --config kubeadm-config.yaml
```

If the files differ between steps, the resulting certificates and manifests can disagree with each
other, and the control plane fails to start.

## Caveats

* Phases are not idempotent in every case. Run a phase twice only after checking what it writes.
* Order matters. Certificates must exist before the kubeconfig files that refer to them.
* After a staged run, check the node with `kubectl get nodes` and the control plane Pods with
  `kubectl get pods -n kube-system`.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.
* Read the [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) reference.

````

## Item cd55df6a0b

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
* To provide an alternative `imageRepository` to be used instead of
  `k8s.gcr.io`.
* To set `useHyperKubeImage` to `true` to use the HyperKube image.
* To provide a specific `imageRepository` and `imageTag` for etcd or DNS add-on.
```

### New page

````markdown
---
title: Preparing Images for Offline kubeadm Installs
content_type: task
weight: 45
---

<!-- overview -->

Some clusters are built on machines that cannot reach the public internet. This page
describes how to list the images kubeadm needs, how to stage them on a private registry
or on local disk, and how to point kubeadm at them. The same steps help when you want
faster, repeatable installs across many machines.

## {{% heading "prerequisites" %}}

* A machine with `kubeadm` installed and access to the registry you plan to copy from.
* A container runtime on every node.
* A private registry that the nodes can reach, or a way to copy files to each node.

<!-- steps -->

## List the images kubeadm requires

The `kubeadm config images list` command prints the images that a control plane node
needs for a given version:

```shell
kubeadm config images list --kubernetes-version v1.20.0
```

The list contains the API server, controller manager, scheduler, proxy, `pause`, etcd
and the DNS add-on images. By default, kubeadm pulls images from `k8s.gcr.io`, and the
names printed by this command reflect that repository unless you override it.

To print the list for a configuration file you intend to use, pass the file:

```shell
kubeadm config images list --config kubeadm-config.yaml
```

Use this form when your configuration sets a custom `imageRepository`, so that the list
matches what `kubeadm init` will request.

## Pre-pull the images

Pulling images before you run `kubeadm init` shortens the time the command takes and lets
you catch network problems early:

```shell
kubeadm config images pull --config kubeadm-config.yaml
```

Run the same command on every node that will host control plane components. Worker
nodes need only the proxy and `pause` images, which are pulled when the node joins.

## Save images to disk

When a node has no registry access at all, export the images on a connected machine and
carry them over as archive files. With a container runtime that provides an image
export command, the steps look like this:

```shell
for image in $(kubeadm config images list --kubernetes-version v1.20.0); do
  file=$(echo "$image" | tr '/:' '__').tar
  <runtime> save -o "$file" "$image"
done
```

Copy the archives to each node and load them with the load command of your runtime.
After loading, kubeadm finds the images locally and does not need to pull them.

## Mirror the images to a private registry

For many nodes, a private registry is easier to manage than archives. Tag each image for
your registry, push it, and then tell kubeadm where to look.

1. Pull each image listed by `kubeadm config images list` on a machine with access.
2. Tag each image with your registry host and path.
3. Push the tagged images.
4. Set the repository in the configuration file:

   ```yaml
   apiVersion: kubeadm.k8s.io/v1beta2
   kind: ClusterConfiguration
   kubernetesVersion: v1.20.0
   imageRepository: registry.internal.example/kubernetes
   ```

5. Run `kubeadm init --config kubeadm-config.yaml`.

Keep the image names and tags identical to those in the original list, with only the
registry host and path changed. kubeadm builds each image reference from
`imageRepository`, the component name, and the version tag.

## Verify before you initialize

Run a preflight check to confirm that the images are available and that nothing else is
missing:

```shell
kubeadm init phase preflight --config kubeadm-config.yaml
```

If an image cannot be found, the output names the full reference that kubeadm tried to
pull. Compare it with the entries in your registry to find a mismatch in a path or tag.

## Tips

* Pin the Kubernetes version explicitly when you stage images, so that the list you
  copied matches the version you install.
* Stage the etcd and DNS images too if your configuration overrides their tags.
* Record the exact list of images in version control, so that other people can
  reproduce the mirror.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Learn about [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
* See the [kubeadm implementation details](/docs/reference/setup-tools/kubeadm/implementation-details/).

````

