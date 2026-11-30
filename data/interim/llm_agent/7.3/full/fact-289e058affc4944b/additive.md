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
