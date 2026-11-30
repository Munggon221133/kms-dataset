---
title: Rolling Out an Application Version with a Deployment
content_type: concept
weight: 37
---

<!-- overview -->
A Deployment lets you move an application from one container image version to
another without downtime. This page walks through a typical rollout of an nginx
application, and explains the options that control how quickly Pods are replaced.

<!-- body -->
## Initial state

Begin with a Deployment that runs three replicas of nginx:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx:1.14.2
        ports:
        - containerPort: 80
```

Create it and wait for the Pods to become available:

```shell
kubectl apply -f web.yaml
kubectl rollout status deployment/web
```

## Moving to a different image version

In this guide, the example Deployment is moved to the image `nginx:1.17.3`. Use
`kubectl set image` to modify the container image:

```shell
kubectl set image deployment/web nginx=nginx:1.17.3
```

You can also run `kubectl edit deployment/web` and modify the value of
`.spec.template.spec.containers[0].image` to `nginx:1.17.3` in the editor.

Either way, the Deployment controller creates a ReplicaSet for the version
`nginx:1.17.3` and scales it up while it scales the old ReplicaSet down.

Confirm the image that the Pods run:

```shell
kubectl describe deployment web
```

The output of the command shows `Image: nginx:1.17.3` in the Pod template.

## Controlling the pace

The `.spec.strategy.rollingUpdate` field has two settings that control how many
Pods are replaced at once:

* `maxUnavailable` - the maximum number of Pods that can be unavailable during the
  rollout. It can be an absolute number or a percentage of the desired replicas.
* `maxSurge` - the maximum number of Pods that can be created above the desired
  number of replicas. It can also be a number or a percentage.

For example, to replace one Pod at a time while never reducing capacity:

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 0
    maxSurge: 1
```

Use `.spec.minReadySeconds` to require that a Pod stays ready for some time before
the controller treats it as available.

## Pausing a rollout

You can pause a Deployment to apply several modifications together, and resume it
when you are ready:

```shell
kubectl rollout pause deployment/web
kubectl set image deployment/web nginx=nginx:1.17.3
kubectl set resources deployment/web -c=nginx --limits=cpu=200m,memory=256Mi
kubectl rollout resume deployment/web
```

While the Deployment is paused, no rollout starts, so only one rollout takes place
after you resume it.

## Checking the history

Each rollout is recorded as a revision. List them with:

```shell
kubectl rollout history deployment/web
```

To see the details of one revision, add the `--revision` flag:

```shell
kubectl rollout history deployment/web --revision=2
```

The number of old ReplicaSets that are kept is controlled by
`.spec.revisionHistoryLimit`. The default value is 10.

## Rolling back

If the rollout does not go well, return to the previous revision:

```shell
kubectl rollout undo deployment/web
```

To go to a specific revision, use `--to-revision`:

```shell
kubectl rollout undo deployment/web --to-revision=1
```

## Common problems

* **ImagePullBackOff.** The image name or tag does not exist, or the node cannot
  reach the registry. Check the spelling of the tag.
* **Pending Pods.** The cluster does not have enough resources to schedule the
  surge Pods. Lower `maxSurge` or add capacity.
* **ProgressDeadlineExceeded.** The rollout did not make progress within
  `.spec.progressDeadlineSeconds`. Inspect the Pods and events to find the cause.

## {{% heading "whatsnext" %}}

* Read about [Deployments](/docs/concepts/workloads/controllers/deployment/).
* Learn how to [manage resources](/docs/concepts/cluster-administration/manage-deployment/).
* See how to [run a stateless application with a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/).
