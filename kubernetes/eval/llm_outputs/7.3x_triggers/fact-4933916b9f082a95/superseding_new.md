---
title: Troubleshoot containers that are being created
content_type: task
---

A Pod can be assigned to a worker node before its containers are ready to run. During startup, kubelet asks the container runtime to prepare the sandbox, pull images, mount volumes, and create each container. A delay or failure in any of these steps can leave the Pod unavailable even though scheduling succeeded.

## Understand the container state

In Kubernetes v1.21, a Pod that has been scheduled but cannot yet run is described as `ContainerCreating` instead of `Waiting`. This state points to work that kubelet or the runtime is performing on the assigned node. It does not by itself identify whether the problem is an image, volume, network sandbox, or runtime configuration issue.

Start with the Pod description and recent events:

```bash
kubectl describe pod web-6c8f6f79c9-qw2z8 -n apps
kubectl get pod web-6c8f6f79c9-qw2z8 -n apps -o wide
kubectl get events -n apps --sort-by=.lastTimestamp
```

The node name shows where to continue the investigation. Events often report image pull failures, missing Secret references, volume attachment timeouts, or sandbox creation errors. Resolve the earliest failure in the sequence first; later messages may be consequences of that initial problem.

## Check images and credentials

Verify the image name and tag, and confirm that the node can reach the registry. For a private registry, check the Pod's `imagePullSecrets` and ensure the Secret exists in the same namespace. On the node, inspect runtime and kubelet logs for authentication, DNS, or network errors. A successful pull from an administrator's workstation does not prove that the worker node has the same network access.

## Check storage and networking

For a volume that has not mounted, inspect the PVC, PV, and storage events. Confirm that the volume supports the requested access mode and can attach to the selected node. For a network sandbox error, inspect the CNI plugin Pods and node logs. A failure that affects many Pods on the same worker may indicate a node-level runtime or network problem rather than an invalid application manifest.

```bash
kubectl get pvc -n apps
kubectl describe node worker-a
kubectl -n kube-system get pods -o wide
```

Do not delete a Pod repeatedly before collecting its events. If a controller owns it, deletion creates another attempt but does not repair a missing image, inaccessible registry, or broken volume. After correcting the cause, watch the replacement Pod until it becomes Ready and confirm that the container health checks pass.

## Separate startup from application failures

Once the container starts, inspect its logs and probes if it exits or remains unready. A container creation delay differs from a process that starts and crashes. Use `kubectl logs --previous` after a restart to inspect the last instance. Keep node-level changes scoped to the affected worker, and drain it only when evidence points to a host problem that requires maintenance.
