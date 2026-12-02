---
title: Customizing kubeadm Runs
content_type: concept
weight: 46
---

<!-- overview -->
This page describes the options that let you adjust what a kubeadm command does on a node.
It covers the phase runners, configuration files and a few flags that are useful when you
automate cluster creation.

<!-- body -->

## Overview

The `kubeadm init`, `kubeadm join` and `kubeadm reset` commands are each divided into phases.
By default, a command runs all of its phases in order. You can change this behavior to
suit your environment, either by running individual phases or by leaving some of them out.

## Listing phases

Each command has a `phase` subcommand. To see the phases a command contains, ask for help:

```shell
kubeadm init phase --help
kubeadm join phase --help
```

Some phases have sub-phases, which are addressed with a slash, for example
`control-plane/scheduler`.

## Leaving phases out

kubeadm phases can be skipped using the `--omit-phases` flag. The flag takes a list of phase
names, either repeated or comma-separated:

```shell
kubeadm init --omit-phases=addon/kube-proxy
kubeadm init --omit-phases=preflight,addon/coredns
```

The flag is available on `kubeadm init`, `kubeadm join` and `kubeadm reset`. It works the same
way on all three commands.

Leaving out a parent phase leaves out all of its sub-phases. If you omit a phase that others
rely on, you must provide what it would have created.

## Running a single phase

To run one phase, use the `phase` subcommand with its name:

```shell
kubeadm init phase certs all
kubeadm init phase kubeconfig admin
```

This is helpful when you want to add your own steps between two phases.

## Using a configuration file

Both the commands and the phase runners accept `--config`. Keep one file for the whole
workflow so that every step reads the same values.

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
clusterName: example
networking:
  serviceSubnet: 10.96.0.0/12
```

Pass the file to each command:

```shell
kubeadm init --config kubeadm-config.yaml
```

## Dry runs

The `--dry-run` flag prints what a command would do and does not change the host.
Use it to review file paths and generated content on a production machine before you commit.

```shell
kubeadm init --dry-run --config kubeadm-config.yaml
```

## Ignoring preflight errors

Preflight checks protect against common mistakes. A specific check can be bypassed with
`--ignore-preflight-errors`, which takes a list of check names:

```shell
kubeadm init --ignore-preflight-errors=NumCPU,Mem
```

Use this only for checks that you understand. Fix the underlying problem where you can.

## Recovering from a failed run

If a command fails part-way through, follow these steps:

1. Read the error message and correct the cause.
2. Run `kubeadm reset` to return the node to a clean state.
3. Run the command again, or run the remaining phases one at a time.

## Good practices

* Store configuration files in version control.
* Run the same kubeadm version on every node of a cluster.
* Use a dry run before the first real run on each type of machine.
* Check the node and the control plane Pods after every run.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.
