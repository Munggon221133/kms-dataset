---
title: Enabling Optional API Groups for Authorization Features
content_type: concept
weight: 25
---

<!-- overview -->

Some authentication and authorization features depend on API groups that the
API server does not serve by default. This page explains how to find out which
groups are served, how to switch groups on and off, and what to verify afterward.

<!-- body -->

## Which groups are served

Ask the API server what it serves before you change anything:

```shell
kubectl api-versions | sort
```

Each line is a `group/version`. A group that is missing from the list is not
served, and any request to it returns a `404 Not Found` response.

For a single group, list its resources:

```shell
kubectl api-resources --api-group=rbac.authorization.k8s.io
```

## Enable or disable groups

API groups and versions are enabled or disabled using the API server's
`--runtime-config` flag. The value is a comma-separated list of settings:

```shell
kube-apiserver --runtime-config=rbac.authorization.k8s.io/v1=true,batch/v2alpha1=false
```

Some details about the syntax that are easy to miss:

* `api/all` addresses every group and version, and `api/legacy` addresses only
  the core group.
* A setting for a whole group, such as `batch=false`, applies to every version
  of that group.
* The flag takes a list, so repeating the flag does not add settings; only the
  last occurrence is used. Put all settings into a single value.
* Individual resources can be switched with a `group/version/resource` form,
  for example `batch/v1beta1/cronjobs=false`.

## Order of evaluation

The settings in the list are evaluated from left to right. When two entries
overlap, the later entry wins. This makes it practical to disable everything and
then enable a short list:

```shell
--runtime-config=api/all=false,rbac.authorization.k8s.io/v1=true
```

Be careful with this pattern. Disabling all groups also disables the groups that
kubectl and controllers rely on, so list every group that your cluster needs.

## Where to put the flag

For a cluster created with kubeadm, the API server runs as a static Pod. Edit
`/etc/kubernetes/manifests/kube-apiserver.yaml` and add the flag to the
container `command`:

```yaml
spec:
  containers:
  - command:
    - kube-apiserver
    - --runtime-config=rbac.authorization.k8s.io/v1=true
```

The kubelet restarts the Pod when the file is saved. During the restart the API
server is briefly unavailable, so plan the change for a quiet period. In a
highly available control plane, change one node at a time.

## Verify the result

After the API server is back, repeat the discovery command:

```shell
kubectl api-versions | grep rbac
```

Then confirm that an authorization check against the group works:

```shell
kubectl auth can-i list clusterroles
```

## Common problems

* **The group still does not appear.** Check that the flag is in the manifest
  of every control plane node, and that there is no typo in the group name.
* **The API server does not start.** An unknown group or version in the list
  makes the process exit. Read its log, correct the value, and save the manifest again.
* **Clients report that a resource type is not found.** The client may be asking
  for a version that is not served. Use `kubectl api-resources` to see what the
  server offers.

## {{% heading "whatsnext" %}}

* Read about [Using Admission Controllers](/docs/reference/access-authn-authz/admission-controllers/).
* Read about [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).
