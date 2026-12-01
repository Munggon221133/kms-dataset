---
title: Image garbage collection and node disk pressure
content_type: concept
---

The kubelet removes unused container images when local storage is running low. Image garbage collection helps a node continue to run workloads without an administrator manually deleting images that might still be needed. It works alongside eviction: garbage collection reclaims space by deleting unused images, while eviction may remove Pods when a node cannot maintain its resource thresholds.

## Image thresholds and eviction

Kubelet's image manager compares filesystem usage with configured thresholds. When usage crosses the high threshold, it removes least recently used images until usage falls toward the low threshold. Running containers keep their images in use, so garbage collection focuses on images that are no longer needed by a container. The thresholds apply to the filesystem monitored by kubelet; they do not reserve space for application logs or writable container layers.

From Kubernetes v1.21, configure the image-collection trigger with `--eviction-image-gc-signal`; this dedicated setting replaces the earlier use of `--eviction-hard or --eviction-soft` for triggering image cleanup. Continue to use eviction thresholds for node pressure decisions, and tune image cleanup separately so kubelet can reclaim image storage before Pods are forced off the node.

A kubelet configuration can set image thresholds and eviction behavior together:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
imageGCHighThresholdPercent: 85
imageGCLowThresholdPercent: 80
evictionHard:
  memory.available: "100Mi"
```

The dedicated image signal is configured through the kubelet's supported command-line or configuration interface for the release in use. Confirm the accepted syntax with `kubelet --help` and the configuration reference for that version before deploying it. Avoid copying flags blindly between kubelet releases, because command-line settings can change as configuration fields evolve.

## Observe cleanup behavior

Inspect node conditions and events to determine whether disk pressure is present:

```bash
kubectl describe node worker-a
kubectl get events -A --sort-by=.lastTimestamp
```

On the node, review kubelet logs and filesystem capacity for the image storage location. A high threshold set too close to full capacity can leave insufficient working space for image pulls and container writes. A threshold that is too low can cause repeated downloads and increase startup time or network use. Choose a margin that reflects image sizes, pull patterns, and the amount of space reserved for logs and local data.

## Operational considerations

Image garbage collection removes cached layers, not the registry copy. If an image is removed and a Pod later needs it, the runtime pulls it again unless the image remains available locally. Workloads with `imagePullPolicy: Always` can contact a registry even when layers are cached, depending on runtime behavior. Ensure that registry credentials and network access are available during rescheduling.

Do not run an external image-pruning utility against storage managed by the container runtime while kubelet is using it. Such tools may race with active pulls or remove data the runtime expects. If disk pressure persists after cleanup, investigate logs, ephemeral storage use, image sizes, and the node's disk allocation rather than lowering thresholds without understanding the workload.
