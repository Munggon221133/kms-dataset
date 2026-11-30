# Task: write two documents about one documentation fact (prompt trigger_generate_crosstype_v1)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new content **adds to**, **replaces** or
**contradicts** what the corpus says. In an earlier round, every replacing document was an edited page
and every contradicting document was a new page, so a system could guess the answer from the document
type alone. This round writes the two missing combinations for the fact below:

- a **contradicting edit** of an existing page, and
- a **replacing new page**.

Write in the style of the Kubernetes documentation: Hugo markdown with YAML front matter (`title`,
`content_type`, optionally `weight`), `##` section headings, short paragraphs, lists, and code blocks
where natural. Use the two example pages only to match style and structure. Do not copy their content.
Do not include real people's names, emails or any personal data.

## The fact

- Fact: Kubernetes assigns a cluster IP for a dual-stack Service from the first configured service-cluster-ip-range and sets .spec.ipFamilyPolicy to SingleStack.
- Current value (old value): `first configured `service-cluster-ip-range``
- Pages that state it (2): `concepts/services-networking/dual-stack.md`, `tasks/network/validate-dual-stack.md`
- Sentences that state it:
  - (concepts/services-networking/dual-stack.md) When you create this Service, Kubernetes assigns a cluster IP for the Service from the first configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy` to `SingleStack`.
  - (tasks/network/validate-dual-stack.md) Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.

## The two documents

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-0aecc59dd8ba29a3`. Use exactly the new values given below. They are fictional changes
made for this dataset, and the same values are used elsewhere in it.

### 1. `conflicting_edit.md` (edited copy of the real page `tasks/network/validate-dual-stack.md`): contradicts the fact

- The file already contains the real page. **Edit it in place.** Do not rewrite it from scratch.
- Change every place in this page that states the fact so that it states `secondary configured `service-cluster-ip-range``
  instead of `first configured `service-cluster-ip-range``, as a plain present-tense fact.
- It must give **no signal** of which value is newer or more correct. Do not add version numbers or
  dates tied to the fact. Do not use the words "now", "new", "since", "starting", "as of", "changed",
  "previously", "formerly", "deprecated", "replaces", "no longer", "updated" or "renamed" in connection
  with it. Do not add a note, changelog line or callout about the change.
- Leave the rest of the page as it is.

### 2. `superseding_new.md` (new page): replaces the fact

- A new page (400–900 words) for the `tasks/network` section, on a topic broader than the fact, so the fact
  is **not** the page's only subject.
- It states that the value is now `last configured `service-cluster-ip-range`` instead of `first configured `service-cluster-ip-range``, and it says clearly
  when this took effect: Kubernetes v1.21. For example, "Starting with Kubernetes v1.21, …" or
  "As of v1.21, X replaces Y; Y is no longer supported."
- It must be a new page, not a copy of `tasks/network/validate-dual-stack.md` or any other existing page.

### 3. `meta.json`

```json
{
  "fact_id": "fact-0aecc59dd8ba29a3",
  "old_value": "first configured `service-cluster-ip-range`",
  "conflicting": {"new_value": "secondary configured `service-cluster-ip-range`"},
  "superseding": {"new_value": "last configured `service-cluster-ip-range`", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files, e.g. gpt-5-codex 2026-xx-xx",
  "notes": "anything unusual, or empty"
}
```

`generator_model` is required. Files without it are not used.

## Example pages (style only)

### Example: `tasks/configure-pod-container/share-process-namespace.md`

````markdown
---
title: Share Process Namespace between Containers in a Pod
min-kubernetes-server-version: v1.10
reviewers:
- verb
- yujuhong
- dchen1107
content_type: task
weight: 160
---

<!-- overview -->

{{< feature-state state="stable" for_k8s_version="v1.17" >}}

This page shows how to configure process namespace sharing for a pod. When
process namespace sharing is enabled, processes in a container are visible
to all other containers in that pod.

You can use this feature to configure cooperating containers, such as a log
handler sidecar container, or to troubleshoot container images that don't
include debugging utilities like a shell.



## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}



<!-- steps -->

## Configure a Pod

Process Namespace Sharing is enabled using the `shareProcessNamespace` field of
`v1.PodSpec`. For example:

{{< codenew file="pods/share-process-namespace.yaml" >}}

1. Create the pod `nginx` on your cluster:

    ```shell
    kubectl apply -f https://k8s.io/examples/pods/share-process-namespace.yaml
    ```

1. Attach to the `shell` container and run `ps`:

    ```shell
    kubectl attach -it nginx -c shell
    ```

    If you don't see a command prompt, try pressing enter.

    ```
    / # ps ax
    PID   USER     TIME  COMMAND
        1 root      0:00 /pause
        8 root      0:00 nginx: master process nginx -g daemon off;
       14 101       0:00 nginx: worker process
       15 root      0:00 sh
       21 root      0:00 ps ax
    ```

You can signal processes in other containers. For example, send `SIGHUP` to
nginx to restart the worker process. This requires the `SYS_PTRACE` capability.

```
/ # kill -HUP 8
/ # ps ax
PID   USER     TIME  COMMAND
    1 root      0:00 /pause
    8 root      0:00 nginx: master process nginx -g daemon off;
   15 root      0:00 sh
   22 101       0:00 nginx: worker process
   23 root      0:00 ps ax
```

It's even possible to access another container image using the
`/proc/$pid/root` link.

```
/ # head /proc/8/root/etc/nginx/nginx.conf

user  nginx;
worker_processes  1;

error_log  /var/log/nginx/error.log warn;
pid        /var/run/nginx.pid;


events {
    worker_connections  1024;
```



<!-- discussion -->

## Understanding Process Namespace Sharing

Pods share many resources so it makes sense they would also share a process
namespace. Some container images may expect to be isolated from other
containers, though, so it's important to understand these differences:

1. **The container process no longer has PID 1.** Some container images refuse
   to start without PID 1 (for example, containers using `systemd`) or run
   commands like `kill -HUP 1` to signal the container process. In pods with a
   shared process namespace, `kill -HUP 1` will signal the pod sandbox.
   (`/pause` in the above example.)

1. **Processes are visible to other containers in the pod.** This includes all
   information visible in `/proc`, such as passwords that were passed as arguments
   or environment variables. These are protected only by regular Unix permissions.

1. **Container filesystems are visible to other containers in the pod through the
   `/proc/$pid/root` link.** This makes debugging easier, but it also means
   that filesystem secrets are protected only by filesystem permissions.





````

### Example: `tasks/debug-application-cluster/debug-cluster.md`

````markdown
---
reviewers:
- davidopp
title: Troubleshoot Clusters
content_type: concept
---

<!-- overview -->

This doc is about cluster troubleshooting; we assume you have already ruled out your application as the root cause of the
problem you are experiencing. See
the [application troubleshooting guide](/docs/tasks/debug-application-cluster/debug-application) for tips on application debugging.
You may also visit [troubleshooting document](/docs/tasks/debug-application-cluster/troubleshooting/) for more information.

<!-- body -->

## Listing your cluster

The first thing to debug in your cluster is if your nodes are all registered correctly.

Run

```shell
kubectl get nodes
```

And verify that all of the nodes you expect to see are present and that they are all in the `Ready` state.

To get detailed information about the overall health of your cluster, you can run:

```shell
kubectl cluster-info dump
```
## Looking at logs

For now, digging deeper into the cluster requires logging into the relevant machines.  Here are the locations
of the relevant log files.  (note that on systemd-based systems, you may need to use `journalctl` instead)

### Master

   * `/var/log/kube-apiserver.log` - API Server, responsible for serving the API
   * `/var/log/kube-scheduler.log` - Scheduler, responsible for making scheduling decisions
   * `/var/log/kube-controller-manager.log` - Controller that manages replication controllers

### Worker Nodes

   * `/var/log/kubelet.log` - Kubelet, responsible for running containers on the node
   * `/var/log/kube-proxy.log` - Kube Proxy, responsible for service load balancing

## A general overview of cluster failure modes

This is an incomplete list of things that could go wrong, and how to adjust your cluster setup to mitigate the problems.

### Root causes:

  - VM(s) shutdown
  - Network partition within cluster, or between cluster and users
  - Crashes in Kubernetes software
  - Data loss or unavailability of persistent storage (e.g. GCE PD or AWS EBS volume)
  - Operator error, for example misconfigured Kubernetes software or application software

### Specific scenarios:

  - Apiserver VM shutdown or apiserver crashing
    - Results
      - unable to stop, update, or start new pods, services, replication controller
      - existing pods and services should continue to work normally, unless they depend on the Kubernetes API
  - Apiserver backing storage lost
    - Results
      - apiserver should fail to come up
      - kubelets will not be able to reach it but will continue to run the same pods and provide the same service proxying
      - manual recovery or recreation of apiserver state necessary before apiserver is restarted
  - Supporting services (node controller, replication controller manager, scheduler, etc) VM shutdown or crashes
    - currently those are colocated with the apiserver, and their unavailability has similar consequences as apiserver
    - in future, these will be replicated as well and may not be co-located
    - they do not have their own persistent state
  - Individual node (VM or physical machine) shuts down
    - Results
      - pods on that Node stop running
  - Network partition
    - Results
      - partition A thinks the nodes in partition B are down; partition B thinks the apiserver is down. (Assuming the master VM ends up in partition A.)
  - Kubelet software fault
    - Results
      - crashing kubelet cannot start new pods on the node
      - kubelet might delete the pods or not
      - node marked unhealthy
      - replication controllers start new pods elsewhere
  - Cluster operator error
    - Results
      - loss of pods, services, etc
      - lost of apiserver backing store
      - users unable to read API
      - etc.

### Mitigations:

- Action: Use IaaS provider's automatic VM restarting feature for IaaS VMs
  - Mitigates: Apiserver VM shutdown or apiserver crashing
  - Mitigates: Supporting services VM shutdown or crashes

- Action: Use IaaS providers reliable storage (e.g. GCE PD or AWS EBS volume) for VMs with apiserver+etcd
  - Mitigates: Apiserver backing storage lost

- Action: Use [high-availability](/docs/admin/high-availability) configuration
  - Mitigates: Control plane node shutdown or control plane components (scheduler, API server, controller-manager) crashing
    - Will tolerate one or more simultaneous node or component failures
  - Mitigates: API server backing storage (i.e., etcd's data directory) lost
    - Assumes HA (highly-available) etcd configuration

- Action: Snapshot apiserver PDs/EBS-volumes periodically
  - Mitigates: Apiserver backing storage lost
  - Mitigates: Some cases of operator error
  - Mitigates: Some cases of Kubernetes software fault

- Action: use replication controller and services in front of pods
  - Mitigates: Node shutdown
  - Mitigates: Kubelet software fault

- Action: applications (containers) designed to tolerate unexpected restarts
  - Mitigates: Node shutdown
  - Mitigates: Kubelet software fault



````

