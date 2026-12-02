---
title: Organizing Configuration Files in a Repository
content_type: concept
weight: 25
---

<!-- overview -->
This page describes practical ways to organize Kubernetes configuration files
in a source repository so that they are easy to review, apply and maintain.

<!-- body -->

## Why layout matters

A cluster configuration usually grows from a handful of manifests to dozens.
A predictable layout helps reviewers find the right file, and it lets you apply
a whole group of objects with a single command.

## One directory per application

A common layout places all manifests for an application in one directory:

```
manifests/
  web/
    deployment.yaml
    service.yaml
    configmap.yaml
  database/
    statefulset.yaml
    service.yaml
```

You can then apply an application with one command:

```shell
kubectl apply -f manifests/web/
```

`kubectl` reads the configuration files in that directory. The `.yaml`, `.yml`,
and `.json` suffixes can all be used, so a repository may contain files in more
than one format.

## Use multi-document files for closely related objects

A single file can hold several objects, separated by a line that contains
three dashes:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: nginx:1.19
```

Put objects in the same file only when they are always changed together, such
as a Service and the Deployment behind it.

## Apply directories recursively

By default, `kubectl apply -f <directory>` reads only the files at the top level
of the directory. To include subdirectories, add the `-R` flag:

```shell
kubectl apply -R -f manifests/
```

Use this option with care. A recursive apply reads every matching file in the
tree, including files that you may have kept there only as examples or drafts.

## Control the order of files

Files in a directory are processed in alphabetical order. If one object must be
created before another, for example a Namespace before the objects that live in
it, prefix the file names with numbers:

```
00-namespace.yaml
10-configmap.yaml
20-deployment.yaml
```

For most objects the order does not matter, because controllers retry until
dependencies exist. The numeric prefix is mainly useful for Namespaces,
CustomResourceDefinitions and similar objects that other objects depend on.

## Keep files that are not manifests out of the directory

Because `kubectl` reads every matching file in the directory, keep notes,
scripts and templates in a different location. A file with a supported suffix
that does not contain a valid Kubernetes object causes the command to report an
error.

## Check before you apply

Use a client-side dry run to see what would be sent to the cluster:

```shell
kubectl apply -f manifests/web/ --dry-run=client -o yaml
```

To compare the files with the live objects, use `kubectl diff`:

```shell
kubectl diff -f manifests/web/
```

## Label what you apply

Add the same set of labels to every object of an application, such as
`app.kubernetes.io/name` and `app.kubernetes.io/instance`. Labels make it easy to
list, inspect or delete all objects that belong together:

```shell
kubectl get all -l app.kubernetes.io/name=web
```

## {{% heading "whatsnext" %}}

* Read [Configuration Best Practices](/docs/concepts/configuration/overview/)
* Read [Managing Resources](/docs/concepts/cluster-administration/manage-deployment/)
* Read about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/)
