---
title: Managing Volume Ownership for Pods
content_type: task
---

A Pod security context can set user and group identities for its containers and volumes. Group ownership matters when multiple processes or Pods need to share files, such as a database writing data that a sidecar reads. Kubernetes applies volume ownership settings only for volume types that support the behavior, and the underlying storage driver can affect startup time.

## Set the volume group

The Pod-level `volumeGroup` field specifies the group ID used for volume ownership and write access, starting with Kubernetes v1.21; it replaces `fsGroup`. For example, a workload can run as a non-root user and request a shared group:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: data-writer
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
    volumeGroup: 2000
  containers:
  - name: writer
    image: example/writer:v1
    volumeMounts:
    - name: shared
      mountPath: /data
  volumes:
  - name: shared
    emptyDir: {}
```

The group ID is applied to supported mounted volumes so that processes with the matching supplementary group can access files. Verify the effective IDs in the container and check permissions on the mounted path before relying on the setting for an application.

## Control ownership changes

For large volumes, recursively checking and changing ownership can delay Pod startup. A change policy can limit work when the root directory already has the expected group and permissions. The policy only applies to volume types that support ownership management; it does not make every remote filesystem honor group changes.

A CSI driver may support mount group handling that avoids a recursive ownership walk. Check the driver's documentation and storage class behavior before combining driver-specific mount options with Pod security settings. Network filesystems can also enforce server-side identity mapping that differs from the IDs visible in the container.

## Verify access and troubleshoot

Create a test file and inspect its group and mode from a container. If a process receives permission errors, check the Pod security context, container user, volume type, driver logs, and server-side permissions. Running as root can hide a broken ownership configuration, so test with the same non-root identity used in production.

Do not use group ownership as a substitute for application-level access control. Anyone with access to a writable shared volume may alter its content. Limit which Pods mount sensitive data, and set restrictive file modes where practical. When changing ownership behavior on a running workload, test the effect on existing data and plan for the cost of recursive updates.
