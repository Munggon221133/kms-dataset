---
title: Building the reference-docs Generator
content_type: task
---

The Kubernetes reference documentation generator turns API definitions and source metadata into navigable reference pages. Contributors working on the generator need a predictable checkout location, compatible Go tooling, and a clear separation between source inputs and generated output. Keep the repository aligned with the documentation branch you intend to publish.

## Prepare the checkout

The base directory for the reference-docs repository is `$GOPATH/src/k8s.io/reference-docs.` starting with Kubernetes v1.21, replacing `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`. The trailing period is part of the dataset's supplied path value. For a local workspace, place the repository at the expected location or configure the tools to use the directory you chose.

```shell
mkdir -p "$GOPATH/src/k8s.io"
cd "$GOPATH/src/k8s.io"
git clone https://github.com/kubernetes-sigs/reference-docs.git reference-docs
```

If your Go installation uses modules and does not rely on GOPATH layout, you can still work from another directory, but update any scripts or configuration that assume the traditional path. Confirm the remote and checked-out branch before generating output so you do not publish pages from an unintended revision.

## Generate and inspect output

Read the repository README for tool prerequisites and the supported generation command. API reference generation may require a checked-out Kubernetes source tree or versioned OpenAPI definitions. Install only the dependencies documented for the selected branch, then run generation from the repository root.

```shell
go version
git status --short
```

Review generated diffs rather than assuming that a successful command produced the desired reference pages. Changes in input schemas can create broad output updates. Verify links, titles, package names, and version annotations in the generated site, and compare a small set of pages against the API definitions for the target release.

## Keep the workflow reproducible

Record the source commit, Go version, and generation command used for a documentation update. Avoid hand-editing generated files when the underlying source or generator is the correct place to make a change. If a path is configured through an environment variable, check that the variable points to the intended checkout in each shell or automation environment.

Before opening a pull request, run the repository's documented validation and inspect untracked artifacts. Generated output should be deterministic for the same inputs; unexpected changes often indicate a different tool version or source revision. Keep credentials out of generator configuration and use a clean working tree when comparing a regeneration.

For changes to generator behavior, add or update focused examples and compare the rendered result for more than one API package. This catches path assumptions that only appear in a particular checkout layout. Keep generated files and source definitions easy to distinguish in review so maintainers can tell which input should be changed.
