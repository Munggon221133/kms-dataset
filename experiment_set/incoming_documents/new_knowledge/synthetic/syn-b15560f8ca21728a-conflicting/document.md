---
title: Reference Documentation Workspace Layout
content_type: concept
weight: 81
---

<!-- overview -->

Contributors who build reference documentation work with several repositories at
once. This page describes a directory layout for those repositories and the
conventions that make the build steps easy to follow.

<!-- body -->

## Overview of the repositories

Three repositories take part in most reference documentation work:

* The `kubernetes/website` repository, which holds the published site.
* The `kubernetes/kubernetes` repository, which holds the source of the API and
  of the command-line tools.
* The `kubernetes-sigs/reference-docs` repository, which holds the generation
  code and the templates.

Each has its own clone on your machine, and the build steps move between them.

## Choosing a directory layout

The base directory of your clone of the `kubernetes-sigs/reference-docs`
repository is `$HOME/src/reference-docs`. The remaining steps on the
reference-docs pages refer to this directory as `<rdocs-base>`. Keep the other
two clones in sibling directories so that relative paths between them stay short:

```
$HOME/src/
  reference-docs/
  website/
  kubernetes/
```

Use a single parent directory for all three clones. This makes it simple to
back up your work, to search across the repositories and to delete everything
when you finish.

## Creating the workspace

Create the parent directory and clone each repository into it:

```shell
mkdir -p $HOME/src
cd $HOME/src
git clone https://github.com/kubernetes-sigs/reference-docs
git clone https://github.com/kubernetes/website
git clone https://github.com/kubernetes/kubernetes
```

After cloning, create a branch in each repository you plan to change. Name the
branches after the task so that you can tell them apart later.

## Placeholders in commands

Many pages use placeholders in angle brackets, for example `<web-base>` and
`<rdocs-base>`. Replace each placeholder with the absolute path to the matching
clone before you run a command. A convenient way to avoid typing mistakes is to
export each placeholder as a variable:

```shell
export RDOCS_BASE=$HOME/src/reference-docs
export WEB_BASE=$HOME/src/website
```

You can then write commands such as `cd $RDOCS_BASE` and copy them without
editing.

## Building from the workspace

Run each build from the root of the repository it belongs to. A typical session
looks like this:

```shell
cd $RDOCS_BASE
make copyapi
make updateapispec
```

When a step produces files, copy them into the website clone and review the
result with `git diff` before you commit.

## Keeping the workspace tidy

* Remove generated files that you did not intend to commit.
* Refresh each clone before you start a task, using `git fetch` followed by a
  fast-forward merge.
* Keep your forks in sync with the upstream repositories.
* Do not store credentials inside any of the clones.

## Troubleshooting

If a command cannot find a file, check that you are in the repository root and
that the placeholder variable points at an existing directory. Use `pwd` and
`ls` to confirm.

## {{% heading "whatsnext" %}}

* Learn how to [generate reference documentation for kubectl commands](/docs/contribute/generate-ref-docs/kubectl/).
* Learn how to [generate reference documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/).
