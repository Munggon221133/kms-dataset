---
title: Preparing Images for Offline kubeadm Installs
content_type: task
weight: 45
---

<!-- overview -->

Some clusters are built on machines that cannot reach the public internet. This page
describes how to list the images kubeadm needs, how to stage them on a private registry
or on local disk, and how to point kubeadm at them. The same steps help when you want
faster, repeatable installs across many machines.

## {{% heading "prerequisites" %}}

* A machine with `kubeadm` installed and access to the registry you plan to copy from.
* A container runtime on every node.
* A private registry that the nodes can reach, or a way to copy files to each node.

<!-- steps -->

## List the images kubeadm requires

The `kubeadm config images list` command prints the images that a control plane node
needs for a given version:

```shell
kubeadm config images list --kubernetes-version v1.20.0
```

The list contains the API server, controller manager, scheduler, proxy, `pause`, etcd
and the DNS add-on images. By default, kubeadm pulls images from `k8s.gcr.io`, and the
names printed by this command reflect that repository unless you override it.

To print the list for a configuration file you intend to use, pass the file:

```shell
kubeadm config images list --config kubeadm-config.yaml
```

Use this form when your configuration sets a custom `imageRepository`, so that the list
matches what `kubeadm init` will request.

## Pre-pull the images

Pulling images before you run `kubeadm init` shortens the time the command takes and lets
you catch network problems early:

```shell
kubeadm config images pull --config kubeadm-config.yaml
```

Run the same command on every node that will host control plane components. Worker
nodes need only the proxy and `pause` images, which are pulled when the node joins.

## Save images to disk

When a node has no registry access at all, export the images on a connected machine and
carry them over as archive files. With a container runtime that provides an image
export command, the steps look like this:

```shell
for image in $(kubeadm config images list --kubernetes-version v1.20.0); do
  file=$(echo "$image" | tr '/:' '__').tar
  <runtime> save -o "$file" "$image"
done
```

Copy the archives to each node and load them with the load command of your runtime.
After loading, kubeadm finds the images locally and does not need to pull them.

## Mirror the images to a private registry

For many nodes, a private registry is easier to manage than archives. Tag each image for
your registry, push it, and then tell kubeadm where to look.

1. Pull each image listed by `kubeadm config images list` on a machine with access.
2. Tag each image with your registry host and path.
3. Push the tagged images.
4. Set the repository in the configuration file:

   ```yaml
   apiVersion: kubeadm.k8s.io/v1beta2
   kind: ClusterConfiguration
   kubernetesVersion: v1.20.0
   imageRepository: registry.internal.example/kubernetes
   ```

5. Run `kubeadm init --config kubeadm-config.yaml`.

Keep the image names and tags identical to those in the original list, with only the
registry host and path changed. kubeadm builds each image reference from
`imageRepository`, the component name, and the version tag.

## Verify before you initialize

Run a preflight check to confirm that the images are available and that nothing else is
missing:

```shell
kubeadm init phase preflight --config kubeadm-config.yaml
```

If an image cannot be found, the output names the full reference that kubeadm tried to
pull. Compare it with the entries in your registry to find a mismatch in a path or tag.

## Tips

* Pin the Kubernetes version explicitly when you stage images, so that the list you
  copied matches the version you install.
* Stage the etcd and DNS images too if your configuration overrides their tags.
* Record the exact list of images in version control, so that other people can
  reproduce the mirror.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Learn about [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
* See the [kubeadm implementation details](/docs/reference/setup-tools/kubeadm/implementation-details/).
