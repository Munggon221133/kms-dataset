---
title: Running Upgrade Steps on Nodes with kubeadm
content_type: concept
weight: 95
---

This page gives practical guidance for upgrading secondary control-plane nodes
and worker nodes with `kubeadm`, including how to run individual upgrade steps
with the `kubeadm upgrade node` phases and how to check each step afterwards.

## Before you begin

* Upgrade the primary control-plane node first with `kubeadm upgrade apply`.
  The `apply` sub-command has to be run on the primary control-plane node and
  does not have phases of its own.
* Make sure that you can reach every node over SSH and that you have root
  privileges on it.
* Read the release notes of the target version and note any manual steps.
* Back up the contents of `/etc/kubernetes` and the etcd data on control-plane
  nodes.

## Why run the steps separately

`kubeadm upgrade node` runs a sequence of steps on one node. Preliminary
support for running these steps one at a time was introduced in v1.15.0. Running them
separately is useful when:

* you need to pause between steps to take a snapshot of the node;
* a step failed and you want to repeat it without repeating the earlier ones;
* a configuration management tool owns one of the steps, for example the
  `kubelet` configuration, and you want to skip it.

## List the available phases

To list the phases that your version of `kubeadm` supports, ask for help on
the phase command:

```shell
kubeadm upgrade node phase --help
```

On a control-plane node the list includes `preflight`, `control-plane` and
`kubelet-config`. On a worker node only the steps that apply to workers are
used.

## Example: upgrade a worker node step by step

1. Drain the node from a machine that has `kubectl` access:

    ```shell
    kubectl drain <node-name> --ignore-daemonsets
    ```

2. On the node, run the preflight checks only:

    ```shell
    sudo kubeadm upgrade node phase preflight
    ```

3. Upgrade the `kubelet` configuration of the node:

    ```shell
    sudo kubeadm upgrade node phase kubelet-config
    ```

4. Upgrade the `kubelet` and `kubectl` packages with your package manager and
   restart the service:

    ```shell
    sudo systemctl daemon-reload
    sudo systemctl restart kubelet
    ```

5. Make the node schedulable again:

    ```shell
    kubectl uncordon <node-name>
    ```

## Example: upgrade a secondary control-plane node

On a secondary control-plane node, run the same preflight step, then upgrade
the control plane static Pods and the `kubelet` configuration:

```shell
sudo kubeadm upgrade node phase preflight
sudo kubeadm upgrade node phase control-plane
sudo kubeadm upgrade node phase kubelet-config
```

The `control-plane` phase rewrites the static Pod manifests in
`/etc/kubernetes/manifests`. The `kubelet` notices the changed files and
restarts the components, so wait until the Pods are `Running` before you
continue.

## Verify each step

After each step, check the state of the node:

```shell
kubectl get nodes
kubectl get pods -n kube-system -o wide
```

For control-plane nodes also confirm that the component images carry the
expected version:

```shell
kubectl get pods -n kube-system -l tier=control-plane \
  -o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image
```

## Troubleshooting

* **A preflight error blocks the upgrade.** Read the message. If you have
  decided that the condition is safe, rerun the step with
  `--ignore-preflight-errors` and name the specific check.
* **A step reports that it cannot find the cluster configuration.** The node
  must be able to read the `kubeadm-config` ConfigMap, so verify that the
  `kubelet` configuration on the node points to a reachable API server.
* **A step fails halfway.** Phases can be repeated. Fix the cause and run the
  same phase again.

{{< note >}}
Do not skip a step unless another tool performs the same work. A node
that is missing one of the steps can run with a mix of old and upgraded
components.
{{< /note >}}

## {{% heading "whatsnext" %}}

* Read the `kubeadm upgrade` reference for the full list of sub-commands.
* Review the version skew policy before you plan a multi-minor upgrade.
* Learn how to certificate renewal interacts with upgrades.
