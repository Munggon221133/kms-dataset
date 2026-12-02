---
title: Volume Ownership and Group Access for Pods
content_type: task
weight: 31
---

<!-- overview -->
Containers need the right user and group IDs to read and write mounted volumes. This page describes the Pod settings that control volume ownership and shows how to check the result from inside a container.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should be familiar with [configuring a security context for a Pod](/docs/tasks/configure-pod-container/security-context/).

<!-- steps -->
## Pod-level group settings

The `securityContext` of a Pod accepts several fields that influence file access:

- `runAsUser` sets the user ID of container processes.
- `runAsGroup` sets the primary group ID of container processes.
- `supplementalGroups` adds more group IDs to each process.
- `ownerGroup` controls the group that owns volumes.

Of these, `ownerGroup` is the field that affects the volumes themselves. Volumes that support ownership management are modified to be owned by and writable by the GID specified in `ownerGroup`.

## Example

The following Pod sets a user, a primary group and an owner group for its volume:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: volume-permissions
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
    ownerGroup: 2000
  volumes:
  - name: data
    emptyDir: {}
  containers:
  - name: app
    image: busybox:1.28
    command: ["sh", "-c", "sleep 1h"]
    volumeMounts:
    - name: data
      mountPath: /data
```

After the Pod starts, open a shell and inspect the mount path:

```shell
kubectl exec -it volume-permissions -- sh
id
ls -ld /data
```

The `id` output shows user 1000, primary group 3000 and the supplementary group 2000. The `ls` output shows that `/data` has the group ID 2000, which is the value of `ownerGroup`.

## Files created in the volume

Directories in the adjusted volume carry the setgid bit. Files and directories that a process creates inside inherit the group of the parent directory. Therefore files created by a process whose primary group is 3000 still belong to group 2000 on this volume.

```shell
touch /data/testfile
ls -l /data/testfile
```

The output shows the group ID 2000 for `testfile`.

## Volume types

Not every volume type supports ownership management:

- `emptyDir` and block-backed persistent volumes generally support it.
- Network file systems may map IDs on the server, so ownership should be prepared on the server side.
- `hostPath` volumes expose the ownership that already exists on the node.
- Read-only mounts keep the ownership of their files.

## Preparing ownership with an init container

If a volume type does not support ownership management, use an init container that runs as root to set the ownership before the main container starts:

```yaml
initContainers:
- name: fix-permissions
  image: busybox:1.28
  command: ["sh", "-c", "chown -R 1000:3000 /data"]
  securityContext:
    runAsUser: 0
  volumeMounts:
  - name: data
    mountPath: /data
```

This approach requires permission to run as root, which many cluster policies forbid.

## Diagnosing permission problems

When a container logs `permission denied` for a path under a mount, compare numbers rather than names:

```shell
id
ls -ln /data
```

Compare the owner and group IDs in the listing with the IDs reported by `id`. A mismatch means the process is not part of the group that owns the files, and you should adjust the group settings of the Pod accordingly.

## Checklist

1. Print the process identity and the file ownership by number.
2. Check whether the volume type supports ownership management.
3. Choose between `ownerGroup`, `supplementalGroups` and an init container.
4. Re-create the Pod and verify with `ls -ld` and `id`.

## {{% heading "whatsnext" %}}

* Read about [configuring a security context for a Pod or container](/docs/tasks/configure-pod-container/security-context/).
* Learn about [persistent volumes](/docs/concepts/storage/persistent-volumes/).
* See the [Pod Security Standards](/docs/concepts/security/pod-security-standards/).
