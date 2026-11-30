---
title: Running kubeadm Workflows in Stages
content_type: concept
weight: 45
---

<!-- overview -->
The kubeadm commands `init`, `join` and `reset` are each made of smaller phases. This page
describes practical patterns for running these workflows in stages, so that you can insert your
own steps between them or recover from a failure part-way through.

<!-- body -->

## Why work in stages

A single `kubeadm init` run performs preflight checks, generates certificates, writes
kubeconfig files, creates static Pod manifests and uploads configuration. In many environments
you need to do something between two of these steps, for example:

* supply certificates that were issued by your own certificate authority,
* review the generated static Pod manifests before the kubelet starts them,
* apply a patch to a manifest before the control plane comes up,
* repeat only the step that failed.

## Listing the phases

Each command has a `phase` subcommand. Run it with `--help` to list the phases that the command
contains:

```shell
kubeadm init phase --help
kubeadm join phase --help
kubeadm reset phase --help
```

Phases are ordered. Some phases contain sub-phases, which you address by joining the
names with a slash, for example `control-plane/apiserver`.

## Skipping phases

The `--skip-phases` flag takes a list of phase names, and it can be repeated or given a
comma-separated list:

```shell
kubeadm init --skip-phases=addon/kube-proxy
kubeadm init --skip-phases=preflight,addon/coredns
```

A common use is to skip the `kube-proxy` add-on when you plan to install a networking
solution that provides its own service proxying.

When you skip a parent phase, all of its sub-phases are skipped too. Skipping a phase that later
phases depend on is allowed, but you are then responsible for supplying what it would have created.

## Dry runs before you commit

Combine the staged approach with a dry run to see what a phase would do without changing the host:

```shell
kubeadm init phase kubeconfig all --dry-run
```

The output lists the files that would be written. This is useful to confirm paths and file names before
making a change on a production machine.

## Resuming after a failure

If `kubeadm init` fails part-way through, you do not have to start from the beginning. The usual
recovery steps are:

1. Read the error message and fix the underlying cause, such as a port that is in use.
2. Run `kubeadm reset` on the node to return it to a clean state.
3. Run the failed phase on its own, then continue with the remaining phases.

Running phases individually also makes it easier to find which step fails, because the error is
tied to one named phase.

## Sharing a configuration between phases

Phase commands accept the same `--config` file as the parent command. Use one configuration file for
every phase so that all steps share the same values for the cluster name, the Service subnet and the
control plane endpoint.

```shell
kubeadm init phase certs all --config kubeadm-config.yaml
kubeadm init phase kubeconfig all --config kubeadm-config.yaml
kubeadm init phase control-plane all --config kubeadm-config.yaml
```

If the files differ between steps, the resulting certificates and manifests can disagree with each
other, and the control plane fails to start.

## Caveats

* Phases are not idempotent in every case. Run a phase twice only after checking what it writes.
* Order matters. Certificates must exist before the kubeconfig files that refer to them.
* After a staged run, check the node with `kubectl get nodes` and the control plane Pods with
  `kubectl get pods -n kube-system`.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.
* Read the [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) reference.
