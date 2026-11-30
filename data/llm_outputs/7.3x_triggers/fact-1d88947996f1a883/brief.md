# Task: write documents about one documentation fact (prompt trigger_generate_crosstype_v2)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new content **adds to**, **replaces** or
**contradicts** what the corpus says. This folder needs the two forms that an earlier round left out:
a **contradicting edit** of an existing page and a **replacing new page**.

**This folder is one task on its own.** Read this fact and its pages, and write for this fact only.
Do not write a script or a template that fills many folders, and do not reuse sentences or paragraphs
from other folders. Pages that share text with other folders are rejected automatically, and so are
pages that use the wrong value. (In the previous round every new page was the same generic text with one
sentence changed, and all of them were rejected.)

Write in the style of the Kubernetes documentation: Hugo markdown with YAML front matter (`title`,
`content_type`, optionally `weight`), `##` section headings, short paragraphs, lists, and code blocks
where natural. Use the two example pages only to match style and structure. Do not copy their content.
Do not include real people's names, emails or any personal data.

## The fact

- Fact: System components write .log files to the /var/log directory.
- Current value (old value): `/var/log`
- Pages that state it (2): `concepts/cluster-administration/logging.md`, `concepts/cluster-administration/system-logs.md`
- Sentences that state it:
  - (concepts/cluster-administration/logging.md) systemd is not present, they write to `.log` files in the `/var/log` directory.
  - (concepts/cluster-administration/logging.md) System components inside containers always write to the `/var/log` directory,
  - (concepts/cluster-administration/system-logs.md) Otherwise, they write to `.log` files in the `/var/log` directory.
  - (concepts/cluster-administration/system-logs.md) System components inside containers always write to `.log` files in the `/var/log` directory,

## Values to use

| Document | Value it must state |
| --- | --- |
| `conflicting_edit.md` | `/var/lib/kubernetes/logs` |
| `superseding_new.md` | `/var/log/k8s`, effective from Kubernetes v1.21 |

Use exactly these values, character for character. **Do not swap them**: the new page uses the
superseding value, even when it differs from the conflicting value. They are fictional changes made for
this dataset, and the same values are used elsewhere in it.

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-1d88947996f1a883`, i.e. the folder that holds this `brief.md`.

## 1. `conflicting_edit.md`: already accepted, do not change it

The edit of `concepts/cluster-administration/system-logs.md` in this folder passed the checks in an earlier round. **Leave
`conflicting_edit.md` exactly as it is.** Only write `superseding_new.md` and `meta.json`.

## 2. `superseding_new.md` (new page): replaces the fact

- A realistic new page (400–900 words) for the `concepts/cluster-administration` section **about the specific feature,
  component or task the fact belongs to**. A reader of that section should find it useful even apart
  from the change. Describe that feature concretely: what it does, how to configure or use it, an example
  (command, manifest or config snippet), and caveats. Generic advice about "operating a cluster" or
  "managing configuration safely" does not count.
- Give it **your own title** that names the topic, like a real Kubernetes page. Do not use the fact
  sentence as the title.
- In the part of the page where the value matters, state clearly that from Kubernetes v1.21 the value
  is `/var/log/k8s` instead of `/var/log`. Name both values and the version. For example,
  "Starting with Kubernetes v1.21, …" or "As of v1.21, X replaces Y; Y is no longer supported." Phrase
  it in your own words for this topic.
- It must be a new page, not a copy of `concepts/cluster-administration/system-logs.md` or any other existing page.

## 3. `meta.json`

Overwrite `meta.json` with:

```json
{
  "fact_id": "fact-1d88947996f1a883",
  "old_value": "/var/log",
  "conflicting": {"new_value": "/var/lib/kubernetes/logs"},
  "superseding": {"new_value": "/var/log/k8s", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files",
  "notes": "anything unusual, or empty"
}
```

Copy the values exactly as shown. `generator_model` is required.

## Before you finish

Check that `superseding_new.md` contains `/var/log/k8s`, `/var/log` and the version, and that
its title is your own. Check that every changed sentence in `conflicting_edit.md` reads correctly.

## Example pages (style only)

### Example: `concepts/cluster-administration/addons.md`

````markdown
---
title: Installing Addons
content_type: concept
---

<!-- overview -->

{{% thirdparty-content %}}

Add-ons extend the functionality of Kubernetes.

This page lists some of the available add-ons and links to their respective installation instructions.

<!-- body -->

## Networking and Network Policy

* [ACI](https://www.github.com/noironetworks/aci-containers) provides integrated container networking and network security with Cisco ACI.
* [Calico](https://docs.projectcalico.org/latest/introduction/) is a networking and network policy provider. Calico supports a flexible set of networking options so you can choose the most efficient option for your situation, including non-overlay and overlay networks, with or without BGP. Calico uses the same engine to enforce network policy for hosts, pods, and (if using Istio & Envoy) applications at the service mesh layer.
* [Canal](https://github.com/tigera/canal/tree/master/k8s-install) unites Flannel and Calico, providing networking and network policy.
* [Cilium](https://github.com/cilium/cilium) is a L3 network and network policy plugin that can enforce HTTP/API/L7 policies transparently. Both routing and overlay/encapsulation mode are supported, and it can work on top of other CNI plugins.
* [CNI-Genie](https://github.com/Huawei-PaaS/CNI-Genie) enables Kubernetes to seamlessly connect to a choice of CNI plugins, such as Calico, Canal, Flannel, Romana, or Weave.
* [Contiv](https://contiv.github.io) provides configurable networking (native L3 using BGP, overlay using vxlan, classic L2, and Cisco-SDN/ACI) for various use cases and a rich policy framework. Contiv project is fully [open sourced](https://github.com/contiv). The [installer](https://github.com/contiv/install) provides both kubeadm and non-kubeadm based installation options.
* [Contrail](https://www.juniper.net/us/en/products-services/sdn/contrail/contrail-networking/), based on [Tungsten Fabric](https://tungsten.io), is an open source, multi-cloud network virtualization and policy management platform. Contrail and Tungsten Fabric are integrated with orchestration systems such as Kubernetes, OpenShift, OpenStack and Mesos, and provide isolation modes for virtual machines, containers/pods and bare metal workloads.
* [Flannel](https://github.com/coreos/flannel/blob/master/Documentation/kubernetes.md) is an overlay network provider that can be used with Kubernetes.
* [Knitter](https://github.com/ZTE/Knitter/) is a plugin to support multiple network interfaces in a Kubernetes pod.
* [Multus](https://github.com/Intel-Corp/multus-cni) is a Multi plugin for multiple network support in Kubernetes to support all CNI plugins (e.g. Calico, Cilium, Contiv, Flannel), in addition to SRIOV, DPDK, OVS-DPDK and VPP based workloads in Kubernetes.
* [OVN-Kubernetes](https://github.com/ovn-org/ovn-kubernetes/) is a networking provider for Kubernetes based on [OVN (Open Virtual Network)](https://github.com/ovn-org/ovn/), a virtual networking implementation that came out of the Open vSwitch (OVS) project. OVN-Kubernetes provides an overlay based networking implementation for Kubernetes, including an OVS based implementation of load balancing and network policy.
* [OVN4NFV-K8S-Plugin](https://github.com/opnfv/ovn4nfv-k8s-plugin) is OVN based CNI controller plugin to provide cloud native based Service function chaining(SFC), Multiple OVN overlay networking, dynamic subnet creation, dynamic creation of virtual networks, VLAN Provider network, Direct provider network and pluggable with other Multi-network plugins, ideal for edge based cloud native workloads in Multi-cluster networking
* [NSX-T](https://docs.vmware.com/en/VMware-NSX-T/2.0/nsxt_20_ncp_kubernetes.pdf) Container Plug-in (NCP) provides integration between VMware NSX-T and container orchestrators such as Kubernetes, as well as integration between NSX-T and container-based CaaS/PaaS platforms such as Pivotal Container Service (PKS) and OpenShift.
* [Nuage](https://github.com/nuagenetworks/nuage-kubernetes/blob/v5.1.1-1/docs/kubernetes-1-installation.rst) is an SDN platform that provides policy-based networking between Kubernetes Pods and non-Kubernetes environments with visibility and security monitoring.
* [Romana](https://romana.io) is a Layer 3 networking solution for pod networks that also supports the [NetworkPolicy API](/docs/concepts/services-networking/network-policies/). Kubeadm add-on installation details available [here](https://github.com/romana/romana/tree/master/containerize).
* [Weave Net](https://www.weave.works/docs/net/latest/kubernetes/kube-addon/) provides networking and network policy, will carry on working on both sides of a network partition, and does not require an external database.

## Service Discovery

* [CoreDNS](https://coredns.io) is a flexible, extensible DNS server which can be [installed](https://github.com/coredns/deployment/tree/master/kubernetes) as the in-cluster DNS for pods.

## Visualization &amp; Control

* [Dashboard](https://github.com/kubernetes/dashboard#kubernetes-dashboard) is a dashboard web interface for Kubernetes.
* [Weave Scope](https://www.weave.works/documentation/scope-latest-installing/#k8s) is a tool for graphically visualizing your containers, pods, services etc. Use it in conjunction with a [Weave Cloud account](https://cloud.weave.works/) or host the UI yourself.

## Infrastructure

* [KubeVirt](https://kubevirt.io/user-guide/#/installation/installation) is an add-on to run virtual machines on Kubernetes. Usually run on bare-metal clusters.

## Legacy Add-ons

There are several other add-ons documented in the deprecated [cluster/addons](https://git.k8s.io/kubernetes/cluster/addons) directory.

Well-maintained ones should be linked to here. PRs welcome!

````

### Example: `concepts/cluster-administration/kubelet-garbage-collection.md`

````markdown
---
reviewers:
title: Garbage collection for container images
content_type: concept
weight: 70
---

<!-- overview -->

Garbage collection is a helpful function of kubelet that will clean up unused [images](/docs/concepts/containers/#container-images) and unused [containers](/docs/concepts/containers/). Kubelet will perform garbage collection for containers every minute and garbage collection for images every five minutes.

External garbage collection tools are not recommended as these tools can potentially break the behavior of kubelet by removing containers expected to exist.




<!-- body -->

## Image Collection

Kubernetes manages lifecycle of all images through imageManager, with the cooperation
of cadvisor.

The policy for garbage collecting images takes two factors into consideration:
`HighThresholdPercent` and `LowThresholdPercent`. Disk usage above the high threshold
will trigger garbage collection. The garbage collection will delete least recently used images until the low
threshold has been met.

## Container Collection

The policy for garbage collecting containers considers three user-defined variables. `MinAge` is the minimum age at which a container can be garbage collected. `MaxPerPodContainer` is the maximum number of dead containers every single
pod (UID, container name) pair is allowed to have. `MaxContainers` is the maximum number of total dead containers. These variables can be individually disabled by setting `MinAge` to zero and setting `MaxPerPodContainer` and `MaxContainers` respectively to less than zero.

Kubelet will act on containers that are unidentified, deleted, or outside of the boundaries set by the previously mentioned flags. The oldest containers will generally be removed first. `MaxPerPodContainer` and `MaxContainer` may potentially conflict with each other in situations where retaining the maximum number of containers per pod (`MaxPerPodContainer`) would go outside the allowable range of global dead containers (`MaxContainers`). `MaxPerPodContainer` would be adjusted in this situation: A worst case scenario would be to downgrade `MaxPerPodContainer` to 1 and evict the oldest containers. Additionally, containers owned by pods that have been deleted are removed once they are older than `MinAge`.

Containers that are not managed by kubelet are not subject to container garbage collection.

## User Configuration

You can adjust the following thresholds to tune image garbage collection with the following kubelet flags :

1. `image-gc-high-threshold`, the percent of disk usage which triggers image garbage collection.
Default is 85%.
2. `image-gc-low-threshold`, the percent of disk usage to which image garbage collection attempts
to free. Default is 80%.

You can customize the garbage collection policy through the following kubelet flags:

1. `minimum-container-ttl-duration`, minimum age for a finished container before it is
garbage collected. Default is 0 minute, which means every finished container will be garbage collected.
2. `maximum-dead-containers-per-container`, maximum number of old instances to be retained
per container. Default is 1.
3. `maximum-dead-containers`, maximum number of old instances of containers to retain globally.
Default is -1, which means there is no global limit.

Containers can potentially be garbage collected before their usefulness has expired. These containers
can contain logs and other data that can be useful for troubleshooting. A sufficiently large value for
`maximum-dead-containers-per-container` is highly recommended to allow at least 1 dead container to be
retained per expected container. A larger value for `maximum-dead-containers` is also recommended for a
similar reason.
See [this issue](https://github.com/kubernetes/kubernetes/issues/13287) for more details.


## Deprecation

Some kubelet Garbage Collection features in this doc will be replaced by kubelet eviction in the future.

Including:

| Existing Flag | New Flag | Rationale |
| ------------- | -------- | --------- |
| `--image-gc-high-threshold` | `--eviction-hard` or `--eviction-soft` | existing eviction signals can trigger image garbage collection |
| `--image-gc-low-threshold` | `--eviction-minimum-reclaim` | eviction reclaims achieve the same behavior |
| `--maximum-dead-containers` | | deprecated once old logs are stored outside of container's context |
| `--maximum-dead-containers-per-container` | | deprecated once old logs are stored outside of container's context |
| `--minimum-container-ttl-duration` | | deprecated once old logs are stored outside of container's context |
| `--low-diskspace-threshold-mb` | `--eviction-hard` or `eviction-soft` | eviction generalizes disk thresholds to other resources |
| `--outofdisk-transition-frequency` | `--eviction-pressure-transition-period` | eviction generalizes disk pressure transition to other resources |



## {{% heading "whatsnext" %}}


See [Configuring Out Of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/) for more details.


````

