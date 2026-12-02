---
title: Pod restart backoff and recovery
content_type: concept
---

When a container exits repeatedly, kubelet restarts it according to the Pod's restart policy. If each attempt fails quickly, immediate restarts can waste node resources and make logs difficult to inspect. Kubelet applies an increasing delay between attempts so the workload has time to recover and operators can investigate the failure.

## Understand the delay

The restart delay grows exponentially and is capped. The earlier maximum was `40s`; in Kubernetes v1.21, the configured maximum is `60s (sequence 15s, 30s, 60s)`. This replaces the prior `30s (sequence 10s, 20s, 30s)` ceiling. The delay resets after a container has run successfully for a sufficient period. This behavior is separate from a Deployment rollout strategy, which controls how replacement Pods are created.

A Pod with a restart policy of `Always` can continue retrying after a container exits:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: worker
spec:
  restartPolicy: Always
  containers:
  - name: worker
    image: registry.k8s.io/pause:3.9
```

The pause image normally stays running; use an application image to reproduce a failing process. A Pod in `CrashLoopBackOff` is still scheduled, but its container has failed repeatedly and kubelet is waiting before another attempt. The status is a symptom, not the root cause.

## Inspect a failing container

Read the current and previous container logs, then inspect Pod events:

```bash
kubectl logs worker
kubectl logs worker --previous
kubectl describe pod worker
```

The previous log stream is useful when the current container has just restarted. Look for exit codes, failed configuration loads, missing files, permission errors, and dependency timeouts. If the container terminates too quickly to retain useful logs, configure the application to emit diagnostic output to standard output and error.

## Troubleshoot safely

Check that the image can be pulled and that its command, arguments, environment, and mounted configuration are correct. Verify resource requests and limits; an out-of-memory termination may look like an application crash but has a different cause. Inspect node conditions when several unrelated Pods fail on the same node.

Do not delete a Pod before collecting events and previous logs if those details matter to the investigation. For a controller-managed Pod, deleting it usually causes a replacement and may hide the original failure pattern. Fix the configuration or dependency, then watch the Pod become Ready. Use a liveness probe only when restarting an unhealthy process can help; an overly aggressive probe can cause a healthy but slow-starting container to enter repeated back-off.
