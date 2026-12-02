# 7.4 check items, chunk 09 (25 items)

## Item 163de120f3

### Existing text (from `reference/access-authn-authz/rbac.md`)

````markdown
1. Grant a role to an application-specific service account (best practice)

    This requires the application to specify a `serviceAccountName` in its pod spec,
    and for the service account to be created (via the API, application manifest, `kubectl create serviceaccount`, etc.).

    For example, grant read-only permission within "my-namespace" to the "my-sa" service account:

    ```shell
    kubectl create rolebinding my-sa-view \
      --clusterrole=view \
      --serviceaccount=my-namespace:my-sa \
      --namespace=my-namespace
    ```

2. Grant a role to the "default" service account in a namespace

    If an application does not specify a `serviceAccountName`, it uses the "default" service account.

    Note:
    Permissions given to the "default" service account are available to any pod
    in the namespace that does not specify a `serviceAccountName`.

    For example, grant read-only permission within "my-namespace" to the "default" service account:

    ```shell
    kubectl create rolebinding default-view \
      --clusterrole=view \
      --serviceaccount=my-namespace:default \
      --namespace=my-namespace
    ```

    Many [add-ons](/docs/concepts/cluster-administration/addons/) run as the
    "default" service account in the `kube-system` namespace.
    To allow those add-ons to run with super-user access, grant cluster-admin
    permissions to the "default" service account in the `kube-system` namespace.

    Caution:
    Enabling this means the `kube-system` namespace contains Secrets
    that grant super-user access to your cluster's API.

    ```shell
    kubectl create clusterrolebinding add-on-cluster-admin \
      --clusterrole=cluster-admin \
      --serviceaccount=kube-system:default
    ```

3. Grant a role to all service accounts in a namespace

    If you want all applications in a namespace to have a role, no matter what service account they use,
    you can grant a role to the service account group for that namespace.

    For example, grant read-only permission within "my-namespace" to all service accounts in that namespace:

    ```shell
    kubectl create rolebinding serviceaccounts-view \
      --clusterrole=view \
      --group=system:serviceaccounts:my-namespace \
      --namespace=my-namespace
    ```

4. Grant a limited role to all service accounts cluster-wide (discouraged)

    If you don't want to manage permissions per-namespace, you can grant a cluster-wide role to all service accounts.

    For example, grant read-only permission across all namespaces to all service accounts in the cluster:

    ```shell
    kubectl create clusterrolebinding serviceaccounts-view \
      --clusterrole=view \
     --group=system:serviceaccounts
    ```

5. Grant super-user access to all service accounts cluster-wide (strongly discouraged)

    If you don't care about partitioning permissions at all, you can grant super-user access to all service accounts.

    Warning:
    This allows any application full access to your cluster, and also grants
    any user with read access to Secrets (or the ability to create any pod)
    full access to your cluster.

    ```shell
    kubectl create clusterrolebinding serviceaccounts-cluster-admin \
      --clusterrole=cluster-admin \
      --group=system:serviceaccounts
    ```
````

### New page

````markdown
---
title: Pod Identity and ServiceAccounts
content_type: concept
weight: 98
---

<!-- overview -->
This page explains how Pods obtain an identity inside the cluster, how that
identity is chosen, and how it is used for authentication and authorization.

<!-- body -->
## Overview

Processes in a Pod authenticate to the API server as a ServiceAccount. A
ServiceAccount is a namespaced object. Its identity takes the form
`system:serviceaccount:<namespace>:<name>`, and RBAC rules can be bound to it like
to any other subject.

## Choosing the account for a Pod

Set the account in the Pod specification with `serviceAccountName`:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: reporter
spec:
  serviceAccountName: report-runner
  containers:
  - name: main
    image: example/reporter:2.0
```

If a pod does not specify a `serviceAccountName`, it uses the service account that
has the same name as its namespace. For a Pod in the `payments` namespace, this is
a ServiceAccount named `payments`. The account is created together with the
namespace.

The ServiceAccount must exist before the Pod is created. A Pod that names a
missing account is rejected by the admission controller.

## Tokens for Pods

The credential for the identity is a signed token. It is mounted into each
container at:

```
/var/run/secrets/kubernetes.io/serviceaccount/token
```

Client libraries read this file automatically, so applications that use an
official library need no extra configuration to call the API server.

To skip the mount for Pods that never use the API, set
`automountServiceAccountToken: false` on the Pod or on the ServiceAccount.

## Granting permissions

Permissions come from RBAC. Bind a Role to the account within a namespace:

```shell
kubectl create rolebinding reporter-read \
  --role=pod-reader \
  --serviceaccount=payments:report-runner \
  -n payments
```

Test the result:

```shell
kubectl auth can-i get pods \
  --as=system:serviceaccount:payments:report-runner -n payments
```

## Cross-namespace access

A ServiceAccount lives in one namespace, but a ClusterRoleBinding or a
RoleBinding in another namespace can refer to it. Name the namespace of the
account in the subject:

```yaml
subjects:
- kind: ServiceAccount
  name: report-runner
  namespace: payments
```

Use this sparingly, because it spreads permissions beyond the account's own
namespace.

## Groups for ServiceAccounts

Each ServiceAccount is a member of two groups:

* `system:serviceaccounts`, for all accounts in the cluster.
* `system:serviceaccounts:<namespace>`, for all accounts in one namespace.

Bindings to these groups apply to every member, so grant them with care.

## Image pull secrets

A ServiceAccount may list `imagePullSecrets`. Pods that run as the account and do
not list their own receive these entries, which keeps registry credentials out of
Pod templates.

## Auditing

Audit log entries carry the full ServiceAccount username. Filter on the prefix
`system:serviceaccount:` to review what workloads did, and group by namespace to
find noisy applications.

```shell
grep 'system:serviceaccount:payments' /var/log/kubernetes/audit.log
```

## Troubleshooting

* `Forbidden` with a ServiceAccount username means the account lacks a binding for
  the verb and resource in the message.
* A missing token file usually means mounting was disabled.
* A Pod that is rejected for an unknown account needs the account created first.

## {{% heading "whatsnext" %}}

* Read [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Read [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).

````

## Item 803f31bb7d

### Existing text (from `tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`)

```markdown
CustomResources store structured data in custom fields (alongside the built-in
fields `apiVersion`, `kind` and `metadata`, which the API server validates
implicitly). With [OpenAPI v3.0 validation](#validation) a schema can be
specified, which is validated during creation and updates, compare below for
details and limits of such a schema.
```

### New page

````markdown
---
title: Validating Custom Resources
content_type: concept
weight: 16
---

<!-- overview -->
A CustomResourceDefinition (CRD) tells the API server which objects your extension accepts. This page describes how validation of custom resources is configured, which keywords are available, and how to test a schema before you publish it.

<!-- body -->
## Where the schema lives

Each version listed under `spec.versions` of a CRD carries its own schema. CustomResourceDefinition validation schemas use OpenAPI v2.0, and the API server evaluates every create and update request against the schema of the version being written.

Because each version has a separate schema, a field can exist in one version and be missing from another. Keep schemas compatible where possible, so that conversion between versions does not lose data.

## Describing structure

A schema that describes every field is easier to validate and document. Give each property a type, and set limits where they make sense:

```yaml
schema:
  type: object
  properties:
    spec:
      type: object
      required: ["schedule"]
      properties:
        schedule:
          type: string
        retries:
          type: integer
          minimum: 0
          maximum: 10
        targets:
          type: array
          maxItems: 20
          items:
            type: string
```

Limits such as `minimum`, `maximum` and `maxItems` protect the API server and etcd from oversized objects, and they give users an immediate error rather than a failure inside your controller.

## Validation keywords

These keywords cover most needs:

- `enum` restricts a string to a fixed list of values.
- `pattern` applies a regular expression to a string. Keep expressions simple and anchor them with `^` and `$`.
- `format` documents common string shapes, such as `date-time`.
- `nullable: true` allows an explicit `null` for a typed field.
- `required` lists the properties that must be present in an object.

Write a `description` for every property. The text appears in the output of `kubectl explain` and in generated API documentation.

## Unknown fields

Fields that are not described in a structural schema are pruned when an object is stored. If part of your object holds free-form data, mark that subtree:

```yaml
config:
  type: object
  x-kubernetes-preserve-unknown-fields: true
```

When every value in a map has the same type, describe it with `additionalProperties` instead. The values then remain validated.

## Lists and server-side apply

When several clients modify the same object with server-side apply, the API server needs to know how to merge lists. Two markers describe this:

- `x-kubernetes-list-type: map` with `x-kubernetes-list-map-keys` treats a list of objects as a map keyed by the named fields.
- `x-kubernetes-list-type: set` treats a list of scalars as a set, which rejects duplicates.

Choose these markers when you first design the schema, because clients that write the list in different ways can otherwise overwrite each other's entries.

## Defaults

The `default` keyword fills in a missing field. Defaults must pass validation themselves, and they apply only within a structural schema. Use defaults for values that are almost always the same.

## Testing a schema

Exercise the CRD with valid and invalid examples before you publish it:

```shell
kubectl apply -f crd.yaml
kubectl apply -f valid-example.yaml
kubectl apply -f invalid-example.yaml --dry-run=server
```

A server-side dry run reports validation failures without storing anything. Keep these examples in your repository and run them in continuous integration.

## Common pitfalls

- Omitting `type` on a property, which makes the schema non-structural and the CRD invalid.
- Using very large enumerations or deeply nested arrays, which raises the cost of validating each request.
- Relying on defaults to hide a required decision from users.

## Beyond schema validation

Some rules cannot be expressed in a schema, for example a check that compares two fields or consults other objects. For these rules, add a validating admission webhook to your extension. Keep the schema as strict as it can be, and let the webhook handle only the remaining cases.

## {{% heading "whatsnext" %}}

* Read about [CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
* Read about [Custom Resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/).

````

## Item 73479eb08f

### Existing text (from `concepts/overview/working-with-objects/object-management.md`)

```markdown
Warning:
The imperative `replace` command replaces the existing
spec with the newly provided one, dropping all changes to the object missing from
the configuration file. This approach should not be used with resource
types whose specs are updated independently of the configuration file.
Services of type `LoadBalancer`, for example, have their `externalIPs` field updated
independently from the configuration by the cluster.
```

### New page

````markdown
---
title: Imperative Management of Kubernetes Objects Using Configuration Files
content_type: task
weight: 40
---

<!-- overview -->
Kubernetes objects can be created, updated, and deleted by using the `kubectl`
command-line tool along with an object configuration file written in YAML or JSON.
This document explains how to define and manage objects using configuration files.


## {{% heading "prerequisites" %}}


Install [`kubectl`](/docs/tasks/tools/install-kubectl/).

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}



<!-- steps -->

## Trade-offs

The `kubectl` tool supports three kinds of object management:

* Imperative commands
* Imperative object configuration
* Declarative object configuration

See [Kubernetes Object Management](/docs/concepts/overview/working-with-objects/object-management/)
for a discussion of the advantages and disadvantage of each kind of object management.

## How to create objects

You can use `kubectl create -f` to create an object from a configuration file.
Refer to the [kubernetes API reference](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/)
for details.

* `kubectl create -f <filename|url>`

## How to update objects

{{< warning >}}
Updating objects with the `replace` command drops all
parts of the spec not specified in the configuration file.  This
should not be used with objects whose specs are partially managed
by the cluster, such as Services of type `LoadBalancer`, where
the `externalIPs` field is managed through the configuration file.
Starting with Kubernetes v1.21, `externalIPs` is no longer managed independently
from the configuration; the field is part of the configuration file, so
`replace` keeps it and it does not need to be copied from the live object.
{{< /warning >}}

You can use `kubectl replace -f` to update a live object according to a
configuration file.

* `kubectl replace -f <filename|url>`

## How to delete objects

You can use `kubectl delete -f` to delete an object that is described in a
configuration file.

* `kubectl delete -f <filename|url>`

{{< note >}}
If configuration file has specified the `generateName` field in the `metadata`
section instead of the `name` field, you cannot delete the object using
`kubectl delete -f <filename|url>`.
You will have to use other flags for deleting the object. For example:

```shell
kubectl delete <type> <name>
kubectl delete <type> -l <label>
```
{{< /note >}}

## How to view an object

You can use `kubectl get -f` to view information about an object that is
described in a configuration file.

* `kubectl get -f <filename|url> -o yaml`

The `-o yaml` flag specifies that the full object configuration is printed.
Use `kubectl get -h` to see a list of options.

## Limitations

The `create`, `replace`, and `delete` commands work well when each object's
configuration is fully defined and recorded in its configuration
file. However when a live object is updated, and the updates are not merged
into its configuration file, the updates will be lost the next time a `replace`
is executed. This can happen if a controller, such as
a HorizontalPodAutoscaler, makes updates directly to a live object. Here's
an example:

1. You create an object from a configuration file.
1. Another source updates the object by changing some field.
1. You replace the object from the configuration file. Changes made by
the other source in step 2 are lost.

If you need to support multiple writers to the same object, you can use
`kubectl apply` to manage the object.

## Creating and editing an object from a URL without saving the configuration

Suppose you have the URL of an object configuration file. You can use
`kubectl create --edit` to make changes to the configuration before the
object is created. This is particularly useful for tutorials and tasks
that point to a configuration file that could be modified by the reader.

```shell
kubectl create -f <url> --edit
```

## Migrating from imperative commands to imperative object configuration

Migrating from imperative commands to imperative object configuration involves
several manual steps.

1. Export the live object to a local object configuration file:

    ```shell
    kubectl get <kind>/<name> -o yaml > <kind>_<name>.yaml
    ```

1. Manually remove the status field from the object configuration file.

1. For subsequent object management, use `replace` exclusively.

    ```shell
    kubectl replace -f <kind>_<name>.yaml
    ```

## Defining controller selectors and PodTemplate labels

{{< warning >}}
Updating selectors on controllers is strongly discouraged.
{{< /warning >}}

The recommended approach is to define a single, immutable PodTemplate label
used only by the controller selector with no other semantic meaning.

Example label:

```yaml
selector:
  matchLabels:
      controller-selector: "apps/v1/deployment/nginx"
template:
  metadata:
    labels:
      controller-selector: "apps/v1/deployment/nginx"
```



## {{% heading "whatsnext" %}}


* [Managing Kubernetes Objects Using Imperative Commands](/docs/tasks/manage-kubernetes-objects/imperative-command/)
* [Managing Kubernetes Objects Using Object Configuration (Declarative)](/docs/tasks/manage-kubernetes-objects/declarative-config/)
* [Kubectl Command Reference](/docs/reference/generated/kubectl/kubectl-commands/)
* [Kubernetes API Reference](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/)



````

## Item 4201f154e8

### Existing text (from `tasks/administer-cluster/cpu-management-policies.md`)

```markdown
* [`none`](#none-policy): the default policy.
* [`static`](#static-policy): allows pods with certain resource characteristics to be
  granted increased CPU affinity and exclusivity on the node.
```

### New page

````markdown
---
title: Node Resource Management Overview
content_type: concept
weight: 35
---

<!-- overview -->

This page gives a high-level summary of the resource management features that
the kubelet provides on each node. It is intended for cluster administrators
who plan capacity and placement for workloads with different performance needs.

<!-- body -->

## Resource managers in the kubelet

The kubelet contains several cooperating components that influence where and
how a container runs on a node:

* The CPU Manager assigns CPUs to containers.
* The Memory and Device managers handle memory and device allocation.
* The Topology Manager coordinates the others so that resources come from the
  same NUMA node.

Each component is configured through kubelet flags or through the kubelet
configuration file. The rest of this page covers how the CPU Manager chooses
its behavior.

## CPU Manager policies

The CPU Manager policy is selected with the `--cpu-manager-policy` kubelet
option. Two policies are supported:

* `static`: the default policy. It grants Pods in the Guaranteed QoS class
  with integer CPU requests exclusive use of whole CPUs.
* `none`: leaves CPU placement to the operating system scheduler and
  provides no affinity.

Because `static` is the default policy, a node that does not set the option
still gives exclusive CPUs to eligible containers. Administrators who want the
operating system scheduler to decide placement set `--cpu-manager-policy=none`
explicitly in the kubelet configuration.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
# Leave this field unset to use the default (static) policy.
cpuManagerPolicy: static
reservedSystemCPUs: "0,1"
```

## Reserving CPUs

With the `static` policy you must reserve some CPUs for system daemons and
for the kubelet itself. Use one of these options:

* `--kube-reserved`
* `--system-reserved`
* `--reserved-cpus`

The reserved CPUs are excluded from the pool that is handed out exclusively.
The remaining CPUs form the shared pool used by all other containers.

## Topology Manager policies

The Topology Manager has its own policy setting, `--topology-manager-policy`.
The available values are:

* `static` (default): hints are merged and Pods are admitted as long as the
  node can provide the requested resources.
* `best-effort`: the preferred hint is stored, and the Pod is admitted
  whether or not alignment succeeded.
* `restricted`: only Pods with a preferred alignment are admitted.
* `single-numa-node`: only Pods that fit in a single NUMA node are admitted.

The policy applies to every Pod on the node. Choose it according to how
strictly your workloads need their CPUs and devices to share a NUMA node.

## Choosing a policy

Use the following checklist when you plan a node pool:

1. Identify which workloads are sensitive to CPU migration or cache effects.
2. Put those workloads into the Guaranteed QoS class with whole-CPU requests.
3. Select a CPU Manager policy that gives them exclusive CPUs.
4. Select a Topology Manager policy that matches your alignment needs.
5. Test with a representative load before you roll the change out to the
   whole pool.

## Observing the effect

You can check the CPUs assigned to a container by reading its process status
file on the node:

```shell
grep Cpus_allowed_list /proc/<container-pid>/status
```

The kubelet also logs each admission decision. Use `journalctl -u kubelet`
and search for `cpumanager` or `topologymanager`.

## {{% heading "whatsnext" %}}

* Read about [Guaranteed Quality of Service](/docs/tasks/configure-pod-container/quality-service-pod/).
* Learn how to [reserve compute resources for system daemons](/docs/tasks/administer-cluster/reserve-compute-resources/).
* Review the node capacity and allocatable resources reported by your nodes.

````

## Item d6501abc7b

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

In Kubernetes v1.20.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
automatically renew the kubeadm managed certificates on this node, including those stored in kubeconfig files.
Starting with Kubernetes v1.21, v1.20.0 is the first release with this behavior; the v1.15.0 threshold
is no longer used, and releases before v1.20.0 do not renew certificates during an upgrade.
To opt-out, it is possible to pass the flag `--certificate-renewal=false`. For more details about certificate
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

## Item 88995e2a15

### Existing text (from `concepts/configuration/configmap.md`)

```markdown
Starting from v1.19, you can add an `immutable` field to a ConfigMap
definition to create an [immutable ConfigMap](#configmap-immutable).
```

### New page

````markdown
---
title: Rolling Out Configuration Changes Safely
content_type: concept
weight: 25
---

<!-- overview -->

Configuration data stored in ConfigMaps and Secrets often changes more
frequently than the container images that consume it. This page describes
patterns for rolling out configuration changes in a controlled way, and how
the `immutable` field fits into those patterns.

<!-- body -->

## Why configuration rollouts need care

A Pod that mounts a ConfigMap as a volume sees key changes after the kubelet
sync period plus cache propagation delay. Different Pods may therefore observe
a change at different moments, and a Pod that reads its configuration only at
startup may never observe it. If the change is faulty, every Pod that picks it
up is affected at once, which is hard to roll back.

## Version the object name

A common pattern is to treat each configuration revision as a separate object
and put the revision in the name:

```shell
kubectl create configmap app-config-v2 --from-file=./config/
```

The Deployment then refers to `app-config-v2` in its Pod template. To roll out
a change, you create a second object, edit the Pod template to point at it, and
let the Deployment perform an ordinary rolling update. Rolling back is an edit
of the Pod template back to the previous name, which uses the standard
Deployment rollback mechanics.

## Combine versioned names with immutable objects

Versioned names work well together with the `immutable` field. Because an
immutable ConfigMap or Secret cannot be modified, a revision that a Deployment
refers to can never change underneath running Pods. Set the field when you
create the object:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config-v2
data:
  log-level: "info"
immutable: true
```

Once `immutable` is set to `true`, you cannot set it back to `false`, and you
cannot change the `data` or `binaryData` fields. The only permitted way to
change the content is to delete the object and create it again with the same
name, or, preferably, to create an object with a different name.

{{< note >}}
Deleting and recreating an immutable object does not affect Pods that already
mounted the old one. Those Pods keep referring to the old content until they are
restarted, so recreate Pods after you recreate the object.
{{< /note >}}

## Derive the name from the content

Rather than numbering revisions by hand, you can derive the suffix from the
content. Many tools compute a hash of the data and append it to the object
name, then rewrite references to it in the Pod template. Two identical
configurations produce the same name, so no extra object is created, and any
difference produces a different name and therefore triggers a rolling update.

You can approximate this in a shell script:

```shell
HASH=$(cat config/* | sha256sum | cut -c1-8)
kubectl create configmap app-config-$HASH --from-file=./config/
```

## Clean up old revisions

Versioned objects accumulate. Because nothing in the cluster garbage-collects a
ConfigMap that is no longer referenced, you should remove old revisions
yourself. A practical approach is to keep the current revision and the most
recent earlier revision, so a Deployment rollback still finds its
configuration, and delete the rest.

Before deleting, check whether any Pod still refers to a revision:

```shell
kubectl get pods -o json | grep app-config-v1
```

You can also set an `ownerReference` on each revision that points to the
Deployment, so the revisions are removed when the Deployment is deleted.

## Choosing between mutable and immutable objects

Mutable ConfigMaps remain the better fit when you want running Pods to pick up
changes without a restart, for example for a feature flag file that an
application re-reads periodically. Immutable objects suit configuration that
must stay consistent for the lifetime of a Pod. Both approaches can be used in
one cluster, and you can choose per workload.

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/).
* Read about [Secrets](/docs/concepts/configuration/secret/).
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/).

````

## Item 70350e8a22

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
For the template's [restart policy](/docs/concepts/workloads/Pods/pod-lifecycle/#restart-policy) field,
`.spec.template.spec.restartPolicy`, the only allowed value is `Always`, which is the default.
```

### New page

````markdown
---
title: Pod Restart Behavior in Workload Controllers
content_type: concept
weight: 85
---

<!-- overview -->

Every Pod managed by a workload controller is restarted by the
{{< glossary_tooltip text="kubelet" term_id="kubelet" >}} when its containers exit.
This page describes how that restart behavior works in practice, and how to observe it,
so that you can tell a healthy restart cycle from a crash loop.

<!-- body -->

## Who restarts what

There are two levels of recovery in a cluster:

* The kubelet restarts **containers** inside a Pod, on the same node, according to the
  Pod's `restartPolicy`.
* The workload controller (a Deployment, ReplicaSet, DaemonSet or ReplicationController)
  replaces **Pods** that have been deleted, evicted, or that have disappeared along with
  their node.

The two mechanisms are independent. A container can restart many times without the
controller creating a replacement Pod, and a controller can create a replacement Pod
without any container restart having happened.

For the long-running controllers listed above, the `restartPolicy` in the Pod template is
`Always`, which is also the default when the field is omitted.

## Restart back-off

When a container keeps failing, the kubelet does not restart it in a tight loop. It applies
an exponential back-off delay between restarts, starting at ten seconds and doubling each time
(20s, 40s, and so on), capped at five minutes. The delay is reset after a container has run
for ten minutes without problems.

The back-off is visible in the Pod status as the `CrashLoopBackOff` reason. It is a
description of the waiting period, not a separate failure.

## Observing restarts

The `RESTARTS` column of `kubectl get pods` shows how many times the kubelet has restarted
containers in the Pod:

```shell
kubectl get pods -l app=my-app
```
```
NAME                      READY   STATUS             RESTARTS   AGE
my-app-5d59d67564-7xk2p   0/1     CrashLoopBackOff   6          9m
```

For the reason behind the last exit, look at the container's last state:

```shell
kubectl describe pod my-app-5d59d67564-7xk2p
```

Look for the `Last State` block, which lists the exit code, the reason (for example
`Error` or `OOMKilled`) and the start and finish times of the previous run.

To read the output of the container that crashed, rather than the one that is currently
starting, use the `--previous` flag:

```shell
kubectl logs my-app-5d59d67564-7xk2p --previous
```

## Restart counts and rollouts

Restarts of a container do not create a ReplicaSet revision and are not counted as a
rollout. A rollout is triggered only by a change to the Pod template. If you want a rollout
without editing the template contents, you can annotate the template, which modifies it and
causes the controller to create replacement Pods.

## Tips for reducing noisy restarts

* Set a [liveness probe](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
  with a generous `initialDelaySeconds`, or use a startup probe for slow-starting applications,
  so the kubelet does not kill a container that is still initializing.
* Set memory limits based on measured usage, since containers that exceed their limit are
  terminated and restarted.
* Handle the `SIGTERM` signal in your application so that shutdowns are clean and
  quick.
* Alert on a rising restart count rather than on any single restart.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/)
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/)
* Learn about [DaemonSets](/docs/concepts/workloads/controllers/daemonset/)

````

## Item cc23b53666

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-certs.md`)

```markdown
To activate the built-in signer, you must pass the `--cluster-signing-cert-file` and `--cluster-signing-key-file` flags.
```

### New page

````markdown
---
title: Plan the Signing Setup for Cluster Certificates
content_type: task
weight: 45
---

<!-- overview -->
This page describes the choices a cluster administrator makes when preparing
the certificate signing path of a cluster, and lists the settings of the
controller manager that take part in it.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

* Access to a control plane node.
* A Certificate Authority (CA) certificate and its private key.

<!-- steps -->

## How signing works

When a client creates a CertificateSigningRequest (CSR), an approver decides
whether the request is acceptable. After approval, a signer issues the
certificate and stores it in the status of the CSR. The Kubernetes controller
manager contains a default signer for the standard signer names.

## Enable the built-in signer

To enable the built-in signer, pass the `--cluster-signing-cert-file` and
`--cluster-signing-private-key-file` parameters to the controller manager. The
first flag takes the path of the CA certificate. The second flag takes the path
of the matching CA private key.

```shell
kube-controller-manager \
  --cluster-signing-cert-file=/etc/kubernetes/pki/ca.crt \
  --cluster-signing-private-key-file=/etc/kubernetes/pki/ca.key
```

Both flags are required. With only one of them, the controller manager cannot
sign requests.

## Protect the CA key

The private key given to the controller manager can issue certificates that the
whole cluster trusts. Treat it accordingly:

* Store the key on control plane nodes only.
* Set the file mode so that only the user running the controller manager can
  read it.
* Keep an offline, encrypted backup of the key and the certificate.
* Do not copy the key into container images or into ConfigMaps.

## Choose the certificate lifetime

The controller manager issues certificates with a validity that is set by the
`--cluster-signing-duration` flag. The default is one year. Pick a value that
fits how often your components renew their certificates.

| Use case                    | Suggested duration |
|-----------------------------|--------------------|
| Short-lived test cluster    | `24h`              |
| Cluster with kubelet rotation | `720h`           |
| Cluster without rotation    | `8760h`            |

## Check the result

After you start the controller manager with the flags above, create a CSR and
approve it:

```shell
kubectl certificate approve my-request
kubectl get csr my-request
```

The `CONDITION` column shows `Approved,Issued` once the signer has written the
certificate.

If the request stays in the `Approved` state, check the following:

1. The paths passed to the flags are correct.
2. The files are readable by the controller manager.
3. The certificate and key are a matching pair.
4. The `signerName` of the request is one that the built-in signer handles.

## Kubeadm clusters

On a cluster created by kubeadm, the signing flags are part of the static Pod
manifest of the controller manager, at
`/etc/kubernetes/manifests/kube-controller-manager.yaml`. The kubelet restarts
the Pod when you edit the file. The CA files are placed in
`/etc/kubernetes/pki` and are mounted into the Pod.

If you run the control plane in a different way, add the flags to the unit file
or the container arguments that start the controller manager, and restart the
component.

## Alternatives to the built-in signer

You can leave the signing flags unset and run an external signer that watches
for approved CSR objects. An external signer should use a distinct signer name
and should have its own RBAC rule that grants the `sign` verb for that name.

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)
* Read [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
* Read [Manual Rotation of CA Certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/)

````

## Item 2639cd6f6b

### Existing text (from `concepts/overview/working-with-objects/annotations.md`)

```markdown
The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.
```

### New page

````markdown
---
title: Choosing Between Labels and Annotations
content_type: concept
weight: 45
---

<!-- overview -->

Labels and annotations both attach metadata to Kubernetes objects, but they serve different
purposes. This page explains how to decide which one to use, how to design keys that stay
manageable as a cluster grows, and how to inspect both from the command line.

<!-- body -->

## Different jobs

Use **labels** to identify and select objects. Controllers, Services and `kubectl` filter on
labels, so every label value takes part in queries.

Use **annotations** to attach non-identifying information that tools or people read.
Annotations are never used to select objects, so they can hold larger and less structured values.

| Question | Label | Annotation |
|----------|-------|------------|
| Can a selector match on it? | Yes | No |
| Typical size | Short | Short or long |
| Value restrictions | 63 characters, limited character set | Any string |
| Typical use | Grouping, rollout selection | Build info, contact details, tool hints |

## Key design

Both labels and annotations use keys with an optional prefix and a required name. The
`kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.

For keys that your own organization defines, follow these guidelines:

1. Use a prefix that you control, such as a DNS name owned by your team, so that keys from
   different tools do not collide.
2. Keep the name segment short and descriptive, for example `owner` or `build-id`.
3. Document each key in one place, with the allowed values and the tool that reads it.
4. Prefer one key with a structured value over many keys that are always set together.

## Examples

Here is a Pod that uses a label for selection and annotations for information:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: billing-api
  labels:
    app: billing
    tier: backend
  annotations:
    example.com/owner: "payments-team"
    example.com/runbook: "https://wiki.example.com/runbooks/billing"
spec:
  containers:
  - name: api
    image: nginx:1.19
```

Select the Pod by label:

```shell
kubectl get pods -l app=billing,tier=backend
```

Print the annotations of the same Pod:

```shell
kubectl get pod billing-api -o jsonpath='{.metadata.annotations}'
```

## Changing metadata on live objects

Add or modify a label:

```shell
kubectl label pod billing-api release=stable
```

Overwrite an existing label value by adding the `--overwrite` flag. Remove a label by
appending a dash to the key:

```shell
kubectl label pod billing-api release-
```

Annotations work the same way with `kubectl annotate`:

```shell
kubectl annotate pod billing-api example.com/owner=platform-team --overwrite
```

## Common mistakes

* **Storing large values in labels.** Labels are indexed by the API server. Put long text in an annotation.
* **Selecting on an annotation.** Selectors only see labels. If you need to select on a
  piece of information, make it a label.
* **Changing the labels of a Deployment's selector.** The selector of a Deployment is
  immutable in most API versions, so choose its labels carefully before you create it.
* **Inconsistent key names.** Keys such as `Owner`, `owner` and `team-owner` mean three
  different things to a script.

## Audit your keys

To find which annotation keys are in use across a namespace, list them with `jsonpath`:

```shell
kubectl get pods -o jsonpath='{range .items[*]}{.metadata.annotations}{"\n"}{end}'
```

Run the equivalent for labels with `--show-labels`:

```shell
kubectl get pods --show-labels
```

Review the output periodically and remove keys that no tool reads.

## {{% heading "whatsnext" %}}

* Read [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/).
* Read [Annotations](/docs/concepts/overview/working-with-objects/annotations/).
* Read [Recommended Labels](/docs/concepts/overview/working-with-objects/common-labels/).

````

## Item 0008fc4392

### Existing text (from `reference/access-authn-authz/authentication.md`)

```markdown
When enabled, requests that are not rejected by other configured authentication methods are
treated as anonymous requests, and given a username of `system:anonymous` and a group of
`system:unauthenticated`.
```

### New page

````markdown
---
title: Auditing Anonymous Access to the API Server
content_type: concept
weight: 60
---

<!-- overview -->

This page explains how to find out whether unauthenticated requests are
accepted by your API server, what they are allowed to do, and how to reduce
their reach. It extends [Authenticating](/docs/reference/access-authn-authz/authentication/)
and [Using ABAC Authorization](/docs/reference/access-authn-authz/abac/).

<!-- body -->

## How anonymous requests are handled

When anonymous requests are enabled and a request is not rejected by another
authenticator, the API server treats it as coming from the user
`system:anonymous` and places it in the group `system:unauthenticated`.
Authorization then decides what the request may do.

Anonymous access is controlled by the `--anonymous-auth` flag of the API
server. The flag is `true` by default for authorization modes other than
`AlwaysAllow`. Some health checks and bootstrap flows depend on it, so
disabling it blindly can break them.

## Test what an anonymous caller can do

Send a request without credentials from a machine that can reach the API
server:

```shell
curl -k https://<api-server>:6443/api
curl -k https://<api-server>:6443/healthz
curl -k https://<api-server>:6443/api/v1/namespaces/default/pods
```

The first two usually succeed because RBAC grants some discovery and health
endpoints to every caller. The last one is expected to return `403 Forbidden`.
An answer with pod data indicates that anonymous callers are over-permitted.

## Ask the authorizer directly

You can check access for the anonymous identity with impersonation if your own
account has permission to impersonate:

```shell
kubectl auth can-i list pods \
  --as=system:anonymous --as-group=system:unauthenticated
```

Run the same check for other verbs and resources that matter to you, such as
`get secrets` and `create pods`.

## Find bindings that include anonymous callers

List role bindings that refer to the unauthenticated group or user:

```shell
kubectl get clusterrolebindings,rolebindings -A -o json | \
  jq -r '.items[] | select(.subjects[]? | .name=="system:unauthenticated"
  or .name=="system:anonymous") | .metadata.name'
```

Review every result. The default discovery bindings are expected. Anything
that grants access to workloads or secrets is not.

## Read the audit log

If you enable auditing, anonymous requests are recorded with the user name
`system:anonymous`. Filter the log for it:

```shell
grep '"username":"system:anonymous"' /var/log/kubernetes/audit.log | head
```

Look for repeated attempts against sensitive paths. A burst of `403` responses
from one source address usually indicates scanning.

## Reduce the exposure

1. Restrict network access to the API server port to trusted networks.
2. Remove bindings that grant more than discovery to anonymous callers.
3. Disable anonymous requests with `--anonymous-auth=false` if your
   cluster components do not need them. Verify the health probes of your load
   balancer first, because they often use anonymous access.
4. Enable audit logging and review it regularly.

## Anonymous access with ABAC

With the ABAC authorization mode, a policy line that sets `group` to
`system:unauthenticated` applies to every anonymous caller. Keep these lines
narrow and read-only:

```json
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated", "readonly": true, "nonResourcePath": "/healthz"}}
```

Restricting the path to a single health endpoint keeps the policy from exposing
resource data.

## {{% heading "whatsnext" %}}

* Read about [RBAC authorization](/docs/reference/access-authn-authz/rbac/).
* Learn how to [configure audit logging](/docs/tasks/debug-application-cluster/audit/).

````

## Item c970db345c

### Existing text (from `concepts/overview/working-with-objects/annotations.md`)

```markdown
The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.
```

### New page

````markdown
---
title: Metadata Conventions for Cluster Objects
content_type: concept
weight: 50
---

<!-- overview -->

Consistent metadata makes a cluster easier to operate. This page describes conventions for
object names, namespaces, labels and annotations, and how to apply them in a team setting.

<!-- body -->

## Object names

Names identify an object within its namespace and resource type. Most resources require
a DNS subdomain name: lowercase alphanumeric characters, `-` or `.`, beginning and ending
with an alphanumeric character, with at most 253 characters in total.

Some resources need the stricter DNS label form, which allows at most 63 characters and no dots.
Check the API reference of a resource if a name is rejected.

## Namespaces

Use namespaces to divide a cluster between teams or environments. A namespace is also the
scope for resource quotas and many access control rules.

```shell
kubectl create namespace team-a
kubectl get all --namespace=team-a
```

## Label and annotation keys

Keys for both labels and annotations have an optional prefix and a required name, separated
by a slash. The prefix must be a DNS subdomain. The name segment is limited to 63 characters
and may contain alphanumerics, `-`, `_` and `.`.

The `kubernetes.org/` and `k8s.org/` prefixes are reserved for Kubernetes core components.
Choose a prefix of your own for keys that your tools define, for example a domain
that your organization owns.

Keys with no prefix are presumed to be private to the user. Automated tools that add
metadata to objects owned by someone else should always use a prefix.

## Recommended label set

A small, shared set of labels makes dashboards and queries uniform across applications:

| Key | Example | Meaning |
|-----|---------|---------|
| `app` | `billing` | Name of the application |
| `tier` | `backend` | Architectural layer |
| `environment` | `staging` | Deployment environment |
| `release` | `stable` | Release track |

Apply them in the metadata of your manifests:

```yaml
metadata:
  name: billing-api
  labels:
    app: billing
    tier: backend
    environment: staging
    release: stable
```

## Using selectors

Selectors choose objects by label. Equality-based and set-based forms are both available:

```shell
kubectl get pods -l environment=staging
kubectl get pods -l 'tier in (backend,cache)'
kubectl get pods -l 'release notin (canary)'
```

Services and workload controllers use the same selector syntax in their specs, with
`matchLabels` and `matchExpressions`.

## Annotations for tools

Use annotations for information that people or tools read but that does not identify an
object: build identifiers, contact details, links to documentation, or hints for an
external controller.

```yaml
metadata:
  annotations:
    example.com/build-id: "20210112.4"
    example.com/contact: "team-mailing-list"
```

Annotation values can be larger than label values, so use them for descriptive text.

## Governance practices

1. Write down the key conventions in a short document that every team can read.
2. Add an admission policy or a CI check that rejects manifests missing the shared labels.
3. Review the set of keys in use every quarter and remove those nobody reads.
4. Keep ownership information in an annotation so that on-call staff know whom to contact.

## Inspecting metadata

```shell
kubectl get pods --show-labels
kubectl describe pod billing-api
kubectl get pod billing-api -o yaml
```

The `describe` output lists labels and annotations together near the top.

## {{% heading "whatsnext" %}}

* Read [Names and IDs](/docs/concepts/overview/working-with-objects/names/).
* Read [Namespaces](/docs/concepts/overview/working-with-objects/namespaces/).
* Read [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/).

````

## Item 11222cd750

### Existing text (from `concepts/configuration/pod-priority-preemption.md`)

```markdown
Note:
Kubernetes already ships with two PriorityClasses:
`system-cluster-critical` and `system-node-critical`.
These are common classes and are used to [ensure that critical components are always scheduled first](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/).
```

### New page

````markdown
---
title: Auditing Priority and Protecting Cluster Add-ons
content_type: task
weight: 70
---

<!-- overview -->

This page shows how cluster administrators can inspect the priority settings of a
cluster, check which Pods run with elevated priority, and limit who is allowed to
use the highest priorities. It builds on
[Guaranteed Scheduling For Critical Add-On Pods](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/).

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read cluster-scoped resources, and for the later steps,
permission to create ResourceQuota objects.

<!-- steps -->

## Inspect the priority classes in your cluster

PriorityClass is a cluster-scoped resource in the `scheduling.k8s.io` API group.
List all of them with:

```shell
kubectl get priorityclasses
```

The output shows the name, the integer value, and whether the class is the global
default. Every cluster contains the two built-in classes `system-cluster-critical` and
`system-node-critical`, next to any classes that you or your platform team created.

To see the full definition of a class, including its description and its
`preemptionPolicy`:

```shell
kubectl get priorityclass system-node-critical -o yaml
```

The built-in classes have very large values, higher than any value that you may
assign to your own classes. Values above one billion are reserved for system use,
and the API server rejects a user-defined PriorityClass that tries to use one.

## Find Pods that run with elevated priority

Each Pod records the resolved integer value in `spec.priority`, in addition to the
name of the class in `spec.priorityClassName`. You can list both for every Pod in
the cluster:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NAMESPACE:.metadata.namespace,NAME:.metadata.name,CLASS:.spec.priorityClassName,PRIORITY:.spec.priority
```

Review the result regularly. Pods that use a high priority can evict others when
the cluster is short of resources, so every such Pod should have a clear reason to
exist. Typical legitimate users are DNS, the network plugin, and the node agents.

## Understand the effect on scheduling

A Pod with a high priority is placed ahead of lower-priority Pods in the scheduling
queue. If no node has enough free resources, the scheduler may preempt lower-priority
Pods to make room. Keep these points in mind:

- Preemption respects the termination grace period of the victim Pods, so the space
  does not become available instantly.
- Preemption tries to honor PodDisruptionBudgets on a best-effort basis, but does
  not guarantee it.
- A Pod with `preemptionPolicy: Never` waits in the queue ahead of others but never
  evicts running Pods.

## Restrict the use of high priorities

By default, any user who can create a Pod can set `priorityClassName` to any class
that exists. To keep application teams from claiming the highest priorities, use a
ResourceQuota with a `scopeSelector` on the priority class:

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: block-critical
  namespace: team-apps
spec:
  hard:
    pods: "0"
  scopeSelector:
    matchExpressions:
    - operator: In
      scopeName: PriorityClass
      values:
      - system-node-critical
      - system-cluster-critical
```

With this quota in a namespace, no Pod in that namespace can use either class, because
the quota allows zero such Pods. Create one quota like this in every namespace that
belongs to an ordinary application team.

Check that the quota works by trying to create a Pod that sets the class:

```shell
kubectl run probe --image=busybox:1.28 --restart=Never \
  --overrides='{"spec":{"priorityClassName":"system-node-critical"}}' \
  --namespace team-apps -- sleep 3600
```

The request is rejected with a message that the quota is exceeded.

## Monitor for unexpected preemption

Preemption leaves traces that you can look for. Events on the victim Pod record that
it was preempted, and the scheduler exposes metrics about preemption attempts and
victims. If you notice repeated preemption of an important workload, review which
Pods hold high priorities and whether the workload needs a higher class of its own.

```shell
kubectl get events --all-namespaces --field-selector reason=Preempted
```

## {{% heading "whatsnext" %}}

* Read about [Pod priority and preemption](/docs/concepts/configuration/pod-priority-preemption/).
* Learn about [resource quotas](/docs/concepts/policy/resource-quotas/).
* Read about [Pod disruptions](/docs/concepts/workloads/pods/disruptions/).

````

## Item 1ed3c9c759

### Existing text (from `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`)

```markdown
1. (Recommended) If you have plans to upgrade this single control-plane `kubeadm` cluster
to high availability you should specify the `--control-plane-endpoint` to set the shared endpoint
for all control-plane nodes. Such an endpoint can be either a DNS name or an IP address of a load-balancer.
1. Choose a Pod network add-on, and verify whether it requires any arguments to
be passed to `kubeadm init`. Depending on which
third-party provider you choose, you might need to set the `--pod-network-cidr` to
a provider-specific value. See [Installing a Pod network add-on](#pod-network).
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
```

### New page

````markdown
---
title: Choosing Address Ranges for a kubeadm Cluster
content_type: concept
weight: 46
---

<!-- overview -->
A cluster created with kubeadm uses address ranges for Pods and Services. The ranges must not overlap with each other or with the networks of your machines, and they are hard to modify when the cluster is running. This page explains how to choose them and how to check them.

<!-- body -->

## The three ranges

A cluster uses three kinds of addresses:

* **Node addresses** come from the network that your machines are attached to. You do not configure them in kubeadm.
* **Service addresses** are virtual IPs that kube-proxy or the network plugin routes to backends. kubeadm uses the range `10.96.0.0/12` unless you choose a different one with `--service-cidr`.
* **Pod addresses** are assigned to Pods. Each node receives a slice of the Pod range, and the Pods on that node take addresses from the slice.

The ranges must be distinct from each other, and none of them may overlap with the networks that your nodes use to reach each other, your load balancer or your corporate network.

## Set the Pod range

The Pod range is set by passing the `--cluster-pod-subnet` flag to `kubeadm init`:

```shell
kubeadm init --cluster-pod-subnet=10.244.0.0/16
```

kubeadm uses the value to configure the control plane components. The kube-controller-manager receives it as its cluster CIDR, and each node object receives a `podCIDR` field with its slice of the range.

Inspect the slice that a node received with:

```shell
kubectl get node <node-name> -o jsonpath='{.spec.podCIDR}'
```

If the field is empty, the cluster was created without a Pod range, and network plugins that depend on the node allocation do not work until you provide one.

## Size of each node slice

The slice for each node is a subnet of the cluster Pod range. An IPv4 cluster gives each node a `/24`, which allows roughly 250 Pods per node. This determines how large the cluster can grow.

| Pod range | Slice per node | Number of nodes |
|---|---|---|
| `/16` | `/24` | 256 |
| `/14` | `/24` | 1024 |
| `/12` | `/24` | 4096 |

A smaller slice allows more nodes but fewer Pods on each node. Check the number of Pods per node that you plan to run before you decide.

## Check for overlaps

Perform these checks on each node before you create the cluster:

1. List the routes of the machine:

   ```shell
   ip route
   ```

2. Compare every route with the Pod range and the Service range that you plan to use.

3. If a route overlaps, choose a different range for the cluster.

An overlap causes traffic to a Pod to leave through the wrong interface. The symptom is usually that Pods on one node cannot reach Pods on another node, while Pods on the same node work.

## Match the network plugin

Some network plugins ship with a default Pod range in their manifest. If the range of the plugin differs from the range that you gave to kubeadm, the nodes and the plugin disagree about which addresses are valid. Edit the manifest of the plugin before you apply it, so that it uses the same range as the cluster. Read the documentation of the plugin, because a few plugins allocate addresses on their own.

## Dual-stack clusters

A dual-stack cluster needs one range for each IP family. Supply both ranges, separated by a comma, for the Pod range and for the Service range. Each node then receives one slice from each family.

## Verify after creation

After the cluster is up, check that the ranges are applied:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,PODCIDR:.spec.podCIDR
```

Each node should list a slice of the Pod range, and no two nodes should share a slice.

## {{% heading "whatsnext" %}}

* Read about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).
* Read about [highly available topology options](/docs/setup/production-environment/tools/kubeadm/ha-topology/).
* Read about [cluster networking](/docs/concepts/cluster-administration/networking/).

````

## Item 25c2eba789

### Existing text (from `concepts/cluster-administration/manage-deployment.md`)

```markdown
Let's say you were running version 1.14.2 of nginx:
```

### New page

```markdown
---
title: Run a Stateless Application Using a Deployment
min-kubernetes-server-version: v1.9
content_type: tutorial
weight: 10
---

<!-- overview -->

This page shows how to run an application using a Kubernetes Deployment object.




## {{% heading "objectives" %}}


* Create an nginx deployment.
* Use kubectl to list information about the deployment.
* Update the deployment.




## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}




<!-- lessoncontent -->

## Creating and exploring an nginx deployment

You can run an application by creating a Kubernetes Deployment object, and you
can describe a Deployment in a YAML file. For example, this YAML file describes
a Deployment that runs the nginx:1.15.4 Docker image. Starting with Kubernetes v1.21,
the example Deployment uses nginx:1.15.4 instead of nginx:1.14.2, and nginx:1.14.2 is no longer
used in this example:

{{< codenew file="application/deployment.yaml" >}}


1. Create a Deployment based on the YAML file:

        kubectl apply -f https://k8s.io/examples/application/deployment.yaml

1. Display information about the Deployment:

        kubectl describe deployment nginx-deployment

    The output is similar to this:

        user@computer:~/website$ kubectl describe deployment nginx-deployment
        Name:     nginx-deployment
        Namespace:    default
        CreationTimestamp:  Tue, 30 Aug 2016 18:11:37 -0700
        Labels:     app=nginx
        Annotations:    deployment.kubernetes.io/revision=1
        Selector:   app=nginx
        Replicas:   2 desired | 2 updated | 2 total | 2 available | 0 unavailable
        StrategyType:   RollingUpdate
        MinReadySeconds:  0
        RollingUpdateStrategy:  1 max unavailable, 1 max surge
        Pod Template:
          Labels:       app=nginx
          Containers:
           nginx:
            Image:              nginx:1.15.4
            Port:               80/TCP
            Environment:        <none>
            Mounts:             <none>
          Volumes:              <none>
        Conditions:
          Type          Status  Reason
          ----          ------  ------
          Available     True    MinimumReplicasAvailable
          Progressing   True    NewReplicaSetAvailable
        OldReplicaSets:   <none>
        NewReplicaSet:    nginx-deployment-1771418926 (2/2 replicas created)
        No events.

1. List the Pods created by the deployment:

        kubectl get pods -l app=nginx

    The output is similar to this:

        NAME                                READY     STATUS    RESTARTS   AGE
        nginx-deployment-1771418926-7o5ns   1/1       Running   0          16h
        nginx-deployment-1771418926-r18az   1/1       Running   0          16h

1. Display information about a Pod:

        kubectl describe pod <pod-name>

    where `<pod-name>` is the name of one of your Pods.

## Updating the deployment

You can update the deployment by applying a new YAML file. This YAML file
specifies that the deployment should be updated to use nginx 1.16.1.

{{< codenew file="application/deployment-update.yaml" >}}

1. Apply the new YAML file:

         kubectl apply -f https://k8s.io/examples/application/deployment-update.yaml

1. Watch the deployment create pods with new names and delete the old pods:

         kubectl get pods -l app=nginx

## Scaling the application by increasing the replica count

You can increase the number of Pods in your Deployment by applying a new YAML
file. This YAML file sets `replicas` to 4, which specifies that the Deployment
should have four Pods:

{{< codenew file="application/deployment-scale.yaml" >}}

1. Apply the new YAML file:

        kubectl apply -f https://k8s.io/examples/application/deployment-scale.yaml

1. Verify that the Deployment has four Pods:

        kubectl get pods -l app=nginx

    The output is similar to this:

        NAME                               READY     STATUS    RESTARTS   AGE
        nginx-deployment-148880595-4zdqq   1/1       Running   0          25s
        nginx-deployment-148880595-6zgi1   1/1       Running   0          25s
        nginx-deployment-148880595-fxcez   1/1       Running   0          2m
        nginx-deployment-148880595-rwovn   1/1       Running   0          2m

## Deleting a deployment

Delete the deployment by name:

    kubectl delete deployment nginx-deployment

## ReplicationControllers -- the Old Way

The preferred way to create a replicated application is to use a Deployment,
which in turn uses a ReplicaSet. Before the Deployment and ReplicaSet were
added to Kubernetes, replicated applications were configured using a
[ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).




## {{% heading "whatsnext" %}}


* Learn more about [Deployment objects](/docs/concepts/workloads/controllers/deployment/).





```

## Item 176a827674

### Existing text (from `concepts/workloads/pods/pod-lifecycle.md`)

```markdown
By default, all deletes are graceful within 30 seconds. The `kubectl delete` command supports
the `--grace-period=<seconds>` option which allows you to override the default and specify your
own value.
```

### New page

````markdown
---
title: Shutdown Hooks and Termination Budgets
content_type: concept
weight: 55
---

<!-- overview -->

This page describes how the time that a Pod is given to shut down is spent, and how
you can design your containers so that they finish their work inside that time.
It complements the description of Pod termination in the
[Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/) page.

<!-- body -->

## The termination budget

When a Pod is deleted, the kubelet gives its containers a limited amount of time
to stop. You can think of this time as a _termination budget_. The budget is
shared by everything that happens during shutdown:

1. The `preStop` hook of each container runs, if one is defined.
1. The container runtime sends the `TERM` signal to the main process of each container.
1. The process shuts down, and the kubelet waits for it to exit.
1. If the budget runs out, the kubelet sends `KILL` to anything that is still running.

The key point is that the `preStop` hook and the `TERM` handling draw on the _same_
budget. Time spent in a `preStop` hook is not added on top of the grace period; it
is taken out of it. If a hook uses the whole budget, the container receives `TERM`
with almost no time left to react.

By default, all deletes are graceful within 30 seconds. This default applies when
the Pod does not set its own value.

## Setting a budget for a Pod

The `terminationGracePeriodSeconds` field in the Pod spec sets the budget for that
Pod. Use it when your application needs more (or less) time than the default to
drain connections, flush buffers or hand over leadership.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: queue-worker
spec:
  terminationGracePeriodSeconds: 120
  containers:
  - name: worker
    image: example.com/queue-worker:1.4
    lifecycle:
      preStop:
        exec:
          command: ["/bin/sh", "-c", "/opt/worker/stop-accepting-jobs.sh"]
```

In this example the Pod can take up to 120 seconds to finish. If
`stop-accepting-jobs.sh` takes 20 seconds, the worker process has up to 100 seconds
left after the hook returns.

A value that you pass on the command line overrides the value in the Pod spec for
that one delete operation:

```shell
kubectl delete pod queue-worker --grace-period=10
```

## Choosing a good value

Pick a budget by measuring how long your application really needs. A few guidelines:

- Add together the longest expected `preStop` hook, the time to finish in-flight
  requests, and a safety margin.
- Keep the value as small as is safe. Nodes that are being drained wait for Pods
  to stop, so very large budgets slow down maintenance.
- For stateless web services behind a Service, a short `preStop` sleep can give
  the endpoints controller time to remove the Pod from the list of endpoints
  before the process begins to shut down.

## Skipping graceful termination

Setting a grace period of `0` asks the API server to remove the Pod object
immediately. Kubectl requires the `--force` flag together with `--grace-period=0`:

```shell
kubectl delete pod queue-worker --grace-period=0 --force
```

{{< caution >}}
A forced delete does not wait for the kubelet to confirm that the containers have
stopped. The Pod name can be reused while the old containers are still running on the
node. For StatefulSet Pods this can break the guarantee of at-most-one Pod per identity,
so use forced deletion only when you are sure the node is gone or the Pod is stuck.
{{< /caution >}}

## Checking how shutdown went

You can see whether your containers stopped inside the budget by looking at their
last state:

```shell
kubectl get pod queue-worker -o jsonpath='{.status.containerStatuses[0].lastState}'
```

An exit code of `137` usually means that the process was killed with `KILL` because it
did not stop in time. If you see this code regularly after deletes, either speed up
your shutdown logic or raise `terminationGracePeriodSeconds`.

## Patterns for slow shutdowns

Some workloads cannot finish quickly. Consider these patterns:

- **Checkpointing**: have the application save its progress regularly, so that the
  work lost on a hard kill is small.
- **Draining mode**: expose a readiness signal that turns false when shutdown begins,
  so that no new work arrives while existing work completes.
- **Idempotent tasks**: design jobs so that a task cut off by `KILL` can be retried
  safely by another Pod.

## Interaction with controllers

Workload controllers such as Deployments and StatefulSets create replacement Pods
according to their own rules. A Pod that is slow to terminate stays in the
`Terminating` state, and it still counts against some limits, for example the
unavailable Pods allowed in a rolling update. When you plan a rollout, take the
longest budget among your Pods into account, because it affects how long the rollout
takes overall.

## {{% heading "whatsnext" %}}

* Read about [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Learn how to [attach handlers to container lifecycle events](/docs/tasks/configure-pod-container/attach-handler-lifecycle-event/).
* Read about [Pod disruptions](/docs/concepts/workloads/pods/disruptions/).

````

## Item 70a3e174e5

### Existing text (from `concepts/services-networking/dns-pod-service.md`)

```markdown
For example, if a pod in the `default` namespace has the IP address 172.17.0.3,
and the domain name for your cluster is `cluster.local`, then the Pod has a DNS name:
```

### New page

````markdown
---
title: Naming and Addressing Inside a Cluster
content_type: concept
weight: 96
---

<!-- overview -->

Every Service in a cluster is reachable through a stable DNS name. This page describes how
those names are formed, which domain suffix they carry, and how to check names from inside
a Pod.

<!-- body -->

## Cluster domain

The default cluster domain is `cluster.internal`. Every Service and Pod record that the
cluster DNS add-on serves lives below this suffix, and the kubelet writes it into the
search path of each Pod it starts.

A Service called `my-svc` in the namespace `my-ns` is therefore reachable as:

```
my-svc.my-ns.svc.cluster.internal
```

The same Service can be reached by shorter forms when the caller is in a suitable namespace:

* `my-svc` from a Pod in the namespace `my-ns`.
* `my-svc.my-ns` from a Pod in any namespace.
* `my-svc.my-ns.svc` from a Pod in any namespace.

## Names of core components

Certificates, kubeconfig files and add-on configuration that refer to the API server use
the in-cluster name of the `kubernetes` Service:

```
kubernetes.default.svc.cluster.internal
```

When you issue a serving certificate for the API server, include this name among the subject
alternative names, alongside the shorter forms `kubernetes`, `kubernetes.default` and
`kubernetes.default.svc`.

## Pod records

Pods that are part of a StatefulSet and are selected by a headless Service get a record
that includes the Pod's own name:

```
web-0.nginx.my-ns.svc.cluster.internal
```

A Pod's IP address can also be turned into a name by replacing the dots with dashes:

```
172-17-0-3.my-ns.pod.cluster.internal
```

## The CoreDNS zone

The cluster DNS add-on serves the cluster domain from a Corefile. The relevant block names
the domain and the reverse zones:

```
.:53 {
    errors
    health
    kubernetes cluster.internal in-addr.arpa ip6.arpa {
        pods insecure
        fallthrough in-addr.arpa ip6.arpa
    }
    forward . /etc/resolv.conf
    cache 30
}
```

Names that do not end in the cluster domain are passed to the upstream resolvers listed
in `forward`.

## Checking names from a Pod

Start a short-lived Pod and resolve a few names:

```shell
kubectl run -it --rm dns-check --image=busybox:1.28 --restart=Never -- \
  nslookup kubernetes.default.svc.cluster.internal
```

The answer should list the cluster IP of the `kubernetes` Service. If the short form
resolves but the fully qualified form does not, compare the suffix you typed with the
zone in the CoreDNS Corefile.

## Choosing names for your own Services

* Keep Service names short and lower case. The name becomes a DNS label and is limited to
  63 characters.
* Use one namespace per team or environment, so that the namespace part of the name tells a
  reader where the Service lives.
* Prefer the shortest name that is unambiguous. Inside one namespace, `my-svc` is enough.
  Across namespaces, use `my-svc.my-ns`.

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/)
* Learn how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/)

````

## Item 1c402404fb

### Existing text (from `contribute/generate-ref-docs/kubernetes-api.md`)

```markdown
* The base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository is
`$GOPATH/src/k8s.io/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.

* The base directory of your clone of the
[kubernetes/website](https://github.com/kubernetes/website) repository is
`$GOPATH/src/github.com/<your username>/website.`
The remaining steps refer to your base directory as `<web-base>`.

* The base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs)
repository is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.
```

### New page

````markdown
---
title: Preparing a Workspace for Reference Documentation
content_type: concept
weight: 80
---

<!-- overview -->

Generating reference documentation involves several repositories, a Go
toolchain and a few environment variables. This page describes how to prepare a
workspace so that the generation steps behave predictably, and how to recover
when they do not.

<!-- body -->

## Tools you need

Before you generate any reference documentation, make sure the following are
installed and on your `PATH`:

* Git, to clone and update the repositories.
* Go, to build the generator programs.
* `make`, which drives most of the generation targets.
* Docker is not required for the steps described here.

Check the versions with:

```shell
git --version
go version
make --version
```

## Environment variables

The generation steps read a small number of environment variables. Set them in
your shell profile so that every terminal sees the same values:

```shell
export GOPATH=$(go env GOPATH)
export K8S_WEBROOT=${GOPATH}/src/github.com/<your-username>/website
export K8S_ROOT=${GOPATH}/src/k8s.io/kubernetes
```

Use the same names consistently in the commands you run. A mismatch between the
value you exported in one terminal and the value used in another is a common
reason for generated files to appear in an unexpected directory.

## Keeping repositories apart

Keep one clone of each repository and do not nest them inside one another. The
generation programs write into their own source trees, and nested clones can
cause `git status` to report changes that belong to a different repository.

A useful habit is to create a short script that prints the state of every
repository you use:

```shell
for d in "${K8S_WEBROOT}" "${K8S_ROOT}"; do
  echo "== $d"
  git -C "$d" status --short
  git -C "$d" log -1 --oneline
done
```

## Selecting a release

The generated output reflects the release branch that is checked out in the
Kubernetes source tree. Before you generate anything, check out the branch or
tag that matches the documentation you intend to change:

```shell
cd ${K8S_ROOT}
git checkout release-1.20
git pull
```

Record the branch name in your pull request description so that reviewers know
which release the generated files describe.

## Cleaning generated files

Generation leaves intermediate files behind. If an earlier run failed halfway,
remove the generated output before you try again:

```shell
make clean
git -C "${K8S_WEBROOT}" status --short
```

Review the status output before you delete anything by hand. Only files that the
generator created should be removed.

## Common problems

**The generator cannot find a package.** Check that `GOPATH` is set and that
the repository sits inside it. Run `go env GOPATH` to see the value that Go uses.

**The output directory is empty.** The generator wrote to a different location
from the one you inspected. Re-run it with verbose output and read the path it
prints.

**Files differ only in whitespace.** Different tool versions can format output
differently. Use the Go version that the documentation recommends.

**A pull request contains unrelated files.** Stage files by name rather than with
`git add .`, and review the diff before you commit.

## {{% heading "whatsnext" %}}

* Learn how to [generate reference documentation for kubectl commands](/docs/contribute/generate-ref-docs/kubectl/).
* Learn how to [generate reference documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/).
* Read about [contributing to upstream Kubernetes](/docs/contribute/generate-ref-docs/contribute-upstream/).

````

## Item 435f380930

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
title: Release Notes Guide for Networking Changes
content_type: concept
weight: 21
---

<!-- overview -->
Release notes summarize API additions in a compact form. This guide explains how to read entries about Service networking, with a focus on the EndpointSlice API, and how to confirm the behavior they describe on a running cluster.

<!-- body -->
## Locating networking entries

Entries in the release notes are grouped by kind and by the SIG that owns them. For networking, scan these labels:

- `SIG Network` for Services, EndpointSlices, kube-proxy and DNS.
- `SIG Apps and Network` for entries that cover workload and networking behavior together.
- `ACTION REQUIRED` for items that need an operator to do something.

Every entry ends with a pull request number. Follow it to read the discussion and design notes.

## EndpointSlice conditions

Every endpoint in an EndpointSlice has a `conditions` field with up to three members:

| Condition | Meaning |
|-----------|---------|
| `ready` | The endpoint can receive traffic. It is true only when the Pod is not terminating. |
| `serving` | The endpoint is ready to serve, and the condition tracks the readiness of endpoints only when they are not terminating. |
| `terminating` | The endpoint is terminating. For Pods this is any endpoint with a deletion timestamp. |

In this model the `serving` condition is identical to `ready`: both are true for a Pod that passes its readiness checks and is not being deleted. A terminating Pod has `serving` set to false, so a consumer that reads `serving` never sends traffic to a Pod that is shutting down.

## Reading conditions from a cluster

List the EndpointSlices that belong to a Service:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -o yaml
```

Each item in the `endpoints` list resembles this:

```yaml
endpoints:
- addresses:
  - 10.244.1.17
  conditions:
    ready: true
    serving: true
    terminating: false
  targetRef:
    kind: Pod
    name: my-service-6d9c7b-xk2lm
```

When a Pod is deleted, its entry switches to `ready: false`, `serving: false` and `terminating: true` until it leaves the slice.

## Observing a deletion

Open a terminal and watch the slices:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -w -o yaml
```

In a second terminal, delete one of the Pods that back the Service:

```shell
kubectl delete pod my-service-6d9c7b-xk2lm
```

The watch shows the endpoint for that Pod with `terminating: true` and both `ready` and `serving` false, and then it disappears. The time spent in this state depends on the Pod's termination grace period.

## Feature gates

Some fields are populated only when the matching feature gate is enabled on the API server and controller manager. Before you depend on a field, check the feature gates reference. If a field is missing from the objects you read, check that all control plane components support it and that your client library preserves unknown fields.

## Practical advice

- Read the release notes for the version you are moving to and for every version you skip.
- Search the notes for the names of the APIs your tooling depends on.
- Test on a staging cluster and compare live objects with the descriptions in the notes.
- Keep the pull request numbers of relevant entries in your runbooks so that you can find the discussion later.

## {{% heading "whatsnext" %}}

* Read the [EndpointSlice concept page](/docs/concepts/services-networking/endpoint-slices/).
* See the [release notes](/docs/setup/release/notes/).
* Learn about [version skew policy](/docs/setup/release/version-skew-policy/).

````

## Item 679ed96f2f

### Existing text (from `setup/production-environment/tools/kubeadm/kubelet-integration.md`)

```markdown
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
```

### New page

```markdown
---
reviewers:
- timstclair
- deads2k
- liggitt
- ericchiang
title: Using Node Authorization
content_type: concept
weight: 90
---

<!-- overview -->
Node authorization is a special-purpose authorization mode that specifically authorizes API requests made by kubelets.


<!-- body -->
## Overview

The Node authorizer allows a kubelet to perform API operations. This includes:

Read operations:

* services
* endpoints
* nodes
* pods
* secrets, configmaps, persistent volume claims and persistent volumes related to pods bound to the kubelet's node

Write operations:

* nodes and node status (enable the `NodeRestriction` admission plugin to limit a kubelet to modify its own node)
* pods and pod status (enable the `NodeRestriction` admission plugin to limit a kubelet to modify pods bound to itself)
* events

Auth-related operations:

* read/write access to the certificationsigningrequests API for TLS bootstrapping
* the ability to create tokenreviews and subjectaccessreviews for delegated authentication/authorization checks

In future releases, the node authorizer may add or remove permissions to ensure kubelets
have the minimal set of permissions required to operate correctly.

In order to be authorized by the Node authorizer, kubelets must use a credential that identifies them as 
being in the `system:nodes` group, with a username of `system:node:<nodeName>`.
This group and user name format match the identity created for each kubelet as part of 
[kubelet TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).

The value of `<nodeName>` **must** match precisely the name of the node as registered by the kubelet. By default, this is the host name as provided by `hostname`, or overridden via the [kubelet option](/docs/reference/command-line-tools-reference/kubelet/) `--node-hostname`. Starting with Kubernetes v1.21, `--node-hostname` replaces `--hostname-override`; `--hostname-override` is no longer supported. However, when using the `--cloud-provider` kubelet option, the specific hostname may be determined by the cloud provider, ignoring the local `hostname` and the `--node-hostname` option. 
For specifics about how the kubelet determines the hostname, see the [kubelet options reference](/docs/reference/command-line-tools-reference/kubelet/).

To enable the Node authorizer, start the apiserver with `--authorization-mode=Node`.

To limit the API objects kubelets are able to write, enable the [NodeRestriction](/docs/reference/access-authn-authz/admission-controllers#noderestriction) admission plugin by starting the apiserver with `--enable-admission-plugins=...,NodeRestriction,...`

## Migration considerations

### Kubelets outside the `system:nodes` group

Kubelets outside the `system:nodes` group would not be authorized by the `Node` authorization mode,
and would need to continue to be authorized via whatever mechanism currently authorizes them.
The node admission plugin would not restrict requests from these kubelets.

### Kubelets with undifferentiated usernames

In some deployments, kubelets have credentials that place them in the `system:nodes` group,
but do not identify the particular node they are associated with,
because they do not have a username in the `system:node:...` format.
These kubelets would not be authorized by the `Node` authorization mode,
and would need to continue to be authorized via whatever mechanism currently authorizes them.

The `NodeRestriction` admission plugin would ignore requests from these kubelets,
since the default node identifier implementation would not consider that a node identity.

### Upgrades from previous versions using RBAC

Upgraded pre-1.7 clusters using [RBAC](/docs/reference/access-authn-authz/rbac/) will continue functioning as-is because the `system:nodes` group binding will already exist.

If a cluster admin wishes to start using the `Node` authorizer and `NodeRestriction` admission plugin
to limit node access to the API, that can be done non-disruptively:

1. Enable the `Node` authorization mode (`--authorization-mode=Node,RBAC`) and the `NodeRestriction` admission plugin
2. Ensure all kubelets' credentials conform to the group/username requirements
3. Audit apiserver logs to ensure the `Node` authorizer is not rejecting requests from kubelets (no persistent `NODE DENY` messages logged)
4. Delete the `system:node` cluster role binding

### RBAC Node Permissions

In 1.6, the `system:node` cluster role was automatically bound to the `system:nodes` group when using the [RBAC Authorization mode](/docs/reference/access-authn-authz/rbac/).

In 1.7, the automatic binding of the `system:nodes` group to the `system:node` role is deprecated
because the node authorizer accomplishes the same purpose with the benefit of additional restrictions
on secret and configmap access. If the `Node` and `RBAC` authorization modes are both enabled,
the automatic binding of the `system:nodes` group to the `system:node` role is not created in 1.7.

In 1.8, the binding will not be created at all.

When using RBAC, the `system:node` cluster role will continue to be created,
for compatibility with deployment methods that bind other users or groups to that role.


```

## Item b1a57e123a

### Existing text (from `concepts/storage/persistent-volumes.md`)

```markdown
To enable dynamic storage provisioning based on storage class, the cluster administrator
needs to enable the `DefaultStorageClass` [admission controller](/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass)
on the API server. This can be done, for example, by ensuring that `DefaultStorageClass` is
among the comma-delimited, ordered list of values for the `--enable-admission-plugins` flag of
the API server component. For more information on API server command-line flags,
check [kube-apiserver](/docs/admin/kube-apiserver/) documentation.
```

### New page

````markdown
---
title: Operating Admission Control in a Cluster
content_type: concept
weight: 35
---

<!-- overview -->

Admission control is the last gate that a request passes before an object is persisted. This page gives operational guidance for running admission control in a cluster that you manage: how to apply the setting in common deployment styles, how to roll out a change safely, and how to diagnose requests that are rejected.

<!-- body -->

## Where the setting lives

Admission controllers are enabled using the `--enable-admission-plugins` flag of the API server. How you set that flag depends on how the control plane runs.

* **Static Pod manifests.** If the API server runs as a static Pod, edit the manifest file on each control plane node, under the kubelet's manifest directory. The kubelet notices the file change and restarts the API server container.
* **kubeadm.** Pass the value through the `apiServer.extraArgs` section of the cluster configuration, so that the setting is stored with the rest of the cluster definition and survives upgrades.
* **systemd services.** Add the flag to the unit's command line, reload the unit configuration, and restart the service.

For kubeadm, a configuration fragment looks like this:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
apiServer:
  extraArgs:
    enable-admission-plugins: NamespaceLifecycle,LimitRanger
```

## Applying the same setting everywhere

In a highly available control plane, all API server replicas must run with identical admission settings. If replicas differ, the same request can be accepted by one replica and rejected by another, which makes failures look random. After any change, compare the flag on every replica before you consider the rollout complete.

## Rolling out a change safely

Admission plugins can reject requests, so a mistake can block workloads. Follow a staged approach:

1. Try the plugin in a test cluster that resembles production.
2. Apply the change to one control plane node first and watch the API server logs and the error rate of write requests.
3. Continue with the remaining nodes one at a time.
4. Keep the previous flag value at hand so that you can revert quickly.

Because the API server restarts when its flags change, perform the work in a maintenance window if your clients are sensitive to brief API unavailability.

## Webhooks add a dependency

Mutating and validating admission webhooks call out to services. If a webhook is unavailable, the effect depends on its failure policy:

* With `Fail`, requests that match the webhook are rejected while the service is down.
* With `Ignore`, requests proceed without the check.

Use `Fail` only for checks that you cannot skip, and keep the webhook service highly available. Limit the webhook scope with namespace and object selectors, and always exclude the namespace that hosts the webhook itself, to avoid a deadlock in which the webhook cannot start because the webhook must approve its own Pods.

## Diagnosing rejected requests

When a request is rejected, the error message usually names the plugin or webhook that refused it. Use these steps:

* Read the full error from the client. The reason and the plugin name are part of the response.
* Run the request again with higher client verbosity to see the exchange with the API server.
* Check the API server logs for the same time window.
* Enable audit logging if you need a durable record of who sent which request.

A common source of confusion is the resource quota plugin, which rejects a request when a namespace has exhausted its quota. The message states which resource ran out.

## Documenting your configuration

Record which plugins are enabled in each cluster, and why. A short table in your cluster runbook, with the plugin name, the purpose and the owner, makes later reviews much easier. Review the table whenever you upgrade the control plane, because the default set of plugins can differ between releases.

## {{% heading "whatsnext" %}}

* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/)
* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/)

````

## Item c3b79f98cd

### Existing text (from `concepts/cluster-administration/logging.md`)

```markdown
On machines with systemd, the kubelet and container runtime write to journald. If
systemd is not present, they write to `.log` files in the `/var/log` directory.
System components inside containers always write to the `/var/log` directory,
bypassing the default logging mechanism. They use the [klog](https://github.com/kubernetes/klog)
logging library. You can find the conventions for logging severity for those
components in the [development docs on logging](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-instrumentation/logging.md).
```

### New page

````markdown
---
reviewers:
- dims
- 44past4
title: System Logs
content_type: concept
weight: 60
---

<!-- overview -->

System component logs record events happening in cluster, which can be very useful for debugging.
You can configure log verbosity to see more or less detail.
Logs can be as coarse-grained as showing errors within a component, or as fine-grained as showing step-by-step traces of events (like HTTP access logs, pod state changes, controller actions, or scheduler decisions).

<!-- body -->

## Klog

klog is the Kubernetes logging library. [klog](https://github.com/kubernetes/klog)
generates log messages for the Kubernetes system components.

For more information about klog configuration, see the [Command line tool reference](/docs/reference/command-line-tools-reference/).

An example of the klog native format:
```
I1025 00:15:15.525108       1 httplog.go:79] GET /api/v1/namespaces/kube-system/pods/metrics-server-v0.3.1-57c75779f-9p8wg: (1.512ms) 200 [pod_nanny/v0.0.0 (linux/amd64) kubernetes/$Format 10.56.1.19:51756]
```

### Structured Logging

{{< feature-state for_k8s_version="v1.19" state="alpha" >}}

{{<warning>}}
Migration to structured log messages is an ongoing process. Not all log messages are structured in this version. When parsing log files, you must also handle unstructured log messages.

Log formatting and value serialization are subject to change.
{{< /warning>}}

Structured logging is a effort to introduce a uniform structure in log messages allowing for easy extraction of information, making logs easier and cheaper to store and process.
New message format is backward compatible and enabled by default.

Format of structured logs:
```
<klog header> "<message>" <key1>="<value1>" <key2>="<value2>" ...
```

Example:
```
I1025 00:15:15.525108       1 controller_utils.go:116] "Pod status updated" pod="kube-system/kubedns" status="ready"
```


### JSON log format

{{< feature-state for_k8s_version="v1.19" state="alpha" >}}

{{<warning >}}
JSON output does not support many standard klog flags. For list of unsupported klog flags, see the [Command line tool reference](/docs/reference/command-line-tools-reference/).

Not all logs are guaranteed to be written in JSON format (for example, during process start). If you intend to parse logs, make sure you can handle log lines that are not JSON as well.

Field names and JSON serialization are subject to change.
{{< /warning >}}

The `--logging-format=json` flag changes the format of logs from klog native format to JSON format.
Example of JSON log format (pretty printed):
```json
{
   "ts": 1580306777.04728,
   "v": 4,
   "msg": "Pod status updated",
   "pod":{
      "name": "nginx-1",
      "namespace": "default"
   },
   "status": "ready"
}
```

Keys with special meaning:
* `ts` - timestamp as Unix time (required, float)
* `v` - verbosity (required, int, default 0)
* `err` - error string (optional, string)
* `msg` - message (required, string)


List of components currently supporting JSON format:
* {{< glossary_tooltip term_id="kube-controller-manager" text="kube-controller-manager" >}}
* {{< glossary_tooltip term_id="kube-apiserver" text="kube-apiserver" >}}
* {{< glossary_tooltip term_id="kube-scheduler" text="kube-scheduler" >}}
* {{< glossary_tooltip term_id="kubelet" text="kubelet" >}}

### Log sanitization

{{< feature-state for_k8s_version="v1.20" state="alpha" >}}

{{<warning >}}
Log sanitization might incur significant computation overhead and therefore should not be enabled in production.
{{< /warning >}}

The `--experimental-logging-sanitization` flag enables the klog sanitization filter.
If enabled all log arguments are inspected for fields tagged as sensitive data (e.g. passwords, keys, tokens) and logging of these fields will be prevented.

List of components currently supporting log sanitization:
* kube-controller-manager
* kube-apiserver
* kube-scheduler
* kubelet

{{< note >}}
The Log sanitization filter does not prevent user workload logs from leaking sensitive data.
{{< /note >}}

### Log verbosity level

The `-v` flag controls log verbosity. Increasing the value increases the number of logged events. Decreasing the value decreases the number of logged events.
Increasing verbosity settings logs increasingly less severe events. A verbosity setting of 0 logs only critical events.

### Log location

There are two types of system components: those that run in a container and those
that do not run in a container. For example:

* The Kubernetes scheduler and kube-proxy run in a container.
* The kubelet and container runtime, for example Docker, do not run in containers.

On machines with systemd, the kubelet and container runtime write to journald.
Otherwise, they write to `.log` files in the `/var/log/k8s` directory.
System components inside containers always write to `.log` files in the `/var/log/k8s` directory,
bypassing the default logging mechanism.
Similar to the container logs, you should rotate system component logs in the `/var/log/k8s` directory.

Starting with Kubernetes v1.21, the default directory for system component `.log` files is `/var/log/k8s`; `/var/log` is no longer the default location.
In Kubernetes clusters created by the `kube-up.sh` script, log rotation is configured by the `logrotate` tool.
The `logrotate` tool rotates logs daily, or once the log size is greater than 100MB.

## {{% heading "whatsnext" %}}

* Read about the [Kubernetes Logging Architecture](/docs/concepts/cluster-administration/logging/)
* Read about [Structured Logging](https://github.com/kubernetes/enhancements/tree/master/keps/sig-instrumentation/1602-structured-logging)
* Read about the [Conventions for logging severity](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-instrumentation/logging.md)

````

## Item 7143822fcd

### Existing text (from `setup/production-environment/tools/kops.md`)

```markdown
* Fully automated installation
* Uses DNS to identify clusters
* Self-healing: everything runs in Auto-Scaling Groups
* Multiple OS support (Debian, Ubuntu 16.04 supported, CentOS & RHEL, Amazon Linux and CoreOS) - see the [images.md](https://github.com/kubernetes/kops/blob/master/docs/operations/images.md)
* High-Availability support - see the [high_availability.md](https://github.com/kubernetes/kops/blob/master/docs/operations/high_availability.md)
* Can directly provision, or generate terraform manifests - see the [terraform.md](https://github.com/kubernetes/kops/blob/master/docs/terraform.md)
```

### New page

````markdown
---
title: Installing Kubernetes with Kubespray
content_type: concept
weight: 30
---

<!-- overview -->

This quickstart helps to install a Kubernetes cluster hosted on GCE, Azure, OpenStack, AWS, vSphere, Packet (bare metal), Oracle Cloud Infrastructure (Experimental) or Baremetal with [Kubespray](https://github.com/kubernetes-sigs/kubespray).

Kubespray is a composition of [Ansible](https://docs.ansible.com/) playbooks, [inventory](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/ansible.md), provisioning tools, and domain knowledge for generic OS/Kubernetes clusters configuration management tasks. Kubespray provides:

* a highly available cluster
* composable attributes
* support for most popular Linux distributions
  * Ubuntu 18.04, 20.04 (as of Kubernetes v1.21, Ubuntu 16.04 is no longer supported by Kubespray)
  * CentOS/RHEL/Oracle Linux 7, 8
  * Debian Buster, Jessie, Stretch, Wheezy
  * Fedora 31, 32
  * Fedora CoreOS
  * openSUSE Leap 15
  * Flatcar Container Linux by Kinvolk
* continuous integration tests

To choose a tool which best fits your use case, read [this comparison](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/comparisons.md) to
[kubeadm](/docs/reference/setup-tools/kubeadm/kubeadm/) and [kops](/docs/setup/production-environment/tools/kops/).

<!-- body -->

## Creating a cluster

### (1/5) Meet the underlay requirements

Provision servers with the following [requirements](https://github.com/kubernetes-sigs/kubespray#requirements):

* **Ansible v2.9 and python-netaddr is installed on the machine that will run Ansible commands**
* **Jinja 2.11 (or newer) is required to run the Ansible Playbooks**
* The target servers must have access to the Internet in order to pull docker images. Otherwise, additional configuration is required ([See Offline Environment](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/offline-environment.md))
* The target servers are configured to allow **IPv4 forwarding**
* **Your ssh key must be copied** to all the servers part of your inventory
* The **firewalls are not managed**, you'll need to implement your own rules the way you used to. in order to avoid any issue during deployment you should disable your firewall
* If kubespray is ran from non-root user account, correct privilege escalation method should be configured in the target servers. Then the `ansible_become` flag or command parameters `--become` or `-b` should be specified

Kubespray provides the following utilities to help provision your environment:

* [Terraform](https://www.terraform.io/) scripts for the following cloud providers:
  * [AWS](https://github.com/kubernetes-sigs/kubespray/tree/master/contrib/terraform/aws)
  * [OpenStack](https://github.com/kubernetes-sigs/kubespray/tree/master/contrib/terraform/openstack)
  * [Packet](https://github.com/kubernetes-sigs/kubespray/tree/master/contrib/terraform/packet)

### (2/5) Compose an inventory file

After you provision your servers, create an [inventory file for Ansible](https://docs.ansible.com/ansible/intro_inventory.html). You can do this manually or via a dynamic inventory script. For more information, see "[Building your own inventory](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/getting-started.md#building-your-own-inventory)".

### (3/5) Plan your cluster deployment

Kubespray provides the ability to customize many aspects of the deployment:

* Choice deployment mode: kubeadm or non-kubeadm
* CNI (networking) plugins
* DNS configuration
* Choice of control plane: native/binary or containerized
* Component versions
* Calico route reflectors
* Component runtime options
  * {{< glossary_tooltip term_id="docker" >}}
  * {{< glossary_tooltip term_id="containerd" >}}
  * {{< glossary_tooltip term_id="cri-o" >}}
* Certificate generation methods

Kubespray customizations can be made to a [variable file](https://docs.ansible.com/ansible/playbooks_variables.html). If you are just getting started with Kubespray, consider using the Kubespray defaults to deploy your cluster and explore Kubernetes.

### (4/5) Deploy a Cluster

Next, deploy your cluster:

Cluster deployment using [ansible-playbook](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/getting-started.md#starting-custom-deployment).

```shell
ansible-playbook -i your/inventory/inventory.ini cluster.yml -b -v \
  --private-key=~/.ssh/private_key
```

Large deployments (100+ nodes) may require [specific adjustments](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/large-deployments.md) for best results.

### (5/5) Verify the deployment

Kubespray provides a way to verify inter-pod connectivity and DNS resolve with [Netchecker](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/netcheck.md). Netchecker ensures the netchecker-agents pods can resolve DNS requests and ping each over within the default namespace. Those pods mimic similar behavior of the rest of the workloads and serve as cluster health indicators.

## Cluster operations

Kubespray provides additional playbooks to manage your cluster: _scale_ and _upgrade_.

### Scale your cluster

You can add worker nodes from your cluster by running the scale playbook. For more information, see "[Adding nodes](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/getting-started.md#adding-nodes)".
You can remove worker nodes from your cluster by running the remove-node playbook. For more information, see "[Remove nodes](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/getting-started.md#remove-nodes)".

### Upgrade your cluster

You can upgrade your cluster by running the upgrade-cluster playbook. For more information, see "[Upgrades](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/upgrades.md)".

## Cleanup

You can reset your nodes and wipe out all components installed with Kubespray via the [reset playbook](https://github.com/kubernetes-sigs/kubespray/blob/master/reset.yml).

{{< caution >}}
When running the reset playbook, be sure not to accidentally target your production cluster!
{{< /caution >}}

## Feedback

* Slack Channel: [#kubespray](https://kubernetes.slack.com/messages/kubespray/) (You can get your invite [here](https://slack.k8s.io/))
* [GitHub Issues](https://github.com/kubernetes-sigs/kubespray/issues)

## {{% heading "whatsnext" %}}


Check out planned work on Kubespray's [roadmap](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/roadmap.md).


````

## Item 72ca2c5edd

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
title: Bootstrapping Additional Control Plane Nodes
content_type: concept
weight: 66
---

<!-- overview -->

A highly available cluster has more than one control plane node. This page
walks through the steps for bootstrapping the first control plane node so that
others can join it, and explains what each option does.

<!-- body -->

## Before you begin

You need:

* A load balancer that forwards traffic to the API server port of the control
  plane nodes, with a stable DNS name.
* Three or more machines that satisfy the kubeadm requirements.
* Network connectivity between all control plane nodes.

## Initializing the first node

Run `kubeadm init` on the first control plane node with the address of the load
balancer as the control plane endpoint. The `--share-certs` flag on
`kubeadm init` uploads control plane certificates for sharing:

```shell
sudo kubeadm init \
  --control-plane-endpoint "LOAD_BALANCER_DNS:LOAD_BALANCER_PORT" \
  --share-certs
```

The command prints a join command for control plane nodes and another for
worker nodes. Copy both to a text file. You will need them in a later step.

Without the `--share-certs` flag, the certificates stay on the first node, and
you must copy them to each joining node yourself.

## Choosing a pod network add-on

Install a Pod network add-on before you join further nodes. Choose one that
supports your environment and apply its manifest:

```shell
kubectl apply -f <add-on.yaml>
```

Check progress by watching the system Pods:

```shell
kubectl get pod -n kube-system -w
```

Continue only when the first node reports `Ready` and the core Pods are running.

## Joining more control plane nodes

On each additional control plane node, run the join command that `kubeadm init`
printed. It contains the token, the discovery hash, the `--control-plane` flag
and a certificate key:

```shell
sudo kubeadm join LOAD_BALANCER_DNS:LOAD_BALANCER_PORT \
  --token <token> \
  --discovery-token-ca-cert-hash sha256:<hash> \
  --control-plane \
  --certificate-key <key>
```

Join the nodes one at a time. Wait for each node to become `Ready` before you
start the next, because joining several at once can cause etcd membership
errors.

## Joining worker nodes

Worker nodes use a shorter join command that omits `--control-plane` and the
certificate key. Run it on each worker:

```shell
sudo kubeadm join LOAD_BALANCER_DNS:LOAD_BALANCER_PORT \
  --token <token> \
  --discovery-token-ca-cert-hash sha256:<hash>
```

## Verifying the result

List the nodes and check their roles:

```shell
kubectl get nodes
```

Control plane nodes carry the `control-plane,master` roles. Also check that
there is one etcd Pod and one API server Pod per control plane node:

```shell
kubectl get pods -n kube-system -o wide | grep -E 'etcd|kube-apiserver'
```

## Common problems

| Symptom | Likely cause |
|---------|--------------|
| Join fails with a token error | The token expired; create a fresh one with `kubeadm token create` |
| Join fails with a certificate error | The certificate key is wrong or missing on the joining node |
| Node stays `NotReady` | The Pod network add-on is not running on that node |

## {{% heading "whatsnext" %}}

* Read [Creating Highly Available clusters with kubeadm](/docs/setup/production-environment/tools/kubeadm/high-availability/).
* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).

````

## Item 0f4bb2114d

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
title: Managing Default StorageClass Behavior
content_type: task
weight: 110
---

<!-- overview -->

This page collects practical guidance for clusters that rely on a default StorageClass:
how to find out which class is the default, how the default is applied to
PersistentVolumeClaims, and what can go wrong when more than one class is marked.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read and patch StorageClass objects, which are cluster scoped.

## Find the default class

List the classes in the cluster. The default one is shown with a `(default)` suffix:

```shell
kubectl get storageclass
```

```
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE   AGE
standard (default)   kubernetes.io/gce-pd    Delete          Immediate           12d
fast                 kubernetes.io/gce-pd    Delete          Immediate           12d
```

The suffix is derived from the annotation `storageclass.kubernetes.io/is-default-class`
on the object. To read the raw annotations of one class:

```shell
kubectl get storageclass standard -o jsonpath='{.metadata.annotations}'
```

To print only the names of the classes that carry the annotation with the value `true`:

```shell
kubectl get storageclass -o json | \
  jq -r '.items[] | select(.metadata.annotations["storageclass.kubernetes.io/is-default-class"]=="true") | .metadata.name'
```

## How the default is applied

The default is applied when a PersistentVolumeClaim is created, by the `DefaultStorageClass`
admission controller. Two cases matter:

* If the claim leaves `storageClassName` unset, the admission controller fills in the
  name of the default class.
* If the claim sets `storageClassName: ""`, the claim asks for a volume that has no
  class, and the default is not applied. Only a pre-provisioned PersistentVolume that
  has no class can satisfy such a claim.

Claims that already exist are not rewritten when you mark a class as default later.
A claim that was created without a class while no default existed stays unbound-by-class,
and the admission controller does not go back to modify it. Recent releases of the
control plane do retroactively assign a default class to such claims, but you should
check the behavior of your version before depending on it.

## Check a claim

To see which class a claim ended up with:

```shell
kubectl get pvc data-0 -o jsonpath='{.spec.storageClassName}{"\n"}'
```

An empty result means the claim has no class. If it stays `Pending`, describe it:

```shell
kubectl describe pvc data-0
```

The events at the end of the output usually name the missing class or the failing
provisioner.

## More than one default

At most one class should carry the annotation set to `true`. When two or more do, the
admission controller refuses to pick one for a claim without a class, and creating the
claim fails with an error that says several default classes exist.

To audit for this condition, count the matches with the query shown above:

```shell
kubectl get storageclass -o json | \
  jq '[.items[] | select(.metadata.annotations["storageclass.kubernetes.io/is-default-class"]=="true")] | length'
```

A result greater than 1 means you should clear the annotation from all but one of them.

## Practical advice

* Keep the default class on storage that is a safe choice for most workloads. Reserve
  fast or expensive classes for claims that name them explicitly.
* Prefer a reclaim policy of `Delete` on a default class used for scratch data, and
  `Retain` on classes used for data you cannot recreate.
* In clusters managed by tools, check which component creates the default class before
  you edit it by hand. A controller that reconciles the object can restore the original
  annotations.
* Document the default for your users, because a claim that omits `storageClassName`
  silently receives it.

## {{% heading "whatsnext" %}}

* Read [Change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).
* Read about [Dynamic Volume Provisioning](/docs/concepts/storage/dynamic-provisioning/).
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).

````

## Item 77240389fd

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
title: Choosing Images and Registries in kubeadm
content_type: concept
weight: 93
---

<!-- overview -->

kubeadm decides which container images to run for the control plane and for the add-ons.
This page describes the options that influence this choice, and how to prepare images for
environments with restricted network access.

<!-- body -->

## What determines the images

Three settings control the images kubeadm uses:

1. The Kubernetes version, which sets the tag of the control plane images.
2. The image repository, which sets the registry and path the images are pulled from.
3. Per-component overrides for etcd and CoreDNS, which let you select their repository and tag separately.

The `--k8s-release` flag sets the Kubernetes version used by kubeadm. The same value can be given
in the configuration file as the `kubernetesVersion` field of the `ClusterConfiguration`.

```shell
kubeadm init --k8s-release v1.20.2
```

The version determines the tags of the API server, controller manager, scheduler and kube-proxy
images, and it selects the matching etcd and CoreDNS versions when you do not override them.

## Setting the image repository

By default, kubeadm pulls from the community registry. If your nodes cannot reach it, set
`imageRepository` to a registry that you operate:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.20.2
imageRepository: registry.example.internal/k8s
```

kubeadm builds each image reference from the repository, the component name and the tag.
For example, the API server image becomes
`registry.example.internal/k8s/kube-apiserver:v1.20.2`.

## Overriding etcd and CoreDNS

The add-ons often follow their own release cycle, so the configuration allows separate settings:

```yaml
etcd:
  local:
    imageRepository: registry.example.internal/etcd
    imageTag: 3.4.13-0
dns:
  type: CoreDNS
  imageRepository: registry.example.internal/coredns
  imageTag: 1.7.0
```

When you set these fields, they take precedence over the repository and tag derived
from the general settings for that one component.

## Preparing images in advance

List the images for a given release, and pull them on every node, or copy them into your
mirror:

```shell
kubeadm config images list --k8s-release v1.20.2
kubeadm config images pull --k8s-release v1.20.2
```

The `list` command prints one image reference per line, which makes it easy to feed into a
script that mirrors the images:

```shell
kubeadm config images list --k8s-release v1.20.2 | while read image; do
  echo "mirror ${image}"
done
```

## Pulling the images on every node

All control plane nodes need the images before `kubeadm init` or `kubeadm join --control-plane`
can finish its work. Worker nodes need the kube-proxy image and the images of any
add-on Pods that run there. Pre-pulling reduces the time that a join takes, and it avoids
failures caused by a slow or unreachable registry.

## Verifying what is running

After the cluster is up, list the images used by system Pods:

```shell
kubectl -n kube-system get pods \
  -o jsonpath='{range .items[*]}{.spec.containers[*].image}{"\n"}{end}' | sort -u
```

Compare the output with the list that kubeadm printed earlier.

## Common problems

* **ImagePullBackOff on a control plane Pod.** The registry is not reachable from the node,
  or the tag is missing from your mirror.
* **Mixed registries.** Only some components point at the private registry. Check the per-component
  overrides in the configuration file.
* **Unexpected tag.** The `kubernetesVersion` field and a command-line flag disagree. Keep the version in one place.

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node
* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/) to work with kubeadm configuration
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster

````

