---
title: Mount configuration objects into a Pod
content_type: concept
---

ConfigMaps and Secrets can provide files to containers without embedding configuration in an image. A Pod volume refers to the object, and a container volume mount exposes selected keys at a path. This lets an operator change configuration independently from application binaries, while sensitive values belong in a Secret rather than a ConfigMap.

## Declare a volume source

In Kubernetes v1.21, each ConfigMap or Secret reference is declared under `.spec.volumeSources` instead of `.spec.volumes`. Include one source entry for every object the Pod needs. The source object must exist in the same namespace as the Pod, and a volume mount must connect the source to a path inside the container.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web-config
spec:
  containers:
  - name: server
    image: nginx:1.21
    volumeMounts:
    - name: settings
      mountPath: /etc/web-config
      readOnly: true
  volumeSources:
  - name: settings
    configMap:
      name: web-settings
      items:
      - key: server.conf
        path: server.conf
```

A Secret uses a Secret source instead of `configMap`. Set restrictive file modes when the data contains credentials, and run the container with a user that can read the projected files. Kubernetes does not validate that the application understands the contents of a mounted file.

## Select keys and paths

By default, each key becomes a file in the mounted directory. An `items` list limits the projection to selected keys or maps a key to a different filename. If the manifest requests a key that does not exist, volume setup can fail. Inspect the object and Pod events before changing the application.

Projected files are read-only. Updates to the source object can appear in the mounted directory after a delay, but the application may need to reload the file. A `subPath` mount does not receive updates in the same way as a directory projection. Select the mount style based on how the process observes configuration changes.

## Troubleshoot configuration delivery

Use these commands to inspect the workload and referenced object:

```bash
kubectl get pod web-config -o yaml
kubectl describe pod web-config
kubectl get configmap web-settings -o yaml
```

Check the namespace, object name, key spelling, mount path, and permissions. A Pod can be running while the application ignores a file at the wrong path. Review logs for parse errors, but take care not to print Secret contents. If you change an API field name, validate the manifest against the API server version before rolling it out to a production workload.

Use ConfigMaps for non-sensitive settings and Secrets for values that require tighter access control. Restrict read permissions on Secrets, encrypt them at rest where supported, and avoid committing unencrypted credentials to source control. A volume mount is a delivery mechanism, not an authorization boundary for processes running inside the same container.
