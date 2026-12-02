---
title: Troubleshooting Volume Permissions in Pods
content_type: task
weight: 30
---

<!-- overview -->
When a container cannot read or write a mounted volume, the cause is usually a mismatch between the user and group IDs of the process and the ownership of the files. This page describes a practical approach to diagnosing these problems and the Pod settings that help.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should be familiar with [configuring a security context for a Pod](/docs/tasks/configure-pod-container/security-context/).

<!-- steps -->
## Identify the symptoms

Permission problems on volumes typically appear as one of the following:

- Application logs that contain `permission denied` when opening or creating files under the mount path.
- A container that exits right after start because it cannot write a lock file or a socket.
- Files created by one Pod that cannot be modified by another Pod that mounts the same volume.

## Inspect the process and the files

Start a shell in the failing container, or in a debugging Pod that mounts the same volume, and print the identity of the process and the ownership of the mount path:

```shell
kubectl exec -it my-pod -- sh
id
ls -ld /data
ls -ln /data
```

The `id` command prints the user ID, the primary group ID and the supplementary groups. Compare these numbers with the owner and group shown by `ls -ln`. The numeric form is useful because names in the container image may not match the names on the volume.

## Use fsGroup for shared access

For volume types that support ownership management, you can set the `fsGroup` field in the Pod's `securityContext` so that the mounted volume is accessible to a common group. The process is then given that group as a supplementary group, and the group has access to the files:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: volume-permissions
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
    fsGroup: 2000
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

After the Pod starts, run `ls -ld /data` inside the container. The directory should show the group ID 2000 and the group should have write permission.

## The setgid bit

Kubernetes sets the setgid bit on directories in a volume that it adjusts for `fsGroup`. As a result, files and directories created inside inherit the group of the parent directory, not the primary group of the process. This is why files created by a process with `runAsGroup: 3000` still carry the group 2000 inside the volume.

You can confirm this by looking for the `s` in the permission string:

```shell
ls -ld /data
# drwxrwsrwx 2 root 2000 4096 /data
```

## Volume types that behave differently

Not every volume type supports ownership management. Keep these points in mind:

- `emptyDir`, and block-backed persistent volumes formatted by the kubelet, generally support it.
- Network file systems may not support ownership changes, or may map IDs on the server side. For these, set the ownership on the server or in the export configuration.
- `hostPath` volumes expose whatever ownership already exists on the node, so the process must match it, or the directory must be prepared in advance.
- Read-only mounts cannot be adjusted, and files in them keep their original ownership.

## Prepare ownership with an init container

If you cannot rely on `fsGroup`, an init container that runs as root can set up the ownership before the main container starts:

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

This approach works for any volume that the init container can write to, but it requires permission to run as root, which many policies forbid.

## Supplemental groups

When a volume is already owned by a known group, you can instead add that group to the process with `supplementalGroups`:

```yaml
securityContext:
  supplementalGroups: [4000]
```

This setting adds the listed groups to the process but does not alter the ownership of any files.

## Checklist

1. Print the process identity and the file ownership by number.
2. Check whether the volume type supports ownership management.
3. Choose between `fsGroup`, `supplementalGroups` and an init container.
4. Re-create the Pod and verify with `ls -ld` and `id`.

## {{% heading "whatsnext" %}}

* Read about [configuring a security context for a Pod or container](/docs/tasks/configure-pod-container/security-context/).
* Learn about [persistent volumes](/docs/concepts/storage/persistent-volumes/).
* See the [Pod Security Standards](/docs/concepts/security/pod-security-standards/).
