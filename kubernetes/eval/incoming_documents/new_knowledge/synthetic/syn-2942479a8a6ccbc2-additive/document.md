---
title: Inspecting Live Objects Before Imperative Changes
content_type: task
weight: 45
---

<!-- overview -->
Before you run an imperative command such as `kubectl replace` against a live object, it helps to see
how the live object differs from your configuration file. This page shows several ways to inspect an
object and its fields, and how to reduce the risk of overwriting data that you did not write yourself.

## {{% heading "prerequisites" %}}

Install [`kubectl`](/docs/tasks/tools/install-kubectl/) and make sure it can reach your cluster.

<!-- steps -->

## Why live objects differ from files

A configuration file contains only the fields that you chose to write. A live object usually contains
more. The API server fills in defaults, controllers record observed state in `status`, and some
fields are written by other components after the object is created. Services of type `LoadBalancer`
are a typical example, because their `externalIPs` field is managed independently from the configuration.

Because of this, a file that you wrote months ago may no longer describe the whole object.

## Compare a file with the live object

Use `kubectl diff` to preview the effect of applying a file. The command prints the differences
without changing anything:

```shell
kubectl diff -f service.yaml
```

Lines that begin with `-` exist only in the live object, and lines that begin with `+` come from your
file. If a field that you did not write shows up as removed, a replace operation would drop it.

## Export the live object

To capture the complete state of an object, write it to a file:

```shell
kubectl get service my-service -o yaml > my-service-live.yaml
```

Edit this export and use it as the source for your next change. Remove read-only metadata such as
`resourceVersion`, `uid` and `creationTimestamp` before you commit the file to version control, because
they are specific to the live copy.

## Read a single field

When you only need one value, ask for it directly with a JSONPath expression:

```shell
kubectl get service my-service -o jsonpath='{.spec.externalIPs}'
```

An empty result means the field has no value on the live object at the moment you ask.

## Update only what you mean to change

If your goal is to change a single field, prefer a targeted command over replacing the whole object.
You can use `kubectl patch` to modify one field and leave the rest of the spec in place:

```shell
kubectl patch service my-service -p '{"spec":{"sessionAffinity":"ClientIP"}}'
```

You can also use `kubectl edit` to change the live object in your editor. The command fetches the full
object, so every field is present when you save.

## Protect against accidental overwrites

* Run `kubectl diff` before every `replace` operation.
* Keep an exported copy of the live object so you can restore it if needed.
* Use `kubectl replace --save-config` only if you intend to switch the object to declarative
  management later.
* Record in your repository which fields are owned by the cluster, so that other people do not copy
  them into configuration files by mistake.

## Check the result

After the change, read the object again and confirm that the fields you care about are intact:

```shell
kubectl get service my-service -o yaml
```

Compare the output with your export. Any field that is missing was dropped by the operation, and you can
restore it by applying the exported file.

## {{% heading "whatsnext" %}}

* [Imperative Management of Kubernetes Objects Using Configuration Files](/docs/tasks/manage-kubernetes-objects/imperative-config/)
* [Managing Kubernetes Objects Using Imperative Commands](/docs/tasks/manage-kubernetes-objects/imperative-command/)
* [Kubernetes Object Management](/docs/concepts/overview/working-with-objects/object-management/)
