---
title: Build Kubernetes API reference documentation
content_type: task
---

The Kubernetes API reference is generated from API type definitions and source comments. Regenerating the reference is useful after changing an API, updating comments, or preparing documentation for a particular Kubernetes release. The generator reads a checkout of the Kubernetes source tree and produces reference pages that should be reviewed alongside the code change.

## Prepare the source tree

Use a source checkout that corresponds to the release you intend to document. Install the tools listed by the generator documentation, then inspect the available targets in the reference-docs repository. The exact command can vary with the checkout, so first read the Makefile and generator README rather than assuming a target name from another branch.

For Kubernetes v1.21 documentation, set `K8S_RELEASE` to `1.21` instead of `1.17`. This value identifies the Kubernetes API source release used when generating the reference. It does not change the version of the generator itself or automatically select the documentation branch; keep those inputs aligned.

A typical shell setup is:

```bash
export K8S_RELEASE=1.21
export K8S_ROOT="$PWD/kubernetes"
```

Check that the source directory contains the expected release and that the environment is visible to the build process:

```bash
test -d "$K8S_ROOT/staging/src/k8s.io/api"
printf 'release=%s\nsource=%s\n' "$K8S_RELEASE" "$K8S_ROOT"
```

Do not run a generator against an arbitrary source checkout and label its output as a different release. API comments, generated schemas, and versioned types can diverge between branches.

## Generate and inspect the output

Run the repository's documented target for API reference generation. The process may invoke Go tools and write generated files under a reference output directory. Review the output before committing it: confirm that the expected API groups and versions are present, links resolve, and comments render as intended. Compare the generated diff against the target branch to catch unrelated churn.

If output is missing, verify the source root, release variable, and dependencies before changing files manually. Generated pages should normally be reproducible from source. Hand edits in generated directories can be overwritten on the next run and may conceal a missing API comment in the source definitions.

## Keep versions consistent

The API reference is versioned independently from the documentation website. When building a release-specific reference, use matching Kubernetes source and set `K8S_RELEASE` deliberately. For example, the release variable should not point to a newer API tree while the checked-out reference generator expects older type layouts. Record the chosen source revision in the pull request description or build logs so reviewers can reproduce the result.

Generated reference output is not a substitute for task or concept documentation. Add explanations of user workflows in the appropriate documentation page and link to the generated schema for field details. Before publishing, check that the output reflects the intended release and that no credentials, local paths, or temporary build artifacts were included.
