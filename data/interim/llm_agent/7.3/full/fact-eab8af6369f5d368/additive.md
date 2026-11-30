---
title: Verifying and Troubleshooting Deployment Rollouts
content_type: concept
weight: 35
---

<!-- overview -->
A rollout is the process by which a Deployment replaces Pods that run one version
of your application with Pods that run another. This page describes practical ways
to verify that a rollout has finished, to slow it down to protect availability, and
to find out why it is stuck.

<!-- body -->
## What a successful rollout looks like

A rollout is complete when all of the following are true:

* The number of updated replicas equals the desired number of replicas.
* All replicas are available, which means they have been ready for at least
  `.spec.minReadySeconds`.
* No old replicas are still running.

The Deployment reports this through its `Progressing` and `Available` conditions.
When the rollout finishes, the `Progressing` condition has the reason
`NewReplicaSetAvailable`.

## Waiting for a rollout in scripts

In a deployment pipeline, you usually want to block until the rollout is finished
and fail the job if it is not. Use `kubectl rollout status` with a timeout:

```shell
kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1
kubectl rollout status deployment/nginx-deployment --timeout=120s
```

The command exits with status `0` when the rollout succeeds and a non-zero status
when the timeout is reached or the Deployment exceeds its progress deadline. You
can also wait on a condition:

```shell
kubectl wait deployment/nginx-deployment --for=condition=Available --timeout=120s
```

## Slowing a rollout with `minReadySeconds`

By default, a Pod counts as available as soon as it is ready. A Pod that passes its
readiness probe but crashes a few seconds later would still allow the rollout to
continue. Set `.spec.minReadySeconds` to require that a Pod stays ready for some
time before it counts:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx-deployment
spec:
  replicas: 3
  minReadySeconds: 20
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 0
      maxSurge: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:1.16.1
```

With `maxUnavailable: 0` and `maxSurge: 1`, the Deployment starts one extra Pod
and waits for it to be available for 20 seconds before it removes an old Pod. This
trades rollout speed for safety.

## Finding out why a rollout is stuck

If `kubectl rollout status` does not finish, check the following in order:

1. **Look at the Deployment conditions.**

   ```shell
   kubectl describe deployment nginx-deployment
   ```

   A condition with the reason `ProgressDeadlineExceeded` means no progress was
   made within `.spec.progressDeadlineSeconds`.

2. **Look at the ReplicaSets.** The ReplicaSet for the target version should have
   more replicas over time while the old ReplicaSet shrinks.

   ```shell
   kubectl get replicasets -l app=nginx
   ```

3. **Look at the Pods.** Pods that stay in `Pending` point at scheduling problems
   such as missing resources. Pods in `ImagePullBackOff` point at a wrong image name
   or missing pull credentials. Pods that restart repeatedly point at an application
   or probe problem.

   ```shell
   kubectl get pods -l app=nginx
   kubectl describe pod <pod-name>
   ```

4. **Look at events.**

   ```shell
   kubectl get events --sort-by=.metadata.creationTimestamp
   ```

## Inspecting a specific revision

The rollout history stores a number for each revision. To see the Pod template of
one revision, use the `--revision` flag:

```shell
kubectl rollout history deployment/nginx-deployment --revision=2
```

Compare two revisions by saving their output to files and using a diff tool. This
helps you see which field of the Pod template differs between a working version and
a broken one.

## Caveats

* A Deployment only starts a rollout when `.spec.template` is modified. Scaling the
  Deployment or editing its labels does not create a revision.
* `.spec.progressDeadlineSeconds` only reports a stalled rollout. It does not roll
  back automatically.
* Setting a very high `minReadySeconds` value together with a small
  `progressDeadlineSeconds` value can make a healthy rollout appear to fail.
  Keep the deadline larger than the time needed to bring up all replicas one by
  one.

## {{% heading "whatsnext" %}}

* Read about [Deployments](/docs/concepts/workloads/controllers/deployment/).
* Learn how to [manage resources](/docs/concepts/cluster-administration/manage-deployment/).
* See how to [run a stateless application with a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/).
