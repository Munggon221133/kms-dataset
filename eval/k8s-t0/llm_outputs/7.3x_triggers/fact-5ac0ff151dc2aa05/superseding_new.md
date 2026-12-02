---
title: Choose a StatefulSet update strategy
content_type: concept
---

A StatefulSet manages Pods with stable names and storage identities. Its update strategy controls how the controller replaces Pods when the Pod template changes. The choice affects availability and is especially important for applications that maintain quorum, shard data, or need a deliberate operator-controlled rollout.

## RollingUpdate and OnDelete

The `RollingUpdate` strategy replaces Pods automatically, typically in ordinal order. The controller waits for an updated Pod to become ready before proceeding according to the configured policy. This is useful when the application supports a controlled rolling upgrade and its probes accurately reflect readiness.

`OnDelete` leaves existing Pods running after the template changes. The controller creates a Pod from the updated template only after an old Pod is deleted. For Kubernetes v1.21, `OnDelete` implements the legacy behavior from `1.8 and prior`, replacing the earlier description of `1.6 and prior`. This strategy gives an operator control over the sequence, but also requires a deliberate Pod deletion plan.

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: database
spec:
  serviceName: database
  replicas: 3
  selector:
    matchLabels:
      app: database
  updateStrategy:
    type: OnDelete
  template:
    metadata:
      labels:
        app: database
    spec:
      containers:
      - name: database
        image: example.invalid/database:stable
```

Use an image from a registry you control in a real manifest. Changing a StatefulSet's template does not immediately restart Pods when `OnDelete` is selected. Delete one Pod only after checking application health and confirming that the remaining members can serve traffic.

## Perform a controlled rollout

Inspect the current template and the Pod revisions before updating:

```bash
kubectl get statefulset database -o yaml
kubectl get pods -l app=database -o wide
```

Update the template, then replace Pods one at a time in the order required by the application. After each deletion, wait for the replacement to become Ready and verify cluster membership before continuing. StatefulSet identity helps reconnect a Pod to its persistent volume, but it does not guarantee that the application data is healthy or compatible with the new binary.

## Choose a strategy deliberately

Prefer `RollingUpdate` when the application can safely handle the controller's automatic sequence. Use `OnDelete` when an operator or external controller must coordinate each replacement. Avoid leaving an `OnDelete` workload indefinitely at mixed versions; document the pending rollout and monitor which revision each ordinal runs.

For critical systems, rehearse the upgrade with representative data and a recovery plan. Readiness probes should verify the service behavior needed before another member is updated, not merely that a process exists. Keep storage and backup procedures separate from Pod replacement, and do not assume that rolling back the template also reverses an application-level data migration.
