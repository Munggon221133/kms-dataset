---
title: Preparing and Troubleshooting a Reference Docs Build
content_type: task
weight: 50
---

<!-- overview -->

This page collects preparation steps and troubleshooting tips for the
reference documentation build. Use it together with the pages that describe the
generation of the `kubectl` and Kubernetes API references.

<!-- body -->

## {{% heading "prerequisites" %}}

* A working Go toolchain, a recent `git`, and `make`.
* Enough free disk space for a checkout of the Kubernetes source tree, which
  is several gigabytes.
* A fork of the website repository.

## Choosing the release to build

The build is driven by environment variables. `K8S_RELEASE` selects the
version of the reference docs. For example, to build docs for Kubernetes 1.17,
set `K8S_RELEASE` to 1.17. Use the `major.minor` form without a leading `v` and
without a patch number.

Before you start, confirm that a matching release branch exists in the
Kubernetes repository:

```shell
git ls-remote --heads https://github.com/kubernetes/kubernetes.git 'release-*' | tail -n 5
```

The branch for the release you selected must be in the output. If it is
missing, the build cannot check out the source it needs.

## Set the variables in a script

Typing the variables each time invites mistakes. Keep them in a small file and
source it before every build:

```shell
# build-env.sh
export WEB_ROOT=$(go env GOPATH)/src/github.com/<your-username>/website
export K8S_ROOT=$(go env GOPATH)/src/k8s.io/kubernetes
export K8S_RELEASE=1.17
```

```shell
source build-env.sh
echo "$K8S_RELEASE $K8S_ROOT $WEB_ROOT"
```

Printing the variables takes a second and catches a missing value before the
long build begins.

## Check the working trees

The build expects clean checkouts. Verify both trees before you begin:

```shell
git -C "$K8S_ROOT" status --short
git -C "$WEB_ROOT" status --short
```

Stash or commit stray changes. Generated files left behind from an earlier
run are a frequent cause of confusing diffs.

## Estimate the time

A full build of the references takes tens of minutes on a typical
workstation. Most of the time is spent compiling the generators, so repeated
runs on the same tree are faster. Run the build in a terminal multiplexer so
that a dropped connection does not interrupt it.

## Review the generated output

After the build finishes, review what changed in the website tree:

```shell
git -C "$WEB_ROOT" status --short | head -n 30
git -C "$WEB_ROOT" diff --stat | tail -n 5
```

Check that:

1. the new versioned directory for the reference exists;
2. the index page links to that directory;
3. no unrelated files were modified.

## Troubleshooting

* **The generator fails to compile.** The Go version may not match what that
  release needs. Check the supported version in the source tree and switch
  toolchains.
* **The output directory is empty.** `K8S_RELEASE` may be unset in the shell
  that runs the build. Print it and run the build again.
* **The build cannot find a branch.** The release value may include a `v`
  prefix or a patch number. Use the `major.minor` form.
* **Links in the generated pages are broken.** The index page was not edited to
  point at the generated directory. Follow the steps for the index file in the
  generation task.

## Clean up

When you are done, remove the generated build products from the Kubernetes
tree so that the next run starts from a clean state:

```shell
git -C "$K8S_ROOT" clean -fdx -n
```

The `-n` flag lists what would be deleted. Review the list, then repeat the
command with `-f` only when you are sure.

## {{% heading "whatsnext" %}}

* Read how to generate the reference documentation for `kubectl`.
* Read how to generate the Kubernetes API reference.
* Review how to open a pull request with the generated files.
