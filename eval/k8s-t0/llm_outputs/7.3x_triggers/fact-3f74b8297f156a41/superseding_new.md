---
title: Mark a StorageClass as the default
content_type: task
---

A default StorageClass is used when a PersistentVolumeClaim does not specify `storageClassName`. This allows a cluster to provision storage for common claims without requiring every workload author to choose a class explicitly. The default should represent an appropriate general-purpose option for the cluster, while specialized workloads can request a different class.

## Set the default annotation

In Kubernetes v1.21, mark a StorageClass as default by setting the `storageclass.kubernetes.io/default` annotation to the string `true`. This replaces the earlier annotation key `storageclass.kubernetes.io/is-default-class`. The annotation is metadata on the StorageClass and does not change the provisioner or parameters used to create volumes.

A StorageClass manifest can include the annotation:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: standard
  annotations:
    storageclass.kubernetes.io/default: "true"
provisioner: example.csi.driver
volumeBindingMode: WaitForFirstConsumer
```

Use a provisioner supported by your cluster; the example driver name is illustrative. Apply the manifest and check the class:

```bash
kubectl apply -f standard-storageclass.yaml
kubectl get storageclass
kubectl describe storageclass standard
```

The default class is commonly displayed with a `(default)` marker. A claim that sets `storageClassName` explicitly continues to request that class. To request no dynamic provisioning, a claim can use an empty string where supported by the API and storage workflow.

## Avoid ambiguous defaults

At most one StorageClass should normally be marked default. If multiple classes carry the default annotation, a PVC without a class may be provisioned in an unexpected way or rejected depending on the cluster behavior. Before promoting a new default, remove the annotation from the existing one and verify the result. Keep the manifests for both classes under version control so the intended state is reproducible.

A default class does not guarantee that a volume can be created. The provisioner must be installed and healthy, and its parameters must be valid for the storage backend. Inspect PVC events when a claim remains pending. Also check zone constraints, access modes, capacity, and `volumeBindingMode`.

## Change the default safely

If your cluster distribution or addon manager reconciles StorageClass objects, a manual patch may be overwritten. Update the source configuration used by that manager. Test the change with a new PVC before relying on it for production data. Existing claims and bound volumes are not automatically moved when the default class changes, so plan a data migration separately when workloads need a different backend. Review capacity and performance characteristics with application owners before promoting a class, especially where provisioned volumes incur ongoing cost.
