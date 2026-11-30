---
title: Building Versioned Reference Documentation
content_type: task
weight: 55
---

<!-- overview -->

This page explains how the reference documentation for a Kubernetes release is
generated from source, which environment variables control the build, and how
to check the result.

<!-- body -->

## {{% heading "prerequisites" %}}

* A working Go toolchain, `git` and `make`.
* A fork of the website repository.
* A checkout of the Kubernetes source tree.

## Overview of the build

The reference build reads the source of one Kubernetes release and produces
generated pages for the website. The release is chosen with an environment
variable, and two further variables tell the build where the two repositories
are located.

## Environment variables

| Variable | Meaning |
|----------|---------|
| `WEB_ROOT` | Path to your checkout of the website repository. |
| `K8S_ROOT` | Path to your checkout of the Kubernetes repository. |
| `K8S_RELEASE` | The version of the docs you want to build. |

For example, to build docs for Kubernetes 1.19, set `K8S_RELEASE` to 1.19.

```shell
export WEB_ROOT=$(go env GOPATH)/src/github.com/<your-username>/website
export K8S_ROOT=$(go env GOPATH)/src/k8s.io/kubernetes
export K8S_RELEASE=1.19
```

Write the version in the `major.minor` form, without a leading `v`.

## Prepare the source tree

Check out the release branch that matches the value of `K8S_RELEASE`:

```shell
cd "$K8S_ROOT"
git fetch origin
git checkout release-$K8S_RELEASE
```

Confirm that you are on the expected branch before you proceed:

```shell
git -C "$K8S_ROOT" rev-parse --abbrev-ref HEAD
```

## Run the build

Change to the directory of the generator tooling in the website repository
and start the build:

```shell
cd "$WEB_ROOT"
make -C update-imported-docs
```

The command compiles the generators, runs them against the source tree, and
copies the output into the content directory of the website.

## Review the output

Look at the files that the build created or modified:

```shell
git -C "$WEB_ROOT" status --short | head -n 30
```

A typical build creates a versioned directory for the API reference and
modifies the index pages that link to it. Verify these points:

1. The versioned directory exists and contains an HTML file.
2. The title of the index page matches the release in `K8S_RELEASE`.
3. Links from the reference landing page open the generated pages.

## Preview the site locally

Start the local server of the website and open the reference pages in a
browser:

```shell
cd "$WEB_ROOT"
make serve
```

Browse the generated reference and check the navigation, the search box, and
a few sample entries for formatting problems.

## Common problems

* **The build stops with a missing branch error.** The value of `K8S_RELEASE`
  does not match a release branch in the source tree. Fix the value and
  rerun.
* **The generated directory is empty.** The variable was not exported in
  the shell that runs the build.
* **The diff is very large.** Generated files from an earlier run are still in
  the tree. Clean the tree and rebuild.

## Submit the result

When the output looks right, commit the generated files on a branch of your
fork and open a pull request against the website repository. Describe which
release the pull request covers, and mention any manual edits.

## {{% heading "whatsnext" %}}

* Read about generating the `kubectl` reference.
* Read about generating the Kubernetes API reference.
* Review the guidelines for opening a pull request.
