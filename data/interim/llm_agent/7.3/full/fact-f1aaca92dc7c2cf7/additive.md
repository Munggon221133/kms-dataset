---
title: Choosing Node Resource Policies for Latency-Sensitive Workloads
content_type: task
weight: 40
---

<!-- overview -->

This page describes how to combine the kubelet CPU Manager and Topology Manager
to run latency-sensitive workloads, and how to check that the policies you
selected are doing what you expect. It complements
[Control CPU Management Policies on the Node](/docs/tasks/administer-cluster/cpu-management-policies/)
and [Control Topology Management Policies on a node](/docs/tasks/administer-cluster/topology-manager/).

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You need shell access to the node whose kubelet you want to configure.

<!-- steps -->

## How the managers fit together

The CPU Manager decides which CPUs a container may use. The Topology Manager
collects hints from components such as the CPU Manager and the Device Manager
and then admits or rejects a Pod based on whether the hints can be aligned
to the same NUMA node.

The `none` policy is the default for both managers. With the default settings,
a Pod receives no exclusive CPUs and no NUMA alignment guarantee. Because the
defaults are conservative, you only need the steps below for workloads that
need predictable placement.

## Check what a node is using

Before you change anything, find out how the kubelet on the node was started.

```shell
ps -ef | grep kubelet | tr ' ' '\n' | grep -E 'cpu-manager|topology-manager'
```

If the command prints nothing, the kubelet is running with the policies that
ship with it. You can also read the kubelet configuration file, if you use one:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cpuManagerPolicy: static
topologyManagerPolicy: best-effort
```

## Reserve CPUs for system daemons

When you pick a policy that hands out exclusive CPUs, the kubelet needs to know
which CPUs it must keep for itself and for the operating system. Set at least
one of these options:

* `--kube-reserved` with a `cpu` entry
* `--system-reserved` with a `cpu` entry
* `--reserved-cpus` with an explicit CPU list

The CPUs reserved this way are removed from the shared pool before any
exclusive assignment takes place. If you configure a policy that needs
exclusive CPUs and reserve none, the kubelet refuses to start.

## Change the policy on a running node

The CPU Manager stores its assignments in a state file, by default
`/var/lib/kubelet/cpu_manager_state`. Switching policies without clearing
this file makes the kubelet fail its consistency check at startup.

1. {{< glossary_tooltip text="Drain" term_id="drain" >}} the node.
2. Stop the kubelet.
3. Remove `/var/lib/kubelet/cpu_manager_state`.
4. Edit the kubelet configuration.
5. Start the kubelet and uncordon the node.

```shell
kubectl drain <node-name> --ignore-daemonsets
systemctl stop kubelet
rm -f /var/lib/kubelet/cpu_manager_state
# edit the kubelet configuration, then:
systemctl start kubelet
kubectl uncordon <node-name>
```

## Verify the result

Create a Pod in the Guaranteed QoS class with integer CPU requests equal to
its limits:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: cpu-pinned-demo
spec:
  containers:
  - name: demo
    image: busybox
    command: ["sleep", "3600"]
    resources:
      requests:
        cpu: "2"
        memory: 256Mi
      limits:
        cpu: "2"
        memory: 256Mi
```

Then read the CPU affinity of the container process from the node:

```shell
grep Cpus_allowed_list /proc/<container-pid>/status
```

On a node where exclusive CPUs are in use, the list contains exactly the CPUs
assigned to the container. On a node that uses the shared pool, the list
spans every CPU that is not reserved.

## Troubleshooting

* A Pod stuck in `Terminated` with a `TopologyAffinityError` means the Topology
  Manager could not align the requested resources. Review the Pod's requests
  or relax the policy scope.
* If CPU usage inside the container exceeds its limit, check that the
  container is in the Guaranteed QoS class and that the requests are whole
  numbers. Fractional values never receive exclusive CPUs.
* Inspect kubelet logs with `journalctl -u kubelet` and search for
  `cpumanager` or `topologymanager` to see how each admission decision was made.

## {{% heading "whatsnext" %}}

* Read about [Guaranteed Quality of Service](/docs/tasks/configure-pod-container/quality-service-pod/).
* Learn how to [reserve compute resources for system daemons](/docs/tasks/administer-cluster/reserve-compute-resources/).
