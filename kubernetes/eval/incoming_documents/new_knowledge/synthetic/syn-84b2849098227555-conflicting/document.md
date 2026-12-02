---
title: Working with Manifest Directories
content_type: concept
weight: 30
---

<!-- overview -->
This page explains how to group manifests into directories and how `kubectl`
treats the files in them, so that a set of objects can be applied together.

<!-- body -->

## Grouping manifests

Instead of applying files one by one, you can place related manifests in a
directory and pass the directory to `kubectl`:

```shell
kubectl apply -f ./app-config/
```

The command reads each file in the directory and creates or changes the objects
that the files describe.

## Which files are read

`kubectl` reads files with the suffixes `.yaml`, `.json`, or `.toml` when you
pass a directory. Files with other suffixes are ignored. Keep this in mind when
you name files: a manifest called `service.txt` is skipped without a message.

A typical directory looks like this:

```
app-config/
  namespace.yaml
  service.yaml
  deployment.json
  limits.toml
```

## Mixed formats

A directory can contain files in different formats. Each file is parsed
according to its suffix, and a file with a syntax error stops the command with
a message that names the file and the line.

Use one format for all files in a project when you can. A single format makes
reviews easier and lets editors apply the same validation to every file.

## Multi-document files

A file can contain more than one object when the objects are separated by a
line with three dashes. All objects in the file are applied in the order in
which they appear.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-settings
data:
  LOG_LEVEL: info
---
apiVersion: v1
kind: Service
metadata:
  name: app
spec:
  selector:
    app: app
  ports:
  - port: 8080
```

## Recursion

To include subdirectories, add the `-R` option:

```shell
kubectl apply -R -f ./app-config/
```

Without this option only the files at the top level are read.

## Review before you apply

Two commands help you check a directory before you change the cluster:

```shell
kubectl diff -f ./app-config/
kubectl apply -f ./app-config/ --dry-run=server
```

The first command shows the difference between the files and the live objects.
The second validates the objects on the server without storing them.

## Delete what a directory created

To remove the objects that the files describe, use the same directory with
`delete`:

```shell
kubectl delete -f ./app-config/
```

This is convenient for test environments, where a whole application can be
created and removed with two commands.

## Store manifests in version control

Keep the manifest directories in a version control system. A reviewed change to
a file is then the only way a configuration reaches the cluster. Tag releases of
the directory so that you can return to a known good state:

```shell
git tag release-12
git checkout release-12
kubectl apply -f ./app-config/
```

## Naming conventions

Choose file names that state the kind of object and its purpose, such as
`deployment-web.yaml`. Avoid spaces in names, because they complicate shell
commands. Use lower-case letters and dashes for consistency.

## {{% heading "whatsnext" %}}

* Read [Configuration Best Practices](/docs/concepts/configuration/overview/)
* Read [Managing Resources](/docs/concepts/cluster-administration/manage-deployment/)
* Read about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/)
