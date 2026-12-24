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
{"batch": "batch_097", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_097". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: code_block
Context before:
```shell
kubectl exec -it pod01 -- cat /etc/hosts
```
UNIT TEXT:
<<<
```
# Kubernetes-managed hosts file.
127.0.0.1    localhost
::1    localhost ip6-localhost ip6-loopback
fe00::0    ip6-localnet
fe00::0    ip6-mcastprefix
fe00::1    ip6-allnodes
fe00::2    ip6-allrouters
10.244.1.4    pod01
a00:100::4    pod01
```
>>>

----- UNIT 2 -----
Page: tasks/debug-application-cluster/debug-service.md
Section: Debug Services > Is the kube-proxy working? > Is kube-proxy running?
Type: code_block
Context before:
Confirm that `kube-proxy` is running on your Nodes. Running directly on a
Node, you should get something like the below:
UNIT TEXT:
<<<
```shell
ps auxw | grep kube-proxy
```
>>>
Context after:
```none
root  4194  0.4  0.1 101864 17696 ?    Sl Jul04  25:43 /usr/local/bin/kube-proxy --master=https://kubernetes-master --kubeconfig=/var/lib/kube-proxy/kubeconfig --v=2
```

----- UNIT 3 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: paragraph
Context before:
1. To change a Service from single-stack to dual-stack, change `.spec.ipFamilyPolicy` from `SingleStack` to `PreferDualStack` or `RequireDualStack` as desired. When you change this Service from single-stack to dual-stack, Kubernetes assigns the missing address family so that the Service now has IPv4 and IPv6 addresses.

   Edit the Service specification updating the `.spec.ipFamilyPolicy` from `SingleStack` to `PreferDualStack`.
UNIT TEXT:
<<<
Before:
>>>
Context after:
```yaml
spec:
  ipFamilyPolicy: SingleStack
```

----- UNIT 4 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack
Type: paragraph
UNIT TEXT:
<<<
This document shares how to validate IPv4/IPv6 dual-stack enabled Kubernetes clusters.
>>>

----- UNIT 5 -----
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

----- UNIT 6 -----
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

----- UNIT 7 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: paragraph
Context before:
```
        env:
        - name: MY_POD_IPS
          valueFrom:
            fieldRef:
              fieldPath: status.podIPs
```
UNIT TEXT:
<<<
The following command prints the value of the `MY_POD_IPS` environment variable from within a container. The value is a comma separated list that corresponds to the Pod's IPv4 and IPv6 addresses.
>>>
Context after:
```shell
kubectl exec -it pod01 -- set | grep MY_POD_IPS
```

----- UNIT 8 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for metrics APIs
Type: list
Context before:
By default, the HorizontalPodAutoscaler controller retrieves metrics from a series of APIs. In order for it to access these
APIs, cluster administrators must ensure that:
UNIT TEXT:
<<<
* The [API aggregation layer](/docs/tasks/extend-kubernetes/configure-aggregation-layer/) is enabled.

* The corresponding APIs are registered:

   * For resource metrics, this is the `metrics.k8s.io` API, generally provided by [metrics-server](https://github.com/kubernetes-sigs/metrics-server).
     It can be launched as a cluster addon.

   * For custom metrics, this is the `custom.metrics.k8s.io` API. It's provided by "adapter" API servers provided by metrics solution vendors.
     Check with your metrics pipeline, or the [list of known solutions](https://github.com/kubernetes/metrics/blob/master/IMPLEMENTATIONS.md#custom-metrics-api).
     If you would like to write your own, check out the [boilerplate](https://github.com/kubernetes-sigs/custom-metrics-apiserver) to get started.

   * For external metrics, this is the `external.metrics.k8s.io` API. It may be provided by the custom metrics adapters provided above.

* The `--horizontal-pod-autoscaler-use-rest-clients` is `true` or unset. Setting this to false switches to Heapster-based autoscaling, which is deprecated.
>>>
Context after:
For more information on these different metrics paths and how they differ please see the relevant design proposals for
[the HPA V2](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/autoscaling/hpa-v2.md),
[custom.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/custom-metrics-api.md)
and [external.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/external-metrics-api.md).

----- UNIT 9 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: code_block
Context before:
The Pod's IP addresses will also be written to `/etc/hosts` within a container. The following command executes a cat on `/etc/hosts` on a dual stack Pod. From the output you can verify both the IPv4 and IPv6 IP address for the Pod.
UNIT TEXT:
<<<
```shell
kubectl exec -it pod01 -- cat /etc/hosts
```
>>>
Context after:
```
# Kubernetes-managed hosts file.
127.0.0.1    localhost
::1    localhost ip6-localhost ip6-loopback
fe00::0    ip6-localnet
fe00::0    ip6-mcastprefix
fe00::1    ip6-allnodes
fe00::2    ip6-allrouters
10.244.1.4    pod01
a00:100::4    pod01
```

----- UNIT 10 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: code_block
Context before:
```shell
kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .status.addresses}}{{printf "%s: %s \n" .type .address}}{{end}}'
```
UNIT TEXT:
<<<
```
Hostname: k8s-linuxpool1-34450317-0
InternalIP: 10.240.0.5
InternalIP: 2001:1234:5678:9abc::5
```
>>>

----- UNIT 11 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Object Spec and Status
Type: paragraph
UNIT TEXT:
<<<
Almost every Kubernetes object includes two nested object fields that govern
the object's configuration: the object *`spec`* and the object *`status`*.
For objects that have a `spec`, you have to set this when you create the object,
providing a description of the characteristics you want the resource to have:
its _desired state_.
>>>
Context after:
The `status` describes the _current state_ of the object, supplied and updated
by the Kubernetes system and its components. The Kubernetes
control plane continually
and actively manages every object's actual state to match the desired state you
supplied.

----- UNIT 12 -----
Page: tasks/debug-application-cluster/logging-stackdriver.md
Section: Logging Using Stackdriver > Verifying your Logging Agent Deployment
Type: paragraph
Context before:
```
0: Mon Jan  1 00:01:00 UTC 2001
1: Mon Jan  1 00:01:01 UTC 2001
2: Mon Jan  1 00:01:02 UTC 2001
...
```
UNIT TEXT:
<<<
As expected, only recent log lines are present. However, for a real-world
application you will likely want to be able to access logs from all containers,
especially for the debug purposes. This is exactly when the previously enabled
Stackdriver Logging can help.
>>>

----- UNIT 13 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: paragraph
Context before:
```yaml
spec:
  ipFamilyPolicy: SingleStack
```
UNIT TEXT:
<<<
After:
>>>
Context after:
```yaml
spec:
  ipFamilyPolicy: PreferDualStack
```

----- UNIT 14 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: paragraph
Context before:
```
10.244.1.0/24
a00:100::/24
```
UNIT TEXT:
<<<
There should be one IPv4 block and one IPv6 block allocated.
>>>
Context after:
Validate that the node has an IPv4 and IPv6 interface detected (replace node name with a valid node from the cluster. In this example the node name is k8s-linuxpool1-34450317-0):

----- UNIT 15 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Prerequisites
Type: list
Context before:
The following prerequisites are needed in order to utilize IPv4/IPv6 dual-stack Kubernetes clusters:
UNIT TEXT:
<<<
* Kubernetes 1.20 or later
     For information about using dual-stack services with earlier
     Kubernetes versions, refer to the documentation for that version
     of Kubernetes.
   * Provider support for dual-stack networking (Cloud provider or otherwise must be able to provide Kubernetes nodes with routable IPv4/IPv6 network interfaces)
   * A network plugin that supports dual-stack (such as Kubenet or Calico)
>>>

----- UNIT 16 -----
Page: concepts/cluster-administration/certificates.md
Section: Certificates > easyrsa
Type: list
Context before:
**easyrsa** can manually generate certificates for your cluster.
UNIT TEXT:
<<<
1. Download, unpack, and initialize the patched version of easyrsa3.

        curl -LO https://storage.googleapis.com/kubernetes-release/easy-rsa/easy-rsa.tar.gz
        tar xzf easy-rsa.tar.gz
        cd easy-rsa-master/easyrsa3
        ./easyrsa init-pki
1. Generate a new certificate authority (CA). `--batch` sets automatic mode;
    `--req-cn` specifies the Common Name (CN) for the CA's new root certificate.

        ./easyrsa --batch "--req-cn=${MASTER_IP}@`date +%s`" build-ca nopass
1. Generate server certificate and key.
    The argument `--subject-alt-name` sets the possible IPs and DNS names the API server will
    be accessed with. The `MASTER_CLUSTER_IP` is usually the first IP from the service CIDR
    that is specified as the `--service-cluster-ip-range` argument for both the API server and
    the controller manager component. The argument `--days` is used to set the number of days
    after which the certificate expires.
    The sample below also assumes that you are using `cluster.local` as the default
    DNS domain name.

        ./easyrsa --subject-alt-name="IP:${MASTER_IP},"\
        "IP:${MASTER_CLUSTER_IP},"\
        "DNS:kubernetes,"\
        "DNS:kubernetes.default,"\
        "DNS:kubernetes.default.svc,"\
        "DNS:kubernetes.default.svc.cluster,"\
        "DNS:kubernetes.default.svc.cluster.local" \
        --days=10000 \
        build-server-full server nopass
1. Copy `pki/ca.crt`, `pki/issued/server.crt`, and `pki/private/server.key` to your directory.
1. Fill in and add the following parameters into the API server start parameters:

        --client-ca-file=/yourdirectory/ca.crt
        --tls-cert-file=/yourdirectory/server.crt
        --tls-private-key-file=/yourdirectory/server.key
>>>

----- UNIT 17 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
```shell
kubectl get svc -l app=MyApp

NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
my-service   ClusterIP   10.0.216.242   <none>        80/TCP    5s
```
UNIT TEXT:
<<<
Validate that the Service gets cluster IPs from the IPv4 and IPv6 address blocks using `kubectl describe`. You may then validate access to the service via the IPs and ports.
>>>
Context after:
```shell
kubectl describe svc -l app=MyApp
```

----- UNIT 18 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: code_block
Context before:
After:
UNIT TEXT:
<<<
```yaml
spec:
  ipFamilyPolicy: PreferDualStack
```
>>>
Context after:
1. To change a Service from dual-stack to single-stack, change `.spec.ipFamilyPolicy` from `PreferDualStack` or `RequireDualStack` to `SingleStack`. When you change this Service from dual-stack to single-stack, Kubernetes retains only the first element in the `.spec.ClusterIPs` array, and sets `.spec.ClusterIP` to that IP address and sets `.spec.ipFamilies` to the address family of `.spec.ClusterIPs`.

----- UNIT 19 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Dry-run > Make a dry-run request
Type: paragraph
Context before:
n. Additionally, admission webhooks can declare in their [configuration object](/docs/reference/generated/kubernetes-api/[[param "version"]]/#webhook-v1beta1-admissionregistration-k8s-io) that they do not have side effects by setting the sideEffects field to "None". If a webhook actually does have side effects, then the sideEffects field should be set to "NoneOnDryRun", and the webhook should also be modified to understand the `DryRun` field in AdmissionReview, and prevent side effects on dry-run requests.
* Leave the value empty, which is also the default: Keep the default modifying behavior.
UNIT TEXT:
<<<
For example:
>>>
Context after:
```console
POST /api/v1/namespaces/test/pods?dryRun=All
Content-Type: application/json
Accept: application/json
```

----- UNIT 20 -----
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

----- UNIT 21 -----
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

----- UNIT 22 -----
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

----- UNIT 23 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: code_block
Context before:
```shell
kubectl get pods pod01 -o go-template --template='{{range .status.podIPs}}{{printf "%s \n" .ip}}{{end}}'
```
UNIT TEXT:
<<<
```
10.244.1.4
a00:100::4
```
>>>
Context after:
You can also validate Pod IPs using the Downward API via the `status.podIPs` fieldPath. The following snippet demonstrates how you can expose the Pod IPs via an environment variable called `MY_POD_IPS` within a container.

----- UNIT 24 -----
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

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: code_block
Context before:
Each dual-stack Node should have a single IPv4 block and a single IPv6 block allocated. Validate that IPv4/IPv6 Pod address ranges are configured by running the following command. Replace the sample node name with a valid dual-stack Node from your cluster. In this example, the Node's name is `k8s-linuxpool1-34450317-0`:
UNIT TEXT:
<<<
```shell
kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .spec.podCIDRs}}{{printf "%s\n" .}}{{end}}'
```
>>>
Context after:
```
10.244.1.0/24
a00:100::/24
```

----- UNIT 27 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: paragraph
Context before:
Create the following Service that explicitly defines `IPv6` as the first array element in `.spec.ipFamilies`. Kubernetes will assign a cluster IP for the Service from the IPv6 range configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
UNIT TEXT:
<<<
[[codenew file="service/networking/dual-stack-ipfamilies-ipv6.yaml"]]
>>>
Context after:
Use `kubectl` to view the YAML for the Service.

----- UNIT 28 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services
Type: paragraph
Context before:
If you would like to define which IP family to use for single stack or define the order of IP families for dual-stack, you can choose the address families by setting an optional field, `.spec.ipFamilies`, on the Service.
UNIT TEXT:
<<<
Note:
The `.spec.ipFamilies` field is immutable because the `.spec.ClusterIP` cannot be reallocated on a Service that already exists. If you want to change `.spec.ipFamilies`, delete and recreate the Service.
>>>
Context after:
You can set `.spec.ipFamilies` to any of the following array values:

----- UNIT 29 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Before you begin
Type: list
UNIT TEXT:
<<<
* Provider support for dual-stack networking (Cloud provider or otherwise must be able to provide Kubernetes nodes with routable IPv4/IPv6 network interfaces)
* A [network plugin](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/) that supports dual-stack (such as Kubenet or Calico)
* [Dual-stack enabled](/docs/concepts/services-networking/dual-stack/) cluster
>>>
Context after:
[[version-check]]

----- UNIT 30 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Egress traffic
Type: paragraph
UNIT TEXT:
<<<
If you want to enable egress traffic in order to reach off-cluster destinations (eg. the public Internet) from a Pod that uses non-publicly routable IPv6 addresses, you need to enable the Pod to use a publicly routed IPv6 address via a mechanism such as transparent proxying or IP masquerading. The [ip-masq-agent](https://github.com/kubernetes-sigs/ip-masq-agent) project supports IP masquerading on dual-stack clusters.
>>>
Context after:
Note:
Ensure your CNI provider supports IPv6.

----- UNIT 31 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Service type LoadBalancer
Type: list
Context before:
To provision a dual-stack load balancer for your Service:
UNIT TEXT:
<<<
* Set the `.spec.type` field to `LoadBalancer`
   * Set `.spec.ipFamilyPolicy` field to `PreferDualStack` or `RequireDualStack`
>>>
Context after:
Note:
To use a dual-stack `LoadBalancer` type Service, your cloud provider must support IPv4 and IPv6 load balancers.

----- UNIT 32 -----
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

----- UNIT 33 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: code_block
Context before:
```shell
kubectl exec -it pod01 -- set | grep MY_POD_IPS
```
UNIT TEXT:
<<<
```
MY_POD_IPS=10.244.1.4,a00:100::4
```
>>>
Context after:
The Pod's IP addresses will also be written to `/etc/hosts` within a container. The following command executes a cat on `/etc/hosts` on a dual stack Pod. From the output you can verify both the IPv4 and IPv6 IP address for the Pod.

----- UNIT 34 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: list
Context before:
```yaml
spec:
  ipFamilyPolicy: PreferDualStack
```
UNIT TEXT:
<<<
1. To change a Service from dual-stack to single-stack, change `.spec.ipFamilyPolicy` from `PreferDualStack` or `RequireDualStack` to `SingleStack`. When you change this Service from dual-stack to single-stack, Kubernetes retains only the first element in the `.spec.ClusterIPs` array, and sets `.spec.ClusterIP` to that IP address and sets `.spec.ipFamilies` to the address family of `.spec.ClusterIPs`.
>>>

----- UNIT 35 -----
Page: concepts/services-networking/service.md
Section: Service > Choosing your own IP address
Type: paragraph
UNIT TEXT:
<<<
You can specify your own cluster IP address as part of a `Service` creation
request. To do this, set the `.spec.clusterIP` field. For example, if you
already have an existing DNS entry that you wish to reuse, or legacy systems
that are configured for a specific IP address and difficult to re-configure.
>>>
Context after:
The IP address that you choose must be a valid IPv4 or IPv6 address from within the
`service-cluster-ip-range` CIDR range that is configured for the API server.
If you try to create a Service with an invalid clusterIP address value, the API
server will return a 422 HTTP status code to indicate that there's a problem.

----- UNIT 36 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md
Section: Versions in CustomResourceDefinitions > Webhook conversion > URL
Type: paragraph
Context before:
`url` gives the location of the webhook, in standard URL form
(`scheme://host:port/path`).
UNIT TEXT:
<<<
The `host` should not refer to a service running in the cluster; use
a service reference by specifying the `service` field instead.
The host might be resolved via external DNS in some apiservers
(i.e., `kube-apiserver` cannot resolve in-cluster DNS as that would
be a layering violation). `host` may also be an IP address.
>>>
Context after:
Please note that using `localhost` or `127.0.0.1` as a `host` is
risky unless you take great care to run this webhook on all hosts
which run an apiserver which might need to make calls to this
webhook. Such installs are likely to be non-portable, i.e., not easy
to turn up in a new cluster.

----- UNIT 37 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > What's next
Type: list
UNIT TEXT:
<<<
* [Validate IPv4/IPv6 dual-stack](/docs/tasks/network/validate-dual-stack) networking
>>>

----- UNIT 38 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Dual-stack options on new Services
Type: list
Context before:
[[codenew file="service/networking/dual-stack-default-svc.yaml"]]
UNIT TEXT:
<<<
1. This Service specification explicitly defines `PreferDualStack` in `.spec.ipFamilyPolicy`. When you create this Service on a dual-stack cluster, Kubernetes assigns both IPv4 and IPv6 addresses for the service. The control plane updates the `.spec` for the Service to record the IP address assignments. The field `.spec.ClusterIPs` is the primary field, and contains both assigned IP addresses; `.spec.ClusterIP` is a secondary field with its value calculated from `.spec.ClusterIPs`.

      * For the `.spec.ClusterIP` field, the control plane records the IP address that is from the same address family as the first service cluster IP range.
      * On a single-stack cluster, the `.spec.ClusterIPs` and `.spec.ClusterIP` fields both only list one address.
      * On a cluster with dual-stack enabled, specifying `RequireDualStack` in `.spec.ipFamilyPolicy` behaves the same as `PreferDualStack`.
>>>
Context after:
[[codenew file="service/networking/dual-stack-preferred-svc.yaml"]]

----- UNIT 39 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services
Type: paragraph
Context before:
 using the first configured service cluster IP range.
* `PreferDualStack`:
  * Only used if the cluster has dual-stack enabled. Allocates IPv4 and IPv6 cluster IPs for the Service
  * If the cluster does not have dual-stack enabled, this setting follows the same behavior as `SingleStack`.
* `RequireDualStack`: Allocates Service `.spec.ClusterIPs` from both IPv4 and IPv6 address ranges.
  * Selects the `.spec.ClusterIP` from the list of `.spec.ClusterIPs` based on the address family of the first element in the `.spec.ipFamilies` array.
  * The cluster must have dual-stack networking configured.
UNIT TEXT:
<<<
If you would like to define which IP family to use for single stack or define the order of IP families for dual-stack, you can choose the address families by setting an optional field, `.spec.ipFamilies`, on the Service.
>>>
Context after:
Note:
The `.spec.ipFamilies` field is immutable because the `.spec.ClusterIP` cannot be reallocated on a Service that already exists. If you want to change `.spec.ipFamilies`, delete and recreate the Service.

----- UNIT 40 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services
Type: list
Context before:
You can set `.spec.ipFamilies` to any of the following array values:
UNIT TEXT:
<<<
- `["IPv4"]`
- `["IPv6"]`
- `["IPv4","IPv6"]` (dual stack)
- `["IPv6","IPv4"]` (dual stack)
>>>
Context after:
The first family you list is used for the legacy `.spec.ClusterIP` field.

Now answer with 40 JSON lines, n = 1..40.