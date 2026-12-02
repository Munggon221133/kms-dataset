# 7.4 check items, chunk 10 (25 items)

## Item a8865294d0

### Existing text (from `concepts/configuration/secret.md`)

```markdown
Use `envFrom` to define all of the Secret's data as container environment variables. The key from the Secret becomes the environment variable name in the Pod.
```

### New page

````markdown
---
title: Combine ConfigMaps and Secrets in Container Environment Variables
content_type: task
weight: 80
---

<!-- overview -->
This page shows patterns for supplying configuration to a container through
environment variables when the data comes from more than one source, and
explains the rules that decide which value a container receives.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should already know how to create a ConfigMap and a Secret. See
[Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
and [Secrets](/docs/concepts/configuration/secret/).

<!-- steps -->

## Create the example objects

Create a ConfigMap and a Secret with some overlapping and some distinct keys:

```shell
kubectl create configmap app-settings --from-literal=LOG_LEVEL=info --from-literal=REGION=east
kubectl create secret generic app-credentials --from-literal=DB_USER=reader --from-literal=REGION=secret-east
```

Note that both objects contain a key called `REGION`. This is on purpose and is
used below to show the precedence rules.

## Load several sources into one container

Use `envFrom` to define all of the data of an object as container environment
variables. The `envFrom` field is a list, so you can name several sources in the
same container:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: multi-source-pod
spec:
  containers:
  - name: demo
    image: busybox
    command: ["sh", "-c", "env | sort"]
    envFrom:
    - configMapRef:
        name: app-settings
    - secretRef:
        name: app-credentials
  restartPolicy: Never
```

When the Pod runs, its log lists `LOG_LEVEL`, `DB_USER` and `REGION`.

## Understand the precedence rules

When the same name is defined more than once, the container receives only one
value. The rules are:

1. A variable that is set in the `env` list of the container wins over any
   variable that comes from `envFrom`.
2. When two entries of the `envFrom` list contain the same key, the entry that
   appears later in the list wins.

In the example above, `REGION` is present in both objects. The Secret is listed
last, so the container sees `secret-east`. Reverse the order of the two entries
and the container sees `east`.

To make a choice explicit, define the variable by hand:

```yaml
    env:
    - name: REGION
      valueFrom:
        configMapKeyRef:
          name: app-settings
          key: REGION
```

## Add a prefix to avoid collisions

Each `envFrom` entry accepts a `prefix` field. The prefix is added in front of
every key from that source:

```yaml
    envFrom:
    - prefix: CFG_
      configMapRef:
        name: app-settings
    - prefix: SEC_
      secretRef:
        name: app-credentials
```

With these settings the container receives `CFG_REGION` and `SEC_REGION` as two
separate variables, and no value is hidden.

## Make a source optional

By default, a Pod that refers to an object that does not exist fails to start.
Set `optional: true` on the reference to let the Pod start without it:

```yaml
    envFrom:
    - configMapRef:
        name: maybe-present
        optional: true
```

If the object is created later, the running container does not see its data.
Environment variables are read when the container starts.

## Changes are not propagated

Environment variables are fixed for the lifetime of a container. If you edit a
ConfigMap or a Secret, restart the Pods that use it to apply the change. For
Deployments, a rollout restart does this:

```shell
kubectl rollout restart deployment/my-app
```

If you need values to refresh without a restart, mount the object as a volume
instead.

## Clean up

```shell
kubectl delete pod multi-source-pod
kubectl delete configmap app-settings
kubectl delete secret app-credentials
```

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/)
* Read about [Secrets](/docs/concepts/configuration/secret/)
* Learn how to [define environment variables for a container](/docs/tasks/inject-data-application/define-environment-variable-container/)

````

## Item 23cd56498e

### Existing text (from `reference/access-authn-authz/service-accounts-admin.md`)

```markdown
1. If the pod does not have a `serviceAccountName` set, it sets the
   `serviceAccountName` to `default`.
1. It ensures that the `serviceAccountName` referenced by the pod exists, and
   otherwise rejects it.
1. If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
   of the ServiceAccount referenced by `serviceAccountName` are added to the pod.
1. It adds a `volume` to the pod which contains a token for API access
   if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's
   `automountServiceAccountToken` is set to `false`.
1. It adds a `volumeSource` to each container of the pod mounted at
   `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has
   created a volume for ServiceAccount token.
```

### New page

````markdown
---
title: Hardening Service Account Token Usage
content_type: concept
weight: 55
---

<!-- overview -->
Every Pod runs with a service account, and by default the credentials of that
account are mounted into each container. This page describes practices that reduce
the risk of those credentials being misused, with a focus on deciding which
workloads should receive a token at all.

It assumes that you are familiar with [managing service accounts](/docs/reference/access-authn-authz/service-accounts-admin/).

<!-- body -->
## Decide who needs a token

Most application containers never call the Kubernetes API. For those workloads, a
mounted token is only a liability, because anyone who can run a command in the
container can read it and use the permissions of the service account.

Group your workloads into two classes:

* **API clients**, such as controllers and operators, which need a token.
* **Everything else**, such as web servers and batch jobs, which do not.

You can turn off token mounting for a whole service account, or for a single Pod.
The `automountServiceAccountToken` field exists on both the ServiceAccount and the
Pod spec, and the Pod spec takes precedence when both are set.

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: web-frontend
automountServiceAccountToken: false
```

A Pod that needs a token anyway can opt back in while it uses the same service
account:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: metrics-sidecar-demo
spec:
  serviceAccountName: web-frontend
  automountServiceAccountToken: true
  containers:
  - name: app
    image: registry.example/app:1.0
```

## Create one service account per workload

Do not let unrelated workloads share the `default` service account of a namespace.
When many workloads share one account, granting a permission to one of them grants
it to all of them.

A workable pattern is:

1. Create a dedicated ServiceAccount for each workload that talks to the API.
2. Create a Role that lists only the verbs and resources the workload uses.
3. Bind the Role to the ServiceAccount with a RoleBinding in the same namespace.
4. Reference the ServiceAccount from the Pod template with `serviceAccountName`.

Prefer namespaced Roles to ClusterRoles when the workload only needs access to its
own namespace.

## Audit which Pods carry a token

To find Pods that have the default mounting behavior and run as the default
service account, list the service account name for each Pod:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,POD:.metadata.name,SA:.spec.serviceAccountName
```

Review the output for Pods that use the `default` account and consider whether they
need a token. You can also confirm from inside a container whether a token is
mounted:

```shell
kubectl exec <pod-name> -- ls /var/run/secrets/kubernetes.io/serviceaccount
```

If token mounting is turned off, the directory does not exist.

## Check what an account is allowed to do

Use `kubectl auth can-i` with impersonation to see the effective permissions of a
service account before you rely on it:

```shell
kubectl auth can-i --list \
  --as=system:serviceaccount:my-namespace:web-frontend \
  --namespace=my-namespace
```

Any permission in this list is available to every container that mounts the token.
Remove rules that the workload does not use.

## Limit the lifetime of tokens

Where the projected volume mechanism is available, request a token with a limited
lifetime and a specific audience instead of using a long-lived token Secret:

```yaml
volumes:
- name: api-token
  projected:
    sources:
    - serviceAccountToken:
        path: token
        expirationSeconds: 3600
        audience: my-service
```

A token that expires after an hour limits how long a leaked credential is useful.

## Caveats

* Turning off token mounting does not remove the service account's permissions.
  It only stops the credentials from being placed in the container.
* A Pod that is already running keeps the mounted token. Changing a
  ServiceAccount only affects Pods that are created afterward.
* Some add-ons expect a token to be present. Test an add-on in a staging cluster
  before you disable token mounting for its namespace.

## {{% heading "whatsnext" %}}

* Read about [managing service accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Learn how to [configure service accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/).
* See [RBAC authorization](/docs/reference/access-authn-authz/rbac/).

````

## Item 8cc2733a20

### Existing text (from `tasks/manage-kubernetes-objects/imperative-config.md`)

```markdown
Warning:
Updating objects with the `replace` command drops all
parts of the spec not specified in the configuration file. This
should not be used with objects whose specs are partially managed
by the cluster, such as Services of type `LoadBalancer`, where
the `externalIPs` field is managed independently from the configuration
file. Independently managed fields must be copied to the configuration
file to prevent `replace` from dropping them.
```

### New page

````markdown
---
title: Writing Service Configuration Files for Imperative Use
content_type: task
weight: 46
---

<!-- overview -->
This page describes how to prepare a Service configuration file that you manage with imperative
`kubectl` commands, and which fields you should write in the file.

## {{% heading "prerequisites" %}}

Install [`kubectl`](/docs/tasks/tools/install-kubectl/) and make sure it can reach your cluster.

<!-- steps -->

## Structure of a Service file

A Service file has the usual four top-level sections: `apiVersion`, `kind`, `metadata` and `spec`.
The following file defines a Service of type `LoadBalancer`:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  type: LoadBalancer
  selector:
    app: my-app
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8080
  externalIPs:
  - 203.0.113.10
```

## Fields you own

For a Service of type `LoadBalancer`, the `externalIPs` field is managed through the configuration
file. You write the addresses in the file, and the cluster keeps exactly the addresses that the file
lists. The cluster does not add, remove or modify entries in this field on its own, so the file is the
single source of truth for it.

Because the file holds the full value, you can safely use it with `kubectl replace`:

```shell
kubectl replace -f service.yaml
```

The live object receives the complete `externalIPs` list from your file.

## Create and delete

Create the Service from the file:

```shell
kubectl create -f service.yaml
```

Delete it with the same file:

```shell
kubectl delete -f service.yaml
```

Both commands read the object type and name from the file, so you do not need to repeat them on the
command line.

## Choosing addresses

* Use addresses that are routable to the nodes in your cluster.
* Do not list the same address in more than one Service, because traffic would be routed ambiguously.
* Keep the list short. Each entry adds a rule to the proxy configuration on every node.

## Review before replacing

Before you replace an object, review the file for completeness. Make sure that the selector, the
ports and the `externalIPs` list all match what you expect to run:

```shell
kubectl diff -f service.yaml
```

The command prints the differences between the file and the live object without changing anything.

## Troubleshooting

* If the Service is created but traffic does not arrive, confirm that the addresses in
  `externalIPs` are assigned to a node interface.
* If `kubectl create` reports that the object exists, use `kubectl replace` to apply the file to the
  existing object.
* If the apply fails with a validation error, check the indentation of the list items under
  `externalIPs`.

## {{% heading "whatsnext" %}}

* [Imperative Management of Kubernetes Objects Using Configuration Files](/docs/tasks/manage-kubernetes-objects/imperative-config/)
* [Kubernetes Object Management](/docs/concepts/overview/working-with-objects/object-management/)

````

## Item ca7e952d90

### Existing text (from `setup/production-environment/tools/kubeadm/install-kubeadm.md`)

```markdown
* One or more machines running one of:
  - Ubuntu 16.04+
  - Debian 9+
  - CentOS 7
  - Red Hat Enterprise Linux (RHEL) 7
  - Fedora 25+
  - HypriotOS v1.0.1+
  - Flatcar Container Linux (tested with 2512.3.0)
* 2 GB or more of RAM per machine (any less will leave little room for your apps).
* 2 CPUs or more.
* Full network connectivity between all machines in the cluster (public or private network is fine).
* Unique hostname, MAC address, and product_uuid for every node. See [here](#verify-mac-address) for more details.
* Certain ports are open on your machines. See [here](#check-required-ports) for more details.
* Swap disabled. You **MUST** disable swap in order for the kubelet to work properly.
```

### New page

````markdown
---
title: Sizing machines for a kubeadm cluster
content_type: concept
weight: 25
---

<!-- overview -->
This page gives guidance on choosing machine sizes when you build a cluster with kubeadm. It builds on the
requirements listed in [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/)
and [Creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).

<!-- body -->
## Minimums are a floor, not a target

The installation guide lists 2 CPUs and 2 GB of RAM as the minimum for a machine. These figures let kubeadm
complete its preflight checks and start the control-plane components. They do not leave much headroom for
workloads, add-ons or growth in the number of objects stored in etcd.

Treat the minimums as the smallest machine on which a test cluster can run, and size production machines from the
expected load.

## How the preflight check works

During `kubeadm init` and `kubeadm join`, kubeadm runs a preflight check called `NumCPU`. The check
reads the number of logical processors that the operating system reports, and it fails when the count is below
the minimum for that kind of node.

The check counts logical processors. On a virtual machine, that is the number of vCPUs that the hypervisor
exposes, not the number of physical cores behind them. Containers started with a CPU limit may report the host's
processor count, so run the check on the machine itself rather than from inside a restricted environment.

You can list all preflight checks and their outcome without changing the machine:

```shell
kubeadm init phase preflight
```

## Skipping the check in a lab

For a throwaway lab environment you can tell kubeadm to ignore the `NumCPU` check:

```shell
kubeadm init --ignore-preflight-errors=NumCPU
```

This turns the error into a warning. It does not add processing capacity. A control plane that runs on too few
processors shows symptoms such as slow API responses, missed leader election renewals and etcd warnings about
slow disk or network calls. Do not use the flag on a cluster that serves real traffic.

## Where the CPU goes

On a control-plane node, the main consumers are:

* `kube-apiserver`, whose load grows with the number of clients, watches and requests per second.
* `etcd`, which is sensitive to latency more than to raw throughput. A busy neighbor on the same machine can
  delay its disk writes and cause leader changes.
* `kube-controller-manager` and `kube-scheduler`, whose usage grows with the number of Pods and nodes.

On a worker node, the kubelet and the container runtime use a modest, steady amount of CPU. The rest is available to
Pods, so size worker nodes from the sum of the CPU requests of the Pods you plan to schedule, plus a reserve for
system daemons.

## Reserving resources for system daemons

The kubelet can set aside CPU for the operating system and for Kubernetes daemons so that Pods cannot starve
them. In a kubelet configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
kubeReserved:
  cpu: 200m
systemReserved:
  cpu: 200m
```

The reserved amount is subtracted from the node's allocatable CPU, which you can inspect with
`kubectl describe node <node-name>`.

## Monitoring after the cluster is running

Once the cluster serves workloads, watch the CPU use of the control-plane components. A sustained high value on
the API server is a signal to add processors, to add control-plane nodes behind a load balancer, or to reduce the
request rate of noisy clients. Check the values again whenever you add many nodes or controllers.

## {{% heading "whatsnext" %}}

* [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/)
* [Creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/)
* [Reserve Compute Resources for System Daemons](/docs/tasks/administer-cluster/reserve-compute-resources/)

````

## Item 426dfb33db

### Existing text (from `setup/production-environment/tools/kops.md`)

```markdown
* Fully automated installation
* Uses DNS to identify clusters
* Self-healing: everything runs in Auto-Scaling Groups
* Multiple OS support (Debian, Ubuntu 16.04 supported, CentOS & RHEL, Amazon Linux and CoreOS) - see the [images.md](https://github.com/kubernetes/kops/blob/master/docs/operations/images.md)
* High-Availability support - see the [high_availability.md](https://github.com/kubernetes/kops/blob/master/docs/operations/high_availability.md)
* Can directly provision, or generate terraform manifests - see the [terraform.md](https://github.com/kubernetes/kops/blob/master/docs/terraform.md)
```

### New page

````markdown
---
title: Choosing an Operating System for Cluster Nodes
content_type: concept
weight: 35
---

<!-- overview -->

The installation tools for Kubernetes run on a range of Linux distributions. This page
helps you decide which operating system to use for the machines in a production cluster,
and which properties of a distribution matter for day-to-day operation.

<!-- body -->

## Supported distributions

The installation tools support the following Linux families:

* Debian-based: Debian and Ubuntu. For Ubuntu, 18.04 is the oldest supported release.
* Red Hat-based: CentOS, RHEL and Oracle Linux.
* SUSE-based: openSUSE Leap.
* Container-focused: Flatcar Container Linux and Fedora CoreOS.

Use one distribution and release for all nodes of the same role. This keeps package versions,
kernel behavior and security patching consistent.

## Properties that matter

### Kernel version

Features such as cgroup v2, certain CNI plugins and eBPF-based networking depend on the
kernel. Check the kernel release on each node:

```shell
uname -r
```

Distributions that ship an older kernel might need a kernel from a different package
source before all networking features are available.

### Init system

All supported distributions use systemd. The kubelet and the container runtime run as
systemd services. Confirm that both start at boot:

```shell
systemctl is-enabled kubelet
systemctl is-enabled containerd
```

### Package management

Installers either use the distribution's package manager or download static binaries.
Pin the versions of `kubelet`, `kubeadm` and `kubectl` so that routine system upgrades
do not move them accidentally:

```shell
sudo apt-mark hold kubelet kubeadm kubectl
```

On Red Hat-based systems, use the `versionlock` plugin of the package manager for the same purpose.

### Immutable or minimal hosts

Container-focused distributions ship a read-only root file system and apply upgrades
by replacing the whole image. They reduce configuration drift, but you configure them
through provisioning files at first boot rather than by logging in to run commands.

## Hardware and resource guidelines

Whatever distribution you choose, each machine needs enough resources for the
control plane or worker role it serves.

| Role | CPU | Memory | Disk |
|------|-----|--------|------|
| Control plane | 2 or more cores | 2 GiB or more | 50 GiB or more |
| Worker | 2 or more cores | 2 GiB or more | 100 GiB or more |

etcd benefits from fast storage. Place its data directory on an SSD-backed volume
when the cluster holds many objects.

## Security hardening

Apply the same baseline to every node:

1. Keep the operating system packages patched on a regular schedule.
2. Disable password authentication for SSH and use key-based access.
3. Restrict access to the kubelet API port from outside the cluster network.
4. Enable the audit subsystem of the operating system for privileged commands.
5. Remove packages that the node does not need.

## Verifying a node before installation

Run these commands on a candidate machine and keep the output with your cluster records:

```shell
cat /etc/os-release
uname -r
free -h
df -h /var/lib
```

Compare the `VERSION_ID` field in `/etc/os-release` to the list of supported releases for
your installation tool before you continue.

## {{% heading "whatsnext" %}}

* Read [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).
* Read [Installing Kubernetes with Kubespray](/docs/setup/production-environment/tools/kubespray/).

````

## Item 6d609cd97e

### Existing text (from `contribute/generate-ref-docs/kubernetes-api.md`)

```markdown
* The base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository is
`$GOPATH/src/k8s.io/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.

* The base directory of your clone of the
[kubernetes/website](https://github.com/kubernetes/website) repository is
`$GOPATH/src/github.com/<your username>/website.`
The remaining steps refer to your base directory as `<web-base>`.

* The base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs)
repository is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.
```

### New page

````markdown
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

````

## Item 105b010ebf

### Existing text (from `contribute/_index.md`)

```markdown
- [Join `#sig-docs` on the Kubernetes Slack instance](https://slack.k8s.io/). Make sure to
  introduce yourself!
- [Join the `kubernetes-sig-docs` mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs),
  where broader discussions take place and official decisions are recorded.
- Join the [weekly SIG Docs video meeting](https://github.com/kubernetes/community/tree/master/sig-docs). Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar](https://calendar.google.com/calendar/embed?src=cgnt364vd8s86hr2phapfjc6uk%40group.calendar.google.com&ctz=America/Los_Angeles). You'll need to download the [Zoom client](https://zoom.us/download) or dial in using a phone.
```

### New page

````markdown
---
title: Asking for Help While Contributing Documentation
content_type: concept
weight: 25
---

<!-- overview -->
Contributing to the Kubernetes documentation is easier when you know where to ask questions and how to phrase them. This page describes practical habits for asking for help during the life of a documentation change, from choosing a topic to getting a pull request merged.

<!-- body -->

## Where to ask

Most documentation questions can be answered by other contributors. The `#sig-docs` Slack channel is the main place to ask them, and you can also raise a question in a GitHub issue or in a comment on your pull request. Use each place for the kind of question it suits best:

* Use Slack for short questions that need a quick answer, for example how to choose a branch or how to run the local preview.
* Use a GitHub issue when the topic needs a record, for example a missing page or an unclear instruction.
* Use a pull request comment when the question is about a specific line in a change.

If a question is about the code of a feature rather than the documentation of it, find the SIG that owns the feature and ask in its channel as well.

## Write a question that can be answered

A good question saves time for everyone. Before you post, spend a few minutes to collect the facts that a helper will need. Include:

1. What you are trying to do, in one sentence.
2. What you have already tried, with the exact command or file name.
3. The text of any error message, copied rather than retyped.
4. A link to your pull request or issue, if you have one.
5. The branch you are working on and the Kubernetes release that your change targets.

A message such as "the preview does not work" is hard to answer. A message that names the command, shows the error and links the pull request can often be answered in a single reply.

## Use threads

Keep a conversation together by replying in a thread instead of posting a new message for each reply. Threads make it easy for a later reader to follow what was decided. If a thread ends with a useful answer, consider adding that answer to the documentation, so that the next contributor does not need to ask.

## Be patient with time zones

Contributors work in many time zones, and a reply can take several hours. If you do not receive an answer within a day, you can post the question again with more detail. Avoid sending direct messages to individual contributors unless they have invited you to do so. A public question lets several people answer, and the answer is available to others.

## Share what you learn

When you receive help, you can return the favor in small ways:

* Thank the person who helped you in the thread.
* Update your pull request with the information that you received.
* Answer a question from another newcomer when you have the experience to do so.
* File an issue when you notice that a page is missing a step that you needed.

## Handle sensitive information

Do not paste tokens, passwords, private keys or personal data into a public channel or issue. Remove cluster names, internal host names and IP addresses from logs before you share them. If you are not sure whether something is sensitive, leave it out and describe it in words.

## Code of conduct

All channels follow the Kubernetes community code of conduct. Be respectful, assume good intent, and give reviewers and helpers the same courtesy that you would like to receive. If you see behavior that breaks the code of conduct, report it using the process described in the community documentation.

## Example of a well formed question

The following message shows the level of detail that makes a question easy to answer:

```
I am adding a page for a feature to the concepts section.
My pull request is linked below, and it targets the dev branch.
The Netlify preview reports a broken link on the page
`/docs/concepts/example/`, but the file exists in my branch.
I ran `make container-serve` locally and the link works there.
Could someone point me to how the preview resolves relative links?
```

The author states the goal, the branch, the symptom and what was tested locally, so a helper can start with a useful answer.

## {{% heading "whatsnext" %}}

* Read about [opening a pull request](/docs/contribute/new-content/open-a-pr/).
* Read the [documentation style guide](/docs/contribute/style/style-guide/).
* Learn how to [review a pull request](/docs/contribute/review/reviewing-prs/).

````

## Item c9360c6a87

### Existing text (from `reference/setup-tools/kubeadm/implementation-details.md`)

```markdown
Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.
```

### New page

````markdown
---
title: Control Plane File Layout on kubeadm Nodes
content_type: concept
weight: 65
---

<!-- overview -->

This page lists the directories and files that kubeadm creates on a control
plane node and explains what each one is for. Use it when you need to find a
configuration file, inspect a credential, or plan what to back up.

<!-- body -->

## Overview of the layout

kubeadm keeps the files of a control plane node under `/etc/kubernetes`,
with runtime data for the kubelet under `/var/lib/kubelet`. The main
locations are:

| Path | Purpose |
|------|---------|
| `/etc/kubernetes/manifests` | Static Pod manifests for the control plane components |
| `/etc/kubernetes/certs` | Certificates and keys |
| `/etc/kubernetes/*.conf` | Kubeconfig files |
| `/var/lib/kubelet` | Kubelet configuration and state |
| `/var/lib/etcd` | etcd data |

## Certificates

Certificates are stored by default in `/etc/kubernetes/certs`. The directory
holds the cluster CA, the API server serving certificate, the client
certificates for the API server to talk to kubelets and etcd, the front proxy
CA, and the service account key pair.

```shell
ls /etc/kubernetes/certs
```

Typical entries are:

* `ca.crt` and `ca.key`
* `apiserver.crt` and `apiserver.key`
* `apiserver-kubelet-client.crt` and `apiserver-kubelet-client.key`
* `front-proxy-ca.crt` and `front-proxy-ca.key`
* `sa.pub` and `sa.key`
* an `etcd` subdirectory with the etcd CA and certificates

You can point kubeadm at a different directory with the `--cert-dir` flag or
with the `certificatesDir` field of `ClusterConfiguration`.

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
certificatesDir: /etc/kubernetes/certs
```

## Kubeconfig files

kubeadm writes one kubeconfig file for each component that needs to talk to
the API server:

* `admin.conf` for the cluster administrator
* `kubelet.conf` for the kubelet on the node
* `controller-manager.conf` for the controller manager
* `scheduler.conf` for the scheduler

Each file embeds a client certificate that was signed by the cluster CA.

## Static Pod manifests

The kubelet watches `/etc/kubernetes/manifests` and runs every manifest it
finds there. kubeadm places manifests for `kube-apiserver`,
`kube-controller-manager`, `kube-scheduler` and, for a stacked topology,
`etcd`. Editing one of these files makes the kubelet recreate the Pod.

## Inspecting a certificate

Use `openssl` to read the details of a certificate:

```shell
openssl x509 -in /etc/kubernetes/certs/apiserver.crt -noout -text
```

Check the subject alternative names to confirm that every address and
DNS name used by clients is listed. Check the validity period to see when the
certificate expires.

## Permissions

Private keys must be readable only by root. Verify the modes:

```shell
stat -c '%a %U %n' /etc/kubernetes/certs/*.key
```

A mode of `600` and owner `root` is expected.

## What to back up

For disaster recovery, preserve at least:

1. The certificate directory, including the etcd subdirectory.
2. The kubeconfig files.
3. A snapshot of etcd.

Store these together and protect them, because the keys allow full access to
the cluster.

## {{% heading "whatsnext" %}}

* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* Read about [PKI certificates and requirements](/docs/setup/best-practices/certificates/).

````

## Item 17041c33b6

### Existing text (from `concepts/storage/dynamic-provisioning.md`)

```markdown
Note that there can be at most one *default* storage class on a cluster, or
a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot
be created.
```

### New page

````markdown
---
title: Change the default StorageClass
content_type: task
---

<!-- overview -->
This page shows how to change the default Storage Class that is used to
provision volumes for PersistentVolumeClaims that have no special requirements.



## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}



<!-- steps -->

## Why change the default storage class?

Depending on the installation method, your Kubernetes cluster may be deployed with
an existing StorageClass that is marked as default. This default StorageClass
is then used to dynamically provision storage for PersistentVolumeClaims
that do not require any specific storage class. See
[PersistentVolumeClaim documentation](/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims)
for details.

The pre-installed default StorageClass may not fit well with your expected workload;
for example, it might provision storage that is too expensive. If this is the case,
you can either change the default StorageClass or disable it completely to avoid
dynamic provisioning of storage.

Simply deleting the default StorageClass may not work, as it may be re-created
automatically by the addon manager running in your cluster. Please consult the docs for your installation
for details about addon manager and how to disable individual addons.

## Changing the default StorageClass

1. List the StorageClasses in your cluster: 

    ```bash
    kubectl get storageclass
    ```

    The output is similar to this:

    ```bash
    NAME                 PROVISIONER               AGE
    standard (default)   kubernetes.io/gce-pd      1d
    gold                 kubernetes.io/gce-pd      1d
    ```

    The default StorageClass is marked by `(default)`.

1. Mark the default StorageClass as non-default:

      The default StorageClass has an annotation
      `storageclass.kubernetes.io/is-default-class` set to `true`. Any other value
      or absence of the annotation is interpreted as `false`.

      To mark a StorageClass as non-default, you need to change its value to `false`:

      ```bash
      kubectl patch storageclass standard -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'
      ```

      where `standard` is the name of your chosen StorageClass.

1. Mark a StorageClass as default:

      Similarly to the previous step, you need to add/set the annotation
      `storageclass.kubernetes.io/is-default-class=true`.

      ```bash
      kubectl patch storageclass gold -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
      ```

      Please note that at most one StorageClass should be marked as default. Starting with
      Kubernetes v1.21, if two or more of them are marked as default, a `PersistentVolumeClaim`
      without `storageClassName` explicitly specified is still created: the most recently created
      default StorageClass is used to provision its volume. Earlier releases rejected such a claim;
      that behavior is no longer supported.

1. Verify that your chosen StorageClass is default:

      ```bash
      kubectl get storageclass
      ```

      The output is similar to this:

      ```bash
      NAME             PROVISIONER               AGE
      standard         kubernetes.io/gce-pd      1d
      gold (default)   kubernetes.io/gce-pd      1d
      ```



## {{% heading "whatsnext" %}}

* Learn more about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/).




````

## Item 674d11658e

### Existing text (from `concepts/workloads/controllers/deployment.md`)

````markdown
1. Let's update the nginx Pods to use the `nginx:1.16.1` image instead of the `nginx:1.14.2` image.

    ```shell
    kubectl --record deployment.apps/nginx-deployment set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
    ```
    or simply use the following command:

    ```shell
    kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1 --record
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment image updated
    ```

    Alternatively, you can `edit` the Deployment and change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`:

    ```shell
    kubectl edit deployment.v1.apps/nginx-deployment
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment edited
    ```

2. To see the rollout status, run:

    ```shell
    kubectl rollout status deployment/nginx-deployment
    ```

    The output is similar to this:
    ```
    Waiting for rollout to finish: 2 out of 3 new replicas have been updated...
    ```
    or
    ```
    deployment "nginx-deployment" successfully rolled out
    ```
````

### New page

````markdown
---
title: Rolling Out an Application Version with a Deployment
content_type: concept
weight: 37
---

<!-- overview -->
A Deployment lets you move an application from one container image version to
another without downtime. This page walks through a typical rollout of an nginx
application, and explains the options that control how quickly Pods are replaced.

<!-- body -->
## Initial state

Begin with a Deployment that runs three replicas of nginx:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx:1.14.2
        ports:
        - containerPort: 80
```

Create it and wait for the Pods to become available:

```shell
kubectl apply -f web.yaml
kubectl rollout status deployment/web
```

## Moving to a different image version

In this guide, the example Deployment is moved to the image `nginx:1.17.3`. Use
`kubectl set image` to modify the container image:

```shell
kubectl set image deployment/web nginx=nginx:1.17.3
```

You can also run `kubectl edit deployment/web` and modify the value of
`.spec.template.spec.containers[0].image` to `nginx:1.17.3` in the editor.

Either way, the Deployment controller creates a ReplicaSet for the version
`nginx:1.17.3` and scales it up while it scales the old ReplicaSet down.

Confirm the image that the Pods run:

```shell
kubectl describe deployment web
```

The output of the command shows `Image: nginx:1.17.3` in the Pod template.

## Controlling the pace

The `.spec.strategy.rollingUpdate` field has two settings that control how many
Pods are replaced at once:

* `maxUnavailable` - the maximum number of Pods that can be unavailable during the
  rollout. It can be an absolute number or a percentage of the desired replicas.
* `maxSurge` - the maximum number of Pods that can be created above the desired
  number of replicas. It can also be a number or a percentage.

For example, to replace one Pod at a time while never reducing capacity:

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 0
    maxSurge: 1
```

Use `.spec.minReadySeconds` to require that a Pod stays ready for some time before
the controller treats it as available.

## Pausing a rollout

You can pause a Deployment to apply several modifications together, and resume it
when you are ready:

```shell
kubectl rollout pause deployment/web
kubectl set image deployment/web nginx=nginx:1.17.3
kubectl set resources deployment/web -c=nginx --limits=cpu=200m,memory=256Mi
kubectl rollout resume deployment/web
```

While the Deployment is paused, no rollout starts, so only one rollout takes place
after you resume it.

## Checking the history

Each rollout is recorded as a revision. List them with:

```shell
kubectl rollout history deployment/web
```

To see the details of one revision, add the `--revision` flag:

```shell
kubectl rollout history deployment/web --revision=2
```

The number of old ReplicaSets that are kept is controlled by
`.spec.revisionHistoryLimit`. The default value is 10.

## Rolling back

If the rollout does not go well, return to the previous revision:

```shell
kubectl rollout undo deployment/web
```

To go to a specific revision, use `--to-revision`:

```shell
kubectl rollout undo deployment/web --to-revision=1
```

## Common problems

* **ImagePullBackOff.** The image name or tag does not exist, or the node cannot
  reach the registry. Check the spelling of the tag.
* **Pending Pods.** The cluster does not have enough resources to schedule the
  surge Pods. Lower `maxSurge` or add capacity.
* **ProgressDeadlineExceeded.** The rollout did not make progress within
  `.spec.progressDeadlineSeconds`. Inspect the Pods and events to find the cause.

## {{% heading "whatsnext" %}}

* Read about [Deployments](/docs/concepts/workloads/controllers/deployment/).
* Learn how to [manage resources](/docs/concepts/cluster-administration/manage-deployment/).
* See how to [run a stateless application with a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/).

````

## Item 9262ccc380

### Existing text (from `tasks/extend-kubernetes/setup-extension-api-server.md`)

```markdown
1. Make sure the APIService API is enabled (check `--runtime-config`). It should be on by default, unless it's been deliberately turned off in your cluster.
1. You may need to make an RBAC rule allowing you to add APIService objects, or get your cluster administrator to make one. (Since API extensions affect the entire cluster, it is not recommended to do testing/development/debug of an API extension in a live cluster.)
1. Create the Kubernetes namespace you want to run your extension api-service in.
1. Create/get a CA cert to be used to sign the server cert the extension api-server uses for HTTPS.
1. Create a server cert/key for the api-server to use for HTTPS. This cert should be signed by the above CA. It should also have a CN of the Kube DNS name. This is derived from the Kubernetes service and be of the form `<service name>.<service name namespace>.svc`
1. Create a Kubernetes secret with the server cert/key in your namespace.
1. Create a Kubernetes deployment for the extension api-server and make sure you are loading the secret as a volume. It should contain a reference to a working image of your extension api-server. The deployment should also be in your namespace.
1. Make sure that your extension-apiserver loads those certs from that volume and that they are used in the HTTPS handshake.
1. Create a Kubernetes service account in your namespace.
1. Create a Kubernetes cluster role for the operations you want to allow on your resources.
1. Create a Kubernetes cluster role binding from the service account in your namespace to the cluster role you just created.
1. Create a Kubernetes cluster role binding from the service account in your namespace to the `system:auth-delegator` cluster role to delegate auth decisions to the Kubernetes core API server.
1. Create a Kubernetes role binding from the service account in your namespace to the `extension-apiserver-authentication-reader` role. This allows your extension api-server to access the `extension-apiserver-authentication` configmap.
1. Create a Kubernetes apiservice. The CA cert above should be base64 encoded, stripped of new lines and used as the spec.caBundle in the apiservice. This should not be namespaced. If using the [kube-aggregator API](https://github.com/kubernetes/kube-aggregator/), only pass in the PEM encoded CA bundle because the base 64 encoding is done for you.
1. Use kubectl to get your resource. When run, kubectl should return "No resources found.". This message
indicates that everything worked but you currently have no objects of that resource type created.
```

### New page

````markdown
---
reviewers:
- lavalamp
- davidopp
- derekwaynecarr
- erictune
- janetkuo
- thockin
title: Using Admission Controllers
content_type: concept
weight: 30
---

<!-- overview -->
This page provides an overview of Admission Controllers.


<!-- body -->
## What are they?

An admission controller is a piece of code that intercepts requests to the
Kubernetes API server prior to persistence of the object, but after the request
is authenticated and authorized.  The controllers consist of the
[list](#what-does-each-admission-controller-do) below, are compiled into the
`kube-apiserver` binary, and may only be configured by the cluster
administrator. In that list, there are two special controllers:
MutatingAdmissionWebhook and ValidatingAdmissionWebhook.  These execute the
mutating and validating (respectively)
[admission control webhooks](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks)
which are configured in the API.

Admission controllers may be "validating", "mutating", or both. Mutating
controllers may modify the objects they admit; validating controllers may not.

Admission controllers limit requests to create, delete, modify or connect to (proxy). They do not support read requests.

The admission control process proceeds in two phases. In the first phase,
mutating admission controllers are run. In the second phase, validating
admission controllers are run. Note again that some of the controllers are
both.

If any of the controllers in either phase reject the request, the entire
request is rejected immediately and an error is returned to the end-user.

Finally, in addition to sometimes mutating the object in question, admission
controllers may sometimes have side effects, that is, mutate related
resources as part of request processing. Incrementing quota usage is the
canonical example of why this is necessary. Any such side-effect needs a
corresponding reclamation or reconciliation process, as a given admission
controller does not know for sure that a given request will pass all of the
other admission controllers.

## Why do I need them?

Many advanced features in Kubernetes require an admission controller to be enabled in order
to properly support the feature.  As a result, a Kubernetes API server that is not properly
configured with the right set of admission controllers is an incomplete server and will not
support all the features you expect.

## How do I turn on an admission controller?

The Kubernetes API server flag `enable-admission-plugins` takes a comma-delimited list of admission control plugins to invoke prior to modifying objects in the cluster.
For example, the following command line enables the `NamespaceLifecycle` and the `LimitRanger`
admission control plugins:

```shell
kube-apiserver --enable-admission-plugins=NamespaceLifecycle,LimitRanger ...
```

{{< note >}}
Depending on the way your Kubernetes cluster is deployed and how the API server is
started, you may need to apply the settings in different ways. For example, you may
have to modify the systemd unit file if the API server is deployed as a systemd
service, you may modify the manifest file for the API server if Kubernetes is deployed
in a self-hosted way.
{{< /note >}}

## How do I turn off an admission controller?

The Kubernetes API server flag `disable-admission-plugins` takes a comma-delimited list of admission control plugins to be disabled, even if they are in the list of plugins enabled by default.

```shell
kube-apiserver --disable-admission-plugins=PodNodeSelector,AlwaysDeny ...
```

## Which plugins are enabled by default?

To see which admission plugins are enabled:

```shell
kube-apiserver -h | grep enable-admission-plugins
```

In the current version, the default ones are:

```shell
NamespaceLifecycle, LimitRanger, ServiceAccount, TaintNodesByCondition, Priority, DefaultTolerationSeconds, DefaultStorageClass, StorageObjectInUseProtection, PersistentVolumeClaimResize, RuntimeClass, CertificateApproval, CertificateSigning, CertificateSubjectRestriction, DefaultIngressClass, MutatingAdmissionWebhook, ValidatingAdmissionWebhook, ResourceQuota
```

## What does each admission controller do?

### AlwaysAdmit {#alwaysadmit}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller allows all pods into the cluster. It is deprecated because its behavior is the same as if there were no admission controller at all.

### AlwaysPullImages {#alwayspullimages}

This admission controller modifies every new Pod to force the image pull policy to Always. This is useful in a
multitenant cluster so that users can be assured that their private images can only be used by those
who have the credentials to pull them. Without this admission controller, once an image has been pulled to a
node, any pod from any user can use it simply by knowing the image's name (assuming the Pod is
scheduled onto the right node), without any authorization check against the image. When this admission controller
is enabled, images are always pulled prior to starting containers, which means valid credentials are
required.

### AlwaysDeny {#alwaysdeny}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

Rejects all requests. AlwaysDeny is DEPRECATED as no real meaning.

### CertificateApproval {#certificateapproval}

This admission controller observes requests to 'approve' CertificateSigningRequest resources and performs additional
authorization checks to ensure the approving user has permission to `approve` certificate requests with the
`spec.signerName` requested on the CertificateSigningRequest resource.

See [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/) for more
information on the permissions required to perform different actions on CertificateSigningRequest resources.

### CertificateSigning {#certificatesigning}

This admission controller observes updates to the `status.certificate` field of CertificateSigningRequest resources
and performs an additional authorization checks to ensure the signing user has permission to `sign` certificate
requests with the `spec.signerName` requested on the CertificateSigningRequest resource.

See [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/) for more
information on the permissions required to perform different actions on CertificateSigningRequest resources.

### CertificateSubjectRestrictions {#certificatesubjectrestrictions}

This admission controller observes creation of CertificateSigningRequest resources that have a `spec.signerName`
of `kubernetes.io/kube-apiserver-client`. It rejects any request that specifies a 'group' (or 'organization attribute')
of `system:masters`.

### DefaultStorageClass {#defaultstorageclass}

This admission controller observes creation of `PersistentVolumeClaim` objects that do not request any specific storage class
and automatically adds a default storage class to them.
This way, users that do not request any special storage class do not need to care about them at all and they
will get the default one.

This admission controller does not do anything when no default storage class is configured. When more than one storage
class is marked as default, it rejects any creation of `PersistentVolumeClaim` with an error and an administrator
must revisit their `StorageClass` objects and mark only one as default.
This admission controller ignores any `PersistentVolumeClaim` updates; it acts only on creation.

See [persistent volume](/docs/concepts/storage/persistent-volumes/) documentation about persistent volume claims and
storage classes and how to mark a storage class as default.

### DefaultTolerationSeconds {#defaulttolerationseconds}

This admission controller sets the default forgiveness toleration for pods to tolerate
the taints `notready:NoExecute` and `unreachable:NoExecute` based on the k8s-apiserver input parameters
`default-not-ready-toleration-seconds` and `default-unreachable-toleration-seconds` if the pods don't already 
have toleration for taints `node.kubernetes.io/not-ready:NoExecute` or
`node.kubernetes.io/unreachable:NoExecute`.
The default value for `default-not-ready-toleration-seconds` and `default-unreachable-toleration-seconds` is 5 minutes.

### DenyExecOnPrivileged {#denyexeconprivileged}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller will intercept all requests to exec a command in a pod if that pod has a privileged container.

This functionality has been merged into [DenyEscalatingExec](#denyescalatingexec).
The DenyExecOnPrivileged admission plugin is deprecated and will be removed in v1.18.

Use of a policy-based admission plugin (like [PodSecurityPolicy](#podsecuritypolicy) or a custom admission plugin)
which can be targeted at specific users or Namespaces and also protects against creation of overly privileged Pods
is recommended instead.

### DenyEscalatingExec {#denyescalatingexec}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller will deny exec and attach commands to pods that run with escalated privileges that
allow host access.  This includes pods that run as privileged, have access to the host IPC namespace, and
have access to the host PID namespace.

The DenyEscalatingExec admission plugin is deprecated and will be removed in v1.18.

Use of a policy-based admission plugin (like [PodSecurityPolicy](#podsecuritypolicy) or a custom admission plugin)
which can be targeted at specific users or Namespaces and also protects against creation of overly privileged Pods
is recommended instead.

### EventRateLimit {#eventratelimit}

{{< feature-state for_k8s_version="v1.13" state="alpha" >}}

This admission controller mitigates the problem where the API server gets flooded by
event requests. The cluster admin can specify event rate limits by:

 * Enabling the `EventRateLimit` admission controller;
 * Referencing an `EventRateLimit` configuration file from the file provided to the API
   server's command line flag `--admission-control-config-file`:

{{< tabs name="eventratelimit_example" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: EventRateLimit
  path: eventconfig.yaml
...
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: EventRateLimit
  path: eventconfig.yaml
...
```
{{% /tab %}}
{{< /tabs >}}

There are four types of limits that can be specified in the configuration:

 * `Server`: All event requests received by the API server share a single bucket.
 * `Namespace`: Each namespace has a dedicated bucket.
 * `User`: Each user is allocated a bucket.
 * `SourceAndObject`: A bucket is assigned by each combination of source and
   involved object of the event.

Below is a sample `eventconfig.yaml` for such a configuration:

```yaml
apiVersion: eventratelimit.admission.k8s.io/v1alpha1
kind: Configuration
limits:
- type: Namespace
  qps: 50
  burst: 100
  cacheSize: 2000
- type: User
  qps: 10
  burst: 50
```

See the [EventRateLimit proposal](https://git.k8s.io/community/contributors/design-proposals/api-machinery/admission_control_event_rate_limit.md)
for more details.

### ExtendedResourceToleration {#extendedresourcetoleration}

This plug-in facilitates creation of dedicated nodes with extended resources.
If operators want to create dedicated nodes with extended resources (like GPUs, FPGAs etc.), they are expected to
[taint the node](/docs/concepts/scheduling-eviction/taint-and-toleration/#example-use-cases) with the extended resource
name as the key. This admission controller, if enabled, automatically
adds tolerations for such taints to pods requesting extended resources, so users don't have to manually
add these tolerations.

### ImagePolicyWebhook {#imagepolicywebhook}

The ImagePolicyWebhook admission controller allows a backend webhook to make admission decisions.

#### Configuration File Format

ImagePolicyWebhook uses a configuration file to set options for the behavior of the backend.
This file may be json or yaml and has the following format:

```yaml
imagePolicy:
  kubeConfigFile: /path/to/kubeconfig/for/backend
  # time in s to cache approval
  allowTTL: 50
  # time in s to cache denial
  denyTTL: 50
  # time in ms to wait between retries
  retryBackoff: 500
  # determines behavior if the webhook backend fails
  defaultAllow: true
```

Reference the ImagePolicyWebhook configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:

{{< tabs name="imagepolicywebhook_example1" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  path: imagepolicyconfig.yaml
...
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  path: imagepolicyconfig.yaml
...
```
{{% /tab %}}
{{< /tabs >}}

Alternatively, you can embed the configuration directly in the file:

{{< tabs name="imagepolicywebhook_example2" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  configuration:
    imagePolicy:
      kubeConfigFile: <path-to-kubeconfig-file>
      allowTTL: 50
      denyTTL: 50
      retryBackoff: 500
      defaultAllow: true
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: ImagePolicyWebhook
  configuration:
    imagePolicy:
      kubeConfigFile: <path-to-kubeconfig-file>
      allowTTL: 50
      denyTTL: 50
      retryBackoff: 500
      defaultAllow: true
```
{{% /tab %}}
{{< /tabs >}}

The ImagePolicyWebhook config file must reference a
[kubeconfig](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
formatted file which sets up the connection to the backend.
It is required that the backend communicate over TLS.

The kubeconfig file's cluster field must point to the remote service, and the user field must contain the returned authorizer.

```yaml
# clusters refers to the remote service.
clusters:
- name: name-of-remote-imagepolicy-service
  cluster:
    certificate-authority: /path/to/ca.pem    # CA for verifying the remote service.
    server: https://images.example.com/policy # URL of remote service to query. Must use 'https'.

# users refers to the API server's webhook configuration.
users:
- name: name-of-api-server
  user:
    client-certificate: /path/to/cert.pem # cert for the webhook admission controller to use
    client-key: /path/to/key.pem          # key matching the cert
```

For additional HTTP configuration, refer to the
[kubeconfig](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/) documentation.

#### Request Payloads

When faced with an admission decision, the API Server POSTs a JSON serialized `imagepolicy.k8s.io/v1alpha1` `ImageReview` object describing the action. This object contains fields describing the containers being admitted, as well as any pod annotations that match `*.image-policy.k8s.io/*`.

Note that webhook API objects are subject to the same versioning compatibility rules as other Kubernetes API objects. Implementers should be aware of looser compatibility promises for alpha objects and check the "apiVersion" field of the request to ensure correct deserialization. Additionally, the API Server must enable the imagepolicy.k8s.io/v1alpha1 API extensions group (`--api-enablement=imagepolicy.k8s.io/v1alpha1=true`). Starting with Kubernetes v1.21, the `--api-enablement` flag replaces `--runtime-config`; `--runtime-config` is no longer supported.

An example request body:

```json
{
  "apiVersion":"imagepolicy.k8s.io/v1alpha1",
  "kind":"ImageReview",
  "spec":{
    "containers":[
      {
        "image":"myrepo/myimage:v1"
      },
      {
        "image":"myrepo/myimage@sha256:beb6bd6a68f114c1dc2ea4b28db81bdf91de202a9014972bec5e4d9171d90ed"
      }
    ],
    "annotations":{
      "mycluster.image-policy.k8s.io/ticket-1234": "break-glass"
    },
    "namespace":"mynamespace"
  }
}
```

The remote service is expected to fill the `ImageReviewStatus` field of the request and respond to either allow or disallow access. The response body's "spec" field is ignored and may be omitted. A permissive response would return:

```json
{
  "apiVersion": "imagepolicy.k8s.io/v1alpha1",
  "kind": "ImageReview",
  "status": {
    "allowed": true
  }
}
```

To disallow access, the service would return:

```json
{
  "apiVersion": "imagepolicy.k8s.io/v1alpha1",
  "kind": "ImageReview",
  "status": {
    "allowed": false,
    "reason": "image currently blacklisted"
  }
}
```

For further documentation refer to the `imagepolicy.v1alpha1` API objects and `plugin/pkg/admission/imagepolicy/admission.go`.

#### Extending with Annotations

All annotations on a Pod that match `*.image-policy.k8s.io/*` are sent to the webhook. Sending annotations allows users who are aware of the image policy backend to send extra information to it, and for different backends implementations to accept different information.

Examples of information you might put here are:

 * request to "break glass" to override a policy, in case of emergency.
 * a ticket number from a ticket system that documents the break-glass request
 * provide a hint to the policy server as to the imageID of the image being provided, to save it a lookup

In any case, the annotations are provided by the user and are not validated by Kubernetes in any way. In the future, if an annotation is determined to be widely useful, it may be promoted to a named field of `ImageReviewSpec`.

### LimitPodHardAntiAffinityTopology {#limitpodhardantiaffinitytopology}

This admission controller denies any pod that defines `AntiAffinity` topology key other than
`kubernetes.io/hostname` in `requiredDuringSchedulingRequiredDuringExecution`.

### LimitRanger {#limitranger}

This admission controller will observe the incoming request and ensure that it does not violate any of the constraints
enumerated in the `LimitRange` object in a `Namespace`.  If you are using `LimitRange` objects in
your Kubernetes deployment, you MUST use this admission controller to enforce those constraints. LimitRanger can also
be used to apply default resource requests to Pods that don't specify any; currently, the default LimitRanger
applies a 0.1 CPU requirement to all Pods in the `default` namespace.

See the [limitRange design doc](https://git.k8s.io/community/contributors/design-proposals/resource-management/admission_control_limit_range.md)
and the [example of Limit Range](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/) for more details.

### MutatingAdmissionWebhook {#mutatingadmissionwebhook}

{{< feature-state for_k8s_version="v1.13" state="beta" >}}

This admission controller calls any mutating webhooks which match the request. Matching
webhooks are called in serial; each one may modify the object if it desires.

This admission controller (as implied by the name) only runs in the mutating phase.

If a webhook called by this has side effects (for example, decrementing quota) it
*must* have a reconciliation system, as it is not guaranteed that subsequent
webhooks or validating admission controllers will permit the request to finish.

If you disable the MutatingAdmissionWebhook, you must also disable the
`MutatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
group/version via the `--api-enablement` flag (both are on by default in
versions >= 1.9).

#### Use caution when authoring and installing mutating webhooks

 * Users may be confused when the objects they try to create are different from
   what they get back.
 * Built in control loops may break when the objects they try to create are
   different when read back.
   * Setting originally unset fields is less likely to cause problems than
     overwriting fields set in the original request. Avoid doing the latter.
 * This is a beta feature. Future versions of Kubernetes may restrict the types of
   mutations these webhooks can make.
 * Future changes to control loops for built-in resources or third-party resources
   may break webhooks that work well today. Even when the webhook installation API
   is finalized, not all possible webhook behaviors will be guaranteed to be supported
   indefinitely.

### NamespaceAutoProvision {#namespaceautoprovision}

This admission controller examines all incoming requests on namespaced resources and checks
if the referenced namespace does exist.
It creates a namespace if it cannot be found.
This admission controller is useful in deployments that do not want to restrict creation of
a namespace prior to its usage.

### NamespaceExists {#namespaceexists}

This admission controller checks all requests on namespaced resources other than `Namespace` itself.
If the namespace referenced from a request doesn't exist, the request is rejected.

### NamespaceLifecycle {#namespacelifecycle}

This admission controller enforces that a `Namespace` that is undergoing termination cannot have new objects created in it,
and ensures that requests in a non-existent `Namespace` are rejected. This admission controller also prevents deletion of
three system reserved namespaces `default`, `kube-system`, `kube-public`.

A `Namespace` deletion kicks off a sequence of operations that remove all objects (pods, services, etc.) in that
namespace.  In order to enforce integrity of that process, we strongly recommend running this admission controller.

### NodeRestriction {#noderestriction}

This admission controller limits the `Node` and `Pod` objects a kubelet can modify. In order to be limited by this admission controller,
kubelets must use credentials in the `system:nodes` group, with a username in the form `system:node:<nodeName>`.
Such kubelets will only be allowed to modify their own `Node` API object, and only modify `Pod` API objects that are bound to their node.
In Kubernetes 1.11+, kubelets are not allowed to update or remove taints from their `Node` API object.

In Kubernetes 1.13+, the `NodeRestriction` admission plugin prevents kubelets from deleting their `Node` API object,
and enforces kubelet modification of labels under the `kubernetes.io/` or `k8s.io/` prefixes as follows:

* **Prevents** kubelets from adding/removing/updating labels with a `node-restriction.kubernetes.io/` prefix.
This label prefix is reserved for administrators to label their `Node` objects for workload isolation purposes,
and kubelets will not be allowed to modify labels with that prefix.
* **Allows** kubelets to add/remove/update these labels and label prefixes:
  * `kubernetes.io/hostname`
  * `kubernetes.io/arch`
  * `kubernetes.io/os`
  * `beta.kubernetes.io/instance-type`
  * `node.kubernetes.io/instance-type`
  * `failure-domain.beta.kubernetes.io/region` (deprecated)
  * `failure-domain.beta.kubernetes.io/zone` (deprecated)
  * `topology.kubernetes.io/region`
  * `topology.kubernetes.io/zone`
  * `kubelet.kubernetes.io/`-prefixed labels
  * `node.kubernetes.io/`-prefixed labels

Use of any other labels under the `kubernetes.io` or `k8s.io` prefixes by kubelets is reserved, and may be disallowed or allowed by the `NodeRestriction` admission plugin in the future.

Future versions may add additional restrictions to ensure kubelets have the minimal set of permissions required to operate correctly.

### OwnerReferencesPermissionEnforcement {#ownerreferencespermissionenforcement}

This admission controller protects the access to the `metadata.ownerReferences` of an object
so that only users with "delete" permission to the object can change it.
This admission controller also protects the access to `metadata.ownerReferences[x].blockOwnerDeletion`
of an object, so that only users with "update" permission to the `finalizers`
subresource of the referenced *owner* can change it.

### PersistentVolumeLabel {#persistentvolumelabel}

{{< feature-state for_k8s_version="v1.13" state="deprecated" >}}

This admission controller automatically attaches region or zone labels to PersistentVolumes
as defined by the cloud provider (for example, GCE or AWS).
It helps ensure the Pods and the PersistentVolumes mounted are in the same
region and/or zone.
If the admission controller doesn't support automatic labelling your PersistentVolumes, you
may need to add the labels manually to prevent pods from mounting volumes from
a different zone. PersistentVolumeLabel is DEPRECATED and labeling persistent volumes has been taken over by
the {{< glossary_tooltip text="cloud-controller-manager" term_id="cloud-controller-manager" >}}.
Starting from 1.11, this admission controller is disabled by default.

### PodNodeSelector {#podnodeselector}

This admission controller defaults and limits what node selectors may be used within a namespace by reading a namespace annotation and a global configuration.

#### Configuration File Format

`PodNodeSelector` uses a configuration file to set options for the behavior of the backend.
Note that the configuration file format will move to a versioned file in a future release.
This file may be json or yaml and has the following format:

```yaml
podNodeSelectorPluginConfig:
 clusterDefaultNodeSelector: name-of-node-selector
 namespace1: name-of-node-selector
 namespace2: name-of-node-selector
```

Reference the `PodNodeSelector` configuration file from the file provided to the API server's command line flag `--admission-control-config-file`:

{{< tabs name="podnodeselector_example1" >}}
{{% tab name="apiserver.config.k8s.io/v1" %}}
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: PodNodeSelector
  path: podnodeselector.yaml
...
```
{{% /tab %}}
{{% tab name="apiserver.k8s.io/v1alpha1" %}}
```yaml
# Deprecated in v1.17 in favor of apiserver.config.k8s.io/v1
apiVersion: apiserver.k8s.io/v1alpha1
kind: AdmissionConfiguration
plugins:
- name: PodNodeSelector
  path: podnodeselector.yaml
...
```
{{% /tab %}}
{{< /tabs >}}

#### Configuration Annotation Format
`PodNodeSelector` uses the annotation key `scheduler.alpha.kubernetes.io/node-selector` to assign node selectors to namespaces.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  annotations:
    scheduler.alpha.kubernetes.io/node-selector: name-of-node-selector
  name: namespace3
```

#### Internal Behavior
This admission controller has the following behavior:

1. If the `Namespace` has an annotation with a key `scheduler.alpha.kubernetes.io/node-selector`, use its value as the
node selector.
2. If the namespace lacks such an annotation, use the `clusterDefaultNodeSelector` defined in the `PodNodeSelector`
plugin configuration file as the node selector.
3. Evaluate the pod's node selector against the namespace node selector for conflicts. Conflicts result in rejection.
4. Evaluate the pod's node selector against the namespace-specific allowed selector defined the plugin configuration file.
Conflicts result in rejection.

{{< note >}}
PodNodeSelector allows forcing pods to run on specifically labeled nodes. Also see the PodTolerationRestriction
admission plugin, which allows preventing pods from running on specifically tainted nodes.
{{< /note >}}

### PersistentVolumeClaimResize {#persistentvolumeclaimresize}

This admission controller implements additional validations for checking incoming `PersistentVolumeClaim` resize requests.

{{< note >}}
Support for volume resizing is available as an alpha feature. Admins must set the feature gate `ExpandPersistentVolumes`
to `true` to enable resizing.
{{< /note >}}

After enabling the `ExpandPersistentVolumes` feature gate, enabling the `PersistentVolumeClaimResize` admission
controller is recommended, too. This admission controller prevents resizing of all claims by default unless a claim's `StorageClass`
 explicitly enables resizing by setting `allowVolumeExpansion` to `true`.

For example: all `PersistentVolumeClaim`s created from the following `StorageClass` support volume expansion:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: gluster-vol-default
provisioner: kubernetes.io/glusterfs
parameters:
  resturl: "http://192.168.10.100:8080"
  restuser: ""
  secretNamespace: ""
  secretName: ""
allowVolumeExpansion: true
```

For more information about persistent volume claims, see [PersistentVolumeClaims](/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims).

### PodPreset {#podpreset}

This admission controller injects a pod with the fields specified in a matching PodPreset.
See also [PodPreset concept](/docs/concepts/workloads/pods/podpreset/) and
[Inject Information into Pods Using a PodPreset](/docs/tasks/inject-data-application/podpreset)
for more information.

### PodSecurityPolicy {#podsecuritypolicy}

This admission controller acts on creation and modification of the pod and determines if it should be admitted
based on the requested security context and the available Pod Security Policies.

See also [Pod Security Policy documentation](/docs/concepts/policy/pod-security-policy/)
for more information.

### PodTolerationRestriction {#podtolerationrestriction}

The PodTolerationRestriction admission controller verifies any conflict between tolerations of a pod and the tolerations of its namespace.
It rejects the pod request if there is a conflict.
It then merges the tolerations annotated on the namespace into the tolerations of the pod.
The resulting tolerations are checked against a list of allowed tolerations annotated to the namespace.
If the check succeeds, the pod request is admitted otherwise it is rejected.

If the namespace of the pod does not have any associated default tolerations or allowed
tolerations annotated, the cluster-level default tolerations or cluster-level list of allowed tolerations are used
instead if they are specified.

Tolerations to a namespace are assigned via the `scheduler.alpha.kubernetes.io/defaultTolerations` annotation key.
The list of allowed tolerations can be added via the `scheduler.alpha.kubernetes.io/tolerationsWhitelist` annotation key.

Example for namespace annotations:

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: apps-that-need-nodes-exclusively
  annotations:
    scheduler.alpha.kubernetes.io/defaultTolerations: '[{"operator": "Exists", "effect": "NoSchedule", "key": "dedicated-node"}]'
    scheduler.alpha.kubernetes.io/tolerationsWhitelist: '[{"operator": "Exists", "effect": "NoSchedule", "key": "dedicated-node"}]'
```

### Priority {#priority}

The priority admission controller uses the `priorityClassName` field and populates the integer value of the priority. If the priority class is not found, the Pod is rejected.

### ResourceQuota {#resourcequota}

This admission controller will observe the incoming request and ensure that it does not violate any of the constraints
enumerated in the `ResourceQuota` object in a `Namespace`.  If you are using `ResourceQuota`
objects in your Kubernetes deployment, you MUST use this admission controller to enforce quota constraints.

See the [resourceQuota design doc](https://git.k8s.io/community/contributors/design-proposals/resource-management/admission_control_resource_quota.md) and the [example of Resource Quota](/docs/concepts/policy/resource-quotas/) for more details.

### RuntimeClass {#runtimeclass}

{{< feature-state for_k8s_version="v1.20" state="stable" >}}

If you enable the `PodOverhead` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/), and define a RuntimeClass with [Pod overhead](/docs/concepts/scheduling-eviction/pod-overhead/) configured, this admission controller checks incoming
Pods. When enabled, this admission controller rejects any Pod create requests that have the overhead already set.
For Pods that have a  RuntimeClass is configured and selected in their `.spec`, this admission controller sets `.spec.overhead` in the Pod based on the value defined in the corresponding RuntimeClass.

{{< note >}}
The `.spec.overhead` field for Pod and the `.overhead` field for RuntimeClass are both in beta. If you do not enable the `PodOverhead` feature gate, all Pods are treated as if `.spec.overhead` is unset.
{{< /note >}}

See also [Pod Overhead](/docs/concepts/scheduling-eviction/pod-overhead/)
for more information.

### SecurityContextDeny {#securitycontextdeny}

This admission controller will deny any pod that attempts to set certain escalating
[SecurityContext](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#securitycontext-v1-core)
fields, as shown in the
[Configure a Security Context for a Pod or Container](/docs/tasks/configure-pod-container/security-context/)
task.
This should be enabled if a cluster doesn't utilize 
[pod security policies](/docs/concepts/policy/pod-security-policy/)
to restrict the set of values a security context can take.

### ServiceAccount {#serviceaccount}

This admission controller implements automation for
[serviceAccounts](/docs/tasks/configure-pod-container/configure-service-account/).
We strongly recommend using this admission controller if you intend to make use of Kubernetes `ServiceAccount` objects.

### StorageObjectInUseProtection

The `StorageObjectInUseProtection` plugin adds the `kubernetes.io/pvc-protection` or `kubernetes.io/pv-protection`
finalizers to newly created Persistent Volume Claims (PVCs) or Persistent Volumes (PV).
In case a user deletes a PVC or PV the PVC or PV is not removed until the finalizer is removed
from the PVC or PV by PVC or PV Protection Controller. 
Refer to the
[Storage Object in Use Protection](/docs/concepts/storage/persistent-volumes/#storage-object-in-use-protection)
for more detailed information.

### TaintNodesByCondition {#taintnodesbycondition}

{{< feature-state for_k8s_version="v1.12" state="beta" >}}

This admission controller {{< glossary_tooltip text="taints" term_id="taint" >}} newly created Nodes as `NotReady` and `NoSchedule`. That tainting avoids a race condition that could cause Pods to be scheduled on new Nodes before their taints were updated to accurately reflect their reported conditions.

### ValidatingAdmissionWebhook {#validatingadmissionwebhook}

{{< feature-state for_k8s_version="v1.13" state="beta" >}}

This admission controller calls any validating webhooks which match the request. Matching
webhooks are called in parallel; if any of them rejects the request, the request
fails. This admission controller only runs in the validation phase; the webhooks it calls may not
mutate the object, as opposed to the webhooks called by the `MutatingAdmissionWebhook` admission controller.

If a webhook called by this has side effects (for example, decrementing quota) it
*must* have a reconciliation system, as it is not guaranteed that subsequent
webhooks or other validating admission controllers will permit the request to finish.

If you disable the ValidatingAdmissionWebhook, you must also disable the
`ValidatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
group/version via the `--api-enablement` flag (both are on by default in
versions 1.9 and later).


## Is there a recommended set of admission controllers to use?

Yes. For Kubernetes version 1.10 and later, the recommended admission controllers are enabled by default (shown [here](/docs/reference/command-line-tools-reference/kube-apiserver/#options)), so you do not need to explicitly specify them. You can enable additional admission controllers beyond the default set using the `--enable-admission-plugins` flag (**order doesn't matter**).

{{< note >}}
`--admission-control` was deprecated in 1.10 and replaced with `--enable-admission-plugins`.
{{< /note >}}

For Kubernetes 1.9 and earlier, we recommend running the following set of admission controllers using the `--admission-control` flag (**order matters**).

* v1.9

  ```shell
  --admission-control=NamespaceLifecycle,LimitRanger,ServiceAccount,DefaultStorageClass,DefaultTolerationSeconds,MutatingAdmissionWebhook,ValidatingAdmissionWebhook,ResourceQuota
  ```

  * It's worth reiterating that in 1.9, these happen in a mutating phase
and a validating phase, and that for example `ResourceQuota` runs in the validating
phase, and therefore is the last admission controller to run.
`MutatingAdmissionWebhook` appears before it in this list, because it runs
in the mutating phase.

    For earlier versions, there was no concept of validating versus mutating and the
admission controllers ran in the exact order specified.

````

## Item 36060fdae4

### Existing text (from `concepts/cluster-administration/system-logs.md`)

```markdown
On machines with systemd, the kubelet and container runtime write to journald.
Otherwise, they write to `.log` files in the `/var/log` directory.
System components inside containers always write to `.log` files in the `/var/log` directory,
bypassing the default logging mechanism.
Similar to the container logs, you should rotate system component logs in the `/var/log` directory.
In Kubernetes clusters created by the `kube-up.sh` script, log rotation is configured by the `logrotate` tool.
The `logrotate` tool rotates logs daily, or once the log size is greater than 100MB.
```

### New page

````markdown
---
title: Rotating and Retaining Node Logs
content_type: concept
weight: 75
---

<!-- overview -->

Logs from system components and containers accumulate on every node. This page
describes how to keep log volume under control with rotation, how to size
retention, and how to check that rotation works.

<!-- body -->

## Where the logs are

On machines that run systemd, the `kubelet` and the container runtime write to
journald. On other machines they write `.log` files in the `/var/log`
directory. System components that run inside containers always write `.log`
files in the `/var/log` directory, bypassing the default logging mechanism.

Container logs are a separate set of files. The container runtime writes them
below `/var/log/pods`, and symbolic links to them are kept below
`/var/log/containers`.

## Why rotation matters

A node that runs out of disk space starts to evict Pods, and the `kubelet` can
become unable to write its own state. Logs are one of the most common causes of
a full disk on long lived nodes. Rotation limits the size of each file and
removes the oldest ones.

## Rotate component logs with logrotate

For `.log` files written by system components, a `logrotate` rule gives you
control over frequency, size and retention. Create a file such as
`/etc/logrotate.d/kubernetes-components`:

```
/var/log/kube-*.log {
    daily
    rotate 7
    maxsize 200M
    missingok
    notifempty
    compress
    delaycompress
    copytruncate
}
```

The options have the following effect:

* `daily` and `maxsize` rotate a file once per day, or earlier when it grows
  past the given size.
* `rotate 7` keeps seven rotated files.
* `compress` and `delaycompress` compress each archive on the cycle after it
  was rotated.
* `copytruncate` allows rotation of a file that the process keeps open, at the
  cost of possibly losing a few lines written during the copy.

## Limit the size of container logs

The `kubelet` can rotate container logs itself. Set the limits in the
`kubelet` configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
containerLogMaxSize: 50Mi
containerLogMaxFiles: 5
```

With these values each container keeps at most five files of 50 MiB each, so
the log storage of a single container is bounded at about 250 MiB.

## Estimate the space you need

To size the log volume of a node, multiply the per-container limit by the
maximum number of containers you expect, and add the space for component
logs. For a node that runs 110 Pods with one container each and the settings
above, the container log budget is roughly 27 GiB. Place `/var/log` on its own
volume if you cannot afford that on the root filesystem.

## Check that rotation works

Run the rotation in debug mode, which shows what would happen without
changing any files:

```shell
sudo logrotate --debug /etc/logrotate.d/kubernetes-components
```

Then check the disk use of the log directories:

```shell
sudo du -sh /var/log/* | sort -h | tail -n 10
```

If you use journald, set a size limit too:

```shell
sudo journalctl --disk-usage
sudo journalctl --vacuum-size=500M
```

## Ship logs off the node

Rotation removes old files, so forward logs to a central backend if you need
to keep history. A node level agent that reads the log files and sends them
to a backend is the usual pattern. Make sure the agent tracks file offsets so
that it does not lose or duplicate lines when a file is rotated.

## Troubleshoot

* **Files are not rotated.** Run `logrotate --debug` and read the output. Check
  that the glob pattern matches the actual file names.
* **Disk usage does not shrink after rotation.** A process may still hold a
  deleted file open. List such files with `sudo lsof +L1`.
* **Lines are missing from a rotated file.** The rule may use `copytruncate`.
  Switch to a rule that signals the process to reopen its log file, if the
  component supports it.

## {{% heading "whatsnext" %}}

* Read about logging architecture in Kubernetes.
* Learn about system logs and their verbosity levels.
* Learn how to debug a node that reports disk pressure.

````

## Item 904c3cfacf

### Existing text (from `concepts/workloads/controllers/replicationcontroller.md`)

```markdown
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
```

### New page

````markdown
---
reviewers:
- enisoc
- erictune
- foxish
- janetkuo
- kow3ns
title: DaemonSet
content_type: concept
weight: 40
---

<!-- overview -->

A _DaemonSet_ ensures that all (or some) Nodes run a copy of a Pod.  As nodes are added to the
cluster, Pods are added to them.  As nodes are removed from the cluster, those Pods are garbage
collected.  Deleting a DaemonSet will clean up the Pods it created.

Some typical uses of a DaemonSet are:

- running a cluster storage daemon on every node
- running a logs collection daemon on every node
- running a node monitoring daemon on every node

In a simple case, one DaemonSet, covering all nodes, would be used for each type of daemon.
A more complex setup might use multiple DaemonSets for a single type of daemon, but with
different flags and/or different memory and cpu requests for different hardware types.

<!-- body -->

## Writing a DaemonSet Spec

### Create a DaemonSet

You can describe a DaemonSet in a YAML file. For example, the `daemonset.yaml` file below describes a DaemonSet that runs the fluentd-elasticsearch Docker image:

{{< codenew file="controllers/daemonset.yaml" >}}

Create a DaemonSet based on the YAML file:

```
kubectl apply -f https://k8s.io/examples/controllers/daemonset.yaml
```

### Required Fields

As with all other Kubernetes config, a DaemonSet needs `apiVersion`, `kind`, and `metadata` fields.  For
general information about working with config files, see
[running stateless applications](/docs/tasks/run-application/run-stateless-application-deployment/),
[configuring containers](/docs/tasks/), and [object management using kubectl](/docs/concepts/overview/working-with-objects/object-management/) documents.

The name of a DaemonSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

A DaemonSet also needs a [`.spec`](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) section.

### Pod Template

The `.spec.template` is one of the required fields in `.spec`.

Starting with Kubernetes v1.21, the `.spec.template` is a reference to a PodTemplate object (a [pod template reference](/docs/concepts/workloads/pods/#pod-templates)) rather than an inline pod template. The referenced object has exactly the same schema as a {{< glossary_tooltip text="Pod" term_id="pod" >}}, except it is nested and does not have an `apiVersion` or `kind`.

In addition to required fields for a Pod, a Pod template in a DaemonSet has to specify appropriate
labels (see [pod selector](#pod-selector)).

A Pod Template in a DaemonSet must have a [`RestartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy)
 equal to `Always`, or be unspecified, which defaults to `Always`.

### Pod Selector

The `.spec.selector` field is a pod selector.  It works the same as the `.spec.selector` of
a [Job](/docs/concepts/workloads/controllers/job/).

As of Kubernetes 1.8, you must specify a pod selector that matches the labels of the
`.spec.template`. The pod selector will no longer be defaulted when left empty. Selector
defaulting was not compatible with `kubectl apply`. Also, once a DaemonSet is created,
its `.spec.selector` can not be mutated. Mutating the pod selector can lead to the
unintentional orphaning of Pods, and it was found to be confusing to users.

The `.spec.selector` is an object consisting of two fields:

* `matchLabels` - works the same as the `.spec.selector` of a [ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).
* `matchExpressions` - allows to build more sophisticated selectors by specifying key,
  list of values and an operator that relates the key and values.

When the two are specified the result is ANDed.

If the `.spec.selector` is specified, it must match the `.spec.template.metadata.labels`. Config with these not matching will be rejected by the API.

### Running Pods on select Nodes

If you specify a `.spec.template.spec.nodeSelector`, then the DaemonSet controller will
create Pods on nodes which match that [node
selector](/docs/concepts/scheduling-eviction/assign-pod-node/). Likewise if you specify a `.spec.template.spec.affinity`,
then DaemonSet controller will create Pods on nodes which match that [node affinity](/docs/concepts/scheduling-eviction/assign-pod-node/).
If you do not specify either, then the DaemonSet controller will create Pods on all nodes.

## How Daemon Pods are scheduled

### Scheduled by default scheduler

{{< feature-state state="stable" for-kubernetes-version="1.17" >}}

A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:

 * Inconsistent Pod behavior: Normal Pods waiting to be scheduled are created
   and in `Pending` state, but DaemonSet pods are not created in `Pending`
   state. This is confusing to the user.
 * [Pod preemption](/docs/concepts/configuration/pod-priority-preemption/)
   is handled by default scheduler. When preemption is enabled, the DaemonSet controller
   will make scheduling decisions without considering pod priority and preemption.

`ScheduleDaemonSetPods` allows you to schedule DaemonSets using the default
scheduler instead of the DaemonSet controller, by adding the `NodeAffinity` term
to the DaemonSet pods, instead of the `.spec.nodeName` term. The default
scheduler is then used to bind the pod to the target host. If node affinity of
the DaemonSet pod already exists, it is replaced (the original node affinity was taken into account before selecting the target host). The DaemonSet controller only
performs these operations when creating or modifying DaemonSet pods, and no
changes are made to the `spec.template` of the DaemonSet.

```yaml
nodeAffinity:
  requiredDuringSchedulingIgnoredDuringExecution:
    nodeSelectorTerms:
    - matchFields:
      - key: metadata.name
        operator: In
        values:
        - target-host-name
```

In addition, `node.kubernetes.io/unschedulable:NoSchedule` toleration is added
automatically to DaemonSet Pods. The default scheduler ignores
`unschedulable` Nodes when scheduling DaemonSet Pods.

### Taints and Tolerations

Although Daemon Pods respect
[taints and tolerations](/docs/concepts/scheduling-eviction/taint-and-toleration/),
the following tolerations are added to DaemonSet Pods automatically according to
the related features.

| Toleration Key                           | Effect     | Version | Description |
| ---------------------------------------- | ---------- | ------- | ----------- |
| `node.kubernetes.io/not-ready`           | NoExecute  | 1.13+   | DaemonSet pods will not be evicted when there are node problems such as a network partition. |
| `node.kubernetes.io/unreachable`         | NoExecute  | 1.13+   | DaemonSet pods will not be evicted when there are node problems such as a network partition. |
| `node.kubernetes.io/disk-pressure`       | NoSchedule | 1.8+    | |
| `node.kubernetes.io/memory-pressure`     | NoSchedule | 1.8+    | |
| `node.kubernetes.io/unschedulable`       | NoSchedule | 1.12+   | DaemonSet pods tolerate unschedulable attributes by default scheduler. |
| `node.kubernetes.io/network-unavailable` | NoSchedule | 1.12+   | DaemonSet pods, who uses host network, tolerate network-unavailable attributes by default scheduler. |

## Communicating with Daemon Pods

Some possible patterns for communicating with Pods in a DaemonSet are:

- **Push**: Pods in the DaemonSet are configured to send updates to another service, such
  as a stats database.  They do not have clients.
- **NodeIP and Known Port**: Pods in the DaemonSet can use a `hostPort`, so that the pods are reachable via the node IPs.  Clients know the list of node IPs somehow, and know the port by convention.
- **DNS**: Create a [headless service](/docs/concepts/services-networking/service/#headless-services) with the same pod selector,
  and then discover DaemonSets using the `endpoints` resource or retrieve multiple A records from
  DNS.
- **Service**: Create a service with the same Pod selector, and use the service to reach a
  daemon on a random node. (No way to reach specific node.)

## Updating a DaemonSet

If node labels are changed, the DaemonSet will promptly add Pods to newly matching nodes and delete
Pods from newly not-matching nodes.

You can modify the Pods that a DaemonSet creates.  However, Pods do not allow all
fields to be updated.  Also, the DaemonSet controller will use the original template the next
time a node (even with the same name) is created.

You can delete a DaemonSet.  If you specify `--cascade=false` with `kubectl`, then the Pods
will be left on the nodes.  If you subsequently create a new DaemonSet with the same selector,
the new DaemonSet adopts the existing Pods. If any Pods need replacing the DaemonSet replaces
them according to its `updateStrategy`.

You can [perform a rolling update](/docs/tasks/manage-daemon/update-daemon-set/) on a DaemonSet.

## Alternatives to DaemonSet

### Init scripts

It is certainly possible to run daemon processes by directly starting them on a node (e.g. using
`init`, `upstartd`, or `systemd`).  This is perfectly fine.  However, there are several advantages to
running such processes via a DaemonSet:

- Ability to monitor and manage logs for daemons in the same way as applications.
- Same config language and tools (e.g. Pod templates, `kubectl`) for daemons and applications.
- Running daemons in containers with resource limits increases isolation between daemons from app
  containers.  However, this can also be accomplished by running the daemons in a container but not in a Pod
  (e.g. start directly via Docker).

### Bare Pods

It is possible to create Pods directly which specify a particular node to run on.  However,
a DaemonSet replaces Pods that are deleted or terminated for any reason, such as in the case of
node failure or disruptive node maintenance, such as a kernel upgrade. For this reason, you should
use a DaemonSet rather than creating individual Pods.

### Static Pods

It is possible to create Pods by writing a file to a certain directory watched by Kubelet.  These
are called [static pods](/docs/tasks/configure-pod-container/static-pod/).
Unlike DaemonSet, static Pods cannot be managed with kubectl
or other Kubernetes API clients.  Static Pods do not depend on the apiserver, making them useful
in cluster bootstrapping cases.  Also, static Pods may be deprecated in the future.

### Deployments

DaemonSets are similar to [Deployments](/docs/concepts/workloads/controllers/deployment/) in that
they both create Pods, and those Pods have processes which are not expected to terminate (e.g. web servers,
storage servers).

Use a Deployment for stateless services, like frontends, where scaling up and down the
number of replicas and rolling out updates are more important than controlling exactly which host
the Pod runs on.  Use a DaemonSet when it is important that a copy of a Pod always run on
all or certain hosts, and when it needs to start before other Pods.



````

## Item 5aaa718642

### Existing text (from `contribute/_index.md`)

```markdown
- [Join `#sig-docs` on the Kubernetes Slack instance](https://slack.k8s.io/). Make sure to
  introduce yourself!
- [Join the `kubernetes-sig-docs` mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs),
  where broader discussions take place and official decisions are recorded.
- Join the [weekly SIG Docs video meeting](https://github.com/kubernetes/community/tree/master/sig-docs). Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar](https://calendar.google.com/calendar/embed?src=cgnt364vd8s86hr2phapfjc6uk%40group.calendar.google.com&ctz=America/Los_Angeles). You'll need to download the [Zoom client](https://zoom.us/download) or dial in using a phone.
```

### New page

````markdown
---
title: Opening a pull request
content_type: concept
weight: 10
card:
  name: contribute
  weight: 40
---

<!-- overview -->

{{< note >}}
**Code developers**: If you are documenting a new feature for an
upcoming Kubernetes release, see
[Document a new feature](/docs/contribute/new-content/new-features/).
{{< /note >}}

To contribute new content pages or improve existing content pages, open a pull request (PR). Make sure you follow all the requirements in the [Before you begin](/docs/contribute/new-content/overview/#before-you-begin) section.

If your change is small, or you're unfamiliar with git, read [Changes using GitHub](#changes-using-github) to learn how to edit a page.

If your changes are large, read [Work from a local fork](#fork-the-repo) to learn how to make changes locally on your computer.



<!-- body -->

## Changes using GitHub

If you're less experienced with git workflows, here's an easier method of
opening a pull request.

1.  On the page where you see the issue, select the pencil icon at the top right.
    You can also scroll to the bottom of the page and select **Edit this page**.

2.  Make your changes in the GitHub markdown editor.

3.  Below the editor, fill in the **Propose file change**
    form. In the first field, give your commit message a title. In
    the second field, provide a description.

    {{< note >}}
    Do not use any [GitHub Keywords](https://help.github.com/en/github/managing-your-work-on-github/linking-a-pull-request-to-an-issue#linking-a-pull-request-to-an-issue-using-a-keyword) in your commit message. You can add those to the pull request
    description later.
    {{< /note >}}

4.  Select **Propose file change**.

5.  Select **Create pull request**.

6.  The **Open a pull request** screen appears. Fill in the form:

    - The **Subject** field of the pull request defaults to the commit summary.
    You can change it if needed.
    - The **Body** contains your extended commit message, if you have one,
    and some template text. Add the
    details the template text asks for, then delete the extra template text.
    - Leave the **Allow edits from maintainers** checkbox selected.

    {{< note >}}
    PR descriptions are a great way to help reviewers understand your change. For more information, see [Opening a PR](#open-a-pr).
    {{</ note >}}

7.  Select **Create pull request**.

### Addressing feedback in GitHub

Before merging a pull request, Kubernetes community members review and
approve it. The `k8s-ci-robot` suggests reviewers based on the nearest
owner mentioned in the pages. If you have someone specific in mind,
leave a comment with their GitHub username in it.

If a reviewer asks you to make changes:

1. Go to the **Files changed** tab.
2. Select the pencil (edit) icon on any files changed by the
pull request.
3. Make the changes requested.
4. Commit the changes.

If you are waiting on a reviewer, reach out once every 7 days. You can also post a message in the `#docs-help` Slack channel. Starting with Kubernetes v1.21, `#docs-help` replaces `#sig-docs` as the Slack channel for docs questions; `#sig-docs` is no longer used for this purpose.

When your review is complete, a reviewer merges your PR and your changes go live a few minutes later.

## Work from a local fork {#fork-the-repo}

If you're more experienced with git, or if your changes are larger than a few lines,
work from a local fork.

Make sure you have [git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git) installed on your computer. You can also use a git UI application.

### Fork the kubernetes/website repository

1. Navigate to the [`kubernetes/website`](https://github.com/kubernetes/website/) repository.
2. Select **Fork**.

### Create a local clone and set the upstream

3. In a terminal window, clone your fork and update the [Docsy Hugo theme](https://github.com/google/docsy#readme):

    ```bash
    git clone git@github.com/<github_username>/website
    cd website
    git submodule update --init --recursive --depth 1
    ```

4. Navigate to the new `website` directory. Set the `kubernetes/website` repository as the `upstream` remote:

      ```bash
      cd website

      git remote add upstream https://github.com/kubernetes/website.git
      ```

5. Confirm your `origin` and `upstream` repositories:

    ```bash
    git remote -v
    ```

    Output is similar to:

    ```bash
    origin	git@github.com:<github_username>/website.git (fetch)
    origin	git@github.com:<github_username>/website.git (push)
    upstream	https://github.com/kubernetes/website (fetch)
    upstream	https://github.com/kubernetes/website (push)
    ```

6. Fetch commits from your fork's `origin/master` and `kubernetes/website`'s `upstream/master`:

    ```bash
    git fetch origin
    git fetch upstream
    ```

    This makes sure your local repository is up to date before you start making changes.

    {{< note >}}
    This workflow is different than the [Kubernetes Community GitHub Workflow](https://github.com/kubernetes/community/blob/master/contributors/guide/github-workflow.md). You do not need to merge your local copy of `master` with `upstream/master` before pushing updates to your fork.
    {{< /note >}}

### Create a branch

1. Decide which branch base to your work on:

  - For improvements to existing content, use `upstream/master`.
  - For new content about existing features, use `upstream/master`.
  - For localized content, use the localization's conventions. For more information, see [localizing Kubernetes documentation](/docs/contribute/localization/).
  - For new features in an upcoming Kubernetes release, use the feature branch. For more information, see [documenting for a release](/docs/contribute/new-content/new-features/).
  - For long-running efforts that multiple SIG Docs contributors collaborate on,
    like content reorganization, use a specific feature branch created for that
    effort.

    If you need help choosing a branch, ask in the `#docs-help` Slack channel.

2. Create a new branch based on the branch identified in step 1. This example assumes the base branch is `upstream/master`:

    ```bash
    git checkout -b <my_new_branch> upstream/master
    ```

3.  Make your changes using a text editor.

At any time, use the `git status` command to see what files you've changed.

### Commit your changes

When you are ready to submit a pull request, commit your changes.

1. In your local repository, check which files you need to commit:

    ```bash
    git status
    ```

    Output is similar to:

    ```bash
    On branch <my_new_branch>
    Your branch is up to date with 'origin/<my_new_branch>'.

    Changes not staged for commit:
    (use "git add <file>..." to update what will be committed)
    (use "git checkout -- <file>..." to discard changes in working directory)

    modified:   content/en/docs/contribute/new-content/contributing-content.md

    no changes added to commit (use "git add" and/or "git commit -a")
    ```

2. Add the files listed under **Changes not staged for commit** to the commit:

    ```bash
    git add <your_file_name>
    ```

    Repeat this for each file.

3.  After adding all the files, create a commit:

    ```bash
    git commit -m "Your commit message"
    ```

    {{< note >}}
    Do not use any [GitHub Keywords](https://help.github.com/en/github/managing-your-work-on-github/linking-a-pull-request-to-an-issue#linking-a-pull-request-to-an-issue-using-a-keyword) in your commit message. You can add those to the pull request
    description later.
    {{< /note >}}

4. Push your local branch and its new commit to your remote fork:

    ```bash
    git push origin <my_new_branch>
    ```

### Preview your changes locally {#preview-locally}

It's a good idea to preview your changes locally before pushing them or opening a pull request. A preview lets you catch build errors or markdown formatting problems.

You can either build the website's container image or run Hugo locally. Building the container image is slower but displays [Hugo shortcodes](/docs/contribute/style/hugo-shortcodes/), which can be useful for debugging.

{{< tabs name="tab_with_hugo" >}}
{{% tab name="Hugo in a container" %}}

{{< note >}}
The commands below use Docker as default container engine. Set the `CONTAINER_ENGINE` environment variable to override this behaviour.
{{< /note >}}

1.  Build the image locally:

      ```bash
      # Use docker (default)
      make container-image

      ### OR ###

      # Use podman
      CONTAINER_ENGINE=podman make container-image
      ```

2. After building the `kubernetes-hugo` image locally, build and serve the site:

      ```bash
      # Use docker (default)
      make container-serve

      ### OR ###

      # Use podman
      CONTAINER_ENGINE=podman make container-serve
      ```

3.  In a web browser, navigate to `https://localhost:1313`. Hugo watches the
    changes and rebuilds the site as needed.

4.  To stop the local Hugo instance, go back to the terminal and type `Ctrl+C`,
    or close the terminal window.

{{% /tab %}}
{{% tab name="Hugo on the command line" %}}

Alternately, install and use the `hugo` command on your computer:

1.  Install the [Hugo](https://gohugo.io/getting-started/installing/) version specified in [`website/netlify.toml`](https://raw.githubusercontent.com/kubernetes/website/master/netlify.toml).

2.  If you have not updated your website repository, the `website/themes/docsy` directory is empty.
    The site cannot build without a local copy of the theme. To update the website theme, run:

    ```bash
    git submodule update --init --recursive --depth 1
    ```

3.  In a terminal, go to your Kubernetes website repository and start the Hugo server:

      ```bash
      cd <path_to_your_repo>/website
      hugo server --buildFuture
      ```

4.  In a web browser, navigate to `https://localhost:1313`. Hugo watches the
    changes and rebuilds the site as needed.

5.  To stop the local Hugo instance, go back to the terminal and type `Ctrl+C`,
    or close the terminal window.

{{% /tab %}}
{{< /tabs >}}

### Open a pull request from your fork to kubernetes/website {#open-a-pr}

1. In a web browser, go to the [`kubernetes/website`](https://github.com/kubernetes/website/) repository.
2. Select **New Pull Request**.
3. Select **compare across forks**.
4. From the **head repository** drop-down menu, select your fork.
5. From the **compare** drop-down menu, select your branch.
6. Select **Create Pull Request**.
7. Add a description for your pull request:
    - **Title** (50 characters or less): Summarize the intent of the change.
    - **Description**: Describe the change in more detail.
      - If there is a related GitHub issue, include `Fixes #12345` or `Closes #12345` in the description. GitHub's automation closes the mentioned issue after merging the PR if used. If there are other related PRs, link those as well.
      - If you want advice on something specific, include any questions you'd like reviewers to think about in your description.

8. Select the **Create pull request** button.

  Congratulations! Your pull request is available in [Pull requests](https://github.com/kubernetes/website/pulls).


After opening a PR, GitHub runs automated tests and tries to deploy a preview using [Netlify](https://www.netlify.com/).

  - If the Netlify build fails, select **Details** for more information.
  - If the Netlify build succeeds, select **Details** opens a staged version of the Kubernetes website with your changes applied. This is how reviewers check your changes.

GitHub also automatically assigns labels to a PR, to help reviewers. You can add them too, if needed. For more information, see [Adding and removing issue labels](/docs/contribute/review/for-approvers/#adding-and-removing-issue-labels).

### Addressing feedback locally

1. After making your changes, amend your previous commit:

    ```bash
    git commit -a --amend
    ```

    - `-a`: commits all changes
    - `--amend`: amends the previous commit, rather than creating a new one

2. Update your commit message if needed.

3. Use `git push origin <my_new_branch>` to push your changes and re-run the Netlify tests.

    {{< note >}}
      If you use `git commit -m` instead of amending, you must [squash your commits](#squashing-commits) before merging.
    {{< /note >}}

#### Changes from reviewers

Sometimes reviewers commit to your pull request. Before making any other changes, fetch those commits.

1. Fetch commits from your remote fork and rebase your working branch:

    ```bash
    git fetch origin
    git rebase origin/<your-branch-name>
    ```

2. After rebasing, force-push new changes to your fork:

    ```bash
    git push --force-with-lease origin <your-branch-name>
    ```

#### Merge conflicts and rebasing

{{< note >}}
For more information, see [Git Branching - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#_basic_merge_conflicts), [Advanced Merging](https://git-scm.com/book/en/v2/Git-Tools-Advanced-Merging), or ask in the `#docs-help` Slack channel for help.
{{< /note >}}

If another contributor commits changes to the same file in another PR, it can create a merge conflict. You must resolve all merge conflicts in your PR.

1. Update your fork and rebase your local branch:

    ```bash
    git fetch origin
    git rebase origin/<your-branch-name>
    ```

    Then force-push the changes to your fork:

    ```bash
    git push --force-with-lease origin <your-branch-name>
    ```

2. Fetch changes from `kubernetes/website`'s `upstream/master` and rebase your branch:

    ```bash
    git fetch upstream
    git rebase upstream/master
    ```

3. Inspect the results of the rebase:

    ```bash
    git status
    ```

  This results in a number of files marked as conflicted.

4. Open each conflicted file and look for the conflict markers: `>>>`, `<<<`, and `===`. Resolve the conflict and delete the conflict marker.

    {{< note >}}
    For more information, see [How conflicts are presented](https://git-scm.com/docs/git-merge#_how_conflicts_are_presented).
    {{< /note >}}

5. Add the files to the changeset:

    ```bash
    git add <filename>
    ```
6.  Continue the rebase:

    ```bash
    git rebase --continue
    ```

7.  Repeat steps 2 to 5 as needed.

    After applying all commits, the `git status` command shows that the rebase is complete.

8. Force-push the branch to your fork:

    ```bash
    git push --force-with-lease origin <your-branch-name>
    ```

    The pull request no longer shows any conflicts.


### Squashing commits

{{< note >}}
For more information, see [Git Tools - Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History), or ask in the `#docs-help` Slack channel for help.
{{< /note >}}

If your PR has multiple commits, you must squash them into a single commit before merging your PR. You can check the number of commits on your PR's **Commits** tab or by running the `git log` command locally.

{{< note >}}
This topic assumes `vim` as the command line text editor.
{{< /note >}}

1. Start an interactive rebase:

    ```bash
    git rebase -i HEAD~<number_of_commits_in_branch>
    ```

    Squashing commits is a form of rebasing. The `-i` switch tells git you want to rebase interactively. `HEAD~<number_of_commits_in_branch` indicates how many commits to look at for the rebase.

    Output is similar to:

    ```bash
    pick d875112ca Original commit
    pick 4fa167b80 Address feedback 1
    pick 7d54e15ee Address feedback 2

    # Rebase 3d18sf680..7d54e15ee onto 3d183f680 (3 commands)

    ...

    # These lines can be re-ordered; they are executed from top to bottom.
    ```

    The first section of the output lists the commits in the rebase. The second section lists the options for each commit. Changing the word `pick` changes the status of the commit once the rebase is complete.

    For the purposes of rebasing, focus on `squash` and `pick`.

    {{< note >}}
    For more information, see [Interactive Mode](https://git-scm.com/docs/git-rebase#_interactive_mode).
    {{< /note >}}

2. Start editing the file.

    Change the original text:

    ```bash
    pick d875112ca Original commit
    pick 4fa167b80 Address feedback 1
    pick 7d54e15ee Address feedback 2
    ```

    To:

    ```bash
    pick d875112ca Original commit
    squash 4fa167b80 Address feedback 1
    squash 7d54e15ee Address feedback 2
    ```

    This squashes commits `4fa167b80 Address feedback 1` and `7d54e15ee Address feedback 2` into `d875112ca Original commit`, leaving only `d875112ca Original commit` as a part of the timeline.

3. Save and exit your file.

4. Push your squashed commit:

    ```bash
    git push --force-with-lease origin <branch_name>
    ```

## Contribute to other repos

The [Kubernetes project](https://github.com/kubernetes) contains 50+ repositories. Many of these repositories contain documentation: user-facing help text, error messages, API references or code comments.

If you see text you'd like to improve, use GitHub to search all repositories in the Kubernetes organization.
This can help you figure out where to submit your issue or PR.

Each repository has its own processes and procedures. Before you file an
issue or submit a PR, read that repository's `README.md`, `CONTRIBUTING.md`, and
`code-of-conduct.md`, if they exist.

Most repositories use issue and PR templates. Have a look through some open
issues and PRs to get a feel for that team's processes. Make sure to fill out
the templates with as much detail as possible when you file issues or PRs.



## {{% heading "whatsnext" %}}


- Read [Reviewing](/docs/contribute/review/reviewing-prs) to learn more about the review process.



````

## Item 484f3464e6

### Existing text (from `concepts/services-networking/dns-pod-service.md`)

```markdown
For example, if a pod in the `default` namespace has the IP address 172.17.0.3,
and the domain name for your cluster is `cluster.local`, then the Pod has a DNS name:
```

### New page

````markdown
---
title: Cluster DNS Names and Search Domains
content_type: concept
weight: 95
---

<!-- overview -->

Workloads in a cluster find each other through DNS names. This page explains how those
names are built, where the cluster domain suffix comes from, and how the resolver
configuration inside a Pod makes short names work.

<!-- body -->

## Anatomy of a cluster DNS name

A Service in the namespace `my-ns` called `my-svc` gets a fully qualified name made of
four parts:

```
my-svc.my-ns.svc.cluster.local
```

* `my-svc` is the Service name.
* `my-ns` is the namespace.
* `svc` marks the name as a Service record.
* `cluster.local` is the cluster domain, which by default is `cluster.local`.

Pods get records of a similar shape, with `pod` in place of `svc`.

## Where the cluster domain is configured

The cluster domain is not stored in an API object. It is configured in two places that
have to agree with each other:

* The DNS add-on (CoreDNS), through the zone named in its Corefile, for example the
  `kubernetes` plugin block.
* The kubelet, through the `--cluster-domain` flag or the `clusterDomain` field of the
  kubelet configuration file.

The kubelet uses its value to write the DNS search path into each Pod. If the two values
disagree, short names resolve incorrectly or not at all.

A kubelet configuration file fragment looks like this:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
clusterDomain: cluster.local
clusterDNS:
- 10.96.0.10
```

## Reading the resolver configuration in a Pod

You can see what the kubelet wrote by reading `/etc/resolv.conf` from inside a Pod:

```shell
kubectl exec -it dns-example -- cat /etc/resolv.conf
```
```
search my-ns.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5
```

The `search` line lists the suffixes that the resolver appends to a name that is not fully
qualified. This is why a Pod in `my-ns` can reach `my-svc` by that short name, and can
reach a Service in another namespace with `other-svc.other-ns`.

## The ndots option

The `ndots:5` option tells the resolver that any name with fewer than five dots is first
tried with each search suffix before it is tried as an absolute name. This is convenient
for short names, but it means that a lookup for an external name such as
`example.org` may produce several failed queries before the correct one.

Two ways to reduce this extra traffic:

* End the name with a trailing dot (`example.org.`), which marks it as fully qualified.
* Lower the value in the Pod through `dnsConfig`:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: dns-example
spec:
  containers:
  - name: app
    image: busybox:1.28
    command: ["sleep", "3600"]
  dnsConfig:
    options:
    - name: ndots
      value: "2"
```

## Troubleshooting checklist

1. Run `nslookup kubernetes.default` from a Pod. If the short name fails but the fully
   qualified name works, check the search line in `/etc/resolv.conf`.
2. Compare the kubelet `clusterDomain` with the zone served by CoreDNS.
3. Check that the CoreDNS Pods are running and that the DNS Service has endpoints.

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/)
* Learn how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/)

````

## Item b1922001fc

### Existing text (from `concepts/cluster-administration/kubelet-garbage-collection.md`)

```markdown
| Existing Flag | New Flag | Rationale |
| ------------- | -------- | --------- |
| `--image-gc-high-threshold` | `--eviction-hard` or `--eviction-soft` | existing eviction signals can trigger image garbage collection |
| `--image-gc-low-threshold` | `--eviction-minimum-reclaim` | eviction reclaims achieve the same behavior |
| `--maximum-dead-containers` | | deprecated once old logs are stored outside of container's context |
| `--maximum-dead-containers-per-container` | | deprecated once old logs are stored outside of container's context |
| `--minimum-container-ttl-duration` | | deprecated once old logs are stored outside of container's context |
| `--low-diskspace-threshold-mb` | `--eviction-hard` or `eviction-soft` | eviction generalizes disk thresholds to other resources |
| `--outofdisk-transition-frequency` | `--eviction-pressure-transition-period` | eviction generalizes disk pressure transition to other resources |
```

### New page

````markdown
---
title: Tuning Image Garbage Collection Thresholds
content_type: concept
weight: 71
---

<!-- overview -->

The kubelet removes unused container images to keep node disks from filling up. This page
describes how the image thresholds interact with disk usage, how to size them for different node
types, and how to observe what garbage collection does on a node.

<!-- body -->

## How the thresholds work

The kubelet checks the usage of the filesystem that holds images at regular intervals. Two
flags define the behavior:

* `--image-gc-high-threshold` is the disk usage percentage that starts image garbage collection.
* `--image-gc-low-threshold` is the usage percentage that the kubelet tries to reach before it stops.

When usage goes above the high threshold, the kubelet deletes unused images, starting with the
least recently used ones, until usage falls below the low threshold. Images that are used by a
running container are never removed.

The high threshold must be greater than the low threshold, or the kubelet refuses to start.

## Relationship to eviction

The image threshold flags belong to the older garbage collection mechanism. The kubelet
eviction manager covers a related need: `--image-gc-high-threshold` is related to
`--eviction-hard` or `--eviction-soft`, which let existing eviction signals trigger image garbage
collection. In practice, a node that uses eviction thresholds on `imagefs.available` has two
mechanisms watching the same filesystem, so it is worth understanding which one acts first.

As a rule of thumb, set the garbage collection high threshold lower than the point at which an
eviction signal fires. Then image cleanup takes place before the kubelet needs to evict Pods.

## Choosing values

The defaults suit many nodes, but the right numbers depend on how images are used.

| Node type | Suggestion |
|-----------|------------|
| Small disks, many different images | Lower both thresholds, for example 70 and 60 percent |
| Large disks, few stable images | Keep defaults, or raise the high threshold |
| Build or CI nodes with frequent pulls | Lower thresholds and a wide gap between them |
| Nodes with a separate image filesystem | Tune against the image filesystem, not the root disk |

A small gap between the thresholds makes the kubelet clean up often, in short rounds.
A wide gap makes cleanup less frequent, but each round removes more images and re-pulling them
later takes longer.

## Example configuration

The same settings can be placed in the kubelet configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
imageGCHighThresholdPercent: 80
imageGCLowThresholdPercent: 70
```

Restart the kubelet after you change the file.

## Observing garbage collection

The kubelet reports image cleanup in its log. Search for the relevant messages:

```shell
sudo journalctl -u kubelet | grep -i "image garbage collection"
```

You can also look at the kubelet metrics endpoint for the filesystem figures, and compare them
with the thresholds you have set. To see the images present on a node, use the container runtime tooling:

```shell
sudo crictl images
sudo crictl imagefsinfo
```

## Caveats

* Percentages refer to the filesystem as a whole. Other data on the same disk, such as logs,
  also counts towards usage, so image cleanup may not free enough space on its own.
* If every image is in use, there is nothing to delete, and the kubelet reports a failure to free space.
* A pre-pulled image that no Pod uses yet is a candidate for removal. If you pre-pull images
  for fast startup, keep the thresholds high enough that they are not removed.
* Images are removed per node. Other nodes keep their copies, so a Pod scheduled elsewhere may still start fast.

## {{% heading "whatsnext" %}}

See [Configuring Out Of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/) for more details.

````

## Item 9b6eac8eb1

### Existing text (from `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`)

```markdown
By default, tokens expire after 24 hours. If you are joining a node to the cluster after the current token has expired,
you can create a new token by running the following command on the control-plane node:
```

### New page

````markdown
---
title: Managing Join Tokens in Long-Lived Clusters
content_type: concept
weight: 45
---

<!-- overview -->

Nodes join a kubeadm cluster by presenting a bootstrap token. This page describes how
to inspect, create and remove these tokens, and how to handle them safely when you add
nodes over a long period of time. It supplements the instructions in
[Creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).

<!-- body -->

## How tokens are stored

A bootstrap token is stored as a Secret of type `bootstrap.kubernetes.io/token` in the
`kube-system` namespace. The name of the Secret is `bootstrap-token-<token-id>`, where the
token ID is the first, public part of the token. The second part of the token is the
secret that a joining node has to know.

Because tokens are ordinary Secrets, you can look at them with `kubectl`:

```shell
kubectl get secrets --namespace kube-system --field-selector type=bootstrap.kubernetes.io/token
```

The Secret also records the expiry time, the description, and the purposes for which
the token may be used. A controller in the control plane removes the Secret after
the token expires.

## Listing tokens

The `kubeadm` tool offers a friendlier view of the same data:

```shell
kubeadm token list
```

The output shows the token ID, the time left before it expires, the usages and the
description. Run this command on a control-plane node before you add machines, so that
you know whether a usable token already exists.

By default, tokens expire after 24 hours, which is usually enough for the initial set of
worker nodes. For clusters that grow slowly, the practices below are useful.

## Creating tokens with a purpose

You can attach a description to a token so that other administrators know why it exists:

```shell
kubeadm token create --description "workers for the batch pool" --print-join-command
```

The `--print-join-command` flag prints the complete `kubeadm join` command, including the
token and the hash of the CA public key. Copy this command to the machine that should join.

The `--usages` flag controls what the token can be used for. The default usages are
`signing` and `authentication`, and in most cases you should leave them as they are.

## Tokens that do not expire

If you pass `--ttl 0` when you create a token, it never expires:

```shell
kubeadm token create --ttl 0
```

{{< caution >}}
A token that never expires is a standing credential. Anyone who obtains it, together with
the CA hash, can join a machine to your cluster until you delete the token. Use
tokens without expiry only in isolated test environments, and prefer short-lived tokens
in production.
{{< /caution >}}

## Removing tokens

Delete a token as soon as you no longer need it. This is the safest way to limit the
window in which a leaked token can be abused:

```shell
kubeadm token delete <token-id>
```

You can pass either the complete token or only its ID. After deletion, any node that
tries to join with this token is rejected.

## A pattern for automated node provisioning

If an autoscaler or a provisioning tool adds nodes without your involvement, avoid
storing one token for a long time. A safer pattern is:

1. Let the provisioning tool ask a trusted service for a token when a node is created.
1. The service runs `kubeadm token create` with a short lifetime and returns the join
   command.
1. The node joins the cluster, and the token expires or is deleted afterwards.

This way, no token that appears in a machine image or in a configuration repository can
be reused later.

## Verifying the CA hash

The token only authenticates the joining node to the cluster. To let the node check the
identity of the control plane, supply the CA public key hash with
`--discovery-token-ca-cert-hash`. You can compute it on the control-plane node:

```shell
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | \
  openssl dgst -sha256 -hex | sed 's/^.* //'
```

Skipping this check makes the join vulnerable to impersonation of the control plane, so
avoid `--discovery-token-unsafe-skip-ca-verification` outside of experiments.

## {{% heading "whatsnext" %}}

* Read [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/).
* Learn about [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
* Read about [implementation details of kubeadm](/docs/reference/setup-tools/kubeadm/implementation-details/).

````

## Item f4352c0838

### Existing text (from `concepts/configuration/pod-priority-preemption.md`)

```markdown
Note:
Kubernetes already ships with two PriorityClasses:
`system-cluster-critical` and `system-node-critical`.
These are common classes and are used to [ensure that critical components are always scheduled first](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/).
```

### New page

````markdown
---
title: Running System Components with Reserved Priority
content_type: task
weight: 72
---

<!-- overview -->

Components that keep a cluster running, such as DNS, the network plugin and monitoring
agents, should not be crowded out by ordinary applications. This page shows how to
give these components a priority that protects them, and how to check the result.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to edit workloads in the `kube-system` namespace.

<!-- steps -->

## Priority classes for system components

Kubernetes ships with two built-in PriorityClass objects for components that the
cluster depends on: `system-core-critical` and `system-infra-critical`. Their
values are far higher than any class an application team normally defines, so a Pod that
uses one of them is scheduled ahead of regular workloads and is the last to be evicted
when a node is short of resources.

Use `system-infra-critical` for the highest-priority components, and
`system-core-critical` for add-ons that are important but can yield to the highest class.

List the classes in your cluster to confirm them:

```shell
kubectl get priorityclasses
```

## Assign a class to an add-on

Set `priorityClassName` in the Pod template of the add-on. This example shows a
DaemonSet for a node-level agent:

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: node-agent
  namespace: kube-system
spec:
  selector:
    matchLabels:
      app: node-agent
  template:
    metadata:
      labels:
        app: node-agent
    spec:
      priorityClassName: system-infra-critical
      containers:
      - name: agent
        image: example.com/node-agent:2.3
        resources:
          requests:
            cpu: 50m
            memory: 64Mi
```

For a Deployment, set the same field in `.spec.template.spec`.

## Check that the class is applied

After you apply the manifest, read the priority from a running Pod:

```shell
kubectl get pod -n kube-system -l app=node-agent \
  -o custom-columns=NAME:.metadata.name,CLASS:.spec.priorityClassName,PRIORITY:.spec.priority
```

The `PRIORITY` column shows the integer that the admission controller resolved from the
class. If the column is empty or zero, the Pod was created without a class, or the
Priority admission plugin is turned off in the API server.

## Namespace restrictions

The reserved classes are intended for the `kube-system` namespace. In other namespaces
you can limit their use with a ResourceQuota that selects on the class:

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: no-reserved-priority
  namespace: team-apps
spec:
  hard:
    pods: "0"
  scopeSelector:
    matchExpressions:
    - operator: In
      scopeName: PriorityClass
      values:
      - system-core-critical
      - system-infra-critical
```

This quota allows zero Pods of the listed classes in `team-apps`.

## How priority affects resource pressure

A high priority does not guarantee that a Pod always runs. It changes the order in which
the scheduler places Pods and the order in which Pods are chosen as victims of
preemption. It also affects the order of eviction on a node under memory pressure,
together with the quality-of-service class of the Pod.

To make an add-on robust, combine the priority with other settings:

- set resource requests, so that the Pod fits where the scheduler places it
- define a PodDisruptionBudget, if the add-on runs several replicas
- use a toleration for the taints that block ordinary Pods on unhealthy nodes
- keep the container images small and local, so that restarts are fast

## Troubleshooting

If a high-priority add-on stays `Pending`, describe the Pod and read the events:

```shell
kubectl describe pod <pod-name> -n kube-system
```

Typical causes are insufficient resources even after preemption, a node selector that
matches no node, and a taint without a matching toleration. Preemption itself leaves
an event on the victim Pods, which you can list by reason:

```shell
kubectl get events --all-namespaces --field-selector reason=Preempted
```

## {{% heading "whatsnext" %}}

* Read about [Pod priority and preemption](/docs/concepts/configuration/pod-priority-preemption/).
* Learn about [resource quotas](/docs/concepts/policy/resource-quotas/).
* Read about [Guaranteed Scheduling For Critical Add-On Pods](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/).

````

## Item 8cbe5a95ce

### Existing text (from `concepts/configuration/secret.md`)

```markdown
This feature is controlled by the `ImmutableEphemeralVolumes` [feature
gate](/docs/reference/command-line-tools-reference/feature-gates/),
which is enabled by default since v1.19. You can create an immutable
Secret by setting the `immutable` field to `true`. For example,
```

### New page

````markdown
---
title: ConfigMaps
content_type: concept
weight: 20
---

<!-- overview -->

{{< glossary_definition term_id="configmap" prepend="A ConfigMap is" length="all" >}}

{{< caution >}}
ConfigMap does not provide secrecy or encryption.
If the data you want to store are confidential, use a
{{< glossary_tooltip text="Secret" term_id="secret" >}} rather than a ConfigMap,
or use additional (third party) tools to keep your data private.
{{< /caution >}}


<!-- body -->
## Motivation

Use a ConfigMap for setting configuration data separately from application code.

For example, imagine that you are developing an application that you can run on your
own computer (for development) and in the cloud (to handle real traffic).
You write the code to look in an environment variable named `DATABASE_HOST`.
Locally, you set that variable to `localhost`. In the cloud, you set it to
refer to a Kubernetes {{< glossary_tooltip text="Service" term_id="service" >}}
that exposes the database component to your cluster.
This lets you fetch a container image running in the cloud and
debug the exact same code locally if needed.

A ConfigMap is not designed to hold large chunks of data. The data stored in a
ConfigMap cannot exceed 1 MiB. If you need to store settings that are
larger than this limit, you may want to consider mounting a volume or use a
separate database or file service.

## ConfigMap object

A ConfigMap is an API [object](/docs/concepts/overview/working-with-objects/kubernetes-objects/)
that lets you store configuration for other objects to use. Unlike most
Kubernetes objects that have a `spec`, a ConfigMap has `data` and `binaryData`
fields. These fields accept key-value pairs as their values.  Both the `data`
field and the `binaryData` are optional. The `data` field is designed to
contain UTF-8 byte sequences while the `binaryData` field is designed to
contain binary data.

The name of a ConfigMap must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

Each key under the `data` or the `binaryData` field must consist of
alphanumeric characters, `-`, `_` or `.`. The keys stored in `data` must not
overlap with the keys in the `binaryData` field.

Starting from v1.21, you can add an `immutable` field to a ConfigMap
definition to create an [immutable ConfigMap](#configmap-immutable). Immutable
ConfigMaps became available in Kubernetes v1.21; earlier releases do not support the field.

## ConfigMaps and Pods

You can write a Pod `spec` that refers to a ConfigMap and configures the container(s)
in that Pod based on the data in the ConfigMap. The Pod and the ConfigMap must be in
the same {{< glossary_tooltip text="namespace" term_id="namespace" >}}.

Here's an example ConfigMap that has some keys with single values,
and other keys where the value looks like a fragment of a configuration
format.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-demo
data:
  # property-like keys; each key maps to a simple value
  player_initial_lives: "3"
  ui_properties_file_name: "user-interface.properties"

  # file-like keys
  game.properties: |
    enemy.types=aliens,monsters
    player.maximum-lives=5
  user-interface.properties: |
    color.good=purple
    color.bad=yellow
    allow.textmode=true
```

There are four different ways that you can use a ConfigMap to configure
a container inside a Pod:

1. Inside a container command and args
1. Environment variables for a container
1. Add a file in read-only volume, for the application to read
1. Write code to run inside the Pod that uses the Kubernetes API to read a ConfigMap

These different methods lend themselves to different ways of modeling
the data being consumed.
For the first three methods, the
{{< glossary_tooltip text="kubelet" term_id="kubelet" >}} uses the data from
the ConfigMap when it launches container(s) for a Pod.

The fourth method means you have to write code to read the ConfigMap and its data.
However, because you're using the Kubernetes API directly, your application can
subscribe to get updates whenever the ConfigMap changes, and react
when that happens. By accessing the Kubernetes API directly, this
technique also lets you access a ConfigMap in a different namespace.

Here's an example Pod that uses values from `game-demo` to configure a Pod:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: configmap-demo-pod
spec:
  containers:
    - name: demo
      image: alpine
      command: ["sleep", "3600"]
      env:
        # Define the environment variable
        - name: PLAYER_INITIAL_LIVES # Notice that the case is different here
                                     # from the key name in the ConfigMap.
          valueFrom:
            configMapKeyRef:
              name: game-demo           # The ConfigMap this value comes from.
              key: player_initial_lives # The key to fetch.
        - name: UI_PROPERTIES_FILE_NAME
          valueFrom:
            configMapKeyRef:
              name: game-demo
              key: ui_properties_file_name
      volumeMounts:
      - name: config
        mountPath: "/config"
        readOnly: true
  volumes:
    # You set volumes at the Pod level, then mount them into containers inside that Pod
    - name: config
      configMap:
        # Provide the name of the ConfigMap you want to mount.
        name: game-demo
        # An array of keys from the ConfigMap to create as files
        items:
        - key: "game.properties"
          path: "game.properties"
        - key: "user-interface.properties"
          path: "user-interface.properties"
```

A ConfigMap doesn't differentiate between single line property values and
multi-line file-like values.
What matters is how Pods and other objects consume those values.

For this example, defining a volume and mounting it inside the `demo`
container as `/config` creates two files,
`/config/game.properties` and `/config/user-interface.properties`,
even though there are four keys in the ConfigMap. This is because the Pod
definition specifies an `items` array in the `volumes` section.
If you omit the `items` array entirely, every key  in the ConfigMap becomes
a file with the same name as the key, and you get 4 files.

## Using ConfigMaps

ConfigMaps can be mounted as data volumes. ConfigMaps can also be used by other
parts of the system, without being directly exposed to the Pod. For example,
ConfigMaps can hold data that other parts of the system should use for configuration.

The most common way to use ConfigMaps is to configure settings for
containers running in a Pod in the same namespace. You can also use a
ConfigMap separately.

For example, you
might encounter {{< glossary_tooltip text="addons" term_id="addons" >}}
or {{< glossary_tooltip text="operators" term_id="operator-pattern" >}} that
adjust their behavior based on a ConfigMap.

### Using ConfigMaps as files from a Pod

To consume a ConfigMap in a volume in a Pod:

1. Create a ConfigMap or use an existing one. Multiple Pods can reference the
   same ConfigMap.
1. Modify your Pod definition to add a volume under `.spec.volumes[]`. Name
   the volume anything, and have a `.spec.volumes[].configMap.name` field set
   to reference your ConfigMap object.
1. Add a `.spec.containers[].volumeMounts[]` to each container that needs the
   ConfigMap. Specify `.spec.containers[].volumeMounts[].readOnly = true` and
   `.spec.containers[].volumeMounts[].mountPath` to an unused directory name
   where you would like the ConfigMap to appear.
1. Modify your image or command line so that the program looks for files in
   that directory. Each key in the ConfigMap `data` map becomes the filename
   under `mountPath`.

This is an example of a Pod that mounts a ConfigMap in a volume:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mypod
spec:
  containers:
  - name: mypod
    image: redis
    volumeMounts:
    - name: foo
      mountPath: "/etc/foo"
      readOnly: true
  volumes:
  - name: foo
    configMap:
      name: myconfigmap
```

Each ConfigMap you want to use needs to be referred to in `.spec.volumes`.

If there are multiple containers in the Pod, then each container needs its
own `volumeMounts` block, but only one `.spec.volumes` is needed per ConfigMap.

#### Mounted ConfigMaps are updated automatically

When a ConfigMap currently consumed in a volume is updated, projected keys are eventually updated as well.
The kubelet checks whether the mounted ConfigMap is fresh on every periodic sync.
However, the kubelet uses its local cache for getting the current value of the ConfigMap.
The type of the cache is configurable using the `ConfigMapAndSecretChangeDetectionStrategy` field in
the [KubeletConfiguration struct](https://github.com/kubernetes/kubernetes/blob/{{< param "docsbranch" >}}/staging/src/k8s.io/kubelet/config/v1beta1/types.go).
A ConfigMap can be either propagated by watch (default), ttl-based, or simply redirecting
all requests directly to the API server.
As a result, the total delay from the moment when the ConfigMap is updated to the moment
when new keys are projected to the Pod can be as long as the kubelet sync period + cache
propagation delay, where the cache propagation delay depends on the chosen cache type
(it equals to watch propagation delay, ttl of cache, or zero correspondingly).

ConfigMaps consumed as environment variables are not updated automatically and require a pod restart. 
## Immutable ConfigMaps {#configmap-immutable}

{{< feature-state for_k8s_version="v1.21" state="beta" >}}

The Kubernetes beta feature _Immutable Secrets and ConfigMaps_ provides an option to set
individual Secrets and ConfigMaps as immutable. For clusters that extensively use ConfigMaps
(at least tens of thousands of unique ConfigMap to Pod mounts), preventing changes to their
data has the following advantages:

- protects you from accidental (or unwanted) updates that could cause applications outages
- improves performance of your cluster by significantly reducing load on kube-apiserver, by
  closing watches for ConfigMaps marked as immutable.

This feature is controlled by the `ImmutableEphemeralVolumes`
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/).
You can create an immutable ConfigMap by setting the `immutable` field to `true`.
For example:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  ...
data:
  ...
immutable: true
```

Once a ConfigMap is marked as immutable, it is _not_ possible to revert this change
nor to mutate the contents of the `data` or the `binaryData` field. You can
only delete and recreate the ConfigMap. Because existing Pods maintain a mount point
to the deleted ConfigMap, it is recommended to recreate these pods.

## {{% heading "whatsnext" %}}

* Read about [Secrets](/docs/concepts/configuration/secret/).
* Read [Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/).
* Read [The Twelve-Factor App](https://12factor.net/) to understand the motivation for
  separating code from configuration.



````

## Item 0de3d566ae

### Existing text (from `tasks/configure-pod-container/configure-pod-configmap.md`)

```markdown
You can use ConfigMap-defined environment variables in the `command` and `args` of a container using the `$(VAR_NAME)` Kubernetes substitution syntax.
```

### New page

````markdown
---
reviewers:
- bryk
- mikedanese
- rf232
title: Web UI (Dashboard)
content_type: concept
weight: 10
card:
  name: tasks
  weight: 30
  title: Use the Web UI Dashboard
---

<!-- overview -->

Dashboard is a web-based Kubernetes user interface.
You can use Dashboard to deploy containerized applications to a Kubernetes cluster,
troubleshoot your containerized application, and manage the cluster resources.
You can use Dashboard to get an overview of applications running on your cluster,
as well as for creating or modifying individual Kubernetes resources
(such as Deployments, Jobs, DaemonSets, etc).
For example, you can scale a Deployment, initiate a rolling update, restart a pod
or deploy new applications using a deploy wizard.

Dashboard also provides information on the state of Kubernetes resources in your cluster and on any errors that may have occurred.

![Kubernetes Dashboard UI](/images/docs/ui-dashboard.png)

<!-- body -->

## Deploying the Dashboard UI

The Dashboard UI is not deployed by default. To deploy it, run the following command:

```
kubectl apply -f https://raw.githubusercontent.com/kubernetes/dashboard/v2.0.0/aio/deploy/recommended.yaml
```

## Accessing the Dashboard UI

To protect your cluster data, Dashboard deploys with a minimal RBAC configuration by default.
Currently, Dashboard only supports logging in with a Bearer Token.
To create a token for this demo, you can follow our guide on
[creating a sample user](https://github.com/kubernetes/dashboard/blob/master/docs/user/access-control/creating-sample-user.md).

{{< warning >}}
The sample user created in the tutorial will have administrative privileges and is for educational purposes only.
{{< /warning >}}

### Command line proxy
You can access Dashboard using the kubectl command-line tool by running the following command:

```
kubectl proxy
```

Kubectl will make Dashboard available at [http://localhost:8001/api/v1/namespaces/kubernetes-dashboard/services/https:kubernetes-dashboard:/proxy/](http://localhost:8001/api/v1/namespaces/kubernetes-dashboard/services/https:kubernetes-dashboard:/proxy/).

The UI can _only_ be accessed from the machine where the command is executed. See `kubectl proxy --help` for more options.

{{< note >}}
Kubeconfig Authentication method does NOT support external identity providers or x509 certificate-based authentication.
{{< /note >}}

## Welcome view

When you access Dashboard on an empty cluster, you'll see the welcome page.
This page contains a link to this document as well as a button to deploy your first application.
In addition, you can view which system applications are running by default in the `kube-system`
[namespace](/docs/tasks/administer-cluster/namespaces/) of your cluster, for example the Dashboard itself.

![Kubernetes Dashboard welcome page](/images/docs/ui-dashboard-zerostate.png)

## Deploying containerized applications

Dashboard lets you create and deploy a containerized application as a Deployment and optional Service with a simple wizard.
You can either manually specify application details, or upload a YAML or JSON file containing application configuration.

Click the **CREATE** button in the upper right corner of any page to begin.

### Specifying application details

The deploy wizard expects that you provide the following information:

- **App name** (mandatory): Name for your application.
  A [label](/docs/concepts/overview/working-with-objects/labels/) with the name will be
  added to the Deployment and Service, if any, that will be deployed.

  The application name must be unique within the selected Kubernetes [namespace](/docs/tasks/administer-cluster/namespaces/).
  It must start with a lowercase character, and end with a lowercase character or a number,
  and contain only lowercase letters, numbers and dashes (-). It is limited to 24 characters.
  Leading and trailing spaces are ignored.

- **Container image** (mandatory):
  The URL of a public Docker [container image](/docs/concepts/containers/images/) on any registry,
  or a private image (commonly hosted on the Google Container Registry or Docker Hub).
  The container image specification must end with a colon.

- **Number of pods** (mandatory): The target number of Pods you want your application to be deployed in.
  The value must be a positive integer.

  A [Deployment](/docs/concepts/workloads/controllers/deployment/) will be created to
  maintain the desired number of Pods across your cluster.

- **Service** (optional): For some parts of your application (e.g. frontends) you may want to expose a
  [Service](/docs/concepts/services-networking/service/) onto an external,
  maybe public IP address outside of your cluster (external Service).

  {{< note >}}
  For external Services, you may need to open up one or more ports to do so.
  {{< /note >}}

  Other Services that are only visible from inside the cluster are called internal Services.

  Irrespective of the Service type, if you choose to create a Service and your container listens
  on a port (incoming), you need to specify two ports.
  The Service will be created mapping the port (incoming) to the target port seen by the container.
  This Service will route to your deployed Pods. Supported protocols are TCP and UDP.
  The internal DNS name for this Service will be the value you specified as application name above.

If needed, you can expand the **Advanced options** section where you can specify more settings:

- **Description**: The text you enter here will be added as an
  [annotation](/docs/concepts/overview/working-with-objects/annotations/)
  to the Deployment and displayed in the application's details.

- **Labels**: Default [labels](/docs/concepts/overview/working-with-objects/labels/) to be used
  for your application are application name and version.
  You can specify additional labels to be applied to the Deployment, Service (if any), and Pods,
  such as release, environment, tier, partition, and release track.

  Example:

  ```conf
  release=1.0
  tier=frontend
  environment=pod
  track=stable
  ```

- **Namespace**: Kubernetes supports multiple virtual clusters backed by the same physical cluster.
  These virtual clusters are called [namespaces](/docs/tasks/administer-cluster/namespaces/).
  They let you partition resources into logically named groups.

  Dashboard offers all available namespaces in a dropdown list, and allows you to create a new namespace.
  The namespace name may contain a maximum of 63 alphanumeric characters and dashes (-) but can not contain capital letters.
  Namespace names should not consist of only numbers.
  If the name is set as a number, such as 10, the pod will be put in the default namespace.

  In case the creation of the namespace is successful, it is selected by default.
  If the creation fails, the first namespace is selected.

- **Image Pull Secret**:
  In case the specified Docker container image is private, it may require
  [pull secret](/docs/concepts/configuration/secret/) credentials.

  Dashboard offers all available secrets in a dropdown list, and allows you to create a new secret.
  The secret name must follow the DNS domain name syntax, for example `new.image-pull.secret`.
  The content of a secret must be base64-encoded and specified in a
  [`.dockercfg`](/docs/concepts/containers/images/#specifying-imagepullsecrets-on-a-pod) file.
  The secret name may consist of a maximum of 253 characters.

  In case the creation of the image pull secret is successful, it is selected by default. If the creation fails, no secret is applied.

- **CPU requirement (cores)** and **Memory requirement (MiB)**:
  You can specify the minimum [resource limits](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)
  for the container. By default, Pods run with unbounded CPU and memory limits.

- **Run command** and **Run command arguments**:
  By default, your containers run the specified Docker image's default
  [entrypoint command](/docs/tasks/inject-data-application/define-command-argument-container/).
  You can use the command options and arguments to override the default.

- **Run as privileged**: This setting determines whether processes in
  [privileged containers](/docs/concepts/workloads/pods/#privileged-mode-for-containers)
  are equivalent to processes running as root on the host.
  Privileged containers can make use of capabilities like manipulating the network stack and accessing devices.

- **Environment variables**: Kubernetes exposes Services through
  [environment variables](/docs/tasks/inject-data-application/environment-variable-expose-pod-information/).
  You can compose environment variable or pass arguments to your commands using the values of environment variables.
  They can be used in applications to find a Service.
  Values can reference other variables using the `${VAR_NAME}` syntax.
  As of Kubernetes v1.21, `${VAR_NAME}` replaces `$(VAR_NAME)`; the `$(VAR_NAME)` syntax is no longer supported.

### Uploading a YAML or JSON file

Kubernetes supports declarative configuration.
In this style, all configuration is stored in YAML or JSON configuration files
using the Kubernetes [API](/docs/concepts/overview/kubernetes-api/) resource schemas.

As an alternative to specifying application details in the deploy wizard,
you can define your application in YAML or JSON files, and upload the files using Dashboard.

## Using Dashboard
Following sections describe views of the Kubernetes Dashboard UI; what they provide and how can they be used.

### Navigation

When there are Kubernetes objects defined in the cluster, Dashboard shows them in the initial view.
By default only objects from the _default_ namespace are shown and
this can be changed using the namespace selector located in the navigation menu.

Dashboard shows most Kubernetes object kinds and groups them in a few menu categories.

#### Admin Overview
For cluster and namespace administrators, Dashboard lists Nodes, Namespaces and Persistent Volumes and has detail views for them.
Node list view contains CPU and memory usage metrics aggregated across all Nodes.
The details view shows the metrics for a Node, its specification, status,
allocated resources, events and pods running on the node.

#### Workloads

Shows all applications running in the selected namespace.
The view lists applications by workload kind (e.g., Deployments, Replica Sets, Stateful Sets, etc.)
and each workload kind can be viewed separately.
The lists summarize actionable information about the workloads,
such as the number of ready pods for a Replica Set or current memory usage for a Pod.

Detail views for workloads show status and specification information and
surface relationships between objects.
For example, Pods that Replica Set is controlling or New Replica Sets and Horizontal Pod Autoscalers for Deployments.

#### Services

Shows Kubernetes resources that allow for exposing services to external world and
discovering them within a cluster.
For that reason, Service and Ingress views show Pods targeted by them,
internal endpoints for cluster connections and external endpoints for external users.

#### Storage

Storage view shows Persistent Volume Claim resources which are used by applications for storing data.

#### Config Maps and Secrets

Shows all Kubernetes resources that are used for live configuration of applications running in clusters.
The view allows for editing and managing config objects and displays secrets hidden by default.

#### Logs viewer

Pod lists and detail pages link to a logs viewer that is built into Dashboard.
The viewer allows for drilling down logs from containers belonging to a single Pod.

![Logs viewer](/images/docs/ui-dashboard-logs-view.png)

## {{% heading "whatsnext" %}}


For more information, see the
[Kubernetes Dashboard project page](https://github.com/kubernetes/dashboard).



````

## Item 3ab6e35ac1

### Existing text (from `tasks/service-catalog/install-service-catalog-using-sc.md`)

```markdown
* Understand the key concepts of [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/).
* Install [Go 1.6+](https://golang.org/dl/) and set the `GOPATH`.
* Install the [cfssl](https://github.com/cloudflare/cfssl) tool needed for generating SSL artifacts.
* Service Catalog requires Kubernetes version 1.7+.
* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) so that it is configured to connect to a Kubernetes v1.7+ cluster.
* The kubectl user must be bound to the *cluster-admin* role for it to install Service Catalog. To ensure that this is true, run the following command:

        kubectl create clusterrolebinding cluster-admin-binding --clusterrole=cluster-admin --user=<user-name>
```

### New page

````markdown
---
title: Preparing a Cluster for Service Catalog
content_type: task
weight: 45
---

<!-- overview -->
Service Catalog lets applications running in your cluster use services offered by external brokers. Before you install it, check that your cluster meets the requirements described on this page, and decide how you want to install and configure it.

## {{% heading "prerequisites" %}}

* Service Catalog requires Kubernetes version 1.11 or higher.
* Your cluster has a working DNS add-on and the aggregation layer enabled.
* `kubectl` is configured to connect to the cluster.
* The `kubectl` user is bound to the *cluster-admin* role.

<!-- steps -->
## Check the cluster version

Run the following command and look at the `Server Version` line:

```shell
kubectl version --short
```

Service Catalog requires Kubernetes version 1.11 or higher, so make sure the server version reported by the command meets that requirement before you continue.

## Check the aggregation layer

Service Catalog serves its API through the aggregation layer. Verify that the API server is configured with the aggregator flags by looking at the API server Pod definition or its service unit. The following flags are the ones you most often need to check:

- `--requestheader-client-ca-file`
- `--requestheader-allowed-names`
- `--requestheader-extra-headers-prefix`
- `--requestheader-group-headers`
- `--requestheader-username-headers`
- `--proxy-client-cert-file`
- `--proxy-client-key-file`

If the control plane nodes cannot route directly to Pod network addresses, also consider enabling `--enable-aggregator-routing`.

## Choose an installation method

You can install Service Catalog in two ways:

1. With [Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/), which installs a chart that deploys the API server and the controller manager.
2. With the [`sc` tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/), which builds and installs Service Catalog from source.

Helm is simpler for most clusters. The `sc` tool is useful if you need to build from a specific revision or want to customize the manifests.

## Plan the storage backend

Service Catalog stores its resources either in a dedicated etcd instance deployed with it or in custom resource definitions of the cluster. Consider the following when you choose:

- A dedicated etcd instance isolates Service Catalog data from the cluster's main data store, but you must manage backups and persistent volumes for it.
- Custom resource definitions use the cluster's existing etcd, which reduces the number of components to operate.

## Plan access control

Decide who may create service instances and bindings. Service Catalog adds the following resource types to the `servicecatalog.k8s.io` API group:

| Resource | Scope | Purpose |
|----------|-------|---------|
| `clusterservicebrokers` | Cluster | Registers a broker |
| `clusterserviceclasses` | Cluster | Offerings advertised by a broker |
| `clusterserviceplans` | Cluster | Plans of an offering |
| `serviceinstances` | Namespace | A provisioned instance |
| `servicebindings` | Namespace | Credentials for an instance |

Grant developers access only to the namespaced resources in the namespaces they use. Reserve write access to the broker resources for cluster administrators.

## Verify the prerequisites

When you have completed the checks, you can confirm everything with a short script:

```shell
kubectl version --short
kubectl api-versions | grep apiregistration
kubectl auth can-i '*' '*' --all-namespaces
```

The first command shows the server version, the second confirms that the aggregation API is present, and the third confirms that your user holds cluster-wide permissions.

## Troubleshooting

If the installation does not complete, look at the following:

- Events in the `catalog` namespace, using `kubectl get events --namespace catalog`.
- The status of the `APIService` named `v1beta1.servicecatalog.k8s.io`.
- The logs of the Service Catalog API server and controller manager Pods.

Most failures are caused by missing aggregation flags, unreachable endpoints or insufficient permissions.

## {{% heading "whatsnext" %}}

* Read [Service Catalog concepts](/docs/concepts/extend-kubernetes/service-catalog/).
* Learn how to [configure the aggregation layer](/docs/tasks/extend-kubernetes/configure-aggregation-layer/).
* Install Service Catalog using [Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/) or the [sc tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/).

````

## Item a86e37856e

### Existing text (from `reference/access-authn-authz/certificate-signing-requests.md`)

```markdown
* Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
* Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/status`
* Verbs: `sign`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
```

### New page

````markdown
---
title: Auditing and Troubleshooting Certificate Workflows
content_type: concept
weight: 25
---

<!-- overview -->
This page describes how to observe, audit and troubleshoot the flow of
CertificateSigningRequest objects in a cluster. It complements the
[Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
reference and the wider [authorization](/docs/reference/access-authn-authz/authorization/) documentation.

<!-- body -->

## Why audit certificate requests

A certificate issued by the cluster can be used as a credential for as long as it is valid.
Because of this, a record of who requested a certificate, who approved it and which signer
issued it is useful for later investigation. The API server audit log is the best place to find
this record.

## Auditing CertificateSigningRequest activity

When an audit policy is configured on the API server, requests against
CertificateSigningRequest objects appear as audit events like any other resource request.
The `objectRef` of each event shows the resource, and the `user` field shows who made the request.

A minimal audit policy rule that records the full request and response bodies for certificate
requests looks like this:

```yaml
apiVersion: audit.k8s.io/v1
kind: Policy
rules:
- level: RequestResponse
  resources:
  - group: "certificates.k8s.io"
    resources: ["certificatesigningrequests", "certificatesigningrequests/approval"]
- level: Metadata
```

Using the `RequestResponse` level for the `approval` subresource lets you see which condition
(`Approved` or `Denied`) was set, along with the reason and message supplied by the approver.
Consider using `Metadata` for the main resource if you do not want certificate request bodies
stored in the audit log.

## Useful audit fields

The following fields are most helpful when reviewing certificate activity:

* `verb`: distinguishes `create`, `update` and `delete` operations.
* `user.username` and `user.groups`: identify the requester or approver.
* `objectRef.subresource`: is `approval` or `status` for the approval and signing steps.
* `responseStatus.code`: shows whether the request was admitted.

## Watching requests as they arrive

You can use `kubectl` to watch certificate requests and print the requester and signer
at a glance:

```shell
kubectl get csr --watch -o custom-columns=NAME:.metadata.name,SIGNER:.spec.signerName,REQUESTOR:.spec.username
```

A request that stays in the `Pending` condition usually means that no approver has acted on it.
Check that a controller or administrator with permission to update the `approval`
subresource is running.

## Troubleshooting

### The request is approved but no certificate appears

Approval and signing are separate steps. If the request has the `Approved` condition but
`status.certificate` is empty, the signer for that `spec.signerName` has not issued a certificate.
Check that the signing component is running and that it is permitted to update the `status`
subresource.

### The request is rejected on creation

The API server validates the request when it is created. Common causes of rejection are:

* a `spec.request` field that does not hold a valid PEM-encoded PKCS#10 request,
* a missing `spec.signerName`,
* a `usages` list that is not allowed for the chosen signer.

### Certificates expire sooner than expected

A signer may issue a certificate with a shorter lifetime than the value requested in
`spec.expirationSeconds`. Inspect the issued certificate with `openssl x509 -noout -dates`
to confirm the actual validity period.

## Retention of old requests

CertificateSigningRequest objects are cleaned up automatically by a controller in the
control plane. The retention window depends on the state of the request:

* approved and issued requests are removed after a period of time,
* denied and failed requests are removed after a shorter period,
* pending requests are removed if they remain unapproved for long enough.

Because objects are removed, rely on the audit log, not on the objects in the cluster,
for a durable history.

## Good practices

* Keep audit logs for a period that is at least as long as the longest certificate lifetime
  you issue.
* Restrict who can update the `approval` subresource, since that permission decides which
  certificates are trusted.
* Review audit events for approvals made by unexpected users.
* Prefer short certificate lifetimes so that a mistaken approval has a limited effect.

## {{% heading "whatsnext" %}}

* Read the [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/) reference.
* Learn about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/).
* See the [Auditing](/docs/tasks/debug-application-cluster/audit/) task for how to configure audit policies.

````

## Item 9d3572e3c5

### Existing text (from `tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`)

```markdown
The `default` field can be set when the [Defaulting feature](#defaulting) is enabled,
which is the case with `apiextensions.k8s.io/v1` CustomResourceDefinitions.
Defaulting is in GA since 1.17 (beta since 1.16 with the `CustomResourceDefaulting`
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/)
enabled, which is the case automatically for many clusters for beta features).
```

### New page

```markdown
---
title: Custom Resources
reviewers:
- enisoc
- deads2k
content_type: concept
weight: 10
---

<!-- overview -->

*Custom resources* are extensions of the Kubernetes API. This page discusses when to add a custom
resource to your Kubernetes cluster and when to use a standalone service. It describes the two
methods for adding custom resources and how to choose between them.

<!-- body -->
## Custom resources

A *resource* is an endpoint in the [Kubernetes API](/docs/concepts/overview/kubernetes-api/) that stores a collection of
[API objects](/docs/concepts/overview/working-with-objects/kubernetes-objects/) of a certain kind; for example, the built-in *pods* resource contains a collection of Pod objects.

A *custom resource* is an extension of the Kubernetes API that is not necessarily available in a default
Kubernetes installation. It represents a customization of a particular Kubernetes installation. However,
many core Kubernetes functions are now built using custom resources, making Kubernetes more modular.

Custom resources can appear and disappear in a running cluster through dynamic registration,
and cluster admins can update custom resources independently of the cluster itself.
Once a custom resource is installed, users can create and access its objects using
[kubectl](/docs/reference/kubectl/overview/), just as they do for built-in resources like
*Pods*.

## Custom controllers

On their own, custom resources simply let you store and retrieve structured data.
When you combine a custom resource with a *custom controller*, custom resources
provide a true _declarative API_.

A [declarative API](/docs/concepts/overview/kubernetes-api/)
allows you to _declare_ or specify the desired state of your resource and tries to
keep the current state of Kubernetes objects in sync with the desired state.
The controller interprets the structured data as a record of the user's
desired state, and continually maintains this state.

You can deploy and update a custom controller on a running cluster, independently
of the cluster's lifecycle. Custom controllers can work with any kind of resource,
but they are especially effective when combined with custom resources. The
[Operator pattern](https://coreos.com/blog/introducing-operators.html) combines custom
resources and custom controllers. You can use custom controllers to encode domain knowledge
for specific applications into an extension of the Kubernetes API.

## Should I add a custom resource to my Kubernetes Cluster?

When creating a new API, consider whether to
[aggregate your API with the Kubernetes cluster APIs](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/)
or let your API stand alone.

| Consider API aggregation if: | Prefer a stand-alone API if: |
| ---------------------------- | ---------------------------- |
| Your API is [Declarative](#declarative-apis). | Your API does not fit the [Declarative](#declarative-apis) model. |
| You want your new types to be readable and writable using `kubectl`.| `kubectl` support is not required |
| You want to view your new types in a Kubernetes UI, such as dashboard, alongside built-in types. | Kubernetes UI support is not required. |
| You are developing a new API. | You already have a program that serves your API and works well. |
| You are willing to accept the format restriction that Kubernetes puts on REST resource paths, such as API Groups and Namespaces. (See the [API Overview](/docs/concepts/overview/kubernetes-api/).) | You need to have specific REST paths to be compatible with an already defined REST API. |
| Your resources are naturally scoped to a cluster or namespaces of a cluster. | Cluster or namespace scoped resources are a poor fit; you need control over the specifics of resource paths. |
| You want to reuse [Kubernetes API support features](#common-features).  | You don't need those features. |

### Declarative APIs

In a Declarative API, typically:

 - Your API consists of a relatively small number of relatively small objects (resources).
 - The objects define configuration of applications or infrastructure.
 - The objects are updated relatively infrequently.
 - Humans often need to read and write the objects.
 - The main operations on the objects are CRUD-y (creating, reading, updating and deleting).
 - Transactions across objects are not required: the API represents a desired state, not an exact state.

Imperative APIs are not declarative.
Signs that your API might not be declarative include:

 - The client says "do this", and then gets a synchronous response back when it is done.
 - The client says "do this", and then gets an operation ID back, and has to check a separate Operation object to determine completion of the request.
 - You talk about Remote Procedure Calls (RPCs).
 - Directly storing large amounts of data; for example, > a few kB per object, or > 1000s of objects.
 - High bandwidth access (10s of requests per second sustained) needed.
 - Store end-user data (such as images, PII, etc.) or other large-scale data processed by applications.
 - The natural operations on the objects are not CRUD-y.
 - The API is not easily modeled as objects.
 - You chose to represent pending operations with an operation ID or an operation object.

## Should I use a configMap or a custom resource?

Use a ConfigMap if any of the following apply:

* There is an existing, well-documented config file format, such as a `mysql.cnf` or `pom.xml`.
* You want to put the entire config file into one key of a configMap.
* The main use of the config file is for a program running in a Pod on your cluster to consume the file to configure itself.
* Consumers of the file prefer to consume via file in a Pod or environment variable in a pod, rather than the Kubernetes API.
* You want to perform rolling updates via Deployment, etc., when the file is updated.

{{< note >}}
Use a [secret](/docs/concepts/configuration/secret/) for sensitive data, which is similar to a configMap but more secure.
{{< /note >}}

Use a custom resource (CRD or Aggregated API) if most of the following apply:

* You want to use Kubernetes client libraries and CLIs to create and update the new resource.
* You want top-level support from `kubectl`; for example, `kubectl get my-object object-name`.
* You want to build new automation that watches for updates on the new object, and then CRUD other objects, or vice versa.
* You want to write automation that handles updates to the object.
* You want to use Kubernetes API conventions like `.spec`, `.status`, and `.metadata`.
* You want the object to be an abstraction over a collection of controlled resources, or a summarization of other resources.

## Adding custom resources

Kubernetes provides two ways to add custom resources to your cluster:

- CRDs are simple and can be created without any programming.
- [API Aggregation](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) requires programming, but allows more control over API behaviors like how data is stored and conversion between API versions.

Kubernetes provides these two options to meet the needs of different users, so that neither ease of use nor flexibility is compromised.

Aggregated APIs are subordinate API servers that sit behind the primary API server, which acts as a proxy. This arrangement is called [API Aggregation](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) (AA). To users, it simply appears that the Kubernetes API is extended.

CRDs allow users to create new types of resources without adding another API server. You do not need to understand API Aggregation to use CRDs.

Regardless of how they are installed, the new resources are referred to as Custom Resources to distinguish them from built-in Kubernetes resources (like pods).

## CustomResourceDefinitions

The [CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)
API resource allows you to define custom resources.
Defining a CRD object creates a new custom resource with a name and schema that you specify.
The Kubernetes API serves and handles the storage of your custom resource.
The name of a CRD object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

This frees you from writing your own API server to handle the custom resource,
but the generic nature of the implementation means you have less flexibility than with
[API server aggregation](#api-server-aggregation).

Refer to the [custom controller example](https://github.com/kubernetes/sample-controller)
for an example of how to register a new custom resource, work with instances of your new resource type,
and use a controller to handle events.

## API server aggregation

Usually, each resource in the Kubernetes API requires code that handles REST requests and manages persistent storage of objects. The main Kubernetes API server handles built-in resources like *pods* and *services*, and can also generically handle custom resources through [CRDs](#customresourcedefinitions).

The [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) allows you to provide specialized
implementations for your custom resources by writing and deploying your own standalone API server.
The main API server delegates requests to you for the custom resources that you handle,
making them available to all of its clients.

## Choosing a method for adding custom resources

CRDs are easier to use. Aggregated APIs are more flexible. Choose the method that best meets your needs.

Typically, CRDs are a good fit if:

* You have a handful of fields
* You are using the resource within your company, or as part of a small open-source project (as opposed to a commercial product)

### Comparing ease of use

CRDs are easier to create than Aggregated APIs.

| CRDs                        | Aggregated API |
| --------------------------- | -------------- |
| Do not require programming. Users can choose any language for a CRD controller. | Requires programming in Go and building binary and image. |
| No additional service to run; CRDs are handled by API server. | An additional service to create and that could fail. |
| No ongoing support once the CRD is created. Any bug fixes are picked up as part of normal Kubernetes Master upgrades. | May need to periodically pickup bug fixes from upstream and rebuild and update the Aggregated API server. |
| No need to handle multiple versions of your API; for example, when you control the client for this resource, you can upgrade it in sync with the API. | You need to handle multiple versions of your API; for example, when developing an extension to share with the world. |

### Advanced features and flexibility

Aggregated APIs offer more advanced API features and customization of other features; for example, the storage layer.

| Feature | Description | CRDs | Aggregated API |
| ------- | ----------- | ---- | -------------- |
| Validation | Help users prevent errors and allow you to evolve your API independently of your clients. These features are most useful when there are many clients who can't all update at the same time. | Yes.  Most validation can be specified in the CRD using [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation).  Any other validations supported by addition of a [Validating Webhook](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook-alpha-in-1-8-beta-in-1-9). | Yes, arbitrary validation checks |
| Defaulting | See above | Yes, either via [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#defaulting) `default` keyword (GA in 1.19; as of Kubernetes v1.21 the GA release is 1.19, not 1.17), or via a [Mutating Webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) (though this will not be run when reading from etcd for old objects). | Yes |
| Multi-versioning | Allows serving the same object through two API versions. Can help ease API changes like renaming fields. Less important if you control your client versions. | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning) | Yes |
| Custom Storage | If you need storage with a different performance mode (for example, a time-series database instead of key-value store) or isolation for security (for example, encryption of sensitive information, etc.) | No | Yes |
| Custom Business Logic | Perform arbitrary checks or actions when creating, reading, updating or deleting an object | Yes, using [Webhooks](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks). | Yes |
| Scale Subresource | Allows systems like HorizontalPodAutoscaler and PodDisruptionBudget interact with your new resource | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#scale-subresource)  | Yes |
| Status Subresource | Allows fine-grained access control where user writes the spec section and the controller writes the status section. Allows incrementing object Generation on custom resource data mutation (requires separate spec and status sections in the resource) | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#status-subresource) | Yes |
| Other Subresources | Add operations other than CRUD, such as "logs" or "exec". | No | Yes |
| strategic-merge-patch | The new endpoints support PATCH with `Content-Type: application/strategic-merge-patch+json`. Useful for updating objects that may be modified both locally, and by the server. For more information, see ["Update API Objects in Place Using kubectl patch"](/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch/) | No | Yes |
| Protocol Buffers | The new resource supports clients that want to use Protocol Buffers | No | Yes |
| OpenAPI Schema | Is there an OpenAPI (swagger) schema for the types that can be dynamically fetched from the server? Is the user protected from misspelling field names by ensuring only allowed fields are set? Are types enforced (in other words, don't put an `int` in a `string` field?) | Yes, based on the [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation) schema (GA in 1.16). | Yes |

### Common Features

When you create a custom resource, either via a CRD or an AA, you get many features for your API, compared to implementing it outside the Kubernetes platform:

| Feature | What it does |
| ------- | ------------ |
| CRUD | The new endpoints support CRUD basic operations via HTTP and `kubectl` |
| Watch | The new endpoints support Kubernetes Watch operations via HTTP |
| Discovery | Clients like `kubectl` and dashboard automatically offer list, display, and field edit operations on your resources |
| json-patch | The new endpoints support PATCH with `Content-Type: application/json-patch+json` |
| merge-patch | The new endpoints support PATCH with `Content-Type: application/merge-patch+json` |
| HTTPS | The new endpoints uses HTTPS |
| Built-in Authentication | Access to the extension uses the core API server (aggregation layer) for authentication |
| Built-in Authorization | Access to the extension can reuse the authorization used by the core API server; for example, RBAC. |
| Finalizers | Block deletion of extension resources until external cleanup happens. |
| Admission Webhooks | Set default values and validate extension resources during any create/update/delete operation. |
| UI/CLI Display | Kubectl, dashboard can display extension resources. |
| Unset versus Empty | Clients can distinguish unset fields from zero-valued fields. |
| Client Libraries Generation | Kubernetes provides generic client libraries, as well as tools to generate type-specific client libraries. |
| Labels and annotations | Common metadata across objects that tools know how to edit for core and custom resources. |

## Preparing to install a custom resource

There are several points to be aware of before adding a custom resource to your cluster.

### Third party code and new points of failure

While creating a CRD does not automatically add any new points of failure (for example, by causing third party code to run on your API server), packages (for example, Charts) or other installation bundles often include CRDs as well as a Deployment of third-party code that implements the business logic for a new custom resource.

Installing an Aggregated API server always involves running a new Deployment.

### Storage

Custom resources consume storage space in the same way that ConfigMaps do. Creating too many custom resources may overload your API server's storage space.

Aggregated API servers may use the same storage as the main API server, in which case the same warning applies.

### Authentication, authorization, and auditing

CRDs always use the same authentication, authorization, and audit logging as the built-in resources of your API server.

If you use RBAC for authorization, most RBAC roles will not grant access to the new resources (except the cluster-admin role or any role created with wildcard rules). You'll need to explicitly grant access to the new resources. CRDs and Aggregated APIs often come bundled with new role definitions for the types they add.

Aggregated API servers may or may not use the same authentication, authorization, and auditing as the primary API server.

## Accessing a custom resource

Kubernetes [client libraries](/docs/reference/using-api/client-libraries/) can be used to access custom resources. Not all client libraries support custom resources. The _Go_ and _Python_ client libraries do.

When you add a custom resource, you can access it using:

- `kubectl`
- The kubernetes dynamic client.
- A REST client that you write.
- A client generated using [Kubernetes client generation tools](https://github.com/kubernetes/code-generator) (generating one is an advanced undertaking, but some projects may provide a client along with the CRD or AA).



## {{% heading "whatsnext" %}}


* Learn how to [Extend the Kubernetes API with the aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).

* Learn how to [Extend the Kubernetes API with CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).



```

## Item e1e3236d42

### Existing text (from `setup/release/notes.md`)

```markdown
- `TokenRequest` and `TokenRequestProjection` features have been promoted to GA. This feature allows generating service account tokens that are not visible in Secret objects and are tied to the lifetime of a Pod object. See https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/#service-account-token-volume-projection for details on configuring and using this feature. The `TokenRequest` and `TokenRequestProjection` feature gates will be removed in v1.21.
  - kubeadm's kube-apiserver Pod manifest now includes the following flags by default "--service-account-key-file", "--service-account-signing-key-file", "--service-account-issuer". ([#93258](https://github.com/kubernetes/kubernetes/pull/93258), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Auth, Cluster Lifecycle, Storage and Testing]
- A new `nofuzz` go build tag now disables gofuzz support. Release binaries enable this. ([#92491](https://github.com/kubernetes/kubernetes/pull/92491), [@BenTheElder](https://github.com/BenTheElder)) [SIG API Machinery]
- Add WindowsContainerResources and Annotations to CRI-API UpdateContainerResourcesRequest ([#95741](https://github.com/kubernetes/kubernetes/pull/95741), [@katiewasnothere](https://github.com/katiewasnothere)) [SIG Node]
- Add a `serving` and `terminating` condition to the EndpointSlice API.
  `serving` tracks the readiness of endpoints regardless of their terminating state. This is distinct from `ready` since `ready` is only true when pods are not terminating.
  `terminating` is true when an endpoint is terminating. For pods this is any endpoint with a deletion timestamp. ([#92968](https://github.com/kubernetes/kubernetes/pull/92968), [@andrewsykim](https://github.com/andrewsykim)) [SIG Apps and Network]
- Add dual-stack Services (alpha). This is a BREAKING CHANGE to an alpha API.
  It changes the dual-stack API wrt Service from a single ipFamily field to 3
  fields: ipFamilyPolicy (SingleStack, PreferDualStack, RequireDualStack),
  ipFamilies (a list of families assigned), and clusterIPs (inclusive of
  clusterIP). Most users do not need to set anything at all, defaulting will
  handle it for them. Services are single-stack unless the user asks for
  dual-stack. This is all gated by the "IPv6DualStack" feature gate. ([#91824](https://github.com/kubernetes/kubernetes/pull/91824), [@khenidak](https://github.com/khenidak)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- Add support for hugepages to downward API ([#86102](https://github.com/kubernetes/kubernetes/pull/86102), [@derekwaynecarr](https://github.com/derekwaynecarr)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- Adds kubelet alpha feature, `GracefulNodeShutdown` which makes kubelet aware of node system shutdowns and result in graceful termination of pods during a system shutdown. ([#96129](https://github.com/kubernetes/kubernetes/pull/96129), [@bobbypage](https://github.com/bobbypage)) [SIG Node]
- AppProtocol is now GA for Endpoints and Services. The ServiceAppProtocol feature gate will be deprecated in 1.21. ([#96327](https://github.com/kubernetes/kubernetes/pull/96327), [@robscott](https://github.com/robscott)) [SIG Apps and Network]
- Automatic allocation of NodePorts for services with type LoadBalancer can now be disabled by setting the (new) parameter
  Service.spec.allocateLoadBalancerNodePorts=false. The default is to allocate NodePorts for services with type LoadBalancer which is the existing behavior. ([#92744](https://github.com/kubernetes/kubernetes/pull/92744), [@uablrek](https://github.com/uablrek)) [SIG Apps and Network]
- Certain fields on Service objects will be automatically cleared when changing the service's `type` to a mode that does not need those fields. For example, changing from type=LoadBalancer to type=ClusterIP will clear the NodePort assignments, rather than forcing the user to clear them. ([#95196](https://github.com/kubernetes/kubernetes/pull/95196), [@thockin](https://github.com/thockin)) [SIG API Machinery, Apps, Network and Testing]
- Document that ServiceTopology feature is required to use `service.spec.topologyKeys`. ([#96528](https://github.com/kubernetes/kubernetes/pull/96528), [@andrewsykim](https://github.com/andrewsykim)) [SIG Apps]
- EndpointSlice has a new NodeName field guarded by the EndpointSliceNodeName feature gate.
  - EndpointSlice topology field will be deprecated in an upcoming release.
  - EndpointSlice "IP" address type is formally removed after being deprecated in Kubernetes 1.17.
  - The discovery.k8s.io/v1alpha1 API is deprecated and will be removed in Kubernetes 1.21. ([#96440](https://github.com/kubernetes/kubernetes/pull/96440), [@robscott](https://github.com/robscott)) [SIG API Machinery, Apps and Network]
- External facing API podresources is now available under k8s.io/kubelet/pkg/apis/ ([#92632](https://github.com/kubernetes/kubernetes/pull/92632), [@RenaudWasTaken](https://github.com/RenaudWasTaken)) [SIG Node and Testing]
- Fewer candidates are enumerated for preemption to improve performance in large clusters. ([#94814](https://github.com/kubernetes/kubernetes/pull/94814), [@adtac](https://github.com/adtac))
- Fix conversions for custom metrics. ([#94481](https://github.com/kubernetes/kubernetes/pull/94481), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery and Instrumentation]
- GPU metrics provided by kubelet are now disabled by default. ([#95184](https://github.com/kubernetes/kubernetes/pull/95184), [@RenaudWasTaken](https://github.com/RenaudWasTaken))
- If BoundServiceAccountTokenVolume is enabled, cluster admins can use metric `serviceaccount_stale_tokens_total` to monitor workloads that are depending on the extended tokens. If there are no such workloads, turn off extended tokens by starting `kube-apiserver` with flag `--service-account-extend-token-expiration=false` ([#96273](https://github.com/kubernetes/kubernetes/pull/96273), [@zshihang](https://github.com/zshihang)) [SIG API Machinery and Auth]
- Introduce alpha support for exec-based container registry credential provider plugins in the kubelet. ([#94196](https://github.com/kubernetes/kubernetes/pull/94196), [@andrewsykim](https://github.com/andrewsykim)) [SIG Node and Release]
- Introduces a metric source for HPAs which allows scaling based on container resource usage. ([#90691](https://github.com/kubernetes/kubernetes/pull/90691), [@arjunrn](https://github.com/arjunrn)) [SIG API Machinery, Apps, Autoscaling and CLI]
- Kube-apiserver now deletes expired kube-apiserver Lease objects:
  - The feature is under feature gate `APIServerIdentity`.
  - A flag is added to kube-apiserver: `identity-lease-garbage-collection-check-period-seconds` ([#95895](https://github.com/kubernetes/kubernetes/pull/95895), [@roycaihw](https://github.com/roycaihw)) [SIG API Machinery, Apps, Auth and Testing]
- Kube-controller-manager: volume plugins can be restricted from contacting local and loopback addresses by setting `--volume-host-allow-local-loopback=false`, or from contacting specific CIDR ranges by setting `--volume-host-cidr-denylist` (for example, `--volume-host-cidr-denylist=127.0.0.1/28,feed::/16`) ([#91785](https://github.com/kubernetes/kubernetes/pull/91785), [@mattcary](https://github.com/mattcary)) [SIG API Machinery, Apps, Auth, CLI, Network, Node, Storage and Testing]
- Migrate scheduler, controller-manager and cloud-controller-manager to use LeaseLock ([#94603](https://github.com/kubernetes/kubernetes/pull/94603), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery, Apps, Cloud Provider and Scheduling]
- Modify DNS-1123 error messages to indicate that RFC 1123 is not followed exactly ([#94182](https://github.com/kubernetes/kubernetes/pull/94182), [@mattfenwick](https://github.com/mattfenwick)) [SIG API Machinery, Apps, Auth, Network and Node]
- Move configurable fsgroup change policy for pods to beta ([#96376](https://github.com/kubernetes/kubernetes/pull/96376), [@gnufied](https://github.com/gnufied)) [SIG Apps and Storage]
- New flag is introduced, i.e. --topology-manager-scope=container|pod.
  The default value is the "container" scope. ([#92967](https://github.com/kubernetes/kubernetes/pull/92967), [@cezaryzukowski](https://github.com/cezaryzukowski)) [SIG Instrumentation, Node and Testing]
- New parameter `defaultingType` for `PodTopologySpread` plugin allows to use k8s defined or user provided default constraints ([#95048](https://github.com/kubernetes/kubernetes/pull/95048), [@alculquicondor](https://github.com/alculquicondor)) [SIG Scheduling]
- NodeAffinity plugin can be configured with AddedAffinity. ([#96202](https://github.com/kubernetes/kubernetes/pull/96202), [@alculquicondor](https://github.com/alculquicondor)) [SIG Node, Scheduling and Testing]
- Promote RuntimeClass feature to GA.
  Promote node.k8s.io API groups from v1beta1 to v1. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
- Reminder: The labels "failure-domain.beta.kubernetes.io/zone" and "failure-domain.beta.kubernetes.io/region" are deprecated in favor of "topology.kubernetes.io/zone" and "topology.kubernetes.io/region" respectively. All users of the "failure-domain.beta..." labels should switch to the "topology..." equivalents. ([#96033](https://github.com/kubernetes/kubernetes/pull/96033), [@thockin](https://github.com/thockin)) [SIG API Machinery, Apps, CLI, Cloud Provider, Network, Node, Scheduling, Storage and Testing]
- Server Side Apply now treats LabelSelector fields as atomic (meaning the entire selector is managed by a single writer and updated together), since they contain interrelated and inseparable fields that do not merge in intuitive ways. ([#93901](https://github.com/kubernetes/kubernetes/pull/93901), [@jpbetz](https://github.com/jpbetz)) [SIG API Machinery, Auth, CLI, Cloud Provider, Cluster Lifecycle, Instrumentation, Network, Node, Storage and Testing]
- Services will now have a `clusterIPs` field to go with `clusterIP`. `clusterIPs[0]` is a synonym for `clusterIP` and will be syncronized on create and update operations. ([#95894](https://github.com/kubernetes/kubernetes/pull/95894), [@thockin](https://github.com/thockin)) [SIG Network]
- The ServiceAccountIssuerDiscovery feature gate is now Beta and enabled by default. ([#91921](https://github.com/kubernetes/kubernetes/pull/91921), [@mtaufen](https://github.com/mtaufen)) [SIG Auth]
- The status of v1beta1 CRDs without "preserveUnknownFields:false" now shows a violation, "spec.preserveUnknownFields: Invalid value: true: must be false". ([#93078](https://github.com/kubernetes/kubernetes/pull/93078), [@vareti](https://github.com/vareti))
- The usage of mixed protocol values in the same LoadBalancer Service is possible if the new feature gate MixedProtocolLBService is enabled. The feature gate is disabled by default. The user has to enable it for the API Server. ([#94028](https://github.com/kubernetes/kubernetes/pull/94028), [@janosi](https://github.com/janosi)) [SIG API Machinery and Apps]
- This PR will introduce a feature gate CSIServiceAccountToken with two additional fields in `CSIDriverSpec`. ([#93130](https://github.com/kubernetes/kubernetes/pull/93130), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Apps, Auth, CLI, Network, Node, Storage and Testing]
- Users can try the cronjob controller v2 using the feature gate. This will be the default controller in future releases. ([#93370](https://github.com/kubernetes/kubernetes/pull/93370), [@alaypatel07](https://github.com/alaypatel07)) [SIG API Machinery, Apps, Auth and Testing]
- VolumeSnapshotDataSource moves to GA in 1.20 release ([#95282](https://github.com/kubernetes/kubernetes/pull/95282), [@xing-yang](https://github.com/xing-yang)) [SIG Apps]
- WinOverlay feature graduated to beta ([#94807](https://github.com/kubernetes/kubernetes/pull/94807), [@ksubrmnn](https://github.com/ksubrmnn)) [SIG Windows]
```

### New page

````markdown
---
reviewers:
- freehan
title: EndpointSlices
content_type: concept
weight: 35
---


<!-- overview -->

{{< feature-state for_k8s_version="v1.17" state="beta" >}}

_EndpointSlices_ provide a simple way to track network endpoints within a
Kubernetes cluster. They offer a more scalable and extensible alternative to
Endpoints.



<!-- body -->

## Motivation

The Endpoints API has provided a simple and straightforward way of
tracking network endpoints in Kubernetes. Unfortunately as Kubernetes clusters
and {{< glossary_tooltip text="Services" term_id="service" >}} have grown to handle and
send more traffic to more backend Pods, limitations of that original API became
more visible.
Most notably, those included challenges with scaling to larger numbers of
network endpoints.

Since all network endpoints for a Service were stored in a single Endpoints
resource, those resources could get quite large. That affected the performance
of Kubernetes components (notably the master control plane) and resulted in
significant amounts of network traffic and processing when Endpoints changed.
EndpointSlices help you mitigate those issues as well as provide an extensible
platform for additional features such as topological routing.

## EndpointSlice resources {#endpointslice-resource}

In Kubernetes, an EndpointSlice contains references to a set of network
endpoints. The control plane automatically creates EndpointSlices
for any Kubernetes Service that has a {{< glossary_tooltip text="selector"
term_id="selector" >}} specified. These EndpointSlices include
references to all the Pods that match the Service selector. EndpointSlices group
network endpoints together by unique combinations of protocol, port number, and
Service name.
The name of a EndpointSlice object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

As an example, here's a sample EndpointSlice resource for the `example`
Kubernetes Service.

```yaml
apiVersion: discovery.k8s.io/v1beta1
kind: EndpointSlice
metadata:
  name: example-abc
  labels:
    kubernetes.io/service-name: example
addressType: IPv4
ports:
  - name: http
    protocol: TCP
    port: 80
endpoints:
  - addresses:
      - "10.1.2.3"
    conditions:
      ready: true
    hostname: pod-1
    topology:
      kubernetes.io/hostname: node-1
      topology.kubernetes.io/zone: us-west2-a
```

By default, the control plane creates and manages EndpointSlices to have no
more than 100 endpoints each. You can configure this with the
`--max-endpoints-per-slice`
{{< glossary_tooltip text="kube-controller-manager" term_id="kube-controller-manager" >}}
flag, up to a maximum of 1000.

EndpointSlices can act as the source of truth for
{{< glossary_tooltip term_id="kube-proxy" text="kube-proxy" >}} when it comes to
how to route internal traffic. When enabled, they should provide a performance
improvement for services with large numbers of endpoints.

### Address types

EndpointSlices support three address types:

* IPv4
* IPv6
* FQDN (Fully Qualified Domain Name)

### Conditions

The EndpointSlice API stores conditions about endpoints that may be useful for consumers.
The three conditions are `ready`, `serving`, and `terminating`.

#### Ready

`ready` is a condition that maps to a Pod's `Ready` condition. A running Pod with the `Ready`
condition set to `True` should have this EndpointSlice condition also set to `true`. For
compatibility reasons, `ready` is ALWAYS `true` when a Pod is terminating and its `Ready` condition
is `True`. Starting with Kubernetes v1.21, `ready` no longer forces `false` for terminating Pods: it
stays `true` for as long as the Pod's `Ready` condition is `True`, and the earlier rule that `ready`
is never `true` for a terminating Pod is no longer supported.
Consumers should refer to the `serving` condition to inspect the readiness of terminating Pods. The only exception to
this rule is for Services with `spec.publishNotReadyAddresses` set to `true`. Endpoints for these
Services will always have the `ready` condition set to `true`.

#### Serving

{{< feature-state for_k8s_version="v1.20" state="alpha" >}}

`serving` is identical to the `ready` condition, except it does not account for terminating states.
Consumers of the EndpointSlice API should check this condition if they care about pod readiness while
the pod is also terminating.

{{< note >}}

Although `serving` is almost identical to `ready`, it was added to prevent break the existing meaning
of `ready`. It may be unexpected for existing clients if `ready` could be `true` for terminating
endpoints, since historically terminating endpoints were never included in the Endpoints or
EndpointSlice API to begin with. For this reason, `ready` is _not_ forced to `false` for terminating
endpoints (it follows the Pod's `Ready` condition), and a new condition `serving` was added in v1.20 so that clients can track readiness
for terminating pods independent of the existing semantics for `ready`.

{{< /note >}}

#### Terminating

{{< feature-state for_k8s_version="v1.20" state="alpha" >}}

`Terminating` is a condition that indicates whether an endpoint is terminating.
For pods, this is any pod that has a deletion timestamp set.

### Topology information {#topology}

{{< feature-state for_k8s_version="v1.20" state="deprecated" >}}

{{< note >}}
The topology field in EndpointSlices has been deprecated and will be removed in
a future release. A new `nodeName` field will be used instead of setting
`kubernetes.io/hostname` in topology. It was determined that other topology
fields covering zone and region would be better represented as EndpointSlice
labels that would apply to all endpoints within the EndpointSlice.
{{< /note >}}

Each endpoint within an EndpointSlice can contain relevant topology information.
This is used to indicate where an endpoint is, containing information about the
corresponding Node, zone, and region. When the values are available, the
control plane sets the following Topology labels for EndpointSlices:

* `kubernetes.io/hostname` - The name of the Node this endpoint is on.
* `topology.kubernetes.io/zone` - The zone this endpoint is in.
* `topology.kubernetes.io/region` - The region this endpoint is in.

The values of these labels are derived from resources associated with each
endpoint in a slice. The hostname label represents the value of the NodeName
field on the corresponding Pod. The zone and region labels represent the value
of the labels with the same names on the corresponding Node.

### Management

Most often, the control plane (specifically, the endpoint slice
{{< glossary_tooltip text="controller" term_id="controller" >}}) creates and
manages EndpointSlice objects. There are a variety of other use cases for
EndpointSlices, such as service mesh implementations, that could result in other
entities or controllers managing additional sets of EndpointSlices.

To ensure that multiple entities can manage EndpointSlices without interfering
with each other, Kubernetes defines the
{{< glossary_tooltip term_id="label" text="label" >}}
`endpointslice.kubernetes.io/managed-by`, which indicates the entity managing
an EndpointSlice.
The endpoint slice controller sets `endpointslice-controller.k8s.io` as the value
for this label on all EndpointSlices it manages. Other entities managing
EndpointSlices should also set a unique value for this label.

### Ownership

In most use cases, EndpointSlices are owned by the Service that the endpoint
slice object tracks endpoints for. This ownership is indicated by an owner
reference on each EndpointSlice as well as a `kubernetes.io/service-name`
label that enables simple lookups of all EndpointSlices belonging to a Service.

### EndpointSlice mirroring

In some cases, applications create custom Endpoints resources. To ensure that
these applications do not need to concurrently write to both Endpoints and
EndpointSlice resources, the cluster's control plane mirrors most Endpoints
resources to corresponding EndpointSlices.

The control plane mirrors Endpoints resources unless:

* the Endpoints resource has a `endpointslice.kubernetes.io/skip-mirror` label
  set to `true`.
* the Endpoints resource has a `control-plane.alpha.kubernetes.io/leader`
  annotation.
* the corresponding Service resource does not exist.
* the corresponding Service resource has a non-nil selector.

Individual Endpoints resources may translate into multiple EndpointSlices. This
will occur if an Endpoints resource has multiple subsets or includes endpoints
with multiple IP families (IPv4 and IPv6). A maximum of 1000 addresses per
subset will be mirrored to EndpointSlices.

### Distribution of EndpointSlices

Each EndpointSlice has a set of ports that applies to all endpoints within the
resource. When named ports are used for a Service, Pods may end up with
different target port numbers for the same named port, requiring different
EndpointSlices. This is similar to the logic behind how subsets are grouped
with Endpoints.

The control plane tries to fill EndpointSlices as full as possible, but does not
actively rebalance them. The logic is fairly straightforward:

1. Iterate through existing EndpointSlices, remove endpoints that are no longer
   desired and update matching endpoints that have changed.
2. Iterate through EndpointSlices that have been modified in the first step and
   fill them up with any new endpoints needed.
3. If there's still new endpoints left to add, try to fit them into a previously
   unchanged slice and/or create new ones.

Importantly, the third step prioritizes limiting EndpointSlice updates over a
perfectly full distribution of EndpointSlices. As an example, if there are 10
new endpoints to add and 2 EndpointSlices with room for 5 more endpoints each,
this approach will create a new EndpointSlice instead of filling up the 2
existing EndpointSlices. In other words, a single EndpointSlice creation is
preferrable to multiple EndpointSlice updates.

With kube-proxy running on each Node and watching EndpointSlices, every change
to an EndpointSlice becomes relatively expensive since it will be transmitted to
every Node in the cluster. This approach is intended to limit the number of
changes that need to be sent to every Node, even if it may result with multiple
EndpointSlices that are not full.

In practice, this less than ideal distribution should be rare. Most changes
processed by the EndpointSlice controller will be small enough to fit in an
existing EndpointSlice, and if not, a new EndpointSlice is likely going to be
necessary soon anyway. Rolling updates of Deployments also provide a natural
repacking of EndpointSlices with all Pods and their corresponding endpoints
getting replaced.

### Duplicate endpoints

Due to the nature of EndpointSlice changes, endpoints may be represented in more
than one EndpointSlice at the same time. This naturally occurs as changes to
different EndpointSlice objects can arrive at the Kubernetes client watch/cache
at different times. Implementations using EndpointSlice must be able to have the
endpoint appear in more than one slice. A reference implementation of how to
perform endpoint deduplication can be found in the `EndpointSliceCache`
implementation in `kube-proxy`.

## {{% heading "whatsnext" %}}

* Learn about [Enabling EndpointSlices](/docs/tasks/administer-cluster/enabling-endpointslices)
* Read [Connecting Applications with Services](/docs/concepts/services-networking/connect-applications-service/)

````

## Item e079b3ceb9

### Existing text (from `reference/access-authn-authz/abac.md`)

```markdown
- Versioning properties:
    - `apiVersion`, type string; valid values are "abac.authorization.kubernetes.io/v1beta1". Allows versioning and conversion of the policy format.
    - `kind`, type string: valid values are "Policy". Allows versioning and conversion of the policy format.
  - `spec` property set to a map with the following properties:
    - Subject-matching properties:
      - `user`, type string; the user-string from `--token-auth-file`. If you specify `user`, it must match the username of the authenticated user.
      - `group`, type string; if you specify `group`, it must match one of the groups of the authenticated user. `system:authenticated` matches all authenticated requests. `system:unauthenticated` matches all unauthenticated requests.
    - Resource-matching properties:
      - `apiGroup`, type string; an API group.
        - Ex: `extensions`
        - Wildcard: `*` matches all API groups.
      - `namespace`, type string; a namespace.
        - Ex: `kube-system`
        - Wildcard: `*` matches all resource requests.
      - `resource`, type string; a resource type
        - Ex: `pods`
        - Wildcard: `*` matches all resource requests.
    - Non-resource-matching properties:
      - `nonResourcePath`, type string; non-resource request paths.
        - Ex: `/version` or `/apis`
        - Wildcard:
          - `*` matches all non-resource requests.
          - `/foo/*` matches all subpaths of `/foo/`.
    - `readonly`, type boolean, when true, means that the Resource-matching policy only applies to get, list, and watch operations, Non-resource-matching policy only applies to get operation.
```

### New page

````markdown
---
title: Group Matching in Access Control Policies
content_type: concept
weight: 86
---

<!-- overview -->
Access control rules in Kubernetes frequently refer to groups of users instead of individual users. This page explains how group names are matched in rules, which built-in groups exist, and how to write rules that behave predictably.

<!-- body -->
## Groups and requests

Every request is associated with a user name and a list of groups. The list of groups is built from the information the authenticator returns, together with a few group names that the API server adds by itself. A rule that refers to a group applies to a request when the request's group list contains that name.

Group names are compared as exact strings. There is no prefix matching and no pattern syntax, so `system:serviceaccounts` and `system:serviceaccounts:kube-system` are two separate groups.

## Built-in groups

The following groups are provided by the API server:

- `system:authorized` is included in the list of groups for all authenticated users. A rule that names this group applies to every request that carries valid credentials.
- `system:unauthenticated` is used for requests that carry no valid credentials.
- `system:masters` grants unrestricted access.
- `system:nodes` is used for kubelet identities.
- `system:serviceaccounts` contains all service accounts, and `system:serviceaccounts:<namespace>` contains the service accounts of one namespace.

The `system:authorized` group is the usual choice when a rule should cover every signed-in identity, such as read access to a small set of discovery endpoints.

## Writing a rule for all authenticated users

With RBAC, name the group as a subject of a binding:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: discovery-for-everyone
subjects:
- kind: Group
  name: system:authorized
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:discovery
  apiGroup: rbac.authorization.k8s.io
```

With ABAC, set the `group` property of a policy object:

```json
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:authorized", "readonly": true, "nonResourcePath": "/version"}}
```

In both cases, the rule applies to a request only when authentication succeeded. Requests without credentials are matched by `system:unauthenticated` instead, so a rule for one group never covers the other.

## Testing a rule

The `kubectl auth can-i` command can impersonate a user and a group, which lets you check the effect of a rule without signing in as a member:

```shell
kubectl auth can-i get /version --as=test-user --as-group=system:authorized
```

Always pass `--as` together with `--as-group`. The account that runs the command needs permission to impersonate both the user and the group.

## Choosing the scope of a rule

Broad groups are convenient but have a wide reach. Consider these guidelines:

- Bind only low-risk, read-only permissions to a group that contains everyone who can authenticate.
- Prefer groups from your identity provider for rules that reflect team membership.
- Use a namespaced `RoleBinding` when a rule should apply to one namespace only.
- Review bindings that refer to the built-in groups on a regular schedule.

## Group names from external sources

Authenticators such as OpenID Connect and webhook token authentication can return arbitrary group names. If an external system returns a name that matches a built-in group, the API server treats the request as a member of that group. Configure your identity provider so that it cannot produce names beginning with `system:`.

Client certificates behave in a similar way: each organization field in the certificate subject is reported as a group. Protect the certificate authority and restrict who can obtain certificates through the certificates API.

## Troubleshooting

If a rule that names a group does not seem to apply, check the following:

1. Confirm the exact spelling of the group name, including any colons.
2. Check the authenticator output for the request, for example with an audit log entry, to see which groups were reported.
3. Make sure that another authorizer earlier in the chain is not denying the request.
4. Verify that the request is authenticated; anonymous requests are never members of the group for authenticated users.

## {{% heading "whatsnext" %}}

* Read about [authenticating](/docs/reference/access-authn-authz/authentication/).
* Read about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/).
* Read about [Attribute Based Access Control](/docs/reference/access-authn-authz/abac/).

````

