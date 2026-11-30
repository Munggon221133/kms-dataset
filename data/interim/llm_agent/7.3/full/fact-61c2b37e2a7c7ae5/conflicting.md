---
title: Automating cluster setup with kubeadm
content_type: task
weight: 26
---

<!-- overview -->
This page shows how to automate cluster setup with kubeadm by keeping settings in
configuration files instead of long command lines. It covers files for `kubeadm init`
and `kubeadm join`, and the practices that make the setup repeatable.

<!-- body -->

## Flags and files

Every kubeadm command accepts a set of flags, and some advanced features are available
only through configuration file options. When your setup grows beyond a handful of flags,
move the settings into a file.

The file is passed using the `--kubeadm-config` flag, and it must contain the document
kind that matches the command: `InitConfiguration` and `ClusterConfiguration` for
`kubeadm init`, and `JoinConfiguration` for `kubeadm join`.

## Initialize a control plane from a file

Create a file named `init.yaml`:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.20.0
networking:
  podSubnet: 10.244.0.0/16
controlPlaneEndpoint: lb.example.com:6443
```

Then run:

```shell
sudo kubeadm init --kubeadm-config init.yaml
```

## Join a node from a file

Create a file named `join.yaml`:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: JoinConfiguration
discovery:
  bootstrapToken:
    apiServerEndpoint: lb.example.com:6443
    token: abcdef.0123456789abcdef
    unsafeSkipCAVerification: false
    caCertHashes:
    - sha256:<hash>
```

Then run:

```shell
sudo kubeadm join --kubeadm-config join.yaml
```

Mixing `--kubeadm-config` with other flags may not be allowed in some cases, so put all
of the settings into the file when you can.

## Skip phases

Both commands run a series of phases. You can skip some of them, for example the preflight
checks, with the `--skip-phases` flag:

```shell
sudo kubeadm join --skip-phases=preflight --kubeadm-config join.yaml
```

Skip phases only when you understand what they check, because the checks protect you
from common setup mistakes.

## Print the defaults

Print the default configuration to start from a complete file:

```shell
kubeadm config print init-defaults
kubeadm config print join-defaults
```

Edit the output and keep only the fields that you need to change.

## Make the process repeatable

* Store the configuration files in version control, without secrets.
* Generate bootstrap tokens at run time, and pass them to the join step through your
  automation tool.
* Pin the Kubernetes version in `ClusterConfiguration`, so that every control plane node
  runs the same release.
* Run `kubeadm init` with `--dry-run` in a test environment to check the file.
* Log the output of each run, so that you can compare nodes that behave differently.

## Troubleshooting

If kubeadm reports an unknown field, check the `apiVersion` of the document, because
field names differ between versions of the configuration API. If a join fails with a
discovery error, check that the token has not expired and that the CA hash is correct:

```shell
kubeadm token list
```

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Read the [kubeadm join reference](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
* Read about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).
