---
title: Managing Pod Configuration with Kustomize
content_type: task
weight: 36
---

<!-- overview -->

Kustomize lets you keep the configuration of a workload together with its
ConfigMaps and Secrets in one directory. This page shows how to generate a
ConfigMap with `kubectl` and how to apply it with a Pod.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a working `kubectl`. The first `kubectl` version that supports `kustomization.yaml` is 1.16,
so check your client version with `kubectl version --client`.

<!-- steps -->

## Create the files

Create a directory and add a properties file:

```shell
mkdir demo-config
cd demo-config
printf 'mode=standard\ntimeout=30\n' > demo.properties
```

## Write the kustomization

Create `kustomization.yaml` in the same directory:

```yaml
configMapGenerator:
- name: demo-config
  files:
  - demo.properties
resources:
- pod.yaml
```

Add a Pod manifest named `pod.yaml` that mounts the ConfigMap as a volume:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: demo
spec:
  containers:
  - name: app
    image: busybox:1.28
    command: ["sleep", "3600"]
    volumeMounts:
    - name: config
      mountPath: /etc/demo
  volumes:
  - name: config
    configMap:
      name: demo-config
```

The generated ConfigMap receives a suffix derived from its content. The
reference in the Pod is rewritten to the suffixed name automatically.

## Preview and apply

Render the output to check it before you create anything:

```shell
kubectl kustomize .
```

Apply the directory:

```shell
kubectl apply -k .
```

## Verify the result

List the objects:

```shell
kubectl get configmaps
kubectl get pod demo
```

Read the mounted file from inside the Pod:

```shell
kubectl exec demo -- cat /etc/demo/demo.properties
```

The output matches the content of the properties file.

## Change a setting

Edit `demo.properties` and apply the directory again:

```shell
kubectl apply -k .
```

Because the ConfigMap name depends on its content, a ConfigMap with a different
name is created and the Pod manifest points to it. Pods that are managed by a
Deployment are replaced by the controller. A bare Pod must be deleted and
created again to pick up the change.

## Choosing generators or plain manifests

Use a generator when:

- the data lives in files that other tools also read;
- you want a change in data to produce a rollout of dependent workloads;
- the same data is shared by several overlays.

Use a plain ConfigMap manifest when the object is small and rarely changes, or
when other systems refer to it by a fixed name.

## Clean up

Delete everything that the directory created:

```shell
kubectl delete -k .
```

## {{% heading "whatsnext" %}}

- Read [Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/).
- See [Declarative Management of Kubernetes Objects Using Kustomize](/docs/tasks/manage-kubernetes-objects/kustomization/).
