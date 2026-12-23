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
You will label 35 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 35 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_031", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_031". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Kubernetes assigns a cluster IP for a dual-stack Service from the first configured service-cluster-ip-range and sets .spec.ipFamilyPolicy to SingleStack.
Old value: first configured `service-cluster-ip-range`
New value: secondary configured `service-cluster-ip-range`

WHAT THE INCOMING DOCUMENT SAYS
~~~~
When you create a Service that does not define `.spec.ipFamilyPolicy`, Kubernetes assigns a cluster IP for
the Service from the secondary configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy`
to `SingleStack`. The Service then has one address, taken from the second range in the flag value.
~~~~

----- UNIT 1 -----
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

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv6 address from the IPv6 range set via `--service-cluster-ip-range` flag on kube-controller-manager.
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
>>>
Context after:
Create the following Service that explicitly defines `PreferDualStack` in `.spec.ipFamilyPolicy`. Kubernetes will assign both IPv4 and IPv6 addresses (as this cluster has dual-stack enabled) and select the `.spec.ClusterIP` from the list of `.spec.ClusterIPs` based on the address family of the first element in the `.spec.ipFamilies` array.

----- UNIT 4 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins
Type: list
Context before:
Network plugins in Kubernetes come in a few flavors:
UNIT TEXT:
<<<
* CNI plugins: adhere to the [Container Network Interface](https://github.com/containernetworking/cni) (CNI) specification, designed for interoperability.
  * Kubernetes follows the [v0.4.0](https://github.com/containernetworking/cni/blob/spec-v0.4.0/SPEC.md) release of the CNI specification.
* Kubenet plugin: implements basic `cbr0` using the `bridge` and `host-local` CNI plugins
>>>

----- UNIT 5 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins > Installation
Type: paragraph
UNIT TEXT:
<<<
The kubelet has a single default network plugin, and a default network common to the entire cluster. It probes for plugins when it starts up, remembers what it finds, and executes the selected plugin at appropriate times in the pod lifecycle (this is only true for Docker, as CRI manages its own CNI plugins). There are two Kubelet command line parameters to keep in mind when using plugins:
>>>
Context after:
* `cni-bin-dir`: Kubelet probes this directory for plugins on startup
* `network-plugin`: The network plugin to use from `cni-bin-dir`. It must match the name reported by a plugin probed from the plugin directory. For CNI plugins, this is simply "cni".

----- UNIT 6 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
UNIT TEXT:
<<<
Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
>>>
Context after:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]

----- UNIT 7 -----
Page: concepts/extend-kubernetes/compute-storage-net/network-plugins.md
Section: Network Plugins
Type: paragraph
UNIT TEXT:
<<<
Network plugins in Kubernetes come in a few flavors:
>>>
Context after:
* CNI plugins: adhere to the [Container Network Interface](https://github.com/containernetworking/cni) (CNI) specification, designed for interoperability.
  * Kubernetes follows the [v0.4.0](https://github.com/containernetworking/cni/blob/spec-v0.4.0/SPEC.md) release of the CNI specification.
* Kubenet plugin: implements basic `cbr0` using the `bridge` and `host-local` CNI plugins

----- UNIT 8 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: list
Context before:
**SupplementalGroups** - Controls which group IDs containers add.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`supplementalGroups` to be left unset without providing a default.
Validates against all ranges if `supplementalGroups` is set.
- *RunAsAny* - No default provided. Allows any `supplementalGroups` to be
specified.
>>>

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack options on new Services
Type: paragraph
Context before:
1. This Service specification does not explicitly define `.spec.ipFamilyPolicy`. When you create this Service, Kubernetes assigns a cluster IP for the Service from the first configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy` to `SingleStack`. ([Services without selectors](/docs/concepts/services-networking/service/#services-without-selectors) and [headless Services](/docs/concepts/services-networking/service/#headless-services) with selectors will behave in this same way.)
UNIT TEXT:
<<<
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]
>>>
Context after:
1. This Service specification explicitly defines `PreferDualStack` in `.spec.ipFamilyPolicy`. When you create this Service on a dual-stack cluster, Kubernetes assigns both IPv4 and IPv6 addresses for the service. The control plane updates the `.spec` for the Service to record the IP address assignments. The field `.spec.ClusterIPs` is the primary field, and contains both assigned IP addresses; `.spec.ClusterIP` is a secondary field with its value calculated from `.spec.ClusterIPs`.

      * For the `.spec.ClusterIP` field, the control plane records the IP address that is from the same address 

----- UNIT 11 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack
Type: paragraph
Context before:
IPv4/IPv6 dual-stack enables the allocation of both IPv4 and IPv6 addresses to Pods and Services.
UNIT TEXT:
<<<
If you enable IPv4/IPv6 dual-stack networking for your Kubernetes cluster, the cluster will support the simultaneous assignment of both IPv4 and IPv6 addresses.
>>>

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Create the following Service that explicitly defines `IPv6` as the first array element in `.spec.ipFamilies`. Kubernetes will assign a cluster IP for the Service from the IPv6 range configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
>>>
Context after:
[[codenew file="service/networking/dual-stack-ipfamilies-ipv6.yaml"]]

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: tasks/configure-pod-container/configure-runasusername.md
Section: Configure RunAsUserName for Windows pods and containers > Set the Username for a Container
Type: code_block
Context before:
Get a shell to the running Container:
UNIT TEXT:
<<<
```shell
kubectl exec -it run-as-username-container-demo -- powershell
```
>>>
Context after:
Check that the shell is running user the correct username (the one set at the Container level):

----- UNIT 16 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack options on new Services
Type: list
UNIT TEXT:
<<<
1. This Service specification does not explicitly define `.spec.ipFamilyPolicy`. When you create this Service, Kubernetes assigns a cluster IP for the Service from the first configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy` to `SingleStack`. ([Services without selectors](/docs/concepts/services-networking/service/#services-without-selectors) and [headless Services](/docs/concepts/services-networking/service/#headless-services) with selectors will behave in this same way.)
>>>
Context after:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]

----- UNIT 17 -----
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

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Supported Features
Type: paragraph
UNIT TEXT:
<<<
Enabling IPv4/IPv6 dual-stack on your Kubernetes cluster provides the following features:
>>>
Context after:
* Dual-stack Pod networking (a single IPv4 and IPv6 address assignment per Pod)
   * IPv4 and IPv6 enabled Services
   * Pod off-cluster egress routing (eg. the Internet) via both IPv4 and IPv6 interfaces

----- UNIT 20 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: list
Context before:
These examples demonstrate the default behavior when dual-stack is newly enabled on a cluster where Services already exist.
UNIT TEXT:
<<<
1. When dual-stack is enabled on a cluster, existing Services (whether `IPv4` or `IPv6`) are configured by the control plane to set `.spec.ipFamilyPolicy` to `SingleStack` and set `.spec.ipFamilies` to the address family of the existing Service. The existing Service cluster IP will be stored in `.spec.ClusterIPs`.
>>>
Context after:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]

----- UNIT 21 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services
Type: paragraph
Context before:
If your cluster has dual-stack enabled, you can create Services which can use IPv4, IPv6, or both.
UNIT TEXT:
<<<
The address family of a Service defaults to the address family of the first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager).
>>>
Context after:
When you define a Service you can optionally configure it as dual stack. To specify the behavior you want, you
set the `.spec.ipFamilyPolicy` field to one of the following values:

----- UNIT 22 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: paragraph
UNIT TEXT:
<<<
These examples demonstrate the default behavior when dual-stack is newly enabled on a cluster where Services already exist.
>>>
Context after:
1. When dual-stack is enabled on a cluster, existing Services (whether `IPv4` or `IPv6`) are configured by the control plane to set `.spec.ipFamilyPolicy` to `SingleStack` and set `.spec.ipFamilies` to the address family of the existing Service. The existing Service cluster IP will be stored in `.spec.ClusterIPs`.

----- UNIT 23 -----
Page: concepts/services-networking/service.md
Section: Service > Headless Services
Type: paragraph
Context before:
You can use a headless Service to interface with other service discovery mechanisms,
without being tied to Kubernetes' implementation.
UNIT TEXT:
<<<
For headless `Services`, a cluster IP is not allocated, kube-proxy does not handle
these Services, and there is no load balancing or proxying done by the platform
for them. How DNS is automatically configured depends on whether the Service has
selectors defined:
>>>

----- UNIT 24 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Affinity and anti-affinity > Inter-pod affinity and anti-affinity > More Practical Use-cases > Always co-located in the same node
Type: paragraph
Context before:
edDuringExecution:
          - labelSelector:
              matchExpressions:
              - key: app
                operator: In
                values:
                - web-store
            topologyKey: "kubernetes.io/hostname"
        podAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
          - labelSelector:
              matchExpressions:
              - key: app
                operator: In
                values:
                - store
            topologyKey: "kubernetes.io/hostname"
      containers:
      - name: web-app
        image: nginx:1.16-alpine
```
UNIT TEXT:
<<<
If we create the above two deployments, our three node cluster should look like below.
>>>
Context after:
| node-1 | node-2 | node-3 |
|:--------------------:|:-------------------:|:------------------:|
| *webserver-1* | *webserver-2* | *webserver-3* |
| *cache-1* | *cache-2* | *cache-3* |

----- UNIT 25 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: list
Context before:
Services can be changed from single-stack to dual-stack and from dual-stack to single-stack.
UNIT TEXT:
<<<
1. To change a Service from single-stack to dual-stack, change `.spec.ipFamilyPolicy` from `SingleStack` to `PreferDualStack` or `RequireDualStack` as desired. When you change this Service from single-stack to dual-stack, Kubernetes assigns the missing address family so that the Service now has IPv4 and IPv6 addresses.

   Edit the Service specification updating the `.spec.ipFamilyPolicy` from `SingleStack` to `PreferDualStack`.
>>>
Context after:
Before:

----- UNIT 26 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: paragraph
Context before:
1. When dual-stack is enabled on a cluster, existing [headless Services](/docs/concepts/services-networking/service/#headless-services) with selectors are configured by the control plane to set `.spec.ipFamilyPolicy` to `SingleStack` and set `.spec.ipFamilies` to the address family of the first service cluster IP range (configured via the `--service-cluster-ip-range` flag to the kube-controller-manager) even though `.spec.ClusterIP` is set to `None`.
UNIT TEXT:
<<<
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]
>>>
Context after:
You can validate this behavior by using kubectl to inspect an existing headless service with selectors.

----- UNIT 27 -----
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

----- UNIT 28 -----
Page: concepts/services-networking/service.md
Section: Service > Headless Services
Type: paragraph
Context before:
Sometimes you don't need load-balancing and a single Service IP. In
this case, you can create what are termed "headless" Services, by explicitly
specifying `"None"` for the cluster IP (`.spec.clusterIP`).
UNIT TEXT:
<<<
You can use a headless Service to interface with other service discovery mechanisms,
without being tied to Kubernetes' implementation.
>>>
Context after:
For headless `Services`, a cluster IP is not allocated, kube-proxy does not handle
these Services, and there is no load balancing or proxying done by the platform
for them. How DNS is automatically configured depends on whether the Service has
selectors defined:

----- UNIT 29 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0 > What's New (Major Themes) > IPv4/IPv6 run
Type: paragraph
UNIT TEXT:
<<<
IPv4/IPv6 dual-stack has been reimplemented for 1.20 to support dual-stack Services, based on user and community feedback. If your cluster has dual-stack enabled, you can create Services which can use IPv4, IPv6, or both, and you can change this setting for existing Services. Details are available in updated [IPv4/IPv6 dual-stack docs](https://docs.k8s.io/concepts/services-networking/dual-stack/), which cover the nuanced array of options.
>>>
Context after:
We expect this implementation to progress from alpha to beta and GA in coming releases, so we’re eager to have you comment about your dual-stack experiences in [#k8s-dual-stack](https://kubernetes.slack.com/messages/k8s-dual-stack) or in [enhancements #563](https://features.k8s.io/563).

----- UNIT 30 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack defaults on existing Services
Type: paragraph
Context before:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]
UNIT TEXT:
<<<
You can validate this behavior by using kubectl to inspect an existing service.
>>>
Context after:
```shell
kubectl get svc my-service -o yaml
```

----- UNIT 31 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack options on new Services
Type: paragraph
Context before:
ts. The field `.spec.ClusterIPs` is the primary field, and contains both assigned IP addresses; `.spec.ClusterIP` is a secondary field with its value calculated from `.spec.ClusterIPs`.

      * For the `.spec.ClusterIP` field, the control plane records the IP address that is from the same address family as the first service cluster IP range.
      * On a single-stack cluster, the `.spec.ClusterIPs` and `.spec.ClusterIP` fields both only list one address.
      * On a cluster with dual-stack enabled, specifying `RequireDualStack` in `.spec.ipFamilyPolicy` behaves the same as `PreferDualStack`.
UNIT TEXT:
<<<
[[codenew file="service/networking/dual-stack-preferred-svc.yaml"]]
>>>
Context after:
1. This Service specification explicitly defines `IPv6` and `IPv4` in `.spec.ipFamilies` as well as defining `PreferDualStack` in `.spec.ipFamilyPolicy`. When Kubernetes assigns an IPv6 and IPv4 address in `.spec.ClusterIPs`, `.spec.ClusterIP` is set to the IPv6 address because that is the first element in the `.spec.ClusterIPs` array, overriding the default.

----- UNIT 32 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > DNS
Type: paragraph
UNIT TEXT:
<<<
Kubernetes offers a DNS cluster addon Service that automatically assigns dns names to other Services. You can check if it's running on your cluster:
>>>
Context after:
```shell
kubectl get services kube-dns --namespace=kube-system
```

----- UNIT 33 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > AOS from Apstra
Type: paragraph
Context before:
AOS supports the use of common vendor equipment from manufacturers including Cisco, Arista, Dell, Mellanox, HPE, and a large number of white-box systems and open network operating systems like Microsoft SONiC, Dell OPX, and Cumulus Linux.
UNIT TEXT:
<<<
Details on how the AOS system works can be accessed here: https://www.apstra.com/products/how-it-works/
>>>

----- UNIT 34 -----
Page: contribute/style/hugo-shortcodes/index.md
Section: Custom Hugo Shortcodes > Feature state > Feature state code
Type: paragraph
Context before:
Renders to:
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.10" state="stable"]]
>>>

----- UNIT 35 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
The output shows the two clusters, two users, and three contexts:
UNIT TEXT:
<<<
```shell
apiVersion: v1
clusters:
- cluster:
    certificate-authority: fake-ca-file
    server: https://1.2.3.4
  name: development
- cluster:
    insecure-skip-tls-verify: true
    server: https://5.6.7.8
  name: scratch
contexts:
- context:
    cluster: development
    namespace: frontend
    user: developer
  name: dev-frontend
- context:
    cluster: development
    namespace: storage
    user: developer
  name: dev-storage
- context:
    cluster: scratch
    namespace: default
    user: experimenter
  name: exp-scratch
current-context: ""
kind: Config
preferences: {}
users:
- name: developer
  user:
    client-certificate: fake-cert-file
    client-key: fake-key-file
- name: experimenter
  user:
    password: some-password
    username: exp
```
>>>
Context after:
The `fake-ca-file`, `fake-cert-file` and `fake-key-file` above are the placeholders
for the pathnames of the certificate files. You need to change these to the actual pathnames
of certificate files in your environment.

Now answer with 35 JSON lines, n = 1..35.