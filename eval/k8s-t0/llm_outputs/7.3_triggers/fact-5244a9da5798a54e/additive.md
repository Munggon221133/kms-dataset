---
title: Rotate Secret Values Consumed by Pods
content_type: task
weight: 55
---

<!-- overview -->

This page shows how to change the data in a Secret and how running Pods pick up
the change, depending on whether the Pod consumes the Secret as environment
variables or as a mounted volume.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

<!-- steps -->

## Create a Secret and two consumers

Create a Secret with one key:

```shell
kubectl create secret generic db-credentials --from-literal=password='s3cr3t-one'
```

Here is a Pod that consumes the Secret in two ways: as an environment variable
and as a volume.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: secret-consumer
spec:
  containers:
  - name: app
    image: busybox:1.33
    command: ["sh", "-c", "while true; do sleep 3600; done"]
    env:
    - name: DB_PASSWORD
      valueFrom:
        secretKeyRef:
          name: db-credentials
          key: password
    volumeMounts:
    - name: creds
      mountPath: /etc/creds
      readOnly: true
  volumes:
  - name: creds
    secret:
      secretName: db-credentials
```

Create the Pod:

```shell
kubectl apply -f secret-consumer.yaml
```

## Change the Secret

Replace the value in the Secret:

```shell
kubectl create secret generic db-credentials --from-literal=password='s3cr3t-two' \
  --dry-run=client -o yaml | kubectl apply -f -
```

## Observe how each consumer reacts

The environment variable and the mounted file behave differently after the
Secret changes.

Check the environment variable:

```shell
kubectl exec secret-consumer -- sh -c 'echo $DB_PASSWORD'
```

The output still shows `s3cr3t-one`. Environment variables are resolved once,
when the container starts, and they are never refreshed while the container runs.

Check the mounted file after about a minute:

```shell
kubectl exec secret-consumer -- cat /etc/creds/password
```

The output shows `s3cr3t-two`. The kubelet periodically syncs mounted Secret
volumes, so the file content is updated without restarting the container.

{{< note >}}
A container that mounts a Secret with a
[subPath](/docs/concepts/storage/volumes/#using-subpath) does not receive
updates to that Secret.
{{< /note >}}

## Make environment variables pick up the change

Because environment variables are fixed at container start, you must restart
the Pods to apply a new value. For a Deployment, trigger a rolling restart:

```shell
kubectl rollout restart deployment/my-app
```

For a bare Pod, delete and re-create it:

```shell
kubectl delete pod secret-consumer
kubectl apply -f secret-consumer.yaml
```

## Make a Secret immutable

If a Secret is never meant to change, mark it immutable. Pods then cannot be
surprised by an edit, and the kubelet stops watching the Secret, which reduces
load on the API server:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: db-credentials-v2
immutable: true
stringData:
  password: s3cr3t-two
```

Once a Secret is immutable, you cannot change its `data`, and you cannot turn
the field back to `false`. To rotate the value, create a Secret under a new name
and point your Pods at it.

## A rotation pattern that avoids restarts of the whole fleet

1. Create a new Secret whose name includes a version, such as `db-credentials-v2`.
2. Update the Deployment template to reference the new name.
3. Let the rolling update replace Pods gradually.
4. Delete the old Secret after the rollout completes.

This approach leaves a clear audit trail of which Pods used which credential
version, and a rollback of the Deployment also rolls back the credential.

## Cleaning up

```shell
kubectl delete pod secret-consumer
kubectl delete secret db-credentials db-credentials-v2
```

## {{% heading "whatsnext" %}}

* Read more about [Secrets](/docs/concepts/configuration/secret/).
* Learn about [distributing credentials securely](/docs/tasks/inject-data-application/distribute-credentials-secure/).
