---
title: Choosing AppArmor Profile References
content_type: tutorial
weight: 25
---

<!-- overview -->

This page explains how to reference an AppArmor profile from a Pod, and which reference to choose in
common situations.

## {{% heading "prerequisites" %}}

* A cluster whose nodes have AppArmor enabled.
* `kubectl` configured to talk to your cluster.

<!-- lessoncontent -->

## Profile references

Profiles are applied to a container with a Pod annotation:

```yaml
container.apparmor.security.beta.kubernetes.io/<container_name>: <profile_ref>
```

The `<container_name>` is the name of the container to apply the profile to, and `<profile_ref>` is one
of the following:

* `runtime/builtin` refers to the container runtime's default profile.
* `localhost/<profile_name>` refers to a profile loaded on the host under the name `<profile_name>`.
* `unconfined` indicates that no profile is loaded for the container.

Only these three forms are accepted. Any other value causes the Pod to be rejected when it is admitted
to the node.

## The runtime profile

The `runtime/builtin` reference selects the profile that the container runtime provides itself.
For Docker, this resolves to a profile that the runtime generates when it starts the container.
For other runtimes, the profile that is selected depends on the runtime's own configuration.

Using the runtime profile is a good choice when you want a sensible baseline without maintaining
profile files on every node. It gives you the protection built into the runtime and needs no extra
setup beyond having AppArmor enabled on the node.

## Example Pod

The following Pod uses the runtime profile for its only container:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hello-apparmor-runtime
  annotations:
    container.apparmor.security.beta.kubernetes.io/hello: runtime/builtin
spec:
  containers:
  - name: hello
    image: busybox
    command: [ "sh", "-c", "echo 'Hello AppArmor!' && sleep 1h" ]
```

Create the Pod and confirm that it is running:

```shell
kubectl create -f ./hello-apparmor-runtime.yaml
kubectl get pod hello-apparmor-runtime
```

## Using a custom profile

When your workload needs tighter restrictions than the runtime profile offers, load your own profile on
the node and reference it with `localhost/`:

```yaml
container.apparmor.security.beta.kubernetes.io/hello: localhost/k8s-apparmor-example-deny-write
```

The profile has to be loaded on every node where the Pod can be scheduled. Use `apparmor_parser` to
load it:

```shell
sudo apparmor_parser -r /etc/apparmor.d/k8s-apparmor-example-deny-write
```

## Mixing profiles in one Pod

Each container in a Pod can use a different profile. Add one annotation per container, with each key
ending in the matching container name:

```yaml
annotations:
  container.apparmor.security.beta.kubernetes.io/frontend: runtime/builtin
  container.apparmor.security.beta.kubernetes.io/worker: localhost/k8s-apparmor-example-deny-write
  container.apparmor.security.beta.kubernetes.io/debug: unconfined
```

Use `unconfined` sparingly, because a container that runs without a profile has no AppArmor
restrictions.

## Verifying the result

You can check the annotation on a running Pod with:

```shell
kubectl get pod hello-apparmor-runtime -o jsonpath='{.metadata.annotations}'
```

To confirm that the profile is enforced, run a command inside the container that the profile should
deny and check that it fails with a permission error.

## {{% heading "whatsnext" %}}

* [Restrict a Container's Access to Resources with AppArmor](/docs/tutorials/clusters/apparmor/)
* [Pod Security Policies](/docs/concepts/policy/pod-security-policy/)
