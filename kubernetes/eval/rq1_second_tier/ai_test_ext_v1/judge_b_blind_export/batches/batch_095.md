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
{"batch": "batch_095", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_095". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The Service address family defaults to that of the first service cluster IP range configured via --service-cluster-ip-range on kube-controller-manager.
Old value: --service-cluster-ip-range
New value: --service-cidr-ranges

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -100,3 +100,3 @@
 
-Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
+Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Kubernetes will assign a cluster IP for the Service from the first configured `service-cidr-ranges` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
 
@@ -110,3 +110,7 @@
 
-The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.
+The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cidr-ranges` flag on kube-controller-manager.
+
+{{< note >}}
+Starting with Kubernetes v1.21, the `--service-cidr-ranges` flag replaces `--service-cluster-ip-range`; `--service-cluster-ip-range` is no longer supported.
+{{< /note >}}
 
@@ -137,3 +141,3 @@
 
-Create the following Service that explicitly defines `IPv6` as the first array element in `.spec.ipFamilies`. Kubernetes will assign a cluster IP for the Service from the IPv6 range configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
+Create the following Service that explicitly defines `IPv6` as the first array element in `.spec.ipFamilies`. Kubernetes will assign a cluster IP for the Service from the IPv6 range configured `service-cidr-ranges` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
 
@@ -147,3 +151,3 @@
 
-The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv6 address from the IPv6 range set via `--service-cluster-ip-range` flag on kube-controller-manager.
+The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv6 address from the IPv6 range set via `--service-cidr-ranges` flag on kube-controller-manager.
 
~~~~

----- UNIT 1 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: list
Context before:
```yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: MyApp
  name: my-service
spec:
  clusterIP: 10.0.197.123
  clusterIPs:
  - 10.0.197.123
  ipFamilies:
  - IPv4
  ipFamilyPolicy: SingleStack
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: MyApp
  type: ClusterIP
status:
  loadBalancer: {}
```
UNIT TEXT:
<<<
1. When dual-stack is enabled on a cluster, existing [headless Services](/docs/concepts/services-networking/service/#headless-services) with selectors are configured by the control plane to set `.spec.ipFamilyPolicy` to `SingleStack` and set `.spec.ipFamilies` to the address family of the first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager) even though `.spec.ClusterIP` is set to `None`.
>>>
Context after:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]

----- UNIT 2 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
```shell
kubectl get svc my-service -o yaml
```
UNIT TEXT:
<<<
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.
>>>
Context after:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
  namespace: default
spec:
  clusterIP: 10.0.217.164
  clusterIPs:
  - 10.0.217.164
  ipFamilies:
  - IPv4
  ipFamilyPolicy: SingleStack
  ports:
  - port: 80
    protocol: TCP
    targetPort: 9376
  selector:
    app: MyApp
  sessionAffinity: None
  type: ClusterIP
status:
  loadBalancer: {}
```

----- UNIT 3 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
  namespace: default
spec:
  clusterIP: 10.0.217.164
  clusterIPs:
  - 10.0.217.164
  ipFamilies:
  - IPv4
  ipFamilyPolicy: SingleStack
  ports:
  - port: 80
    protocol: TCP
    targetPort: 9376
  selector:
    app: MyApp
  sessionAffinity: None
  type: ClusterIP
status:
  loadBalancer: {}
```
>>>
Context after:
Create the following Service that explicitly defines `IPv6` as the first array element in `.spec.ipFamilies`. Kubernetes will assign a cluster IP for the Service from the IPv6 range configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.

----- UNIT 4 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: MyApp
  name: my-service
spec:
  clusterIP: fd00::5118
  clusterIPs:
  - fd00::5118
  ipFamilies:
  - IPv6
  ipFamilyPolicy: SingleStack
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: MyApp
  sessionAffinity: None
  type: ClusterIP
status:
  loadBalancer: {}
```
UNIT TEXT:
<<<
Create the following Service that explicitly defines `PreferDualStack` in `.spec.ipFamilyPolicy`. Kubernetes will assign both IPv4 and IPv6 addresses (as this cluster has dual-stack enabled) and select the `.spec.ClusterIP` from the list of `.spec.ClusterIPs` based on the address family of the first element in the `.spec.ipFamilies` array.
>>>
Context after:
[[codenew file="service/networking/dual-stack-preferred-svc.yaml"]]

----- UNIT 5 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Headless Services without selector
Type: paragraph
UNIT TEXT:
<<<
For [Headless Services without selectors](/docs/concepts/services-networking/service/#without-selectors) and without `.spec.ipFamilyPolicy` explicitly set, the `.spec.ipFamilyPolicy` field defaults to `RequireDualStack`.
>>>

----- UNIT 6 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
Validate that the Service gets cluster IPs from the IPv4 and IPv6 address blocks using `kubectl describe`. You may then validate access to the service via the IPs and ports.
UNIT TEXT:
<<<
```shell
kubectl describe svc -l app=MyApp
```
>>>
Context after:
```
Name:              my-service
Namespace:         default
Labels:            app=MyApp
Annotations:       <none>
Selector:          app=MyApp
Type:              ClusterIP
IP Family Policy:  PreferDualStack
IP Families:       IPv4,IPv6
IP:                10.0.216.242
IPs:               10.0.216.242,fd00::af55
Port:              <unset>  80/TCP
TargetPort:        9376/TCP
Endpoints:         <none>
Session Affinity:  None
Events:            <none>
```

----- UNIT 7 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
Use `kubectl` to view the YAML for the Service.
UNIT TEXT:
<<<
```shell
kubectl get svc my-service -o yaml
```
>>>
Context after:
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.

----- UNIT 8 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Scaling your application
Type: paragraph
Context before:
```shell
horizontalpodautoscaler.autoscaling/my-nginx autoscaled
```
UNIT TEXT:
<<<
Now your nginx replicas will be scaled up and down as needed, automatically.
>>>
Context after:
For more information, please see [kubectl scale](/docs/reference/generated/kubectl/kubectl-commands/#scale), [kubectl autoscale](/docs/reference/generated/kubectl/kubectl-commands/#autoscale) and [horizontal pod autoscaler](/docs/tasks/run-application/horizontal-pod-autoscale/) document.

----- UNIT 9 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Installation
Type: list
Context before:
The kubelet has a single default network plugin, and a default network common to the entire cluster. It probes for plugins when it starts up, remembers what it finds, and executes the selected plugin at appropriate times in the pod lifecycle (this is only true for Docker, as CRI manages its own CNI plugins). There are two Kubelet command line parameters to keep in mind when using plugins:
UNIT TEXT:
<<<
* `cni-bin-dir`: Kubelet probes this directory for plugins on startup
* `network-plugin`: The network plugin to use from `cni-bin-dir`. It must match the name reported by a plugin probed from the plugin directory. For CNI plugins, this is simply "cni".
>>>

----- UNIT 10 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: paragraph
Context before:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]
UNIT TEXT:
<<<
You can validate this behavior by using kubectl to inspect an existing headless service with selectors.
>>>
Context after:
```shell
kubectl get svc my-service -o yaml
```

----- UNIT 11 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics > Autoscaling on metrics not related to Kubernetes objects
Type: paragraph
UNIT TEXT:
<<<
Applications running on Kubernetes may need to autoscale based on metrics that don't have an obvious
relationship to any object in the Kubernetes cluster, such as metrics describing a hosted service with
no direct correlation to Kubernetes namespaces. In Kubernetes 1.10 and later, you can address this use case
with *external metrics*.
>>>
Context after:
Using external metrics requires knowledge of your monitoring system; the setup is
similar to that required when using custom metrics. External metrics allow you to autoscale your cluster
based on any metric available in your monitoring system. Just provide a `metric` block with a
`name` and `selector`, as above, and use the `External` metric type instead of `Object`.
If multiple time series are matched by the `metricSelector`,
the sum of their values is used by the HorizontalPodAutoscaler.
External metrics support both the `Value` and `AverageValue` target types, which function exactly the sam

----- UNIT 12 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: code_block
Context before:
Validate that the node has an IPv4 and IPv6 interface detected (replace node name with a valid node from the cluster. In this example the node name is k8s-linuxpool1-34450317-0):
UNIT TEXT:
<<<
```shell
kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .status.addresses}}{{printf "%s: %s \n" .type .address}}{{end}}'
```
>>>
Context after:
```
Hostname: k8s-linuxpool1-34450317-0
InternalIP: 10.240.0.5
InternalIP: 2001:1234:5678:9abc::5
```

----- UNIT 13 -----
Page: reference/using-api/_index.md
Section: Kubernetes API Overview > API versioning
Type: paragraph
Context before:
The JSON and Protobuf serialization schemas follow the same guidelines for
schema changes. The following descriptions cover both formats.
UNIT TEXT:
<<<
The API versioning and software versioning are indirectly related.
The [API and release versioning proposal](https://git.k8s.io/community/contributors/design-proposals/release/versioning.md)
describes the relationship between API versioning and software versioning.
>>>
Context after:
Different API versions indicate different levels of stability and support. You
can find more information about the criteria for each level in the
[API Changes documentation](https://git.k8s.io/community/contributors/devel/sig-architecture/api_changes.md#alpha-beta-and-stable-versions).

----- UNIT 14 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
UNIT TEXT:
<<<
Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
>>>
Context after:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]

----- UNIT 15 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services
Type: paragraph
Context before:
The address family of a Service defaults to the address family of the first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager).
UNIT TEXT:
<<<
When you define a Service you can optionally configure it as dual stack. To specify the behavior you want, you
set the `.spec.ipFamilyPolicy` field to one of the following values:
>>>
Context after:
* `SingleStack`: Single-stack service. The control plane allocates a cluster IP for the Service, using the first configured service cluster IP range.
* `PreferDualStack`:
  * Only used if the cluster has dual-stack enabled. Allocates IPv4 and IPv6 cluster IPs for the Service
  * If the cluster does not have dual-stack enabled, this setting follows the same behavior as `SingleStack`.
* `RequireDualStack`: Allocates Service `.spec.ClusterIPs` from both IPv4 and IPv6 address ranges.
  * Selects the `.spec.ClusterIP` from the list of `.spec.ClusterIPs` based on the address family of the first elem

----- UNIT 16 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
Use `kubectl` to view the YAML for the Service.
UNIT TEXT:
<<<
```shell
kubectl get svc my-service -o yaml
```
>>>
Context after:
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv6 address from the IPv6 range set via `--service-cluster-ip-range` flag on kube-controller-manager.

----- UNIT 17 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Enable IPv4/IPv6 dual-stack
Type: paragraph
Context before:
* kube-apiserver:
      * `--feature-gates="IPv6DualStack=true"`
      * `--service-cluster-ip-range=<IPv4 CIDR>,<IPv6 CIDR>`
   * kube-controller-manager:
      * `--feature-gates="IPv6DualStack=true"`
      * `--cluster-cidr=<IPv4 CIDR>,<IPv6 CIDR>`
      * `--service-cluster-ip-range=<IPv4 CIDR>,<IPv6 CIDR>`
      * `--node-cidr-mask-size-ipv4|--node-cidr-mask-size-ipv6` defaults to /24 for IPv4 and /64 for IPv6
   * kubelet:
      * `--feature-gates="IPv6DualStack=true"`
   * kube-proxy:
      * `--cluster-cidr=<IPv4 CIDR>,<IPv6 CIDR>`
      * `--feature-gates="IPv6DualStack=true"`
UNIT TEXT:
<<<
Note:
An example of an IPv4 CIDR: `10.244.0.0/16` (though you would supply your own address range)
>>>
Context after:
An example of an IPv6 CIDR: `fdXY:IJKL:MNOP:15::/64` (this shows the format but is not a valid address - see [RFC 4193](https://tools.ietf.org/html/rfc4193))

----- UNIT 18 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Prerequisites
Type: paragraph
UNIT TEXT:
<<<
The following prerequisites are needed in order to utilize IPv4/IPv6 dual-stack Kubernetes clusters:
>>>
Context after:
* Kubernetes 1.20 or later
     For information about using dual-stack services with earlier
     Kubernetes versions, refer to the documentation for that version
     of Kubernetes.
   * Provider support for dual-stack networking (Cloud provider or otherwise must be able to provide Kubernetes nodes with routable IPv4/IPv6 network interfaces)
   * A network plugin that supports dual-stack (such as Kubenet or Calico)

----- UNIT 19 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Restoring an etcd cluster
Type: paragraph
Context before:
Before starting the restore operation, a snapshot file must be present. It can either be a snapshot file from a previous backup operation, or from a remaining [data directory](https://github.com/coreos/etcd/blob/master/Documentation/op-guide/configuration.md#--data-dir). For more information and examples on restoring a cluster from a snapshot file, see [etcd disaster recovery documentation](https://github.com/coreos/etcd/blob/master/Documentation/op-guide/recovery.md#restoring-a-cluster).
UNIT TEXT:
<<<
If the access URLs of the restored cluster is changed from the previous cluster, the Kubernetes API server must be reconfigured accordingly. In this case, restart Kubernetes API server with the flag `--etcd-servers=$NEW_ETCD_CLUSTER` instead of the flag `--etcd-servers=$OLD_ETCD_CLUSTER`. Replace `$NEW_ETCD_CLUSTER` and `$OLD_ETCD_CLUSTER` with the respective IP addresses. If a load balancer is used in front of an etcd cluster, you might need to update the load balancer instead.
>>>
Context after:
If the majority of etcd members have permanently failed, the etcd cluster is considered failed. In this scenario, Kubernetes cannot make any changes to its current state. Although the scheduled pods might continue to run, no new pods can be scheduled. In such cases, recover the etcd cluster and potentially reconfigure Kubernetes API server to fix the issue.

----- UNIT 20 -----
Page: concepts/containers/runtime-class.md
Section: Runtime Class > Usage > CRI Configuration > cri-o
Type: code_block
Context before:
Runtime handlers are configured through CRI-O's configuration at `/etc/crio/crio.conf`. Valid
handlers are configured under the [crio.runtime
table](https://github.com/cri-o/cri-o/blob/master/docs/crio.conf.5.md#crioruntime-table):
UNIT TEXT:
<<<
```
[crio.runtime.runtimes.${HANDLER_NAME}]
  runtime_path = "${PATH_TO_BINARY}"
```
>>>
Context after:
See CRI-O's [config documentation](https://raw.githubusercontent.com/cri-o/cri-o/9f11d1d/docs/crio.conf.5.md) for more details.

----- UNIT 21 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: paragraph
Context before:
```
MY_POD_IPS=10.244.1.4,a00:100::4
```
UNIT TEXT:
<<<
The Pod's IP addresses will also be written to `/etc/hosts` within a container. The following command executes a cat on `/etc/hosts` on a dual stack Pod. From the output you can verify both the IPv4 and IPv6 IP address for the Pod.
>>>
Context after:
```shell
kubectl exec -it pod01 -- cat /etc/hosts
```

----- UNIT 22 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
```shell
kubectl get svc my-service -o yaml
```
UNIT TEXT:
<<<
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv6 address from the IPv6 range set via `--service-cluster-ip-range` flag on kube-controller-manager.
>>>
Context after:
```yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: MyApp
  name: my-service
spec:
  clusterIP: fd00::5118
  clusterIPs:
  - fd00::5118
  ipFamilies:
  - IPv6
  ipFamilyPolicy: SingleStack
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: MyApp
  sessionAffinity: None
  type: ClusterIP
status:
  loadBalancer: {}
```

----- UNIT 23 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: code_block
Context before:
Before:
UNIT TEXT:
<<<
```yaml
spec:
  ipFamilyPolicy: SingleStack
```
>>>
Context after:
After:

----- UNIT 24 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Service type LoadBalancer
Type: paragraph
Context before:
* Set the `.spec.type` field to `LoadBalancer`
   * Set `.spec.ipFamilyPolicy` field to `PreferDualStack` or `RequireDualStack`
UNIT TEXT:
<<<
Note:
To use a dual-stack `LoadBalancer` type Service, your cloud provider must support IPv4 and IPv6 load balancers.
>>>

----- UNIT 25 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services > Create a dual-stack load balanced Service
Type: paragraph
Context before:
[[codenew file="service/networking/dual-stack-prefer-ipv6-lb-svc.yaml"]]
UNIT TEXT:
<<<
Check the Service:
>>>
Context after:
```shell
kubectl get svc -l app=MyApp
```

----- UNIT 26 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: paragraph
Context before:
There should be one IPv4 block and one IPv6 block allocated.
UNIT TEXT:
<<<
Validate that the node has an IPv4 and IPv6 interface detected (replace node name with a valid node from the cluster. In this example the node name is k8s-linuxpool1-34450317-0):
>>>
Context after:
```shell
kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .status.addresses}}{{printf "%s: %s \n" .type .address}}{{end}}'
```

----- UNIT 27 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack options on new Services
Type: list
Context before:
[[codenew file="service/networking/dual-stack-preferred-svc.yaml"]]
UNIT TEXT:
<<<
1. This Service specification explicitly defines `IPv6` and `IPv4` in `.spec.ipFamilies` as well as defining `PreferDualStack` in `.spec.ipFamilyPolicy`. When Kubernetes assigns an IPv6 and IPv4 address in `.spec.ClusterIPs`, `.spec.ClusterIP` is set to the IPv6 address because that is the first element in the `.spec.ClusterIPs` array, overriding the default.
>>>
Context after:
[[codenew file="service/networking/dual-stack-preferred-ipfamilies-svc.yaml"]]

----- UNIT 28 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]
UNIT TEXT:
<<<
Use `kubectl` to view the YAML for the Service.
>>>
Context after:
```shell
kubectl get svc my-service -o yaml
```

----- UNIT 29 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: code_block
Context before:
```shell
kubectl get svc my-service -o yaml
```
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: MyApp
  name: my-service
spec:
  clusterIP: 10.0.197.123
  clusterIPs:
  - 10.0.197.123
  ipFamilies:
  - IPv4
  ipFamilyPolicy: SingleStack
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: MyApp
  type: ClusterIP
status:
  loadBalancer: {}
```
>>>
Context after:
1. When dual-stack is enabled on a cluster, existing [headless Services](/docs/concepts/services-networking/service/#headless-services) with selectors are configured by the control plane to set `.spec.ipFamilyPolicy` to `SingleStack` and set `.spec.ipFamilies` to the address family of the first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager) even though `.spec.ClusterIP` is set to `None`.

----- UNIT 30 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services
Type: list
Context before:
When you define a Service you can optionally configure it as dual stack. To specify the behavior you want, you
set the `.spec.ipFamilyPolicy` field to one of the following values:
UNIT TEXT:
<<<
* `SingleStack`: Single-stack service. The control plane allocates a cluster IP for the Service, using the first configured service cluster IP range.
* `PreferDualStack`:
  * Only used if the cluster has dual-stack enabled. Allocates IPv4 and IPv6 cluster IPs for the Service
  * If the cluster does not have dual-stack enabled, this setting follows the same behavior as `SingleStack`.
* `RequireDualStack`: Allocates Service `.spec.ClusterIPs` from both IPv4 and IPv6 address ranges.
  * Selects the `.spec.ClusterIP` from the list of `.spec.ClusterIPs` based on the address family of the first element in the `.spec.ipFamilies` array.
  * The cluster must have dual-stack networking configured.
>>>
Context after:
If you would like to define which IP family to use for single stack or define the order of IP families for dual-stack, you can choose the address families by setting an optional field, `.spec.ipFamilies`, on the Service.

----- UNIT 31 -----
Page: concepts/services-networking/service.md
Section: Service > Choosing your own IP address
Type: paragraph
Context before:
You can specify your own cluster IP address as part of a `Service` creation
request. To do this, set the `.spec.clusterIP` field. For example, if you
already have an existing DNS entry that you wish to reuse, or legacy systems
that are configured for a specific IP address and difficult to re-configure.
UNIT TEXT:
<<<
The IP address that you choose must be a valid IPv4 or IPv6 address from within the
`service-cluster-ip-range` CIDR range that is configured for the API server.
If you try to create a Service with an invalid clusterIP address value, the API
server will return a 422 HTTP status code to indicate that there's a problem.
>>>

----- UNIT 32 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: paragraph
UNIT TEXT:
<<<
Each dual-stack Node should have a single IPv4 block and a single IPv6 block allocated. Validate that IPv4/IPv6 Pod address ranges are configured by running the following command. Replace the sample node name with a valid dual-stack Node from your cluster. In this example, the Node's name is `k8s-linuxpool1-34450317-0`:
>>>
Context after:
```shell
kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .spec.podCIDRs}}{{printf "%s\n" .}}{{end}}'
```

----- UNIT 33 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
Note:
The `kubectl get svc` command will only show the primary IP in the `CLUSTER-IP` field.
UNIT TEXT:
<<<
```shell
kubectl get svc -l app=MyApp

NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
my-service   ClusterIP   10.0.216.242   <none>        80/TCP    5s
```
>>>
Context after:
Validate that the Service gets cluster IPs from the IPv4 and IPv6 address blocks using `kubectl describe`. You may then validate access to the service via the IPs and ports.

----- UNIT 34 -----
Page: concepts/architecture/control-plane-node-communication.md
Section: Control Plane-Node Communication > Node to Control Plane
Type: paragraph
Context before:
Nodes should be provisioned with the public root certificate for the cluster such that they can connect securely to the apiserver along with valid client credentials. A good approach is that the client credentials provided to the kubelet are in the form of a client certificate. See [kubelet TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/) for automated provisioning of kubelet client certificates.
UNIT TEXT:
<<<
Pods that wish to connect to the apiserver can do so securely by leveraging a service account so that Kubernetes will automatically inject the public root certificate and a valid bearer token into the pod when it is instantiated.
The `kubernetes` service (in all namespaces) is configured with a virtual IP address that is redirected (via kube-proxy) to the HTTPS endpoint on the apiserver.
>>>
Context after:
The control plane components also communicate with the cluster apiserver over the secure port.

----- UNIT 35 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.16" state="alpha"]]
UNIT TEXT:
<<<
IPv4/IPv6 dual-stack enables the allocation of both IPv4 and IPv6 addresses to Pods and Services.
>>>
Context after:
If you enable IPv4/IPv6 dual-stack networking for your Kubernetes cluster, the cluster will support the simultaneous assignment of both IPv4 and IPv6 addresses.

----- UNIT 36 -----
Page: tasks/administer-cluster/ip-masq-agent.md
Section: IP Masquerade Agent User Guide > IP Masquerade Agent User Guide
Type: paragraph
UNIT TEXT:
<<<
The ip-masq-agent configures iptables rules to hide a pod's IP address behind the cluster node's IP address. This is typically done when sending traffic to destinations outside the cluster's pod [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) range.
>>>

----- UNIT 37 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: paragraph
UNIT TEXT:
<<<
These examples demonstrate the default behavior when dual-stack is newly enabled on a cluster where Services already exist.
>>>
Context after:
1. When dual-stack is enabled on a cluster, existing Services (whether `IPv4` or `IPv6`) are configured by the control plane to set `.spec.ipFamilyPolicy` to `SingleStack` and set `.spec.ipFamilies` to the address family of the existing Service. The existing Service cluster IP will be stored in `.spec.ClusterIPs`.

----- UNIT 38 -----
Page: reference/using-api/server-side-apply.md
Section: Server-Side Apply > Merge strategy
Type: paragraph
Context before:
The merging strategy, implemented with Server Side Apply, provides a generally
more stable object lifecycle. Server Side Apply tries to merge fields based on
the fact who manages them instead of overruling just based on values. This way
it is intended to make it easier and more stable for multiple actors updating
the same object by causing less unexpected interference.
UNIT TEXT:
<<<
When a user sends a "fully-specified intent" object to the Server Side Apply
endpoint, the server merges it with the live object favoring the value in the
applied config if it is specified in both places. If the set of items present in
the applied config is not a superset of the items applied by the same user last
time, each missing item not managed by any other appliers is removed. For
more information about how an object's schema is used to make decisions when
merging, see
[sigs.k8s.io/structured-merge-diff](https://sigs.k8s.io/structured-merge-diff).
>>>
Context after:
A number of markers were added in Kubernetes 1.16 and 1.17, to allow API
developers to describe the merge strategy supported by lists, maps, and
structs. These markers can be applied to objects of the respective type,
in Go files or in the OpenAPI schema definition of the
[CRD](/docs/reference/generated/kubernetes-api/[[param "version"]]#jsonschemaprops-v1-apiextensions-k8s-io):

----- UNIT 39 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
[[codenew file="service/networking/dual-stack-ipfamilies-ipv6.yaml"]]
UNIT TEXT:
<<<
Use `kubectl` to view the YAML for the Service.
>>>
Context after:
```shell
kubectl get svc my-service -o yaml
```

----- UNIT 40 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack options on new Services
Type: paragraph
Context before:
1. This Service specification explicitly defines `IPv6` and `IPv4` in `.spec.ipFamilies` as well as defining `PreferDualStack` in `.spec.ipFamilyPolicy`. When Kubernetes assigns an IPv6 and IPv4 address in `.spec.ClusterIPs`, `.spec.ClusterIP` is set to the IPv6 address because that is the first element in the `.spec.ClusterIPs` array, overriding the default.
UNIT TEXT:
<<<
[[codenew file="service/networking/dual-stack-preferred-ipfamilies-svc.yaml"]]
>>>

Now answer with 40 JSON lines, n = 1..40.