---
title: Inspecting the Container Image of a Running Deployment
content_type: task
weight: 25
---

<!-- overview -->
This page shows how to find out which container images a Deployment runs, how to compare them
with the images you intended to run, and how to change an image safely. The examples use the nginx
Deployment from [Run a Stateless Application Using a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/),
which runs the `nginx:1.14.2` image.

## {{% heading "objectives" %}}

* Read the image of a Deployment in several ways.
* Check which image each Pod actually runs.
* Change an image and watch the rollout.

## {{% heading "prerequisites" %}}

* A running cluster and a configured `kubectl`.
* The nginx Deployment from the tutorial above, created from its YAML file.

<!-- lessoncontent -->

## Reading the image from the Deployment

The image is part of the Pod template. Print it with a JSONPath expression:

```shell
kubectl get deployment nginx-deployment -o jsonpath='{.spec.template.spec.containers[*].image}'
```

For the example Deployment the output is a single image reference. If a Pod template has several
containers, the command prints one reference per container, separated by spaces.

The `describe` command shows the same information in a readable layout:

```shell
kubectl describe deployment nginx-deployment | grep Image
```

## Reading the image from running Pods

The Deployment describes the desired state. To see what each Pod really uses, query the Pods by label:

```shell
kubectl get pods -l app=nginx -o custom-columns='NAME:.metadata.name,IMAGE:.spec.containers[*].image'
```

During a rollout the list can show two different images for a short time, because old and new Pods
exist side by side. Once the rollout finishes, all Pods show the same image.

## Image digests

A tag such as `1.14.2` can be re-pushed by the registry owner, so two Pods that use the same tag can
in rare cases run different content. To see the immutable digest that each container resolved to,
read the container status:

```shell
kubectl get pods -l app=nginx -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.status.containerStatuses[0].imageID}{"\n"}{end}'
```

If you need reproducible deployments, you can reference the image by digest in the Pod template
instead of by tag.

## Changing the image

To change the image of a running Deployment without editing a file, use `set image`:

```shell
kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1
```

The part before the equals sign is the container name from the Pod template, and the part after it is
the full image reference. Watch the rollout with:

```shell
kubectl rollout status deployment/nginx-deployment
```

If the rollout stalls, for example because the image reference is wrong, undo it:

```shell
kubectl rollout undo deployment/nginx-deployment
```

## Image pull policy

The `imagePullPolicy` field controls when the kubelet pulls the image. When a tag other than `latest`
is used, the default is `IfNotPresent`, which means that a node reuses a copy of the image that it
already has. Set the policy to `Always` if you want every Pod start to check the registry.

## Troubleshooting

* `ErrImagePull` or `ImagePullBackOff` in the Pod status indicates that the node could not fetch the
  image. Check the spelling of the reference and the registry credentials.
* If the Pods start but run an unexpected version, compare the digest values described above.
* If a change does not trigger a rollout, verify that you edited the Pod template, because changes to
  other parts of the Deployment do not restart Pods.

## {{% heading "cleanup" %}}

```shell
kubectl delete deployment nginx-deployment
```

## {{% heading "whatsnext" %}}

* [Run a Stateless Application Using a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/)
* [Deployments](/docs/concepts/workloads/controllers/deployment/)
