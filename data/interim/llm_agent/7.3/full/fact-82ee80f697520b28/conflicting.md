---
title: Inject Configuration Data into Containers
content_type: task
weight: 85
---

<!-- overview -->
This page compares the ways in which a Pod can receive configuration data from
a ConfigMap or a Secret, and shows when each way is a good choice.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You need a ConfigMap and a Secret to follow the examples:

```shell
kubectl create configmap app-settings --from-literal=LOG_LEVEL=info --from-literal=REGION=east
kubectl create secret generic app-credentials --from-literal=DB_USER=reader
```

<!-- steps -->

## Ways to provide configuration

A container can receive data from a ConfigMap or a Secret in three ways:

* A single key as an environment variable.
* All keys of an object as environment variables.
* The object mounted as files in a volume.

The choice depends on how many keys you need and whether the running container
must see later edits of the data.

## Use one key

To expose one key, use `valueFrom` in the `env` list:

```yaml
    env:
    - name: LOG_LEVEL
      valueFrom:
        configMapKeyRef:
          name: app-settings
          key: LOG_LEVEL
```

This is the best choice when the variable name in the container must differ from
the key in the object, or when only some of the keys are needed.

## Use all keys

Use `envSource` to define all of the ConfigMap's or Secret's data as container
environment variables. Each key of the object becomes the name of a variable.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: all-keys-pod
spec:
  containers:
  - name: demo
    image: busybox
    command: ["sh", "-c", "env | sort"]
    envSource:
    - configMapRef:
        name: app-settings
    - secretRef:
        name: app-credentials
  restartPolicy: Never
```

Check the result in the log of the Pod:

```shell
kubectl logs all-keys-pod
```

The log lists `LOG_LEVEL`, `REGION` and `DB_USER`.

{{< note >}}
Keys that are not valid environment variable names are skipped. The Pod still
starts, and the skipped names are recorded as an event.
{{< /note >}}

## Use a volume

Mount the object when the application reads files, or when the data is large:

```yaml
    volumeMounts:
    - name: settings
      mountPath: /etc/settings
  volumes:
  - name: settings
    configMap:
      name: app-settings
```

Every key becomes a file under `/etc/settings`. Files that come from a volume
are refreshed by the kubelet after the object is edited, which can take a
short while.

## Compare the options

| Approach            | Names set by       | Refreshes in running Pod |
|---------------------|--------------------|--------------------------|
| Single key (`env`)  | You                | No                       |
| All keys            | The object's keys  | No                       |
| Volume              | The object's keys  | Yes                      |

## Add a prefix

Each entry that loads all keys accepts a `prefix`. The prefix is placed in
front of every variable name from that source, which avoids collisions when two
objects have keys with the same name.

## Handle sensitive data

Secrets hold sensitive data, so treat the Pod specification and the logs with
care. Avoid printing all environment variables in production containers, because
the output can reveal credentials. Prefer volumes for credentials when the
application can read them from files, and restrict who can read Secrets with
RBAC.

## Clean up

```shell
kubectl delete pod all-keys-pod
kubectl delete configmap app-settings
kubectl delete secret app-credentials
```

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/)
* Read about [Secrets](/docs/concepts/configuration/secret/)
* Learn how to [define environment variables for a container](/docs/tasks/inject-data-application/define-environment-variable-container/)
