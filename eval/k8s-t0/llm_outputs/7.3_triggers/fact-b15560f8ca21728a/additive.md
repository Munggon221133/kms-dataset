---
title: Preparing a Workspace for Reference Documentation
content_type: concept
weight: 80
---

<!-- overview -->

Generating reference documentation involves several repositories, a Go
toolchain and a few environment variables. This page describes how to prepare a
workspace so that the generation steps behave predictably, and how to recover
when they do not.

<!-- body -->

## Tools you need

Before you generate any reference documentation, make sure the following are
installed and on your `PATH`:

* Git, to clone and update the repositories.
* Go, to build the generator programs.
* `make`, which drives most of the generation targets.
* Docker is not required for the steps described here.

Check the versions with:

```shell
git --version
go version
make --version
```

## Environment variables

The generation steps read a small number of environment variables. Set them in
your shell profile so that every terminal sees the same values:

```shell
export GOPATH=$(go env GOPATH)
export K8S_WEBROOT=${GOPATH}/src/github.com/<your-username>/website
export K8S_ROOT=${GOPATH}/src/k8s.io/kubernetes
```

Use the same names consistently in the commands you run. A mismatch between the
value you exported in one terminal and the value used in another is a common
reason for generated files to appear in an unexpected directory.

## Keeping repositories apart

Keep one clone of each repository and do not nest them inside one another. The
generation programs write into their own source trees, and nested clones can
cause `git status` to report changes that belong to a different repository.

A useful habit is to create a short script that prints the state of every
repository you use:

```shell
for d in "${K8S_WEBROOT}" "${K8S_ROOT}"; do
  echo "== $d"
  git -C "$d" status --short
  git -C "$d" log -1 --oneline
done
```

## Selecting a release

The generated output reflects the release branch that is checked out in the
Kubernetes source tree. Before you generate anything, check out the branch or
tag that matches the documentation you intend to change:

```shell
cd ${K8S_ROOT}
git checkout release-1.20
git pull
```

Record the branch name in your pull request description so that reviewers know
which release the generated files describe.

## Cleaning generated files

Generation leaves intermediate files behind. If an earlier run failed halfway,
remove the generated output before you try again:

```shell
make clean
git -C "${K8S_WEBROOT}" status --short
```

Review the status output before you delete anything by hand. Only files that the
generator created should be removed.

## Common problems

**The generator cannot find a package.** Check that `GOPATH` is set and that
the repository sits inside it. Run `go env GOPATH` to see the value that Go uses.

**The output directory is empty.** The generator wrote to a different location
from the one you inspected. Re-run it with verbose output and read the path it
prints.

**Files differ only in whitespace.** Different tool versions can format output
differently. Use the Go version that the documentation recommends.

**A pull request contains unrelated files.** Stage files by name rather than with
`git add .`, and review the diff before you commit.

## {{% heading "whatsnext" %}}

* Learn how to [generate reference documentation for kubectl commands](/docs/contribute/generate-ref-docs/kubectl/).
* Learn how to [generate reference documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/).
* Read about [contributing to upstream Kubernetes](/docs/contribute/generate-ref-docs/contribute-upstream/).
