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
