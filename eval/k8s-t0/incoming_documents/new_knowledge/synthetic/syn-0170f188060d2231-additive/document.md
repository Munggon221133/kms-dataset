---
title: Tuning Image Garbage Collection Thresholds
content_type: concept
weight: 71
---

<!-- overview -->

The kubelet removes unused container images to keep node disks from filling up. This page
describes how the image thresholds interact with disk usage, how to size them for different node
types, and how to observe what garbage collection does on a node.

<!-- body -->

## How the thresholds work

The kubelet checks the usage of the filesystem that holds images at regular intervals. Two
flags define the behavior:

* `--image-gc-high-threshold` is the disk usage percentage that starts image garbage collection.
* `--image-gc-low-threshold` is the usage percentage that the kubelet tries to reach before it stops.

When usage goes above the high threshold, the kubelet deletes unused images, starting with the
least recently used ones, until usage falls below the low threshold. Images that are used by a
running container are never removed.

The high threshold must be greater than the low threshold, or the kubelet refuses to start.

## Relationship to eviction

The image threshold flags belong to the older garbage collection mechanism. The kubelet
eviction manager covers a related need: `--image-gc-high-threshold` is related to
`--eviction-hard` or `--eviction-soft`, which let existing eviction signals trigger image garbage
collection. In practice, a node that uses eviction thresholds on `imagefs.available` has two
mechanisms watching the same filesystem, so it is worth understanding which one acts first.

As a rule of thumb, set the garbage collection high threshold lower than the point at which an
eviction signal fires. Then image cleanup takes place before the kubelet needs to evict Pods.

## Choosing values

The defaults suit many nodes, but the right numbers depend on how images are used.

| Node type | Suggestion |
|-----------|------------|
| Small disks, many different images | Lower both thresholds, for example 70 and 60 percent |
| Large disks, few stable images | Keep defaults, or raise the high threshold |
| Build or CI nodes with frequent pulls | Lower thresholds and a wide gap between them |
| Nodes with a separate image filesystem | Tune against the image filesystem, not the root disk |

A small gap between the thresholds makes the kubelet clean up often, in short rounds.
A wide gap makes cleanup less frequent, but each round removes more images and re-pulling them
later takes longer.

## Example configuration

The same settings can be placed in the kubelet configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
imageGCHighThresholdPercent: 80
imageGCLowThresholdPercent: 70
```

Restart the kubelet after you change the file.

## Observing garbage collection

The kubelet reports image cleanup in its log. Search for the relevant messages:

```shell
sudo journalctl -u kubelet | grep -i "image garbage collection"
```

You can also look at the kubelet metrics endpoint for the filesystem figures, and compare them
with the thresholds you have set. To see the images present on a node, use the container runtime tooling:

```shell
sudo crictl images
sudo crictl imagefsinfo
```

## Caveats

* Percentages refer to the filesystem as a whole. Other data on the same disk, such as logs,
  also counts towards usage, so image cleanup may not free enough space on its own.
* If every image is in use, there is nothing to delete, and the kubelet reports a failure to free space.
* A pre-pulled image that no Pod uses yet is a candidate for removal. If you pre-pull images
  for fast startup, keep the thresholds high enough that they are not removed.
* Images are removed per node. Other nodes keep their copies, so a Pod scheduled elsewhere may still start fast.

## {{% heading "whatsnext" %}}

See [Configuring Out Of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/) for more details.
