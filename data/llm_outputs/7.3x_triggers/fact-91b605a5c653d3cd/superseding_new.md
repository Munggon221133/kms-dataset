---
title: Configuring kubeadm Image Repositories
content_type: task
---

During cluster initialization, kubeadm pulls control-plane and supporting images from a container registry. The registry must be reachable from each control-plane host, and the required image tags must be available for the Kubernetes version being installed. In restricted or mirrored environments, configure kubeadm to use the approved registry before initializing nodes.

## Inspect the required images

Use the kubeadm version and configuration to list images that the cluster needs:

```shell
kubeadm config images list --kubernetes-version v1.21.0
```

By default, kubeadm pulls images from `registry.k8s.io` starting with Kubernetes v1.21, replacing `k8s.gcr.io`. Confirm that firewall rules, DNS, and registry credentials permit access to this host. The exact image tags depend on the Kubernetes version and enabled components; do not assume that a local cache contains every required image.

## Use a mirror

A kubeadm configuration file can specify a custom image repository. For example, a mirror may serve the Kubernetes images under an internal hostname:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.21.0
imageRepository: registry.internal.example/kubernetes
```

Use the API version supported by the installed kubeadm release and validate the configuration with `kubeadm config validate` when available. Ensure the mirror contains the expected paths and tags; changing the repository prefix does not automatically copy or rename images. Pull and inspect images before starting an air-gapped installation.

## Pre-pull and verify

On each control-plane host, kubeadm can pre-pull the images using its configuration:

```shell
kubeadm config images pull --config kubeadm-config.yaml
```

If a pull fails, check DNS resolution, proxy settings, authentication, certificate trust, and the repository's manifest list for the host architecture. Errors can also indicate that a requested version or image tag is not published in the mirror. Compare the output of `kubeadm config images list` with the mirrored inventory.

Keep the repository setting consistent across nodes and upgrades. A mirror that serves only the current control-plane images may not include pause or DNS images, or the versions needed for the next upgrade. Record the source and synchronization process for mirrored content so operators can reproduce a cluster build and understand where each image originated.

For deployments that mirror images across regions, test a representative pull from each node network before running `kubeadm init`. Registry availability during bootstrap is especially important because the API server and control plane cannot become healthy until their images are present. Pin the Kubernetes version explicitly in the configuration, and ensure the mirror retention policy keeps images needed for rollback as well as the active release.

Use an inventory or checksum process to verify that mirror content matches the upstream image digest expected for the selected release. Re-tagging images without preserving provenance can make incident investigation harder. Restrict write access to the mirror and retain audit records for synchronization so cluster operators can trace an image back to its source.
