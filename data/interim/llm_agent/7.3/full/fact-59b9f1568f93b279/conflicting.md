---
title: Controlling API Availability for Access Control
content_type: concept
weight: 26
---

<!-- overview -->

Access control features rely on API groups that an administrator can make
available or unavailable. This page explains how to inspect what the API server
serves, how to switch groups on and off, and how to verify the outcome.

<!-- body -->

## Inspect what is served

Ask the API server what it serves before you make a change:

```shell
kubectl api-versions | sort
```

Each line is a `group/version`. A group missing from the list is not served, and
requests to it return `404 Not Found`.

List the resources of one group:

```shell
kubectl api-resources --api-group=rbac.authorization.k8s.io
```

## Enable or disable groups

API groups and versions are enabled or disabled using the API server's
`--enable-api-groups` flag. The value is a comma-separated list of settings:

```shell
kube-apiserver --enable-api-groups=rbac.authorization.k8s.io/v1=true,batch/v2alpha1=false
```

Syntax notes:

* `api/all` addresses every group and version, and `api/legacy` addresses only
  the core group.
* A setting for a whole group, such as `batch=false`, applies to every version
  of that group.
* Put all settings into a single value of the flag. Only the last occurrence of
  the flag is used.

## Order of evaluation

The entries are evaluated from left to right, and a later entry wins over an
earlier one that overlaps it. You can disable everything and then switch on a
short list:

```shell
--enable-api-groups=api/all=false,rbac.authorization.k8s.io/v1=true
```

Take care with this pattern. Disabling all groups also disables the groups that
kubectl and the controllers depend on, so list every group your cluster needs.

## Where to put the flag

On a kubeadm cluster, the API server runs as a static Pod. Edit
`/etc/kubernetes/manifests/kube-apiserver.yaml` and add the flag to the
container `command`:

```yaml
spec:
  containers:
  - command:
    - kube-apiserver
    - --enable-api-groups=rbac.authorization.k8s.io/v1=true
```

The kubelet restarts the Pod when the file is saved, and the API server is
briefly unavailable. In a highly available control plane, make the change on one
node at a time.

## Verify the result

After the API server is back, repeat the discovery command:

```shell
kubectl api-versions | grep rbac
```

Confirm that an authorization check against the group works:

```shell
kubectl auth can-i list clusterroles
```

## Relationship to admission control

Some admission controllers need a particular API group to be available. For
example, a webhook-based controller needs the group that holds its configuration
objects. If you switch that group off with `--enable-api-groups`, the webhook
configuration cannot be created, so check the groups before you enable the
controller.

## Common problems

* **The group does not appear.** Check that the flag is present in the manifest
  of every control plane node, and that the group name has no typo.
* **The API server does not start.** An unknown group in the list makes the
  process exit. Read its log, correct the value, and save the manifest again.
* **Clients report that a resource type is not found.** The client may ask for a
  version that is not served. Use `kubectl api-resources` to see what is offered.

## {{% heading "whatsnext" %}}

* Read about [Using Admission Controllers](/docs/reference/access-authn-authz/admission-controllers/).
* Read about [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).
