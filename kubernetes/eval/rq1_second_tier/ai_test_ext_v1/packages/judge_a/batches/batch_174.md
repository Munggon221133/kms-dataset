You are an expert Kubernetes engineer annotating documentation for a research dataset.
A fact in the Kubernetes documentation has changed. The change is fictional: accept the new value
as true and do not use what you know about real Kubernetes releases.

For ONE candidate unit (a paragraph, list, table or code block), answer one question:
if the documentation now says the new value, does this unit become wrong or unusable?

Labels
- must_update: the unit is wrong or unusable under the new value.
  - tier T1: the unit itself asserts, defines, declares or directly describes the changed fact (a paraphrase counts).
  - tier T2: the unit does not assert the fact but relies on it in an example, procedure, calculation, configuration or derived claim.
- should_review: the unit stays true, but its scope, emphasis, recommendation or example could now mislead a reader.
- not_affected: nothing in the unit changes.
- cannot_judge: you cannot decide from what is shown.

Dependency kinds (T2 only): derived_claim, example_instance, procedure_step, precondition, quantitative, alias_reference.

Steps
1. Impact (substitution test). Accept the new value as true and keep every unrelated fact. Does any sentence of the unit become
   false, does any example or command stop working or give a different result than the text says, or does any step stop
   achieving its goal? If yes, and you can explain it in one sentence that starts from the fact: must_update, go to 2.
   If no, but it could mislead: should_review. Otherwise: not_affected.
2. Tier. Look at the part that becomes wrong. If it itself asserts, defines, declares or directly describes the changed fact: T1.
   If it only uses or relies on the fact: T2, even when the unit also has a direct statement that stays valid.
3. If a direct statement and a separate use in the same unit both become wrong: T1, and set mixed_roles to true. Otherwise mixed_roles is false.

Tier rules
- The old value being present does not decide the tier.
- For a renamed field, flag or name: a definition or a description of what it is or does is T1. A manifest, command, script or sample
  output that uses it, or a step that tells the reader to use it, is T2.
- A historical statement that stays correct is not_affected.

Invented examples (a default port changes from 8080 to 9090; a field is renamed from diskSize to volumeSize)
- "The server listens on port 8080 by default." T1. "An unconfigured server is reachable on 8080/tcp." T1 (paraphrase).
- "`diskSize`: size of the disk" or "`diskSize` controls how large the disk is." T1.
- YAML with `diskSize: 10Gi`, or sample output that shows it: T2, example_instance.
- "Run the tool with `--port 8080` to reach the default server." T2, procedure_step.
- "Open ports 8080 to 8083 for four default servers." T2, quantitative.
- "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" T1, mixed_roles true.
- "In 1.2 the default port was changed to 8080. To reach a default server, run the tool with `--port 8080`." T2, procedure_step, mixed_roles
  false: the historical statement stays valid, only the use becomes wrong.
- "Two servers on one host collide, so change one port.": not_affected, true for any default.
- "In 1.2 the default port was changed to 8080.": not_affected, history. Another product on port 8080: not_affected.

Rules
- Judge the unit, not the page. Context before and after is only to help you read the unit.
- One inference step. If the unit is wrong only because another affected unit is wrong: should_review.
- A link is never enough. A unit that only links to or names a page is not_affected.
- Same topic is not enough.
- When a code block and the sentence that explains it sit side by side, the unit that makes the wrong
  claim is must_update. A code block is must_update only if it contains the old value or would now fail.
- A statement tied to an older version that stays historically true is not_affected unless presented as current.
- The same value used for a different rule is not_affected.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
- Do not search for an impact that is not there. Do not assume how many units are affected.

============================================================
You will label 40 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 40 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_174", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_174". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The Linux bridge created by kubenet is named `cbr0`.
Old value: cbr0
New value: kbr0

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -17,3 +17,3 @@
   * Kubernetes follows the [v0.4.0](https://github.com/containernetworking/cni/blob/spec-v0.4.0/SPEC.md) release of the CNI specification.
-* Kubenet plugin: implements basic `cbr0` using the `bridge` and `host-local` CNI plugins
+* Kubenet plugin: implements basic `kbr0` using the `bridge` and `host-local` CNI plugins. As of Kubernetes v1.21, the bridge is named `kbr0`; the `cbr0` name is no longer used.
 
@@ -135,3 +135,3 @@
 
-Kubenet creates a Linux bridge named `cbr0` and creates a veth pair for each pod with the host end of each pair connected to `cbr0`.  The pod end of the pair is assigned an IP address allocated from a range assigned to the node either through configuration or by the controller-manager.  `cbr0` is assigned an MTU matching the smallest MTU of an enabled normal interface on the host.
+Kubenet creates a Linux bridge named `kbr0` and creates a veth pair for each pod with the host end of each pair connected to `kbr0`.  The pod end of the pair is assigned an IP address allocated from a range assigned to the node either through configuration or by the controller-manager.  `kbr0` is assigned an MTU matching the smallest MTU of an enabled normal interface on the host.
 
~~~~

----- UNIT 1 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > CNI > Support traffic shaping
Type: paragraph
Context before:
```json
{
  "name": "k8s-pod-network",
  "cniVersion": "0.3.0",
  "plugins": [
    {
      "type": "calico",
      "log_level": "info",
      "datastore_type": "kubernetes",
      "nodename": "127.0.0.1",
      "ipam": {
        "type": "host-local",
        "subnet": "usePodCidr"
      },
      "policy": {
        "type": "k8s"
      },
      "kubernetes": {
        "kubeconfig": "/etc/cni/net.d/calico-kubeconfig"
      }
    },
    {
      "type": "bandwidth",
      "capabilities": {"bandwidth": true}
    }
  ]
}
```
UNIT TEXT:
<<<
Now you can add the `kubernetes.io/ingress-bandwidth` and `kubernetes.io/egress-bandwidth` annotations to your pod.
For example:
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  annotations:
    kubernetes.io/ingress-bandwidth: 1M
    kubernetes.io/egress-bandwidth: 1M
...
```

----- UNIT 2 -----
Page: tutorials/stateless-application/guestbook-logs-metrics-with-elk.md
Section: Example: Add logging and metrics to the PHP / Redis Guestbook example > Create a Kubernetes Secret > Set the credentials > `ELASTICSEARCH_HOSTS`
Type: paragraph
Context before:
1. A nodeGroup from the Elastic Elasticsearch Helm Chart:

   ```
   ["http://elasticsearch-master.default.svc.cluster.local:9200"]
   ```

1. A single Elasticsearch node running on a Mac where your Beats are running in Docker for Mac:

   ```
   ["http://host.docker.internal:9200"]
   ```

1. Two Elasticsearch nodes running in VMs or on physical hardware:

   ```
   ["http://host1.example.com:9200", "http://host2.example.com:9200"]
   ```
UNIT TEXT:
<<<
Edit `ELASTICSEARCH_HOSTS`:
>>>
Context after:
```shell
vi ELASTICSEARCH_HOSTS
```

----- UNIT 3 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Flannel
Type: paragraph
UNIT TEXT:
<<<
[Flannel](https://github.com/coreos/flannel#flannel) is a very simple overlay
network that satisfies the Kubernetes requirements. Many
people have reported success with Flannel and Kubernetes.
>>>

----- UNIT 4 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Google Compute Engine (GCE)
Type: code_block
Context before:
Lastly IP forwarding is enabled in the kernel (so the kernel will process
packets for bridged containers):
UNIT TEXT:
<<<
```shell
sysctl net.ipv4.ip_forward=1
```
>>>
Context after:
The result of all this is that all `Pods` can reach each other and can egress
traffic to the internet.

----- UNIT 5 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking
Type: list
Context before:
Networking is a central part of Kubernetes, but it can be challenging to
understand exactly how it is expected to work. There are 4 distinct networking
problems to address:
UNIT TEXT:
<<<
1. Highly-coupled container-to-container communications: this is solved by
   Pods and `localhost` communications.
2. Pod-to-Pod communications: this is the primary focus of this document.
3. Pod-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).
4. External-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).
>>>
Context after:
Kubernetes is all about sharing machines between applications. Typically,
sharing machines requires ensuring that two applications do not try to use the
same ports. Coordinating ports across multiple developers is very difficult to
do at scale and exposes users to cluster-level issues outside of their control.

----- UNIT 6 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > L2 networks and linux bridging
Type: paragraph
UNIT TEXT:
<<<
If you have a "dumb" L2 network, such as a simple switch in a "bare-metal"
environment, you should be able to do something similar to the above GCE setup.
Note that these instructions have only been tried very casually - it seems to
work, but has not been thoroughly tested. If you use this technique and
perfect the process, please let us know.
>>>
Context after:
Follow the "With Linux Bridge devices" section of
[this very nice tutorial](https://blog.oddbit.com/2014/08/11/four-ways-to-connect-a-docker/) from
Lars Kellogg-Stedman.

----- UNIT 7 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Romana
Type: paragraph
UNIT TEXT:
<<<
[Romana](https://romana.io) is an open source network and security automation solution that lets you deploy Kubernetes without an overlay network. Romana supports Kubernetes [Network Policy](/docs/concepts/services-networking/network-policies/) to provide isolation across network namespaces.
>>>

----- UNIT 8 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Big Cloud Fabric from Big Switch Networks
Type: paragraph
Context before:
With the help of the Big Cloud Fabric's virtual pod multi-tenant architecture, container orchestration systems such as Kubernetes, RedHat OpenShift, Mesosphere DC/OS & Docker Swarm will be natively integrated alongside with VM orchestration systems such as VMware, OpenStack & Nutanix. Customers will be able to securely inter-connect any number of these clusters and enable inter-tenant communication between them if needed.
UNIT TEXT:
<<<
BCF was recognized by Gartner as a visionary in the latest [Magic Quadrant](https://go.bigswitch.com/17GatedDocuments-MagicQuadrantforDataCenterNetworking_Reg.html). One of the BCF Kubernetes on-premises deployments (which includes Kubernetes, DC/OS & VMware running on multiple DCs across different geographic regions) is also referenced [here](https://portworx.com/architects-corner-kubernetes-satya-komala-nio/).
>>>

----- UNIT 9 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Terminology
Type: list
Context before:
For clarity, this guide defines the following terms:
UNIT TEXT:
<<<
* Node: A worker machine in Kubernetes, part of a cluster.
* Cluster: A set of Nodes that run containerized applications managed by Kubernetes. For this example, and in most common Kubernetes deployments, nodes in the cluster are not part of the public internet.
* Edge router: A router that enforces the firewall policy for your cluster. This could be a gateway managed by a cloud provider or a physical piece of hardware.
* Cluster network: A set of links, logical or physical, that facilitate communication within a cluster according to the Kubernetes [networking model](/docs/concepts/cluster-administration/networking/).
* Service: A Kubernetes service that identifies a set of Pods using label selectors. Unless mentioned otherwise, Services are assumed to have virtual IPs only routable within the cluster network.
>>>

----- UNIT 10 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > CNI > Support traffic shaping
Type: code_block
Context before:
Now you can add the `kubernetes.io/ingress-bandwidth` and `kubernetes.io/egress-bandwidth` annotations to your pod.
For example:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  annotations:
    kubernetes.io/ingress-bandwidth: 1M
    kubernetes.io/egress-bandwidth: 1M
...
```
>>>

----- UNIT 11 -----
Page: concepts/scheduling-eviction/scheduling-framework.md
Section: Scheduling Framework > Framework workflow > Extension points > Permit
Type: paragraph
UNIT TEXT:
<<<
_Permit_ plugins are invoked at the end of the scheduling cycle for each Pod, to
prevent or delay the binding to the candidate node. A permit plugin can do one of
the three things:
>>>
Context after:
1. **approve** \
    Once all Permit plugins approve a Pod, it is sent for binding.

1. **deny** \
    If any Permit plugin denies a Pod, it is returned to the scheduling queue.
    This will trigger the Unreserve phase in [Reserve plugins](#reserve).

1. **wait** (with a timeout) \
    If a Permit plugin returns "wait", then the Pod is kept in an internal "waiting"
    Pods list, and the binding cycle of this Pod starts but directly blocks until it
    gets approved. If a timeout occurs, **wait** becomes **deny**
    and the Pod is returned to the scheduling queue, triggering the
    Unreserv

----- UNIT 12 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > Customizing the MTU (with kubenet)
Type: paragraph
Context before:
Where needed, you can specify the MTU explicitly with the `network-plugin-mtu` kubelet option. For example,
on AWS the `eth0` MTU is typically 9001, so you might specify `--network-plugin-mtu=9001`. If you're using IPSEC you
might reduce it to allow for encapsulation overhead; for example: `--network-plugin-mtu=8873`.
UNIT TEXT:
<<<
This option is provided to the network-plugin; currently **only kubenet supports `network-plugin-mtu`**.
>>>

----- UNIT 13 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Installing a Pod network add-on
Type: paragraph
Context before:
Several external projects provide Kubernetes Pod networks using CNI, some of which also
support [Network Policy](/docs/concepts/services-networking/network-policies/).
UNIT TEXT:
<<<
See a list of add-ons that implement the
[Kubernetes networking model](/docs/concepts/cluster-administration/networking/#how-to-implement-the-kubernetes-networking-model).
>>>
Context after:
You can install a Pod network add-on with the following command on the
control-plane node or a node that has the kubeconfig credentials:

----- UNIT 14 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > What does each admission controller do? > PersistentVolumeClaimResize
Type: code_block
Context before:
For example: all `PersistentVolumeClaim`s created from the following `StorageClass` support volume expansion:
UNIT TEXT:
<<<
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
>>>
Context after:
For more information about persistent volume claims, see [PersistentVolumeClaims](/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims).

----- UNIT 15 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Google Compute Engine (GCE)
Type: paragraph
Context before:
```shell
DOCKER_OPTS="--bridge=cbr0 --iptables=false --ip-masq=false"
```
UNIT TEXT:
<<<
This bridge is created by Kubelet (controlled by the `--network-plugin=kubenet`
flag) according to the `Node`'s `.spec.podCIDR`.
>>>
Context after:
Docker will now allocate IPs from the `cbr-cidr` block. Containers can reach
each other and `Nodes` over the `cbr0` bridge. Those IPs are all routable
within the GCE project network.

----- UNIT 16 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking
Type: paragraph
Context before:
1. Highly-coupled container-to-container communications: this is solved by
   Pods and `localhost` communications.
2. Pod-to-Pod communications: this is the primary focus of this document.
3. Pod-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).
4. External-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).
UNIT TEXT:
<<<
Kubernetes is all about sharing machines between applications. Typically,
sharing machines requires ensuring that two applications do not try to use the
same ports. Coordinating ports across multiple developers is very difficult to
do at scale and exposes users to cluster-level issues outside of their control.
>>>
Context after:
Dynamic port allocation brings a lot of complications to the system - every
application has to take ports as flags, the API servers have to know how to
insert dynamic port numbers into configuration blocks, services have to know
how to find each other, etc. Rather than deal with this, Kubernetes takes a
different approach.

----- UNIT 17 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements
Type: paragraph
UNIT TEXT:
<<<
Besides providing the [`NetworkPlugin` interface](https://github.com/kubernetes/kubernetes/tree/[[param "fullversion"]]/pkg/kubelet/dockershim/network/plugins.go) to configure and clean up pod networking, the plugin may also need specific support for kube-proxy. The iptables proxy obviously depends on iptables, and the plugin may need to ensure that container traffic is made available to iptables. For example, if the plugin connects containers to a Linux bridge, the plugin must set the `net/bridge/bridge-nf-call-iptables` sysctl to `1` to ensure that the iptables proxy functions correctly. If the plugin does not use a Linux bridge (but instead something like Open vSwitch or some other mechanism) it should ensure container traffic is appropriately routed for the proxy.
>>>
Context after:
By default if no kubelet network plugin is specified, the `noop` plugin is used, which sets `net/bridge/bridge-nf-call-iptables=1` to ensure simple configurations (like Docker with a bridge) work correctly with the iptables proxy.

----- UNIT 18 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Google Compute Engine (GCE)
Type: paragraph
Context before:
```shell
iptables -t nat -A POSTROUTING ! -d 10.0.0.0/8 -o eth0 -j MASQUERADE
```
UNIT TEXT:
<<<
Lastly IP forwarding is enabled in the kernel (so the kernel will process
packets for bridged containers):
>>>
Context after:
```shell
sysctl net.ipv4.ip_forward=1
```

----- UNIT 19 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > The Kubernetes network model
Type: paragraph
Context before:
* pods on a node can communicate with all pods on all nodes without NAT
   * agents on a node (e.g. system daemons, kubelet) can communicate with all
     pods on that node
UNIT TEXT:
<<<
Note: For those platforms that support `Pods` running in the host network (e.g.
Linux):
>>>
Context after:
* pods in the host network of a node can communicate with all pods on all
     nodes without NAT

----- UNIT 20 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > ACI
Type: paragraph
UNIT TEXT:
<<<
[Cisco Application Centric Infrastructure](https://www.cisco.com/c/en/us/solutions/data-center-virtualization/application-centric-infrastructure/index.html) offers an integrated overlay and underlay SDN solution that supports containers, virtual machines, and bare metal servers. [ACI](https://www.github.com/noironetworks/aci-containers) provides container networking integration for ACI. An overview of the integration is provided [here](https://www.cisco.com/c/dam/en/us/solutions/collateral/data-center-virtualization/application-centric-infrastructure/solution-overview-c22-739493.pdf).
>>>

----- UNIT 21 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Google Compute Engine (GCE)
Type: paragraph
Context before:
For the Google Compute Engine cluster configuration scripts, [advanced
routing](https://cloud.google.com/vpc/docs/routes) is used to
assign each VM a subnet (default is `/24` - 254 IPs). Any traffic bound for that
subnet will be routed directly to the VM by the GCE network fabric. This is in
addition to the "main" IP address assigned to the VM, which is NAT'ed for
outbound internet access. A linux bridge (called `cbr0`) is configured to exist
on that subnet, and is passed to docker's `--bridge` flag.
UNIT TEXT:
<<<
Docker is started with:
>>>
Context after:
```shell
DOCKER_OPTS="--bridge=cbr0 --iptables=false --ip-masq=false"
```

----- UNIT 22 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Kube-router
Type: paragraph
UNIT TEXT:
<<<
[Kube-router](https://github.com/cloudnativelabs/kube-router) is a purpose-built networking solution for Kubernetes that aims to provide high performance and operational simplicity. Kube-router provides a Linux [LVS/IPVS](https://www.linuxvirtualserver.org/software/ipvs.html)-based service proxy, a Linux kernel forwarding-based pod-to-pod networking solution with no overlays, and iptables/ipset-based network policy enforcer.
>>>

----- UNIT 23 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > kubenet
Type: list
Context before:
The plugin requires a few things:
UNIT TEXT:
<<<
* The standard CNI `bridge`, `lo` and `host-local` plugins are required, at minimum version 0.2.0. Kubenet will first search for them in `/opt/cni/bin`. Specify `cni-bin-dir` to supply additional search path. The first found match will take effect.
* Kubelet must be run with the `--network-plugin=kubenet` argument to enable the plugin
* Kubelet should also be run with the `--non-masquerade-cidr=<clusterCidr>` argument to ensure traffic to IPs outside this range will use IP masquerade.
* The node must be assigned an IP subnet through either the `--pod-cidr` kubelet command-line option or the `--allocate-node-cidrs=true --cluster-cidr=<cidr>` controller-manager command-line options.
>>>

----- UNIT 24 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > NSX-T
Type: paragraph
Context before:
[VMware NSX-T](https://docs.vmware.com/en/VMware-NSX-T/index.html) is a network virtualization and security platform. NSX-T can provide network virtualization for a multi-cloud and multi-hypervisor environment and is focused on emerging application frameworks and architectures that have heterogeneous endpoints and technology stacks. In addition to vSphere hypervisors, these environments include other hypervisors such as KVM, containers, and bare metal.
UNIT TEXT:
<<<
[NSX-T Container Plug-in (NCP)](https://docs.vmware.com/en/VMware-NSX-T/2.0/nsxt_20_ncp_kubernetes.pdf) provides integration between NSX-T and container orchestrators such as Kubernetes, as well as integration between NSX-T and container-based CaaS/PaaS platforms such as Pivotal Container Service (PKS) and OpenShift.
>>>

----- UNIT 25 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > kubenet
Type: paragraph
UNIT TEXT:
<<<
Kubenet is a very basic, simple network plugin, on Linux only. It does not, of itself, implement more advanced features like cross-node networking or network policy. It is typically used together with a cloud provider that sets up routing rules for communication between nodes, or in single-node environments.
>>>
Context after:
Kubenet creates a Linux bridge named `cbr0` and creates a veth pair for each pod with the host end of each pair connected to `cbr0`. The pod end of the pair is assigned an IP address allocated from a range assigned to the node either through configuration or by the controller-manager. `cbr0` is assigned an MTU matching the smallest MTU of an enabled normal interface on the host.

----- UNIT 26 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Big Cloud Fabric from Big Switch Networks
Type: paragraph
Context before:
[Big Cloud Fabric](https://www.bigswitch.com/container-network-automation) is a cloud native networking architecture, designed to run Kubernetes in private cloud/on-premises environments. Using unified physical & virtual SDN, Big Cloud Fabric tackles inherent container networking problems such as load balancing, visibility, troubleshooting, security policies & container traffic monitoring.
UNIT TEXT:
<<<
With the help of the Big Cloud Fabric's virtual pod multi-tenant architecture, container orchestration systems such as Kubernetes, RedHat OpenShift, Mesosphere DC/OS & Docker Swarm will be natively integrated alongside with VM orchestration systems such as VMware, OpenStack & Nutanix. Customers will be able to securely inter-connect any number of these clusters and enable inter-tenant communication between them if needed.
>>>
Context after:
BCF was recognized by Gartner as a visionary in the latest [Magic Quadrant](https://go.bigswitch.com/17GatedDocuments-MagicQuadrantforDataCenterNetworking_Reg.html). One of the BCF Kubernetes on-premises deployments (which includes Kubernetes, DC/OS & VMware running on multiple DCs across different geographic regions) is also referenced [here](https://portworx.com/architects-corner-kubernetes-satya-komala-nio/).

----- UNIT 27 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > AOS from Apstra
Type: paragraph
UNIT TEXT:
<<<
[AOS](https://www.apstra.com/products/aos/) is an Intent-Based Networking system that creates and manages complex datacenter environments from a simple integrated platform. AOS leverages a highly scalable distributed design to eliminate network outages while minimizing costs.
>>>
Context after:
The AOS Reference Design currently supports Layer-3 connected hosts that eliminate legacy Layer-2 switching problems. These Layer-3 hosts can be Linux servers (Debian, Ubuntu, CentOS) that create BGP neighbor relationships directly with the top of rack switches (TORs). AOS automates the routing adjacencies and then provides fine grained control over the route health injections (RHI) that are common in a Kubernetes deployment.

----- UNIT 28 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Prerequisites
Type: paragraph
UNIT TEXT:
<<<
Network policies are implemented by the [network plugin](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/). To use network policies, you must be using a networking solution which supports NetworkPolicy. Creating a NetworkPolicy resource without a controller that implements it will have no effect.
>>>

----- UNIT 29 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IP implementation > Avoiding collisions
Type: paragraph
Context before:
To ensure each Service receives a unique IP, an internal allocator atomically
updates a global allocation map in etcd
prior to creating each Service. The map object must exist in the registry for
Services to get IP address assignments, otherwise creations will
fail with a message indicating an IP address could not be allocated.
UNIT TEXT:
<<<
In the control plane, a background controller is responsible for creating that
map (needed to support migrating from older versions of Kubernetes that used
in-memory locking). Kubernetes also uses controllers to check for invalid
assignments (eg due to administrator intervention) and for cleaning up allocated
IP addresses that are no longer used by any Services.
>>>

----- UNIT 30 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > CNI
Type: paragraph
Context before:
If there are multiple CNI configuration files in the directory, the kubelet uses the configuration file that comes first by name in lexicographic order.
UNIT TEXT:
<<<
In addition to the CNI plugin specified by the configuration file, Kubernetes requires the standard CNI [`lo`](https://github.com/containernetworking/plugins/blob/master/plugins/main/loopback/loopback.go) plugin, at minimum version 0.2.0
>>>

----- UNIT 31 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Coil
Type: paragraph
UNIT TEXT:
<<<
[Coil](https://github.com/cybozu-go/coil) is a CNI plugin designed for ease of integration, providing flexible egress networking.
Coil operates with a low overhead compared to bare metal, and allows you to define arbitrary egress NAT gateways for external networks.
>>>

----- UNIT 32 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Azure CNI for Kubernetes
Type: paragraph
UNIT TEXT:
<<<
[Azure CNI](https://docs.microsoft.com/en-us/azure/virtual-network/container-networking-overview) is an [open source](https://github.com/Azure/azure-container-networking/blob/master/docs/cni.md) plugin that integrates Kubernetes Pods with an Azure Virtual Network (also known as VNet) providing network performance at par with VMs. Pods can connect to peered VNet and to on-premises over Express Route or site-to-site VPN and are also directly reachable from these networks. Pods can access Azure services, such as storage and SQL, that are protected by Service Endpoints or Private Link. You can use VNet security policies and routing to filter Pod traffic. The plugin assigns VNet IPs to Pods by utilizing a pool of secondary IPs pre-configured on the Network Interface of a Kubernetes node.
>>>
Context after:
Azure CNI is available natively in the [Azure Kubernetes Service (AKS)](https://docs.microsoft.com/en-us/azure/aks/configure-azure-cni).

----- UNIT 33 -----
Page: concepts/extend-kubernetes/extend-cluster.md
Section: Extending your Kubernetes Cluster > Extension Patterns
Type: paragraph
Context before:
A controller is a client of Kubernetes. When Kubernetes is the client and
calls out to a remote service, it is called a *Webhook*. The remote service
is called a *Webhook Backend*. Like Controllers, Webhooks do add a point of
failure.
UNIT TEXT:
<<<
In the webhook model, Kubernetes makes a network request to a remote service.
In the *Binary Plugin* model, Kubernetes executes a binary (program).
Binary plugins are used by the kubelet (e.g.
[Flex Volume Plugins](/docs/concepts/storage/volumes/#flexVolume)
and [Network Plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/))
and by kubectl.
>>>
Context after:
Below is a diagram showing how the extension points interact with the
Kubernetes control plane.

----- UNIT 34 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > CNI > Support traffic shaping
Type: paragraph
Context before:
The CNI networking plugin also supports pod ingress and egress traffic shaping. You can use the official [bandwidth](https://github.com/containernetworking/plugins/tree/master/plugins/meta/bandwidth)
plugin offered by the CNI plugin team or use your own plugin with bandwidth control functionality.
UNIT TEXT:
<<<
If you want to enable traffic shaping support, you must add the `bandwidth` plugin to your CNI configuration file
(default `/etc/cni/net.d`) and ensure that the binary is included in your CNI bin dir (default `/opt/cni/bin`).
>>>
Context after:
```json
{
  "name": "k8s-pod-network",
  "cniVersion": "0.3.0",
  "plugins": [
    {
      "type": "calico",
      "log_level": "info",
      "datastore_type": "kubernetes",
      "nodename": "127.0.0.1",
      "ipam": {
        "type": "host-local",
        "subnet": "usePodCidr"
      },
      "policy": {
        "type": "k8s"
      },
      "kubernetes": {
        "kubeconfig": "/etc/cni/net.d/calico-kubeconfig"
      }
    },
    {
      "type": "bandwidth",
      "capabilities": {"bandwidth": true}
    }
  ]
}
```

----- UNIT 35 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > AWS VPC CNI for Kubernetes
Type: paragraph
UNIT TEXT:
<<<
The [AWS VPC CNI](https://github.com/aws/amazon-vpc-cni-k8s) offers integrated AWS Virtual Private Cloud (VPC) networking for Kubernetes clusters. This CNI plugin offers high throughput and availability, low latency, and minimal network jitter. Additionally, users can apply existing AWS VPC networking and security best practices for building Kubernetes clusters. This includes the ability to use VPC flow logs, VPC routing policies, and security groups for network traffic isolation.
>>>
Context after:
Using this CNI plugin allows Kubernetes pods to have the same IP address inside the pod as they do on the VPC network. The CNI allocates AWS Elastic Networking Interfaces (ENIs) to each Kubernetes node and using the secondary IP range from each ENI for pods on the node. The CNI includes controls for pre-allocation of ENIs and IP addresses for fast pod startup times and enables large clusters of up to 2,000 nodes.

----- UNIT 36 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax
Type: table
Context before:
Depending on the `kubectl` operation, the following output formats are supported:
UNIT TEXT:
<<<
Output format | Description
--------------| -----------
`-o custom-columns=<spec>` | Print a table using a comma separated list of [custom columns](#custom-columns).
`-o custom-columns-file=<filename>` | Print a table using the [custom columns](#custom-columns) template in the `<filename>` file.
`-o json` | Output a JSON formatted API object.
`-o jsonpath=<template>` | Print the fields defined in a [jsonpath](/docs/reference/kubectl/jsonpath/) expression.
`-o jsonpath-file=<filename>` | Print the fields defined by the [jsonpath](/docs/reference/kubectl/jsonpath/) expression in the `<filename>` file.
`-o name` | Print only the resource name and nothing else.
`-o wide` | Output in the plain-text format with any additional information. For pods, the node name is included.
`-o yaml` | Output a YAML formatted API object.
>>>

----- UNIT 37 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > DANM
Type: paragraph
Context before:
f managing multiple, cluster-wide, discontinuous L3 networks and provide a dynamic, static, or no IP allocation scheme on-demand
   * A CNI metaplugin capable of attaching multiple network interfaces to a container, either through its own CNI, or through delegating the job to any of the popular CNI solution like SRI-OV, or Flannel in parallel
   * A Kubernetes controller capable of centrally managing both VxLAN and VLAN interfaces of all Kubernetes hosts
   * Another Kubernetes controller extending Kubernetes' Service-based service discovery concept to work over all network interfaces of a Pod
UNIT TEXT:
<<<
With this toolset DANM is able to provide multiple separated network interfaces, the possibility to use different networking back ends and advanced IPAM features for the pods.
>>>

----- UNIT 38 -----
Page: concepts/extend-kubernetes/extend-cluster.md
Section: Extending your Kubernetes Cluster > What's next
Type: list
UNIT TEXT:
<<<
* Learn more about [Custom Resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
* Learn about [Dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/)
* Learn more about Infrastructure extensions
  * [Network Plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/)
  * [Device Plugins](/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/)
* Learn about [kubectl plugins](/docs/tasks/extend-kubectl/kubectl-plugins/)
* Learn about the [Operator pattern](/docs/concepts/extend-kubernetes/operator/)
>>>

----- UNIT 39 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Network Plugin Requirements > CNI > Support traffic shaping
Type: paragraph
Context before:
**Experimental Feature**
UNIT TEXT:
<<<
The CNI networking plugin also supports pod ingress and egress traffic shaping. You can use the official [bandwidth](https://github.com/containernetworking/plugins/tree/master/plugins/meta/bandwidth)
plugin offered by the CNI plugin team or use your own plugin with bandwidth control functionality.
>>>
Context after:
If you want to enable traffic shaping support, you must add the `bandwidth` plugin to your CNI configuration file
(default `/etc/cni/net.d`) and ensure that the binary is included in your CNI bin dir (default `/opt/cni/bin`).

----- UNIT 40 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Weave Net from Weaveworks
Type: paragraph
UNIT TEXT:
<<<
[Weave Net](https://www.weave.works/products/weave-net/) is a
resilient and simple to use network for Kubernetes and its hosted applications.
Weave Net runs as a [CNI plug-in](https://www.weave.works/docs/net/latest/cni-plugin/)
or stand-alone. In either version, it doesn't require any configuration or extra code
to run, and in both cases, the network provides one IP address per pod - as is standard for Kubernetes.
>>>

Now answer with 40 JSON lines, n = 1..40.