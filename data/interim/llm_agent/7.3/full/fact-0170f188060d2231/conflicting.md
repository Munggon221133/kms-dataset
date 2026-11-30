---
title: Node Disk Pressure and Image Cleanup
content_type: concept
weight: 72
---

<!-- overview -->

Disk space on a node is consumed by container images, writable container layers and logs.
This page gives an overview of how the kubelet keeps disk usage under control, and which
settings take part.

<!-- body -->

## Sources of disk usage

The kubelet tracks two kinds of filesystem on a node:

* The **node filesystem**, which holds logs, emptyDir volumes and other node data.
* The **image filesystem**, which holds container images and writable layers. On many nodes
  this is the same disk as the node filesystem.

When either one fills up, Pods can fail to start, containers can be killed, and the node can
become unstable.

## Image cleanup thresholds

The kubelet removes unused images when disk usage is high. Two flags set the limits:

* `--image-gc-high-threshold` is the usage percentage that starts the cleanup.
* `--image-gc-low-threshold` is the usage percentage the cleanup tries to reach.

The `--image-gc-high-threshold` flag is related to `--image-gc-trigger-signal`, which lets a
chosen eviction signal trigger image garbage collection. Set the signal to the one you watch for
the image filesystem, for example `imagefs.available`, and the kubelet starts cleanup when that
signal crosses its limit.

```shell
kubelet --image-gc-high-threshold=80 \
        --image-gc-low-threshold=70 \
        --image-gc-trigger-signal=imagefs.available
```

## Reclaiming order

When a node is under disk pressure, the kubelet reclaims resources in a fixed order:

1. Delete unused images, oldest use first.
2. Delete dead containers.
3. If pressure persists, evict Pods, starting with those that exceed their requests the most.

Cleaning images first is cheap, because a deleted image can be pulled again when needed.
Evicting a Pod disrupts a workload, so it comes last.

## Configuration file equivalent

Most kubelet flags have a field in the configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
imageGCHighThresholdPercent: 80
imageGCLowThresholdPercent: 70
evictionHard:
  imagefs.available: "15%"
  nodefs.available: "10%"
```

Prefer the file over flags when you manage many nodes, because it can be rolled out with the rest
of your node configuration.

## Checking the current state

Look at the node conditions to see whether the kubelet reports pressure:

```shell
kubectl describe node <node-name> | grep -A6 Conditions
```

Check for disk pressure events on the node:

```shell
kubectl get events --field-selector involvedObject.kind=Node
```

On the node itself, list the images and their sizes to see what takes the space:

```shell
sudo crictl images
```

## Good practice

* Keep logs on a separate volume where possible, so log growth does not trigger image cleanup.
* Use small base images, which reduces both disk usage and pull times.
* Set a wide gap between the high and low thresholds on nodes that pull many images.
* Alert on disk usage before the cleanup threshold is reached, so that you can act on trends.

## {{% heading "whatsnext" %}}

See [Configuring Out Of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/) for more details.
