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
{"batch": "batch_129", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_129". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Service Catalog requires Kubernetes 1.7 or higher.
Old value: 1.7
New value: 1.19

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -24,4 +24,4 @@
 * Install the [cfssl](https://github.com/cloudflare/cfssl) tool needed for generating SSL artifacts.
-* Service Catalog requires Kubernetes version 1.7+.
-* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) so that it is configured to connect to a Kubernetes v1.7+ cluster.
+* Service Catalog requires Kubernetes version 1.19+. As of Kubernetes v1.21, the minimum supported version is 1.19; version 1.7 is no longer supported.
+* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) so that it is configured to connect to a Kubernetes v1.19+ cluster.
 * The kubectl user must be bound to the *cluster-admin* role for it to install Service Catalog. To ensure that this is true, run the following command:
~~~~

----- UNIT 1 -----
Page: setup/production-environment/windows/intro-windows-in-kubernetes.md
Section: Intro to Windows support in Kubernetes > Supported Functionality and Limitations > Limitations > API > V1.PodSecurityContext
Type: list
Context before:
None of the PodSecurityContext fields work on Windows. They're listed here for reference.
UNIT TEXT:
<<<
* V1.PodSecurityContext.SELinuxOptions - SELinux is not available on Windows
* V1.PodSecurityContext.RunAsUser - provides a UID, not available on Windows
* V1.PodSecurityContext.RunAsGroup - provides a GID, not available on Windows
* V1.PodSecurityContext.RunAsNonRoot - Windows does not have a root user. The closest equivalent is ContainerAdministrator which is an identity that doesn't exist on the node.
* V1.PodSecurityContext.SupplementalGroups - provides GID, not available on Windows
* V1.PodSecurityContext.Sysctls - these are part of the Linux sysctl interface. There's no equivalent on Windows.
>>>

----- UNIT 2 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Before you begin
Type: paragraph
UNIT TEXT:
<<<
You must use a kubectl version that is within one minor version difference of your cluster.
For example, a v1.2 client should work with v1.1, v1.2, and v1.3 master.
Using the latest version of kubectl helps avoid unforeseen issues.
>>>

----- UNIT 3 -----
Page: tutorials/stateful-application/mysql-wordpress-persistent-volume.md
Section: Example: Deploying WordPress and MySQL with Persistent Volumes > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
The example shown on this page works with `kubectl` 1.14 and above.
>>>
Context after:
Download the following configuration files:

----- UNIT 4 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Before you begin
Type: paragraph
UNIT TEXT:
<<<
In order to complete all steps in this tutorial, you must install
[kind](https://kind.sigs.k8s.io/docs/user/quick-start/) and
[kubectl](/docs/tasks/tools/install-kubectl/). This tutorial will show examples
with both alpha (pre-v1.19) and generally available seccomp functionality, so
make sure that your cluster is [configured
correctly](https://kind.sigs.k8s.io/docs/user/quick-start/#setting-kubernetes-version)
for the version you are using.
>>>

----- UNIT 5 -----
Page: tasks/extend-kubectl/kubectl-plugins.md
Section: Extend kubectl with plugins > Before you begin
Type: paragraph
UNIT TEXT:
<<<
You need to have a working `kubectl` binary installed.
>>>

----- UNIT 6 -----
Page: contribute/style/page-content-types.md
Section: Page content types > Content types > Concept
Type: paragraph
Context before:
| Page section |
|---------------|
| overview |
| body |
| whatsnext |
UNIT TEXT:
<<<
The `overview` and `body` sections appear as comments in the concept page.
You can add the `whatsnext` section to your page with the `heading` shortcode.
>>>
Context after:
Fill each section with content. Follow these guidelines:

----- UNIT 7 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Install Service Catalog in your Kubernetes cluster
Type: paragraph
UNIT TEXT:
<<<
Install Service Catalog from the root of the Helm repository using the following command:
>>>
Context after:
```shell
helm install catalog svc-cat/catalog --namespace catalog
```

----- UNIT 8 -----
Page: tasks/tools/_index.md
Section: Install Tools > kubectl
Type: paragraph
Context before:
The Kubernetes command-line tool, `kubectl`, allows you to run commands against
Kubernetes clusters. You can use `kubectl` to deploy applications, inspect and
manage cluster resources, and view logs.
UNIT TEXT:
<<<
See [Install and Set Up `kubectl`](/docs/tasks/tools/install-kubectl/) for
information about how to download and install `kubectl` and set it up for
accessing your cluster.
>>>
Context after:
<a class="btn btn-primary" href="/docs/tasks/tools/install-kubectl/" role="button" aria-label="View kubectl Install and Set Up Guide">View kubectl Install and Set Up Guide</a>

----- UNIT 9 -----
Page: tasks/administer-cluster/network-policy-provider/cilium-network-policy.md
Section: Use Cilium for NetworkPolicy > Understanding Cilium components
Type: code_block
Context before:
Deploying a cluster with Cilium adds Pods to the `kube-system` namespace. To see
this list of Pods run:
UNIT TEXT:
<<<
```shell
kubectl get pods --namespace=kube-system
```
>>>
Context after:
You'll see a list of Pods similar to this:

----- UNIT 10 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog
Type: paragraph
Context before:
[[glossary_definition length="all" prepend="Service Catalog is" term_id="service-catalog"]]
UNIT TEXT:
<<<
A service broker, as defined by the [Open service broker API spec](https://github.com/openservicebrokerapi/servicebroker/blob/v2.13/spec.md), is an endpoint for a set of managed services offered and maintained by a third-party, which could be a cloud provider such as AWS, GCP, or Azure.
Some examples of managed services are Microsoft Azure Cloud Queue, Amazon Simple Queue Service, and Google Cloud Pub/Sub, but they can be any software offering that can be used by an application.
>>>
Context after:
Using Service Catalog, a cluster operator can browse the list of managed services offered by a service broker, provision an instance of a managed service, and bind with it to make it available to an application in the Kubernetes cluster.

----- UNIT 11 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Before you begin
Type: list
UNIT TEXT:
<<<
* Understand the key concepts of [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/).
* Service Catalog requires a Kubernetes cluster running version 1.7 or higher.
* You must have a Kubernetes cluster with cluster DNS enabled.
    * If you are using a cloud-based Kubernetes cluster or Minikube, you may already have cluster DNS enabled.
    * If you are using `hack/local-up-cluster.sh`, ensure that the `KUBE_ENABLE_CLUSTER_DNS` environment variable is set, then run the install script.
* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) v1.7 or higher. Make sure it is configured to connect to the Kubernetes cluster.
* Install [Helm](https://helm.sh/) v2.7.0 or newer.
    * Follow the [Helm install instructions](https://helm.sh/docs/intro/install/).
    * If you already have an appropriate version of Helm installed, execute `helm init` to install Tiller, the server-side component of Helm.
>>>

----- UNIT 12 -----
Page: reference/access-authn-authz/node.md
Section: Using Node Authorization > Migration considerations > RBAC Node Permissions
Type: paragraph
Context before:
In 1.6, the `system:node` cluster role was automatically bound to the `system:nodes` group when using the [RBAC Authorization mode](/docs/reference/access-authn-authz/rbac/).
UNIT TEXT:
<<<
In 1.7, the automatic binding of the `system:nodes` group to the `system:node` role is deprecated
because the node authorizer accomplishes the same purpose with the benefit of additional restrictions
on secret and configmap access. If the `Node` and `RBAC` authorization modes are both enabled,
the automatic binding of the `system:nodes` group to the `system:node` role is not created in 1.7.
>>>
Context after:
In 1.8, the binding will not be created at all.

----- UNIT 13 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes)
Type: list
Context before:
`Type` values and their behaviors are:
UNIT TEXT:
<<<
* `ClusterIP`: Exposes the Service on a cluster-internal IP. Choosing this value
  makes the Service only reachable from within the cluster. This is the
  default `ServiceType`.
* [`NodePort`](#nodeport): Exposes the Service on each Node's IP at a static port
  (the `NodePort`). A `ClusterIP` Service, to which the `NodePort` Service
  routes, is automatically created. You'll be able to contact the `NodePort` Service,
  from outside the cluster,
  by requesting `<NodeIP>:<NodePort>`.
* [`LoadBalancer`](#loadbalancer): Exposes the Service externally using a cloud
  provider's load balancer. `NodePort` and `ClusterIP` Services, to which the external
  load balancer routes, are automatically created.
* [`ExternalName`](#externalname): Maps the Service to the contents of the
  `externalName` field (e.g. `foo.bar.example.com`), by returning a `CNAME` record
  with its value. No proxying of any kind is set up.
  Note: You need either `kube-dns` version 1.7 or CoreDNS version 0.0.8 or higher
  to use the `ExternalName` type.
>>>
Context after:
You can also use [Ingress](/docs/concepts/services-networking/ingress/) to expose your Service. Ingress is not a Service type, but it acts as the entry point for your cluster. It lets you consolidate your routing rules
into a single resource as it can expose multiple services under the same IP address.

----- UNIT 14 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm
Type: paragraph
UNIT TEXT:
<<<
[[glossary_definition length="all" prepend="Service Catalog is" term_id="service-catalog"]]
>>>
Context after:
Use [Helm](https://helm.sh/) to install Service Catalog on your Kubernetes cluster.
Up to date information on this process can be found at the
[kubernetes-sigs/service-catalog](https://github.com/kubernetes-sigs/service-catalog/blob/master/docs/install.md) repo.

----- UNIT 15 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: paragraph
Context before:
```shell
kubectl get serviceaccounts/build-robot -o yaml
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
apiVersion: v1
kind: ServiceAccount
metadata:
  creationTimestamp: 2015-06-16T00:12:59Z
  name: build-robot
  namespace: default
  resourceVersion: "272500"
  uid: 721ab723-13bc-11e5-aec2-42010af0021e
secrets:
- name: build-robot-token-bvbk5
```

----- UNIT 16 -----
Page: tasks/tls/certificate-rotation.md
Section: Configure Certificate Rotation for the Kubelet > Before you begin
Type: list
UNIT TEXT:
<<<
* Kubernetes version 1.8.0 or later is required
>>>

----- UNIT 17 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Architecture > Authentication
Type: paragraph
UNIT TEXT:
<<<
Service Catalog supports these methods of authentication:
>>>
Context after:
* Basic (username/password)
* [OAuth 2.0 Bearer Token](https://tools.ietf.org/html/rfc6750)

----- UNIT 18 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: paragraph
Context before:
```shell
kubectl get rs
```
UNIT TEXT:
<<<
And see the frontend one you created:
>>>
Context after:
```shell
NAME       DESIRED   CURRENT   READY   AGE
frontend   3         3         3       6s
```

----- UNIT 19 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > All certificates
Type: paragraph
Context before:
---------------|---------------------------------------------|
| kube-etcd | etcd-ca | | server, client | `localhost`, `127.0.0.1` |
| kube-etcd-peer | etcd-ca | | server, client | `<hostname>`, `<Host_IP>`, `localhost`, `127.0.0.1` |
| kube-etcd-healthcheck-client | etcd-ca | | client | |
| kube-apiserver-etcd-client | etcd-ca | system:masters | client | |
| kube-apiserver | kubernetes-ca | | server | `<hostname>`, `<Host_IP>`, `<advertise_IP>`, `[1]` |
| kube-apiserver-kubelet-client | kubernetes-ca | system:masters | client | |
| front-proxy-client | kubernetes-front-proxy-ca | | client | |
UNIT TEXT:
<<<
[1]: any other IP or DNS name you contact your cluster on (as used by [kubeadm](/docs/reference/setup-tools/kubeadm/kubeadm/)
the load balancer stable IP and/or DNS name, `kubernetes`, `kubernetes.default`, `kubernetes.default.svc`,
`kubernetes.default.svc.cluster`, `kubernetes.default.svc.cluster.local`)
>>>
Context after:
where `kind` maps to one or more of the [x509 key usage](https://godoc.org/k8s.io/api/certificates/v1beta1#KeyUsage) types:

----- UNIT 20 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Add the service-catalog Helm repository
Type: paragraph
Context before:
```shell
helm search repo service-catalog
```
UNIT TEXT:
<<<
If the installation was successful, the command should output the following:
>>>
Context after:
```
NAME                	CHART VERSION	APP VERSION	DESCRIPTION
svc-cat/catalog     	0.2.1        	           	service-catalog API server and controller-manager helm chart
svc-cat/catalog-v0.2	0.2.2        	           	service-catalog API server and controller-manager helm chart
```

----- UNIT 21 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy
Type: paragraph
UNIT TEXT:
<<<
For some distributed systems, the StatefulSet ordering guarantees are
unnecessary and/or undesirable. These systems require only uniqueness and
identity. To address this, in Kubernetes 1.7, we introduced
`.spec.podManagementPolicy` to the StatefulSet API Object.
>>>

----- UNIT 22 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Add the service-catalog Helm repository
Type: code_block
Context before:
If the installation was successful, the command should output the following:
UNIT TEXT:
<<<
```
NAME                	CHART VERSION	APP VERSION	DESCRIPTION
svc-cat/catalog     	0.2.1        	           	service-catalog API server and controller-manager helm chart
svc-cat/catalog-v0.2	0.2.2        	           	service-catalog API server and controller-manager helm chart
```
>>>

----- UNIT 23 -----
Page: concepts/services-networking/service-topology.md
Section: Service Topology > Introduction
Type: paragraph
UNIT TEXT:
<<<
By default, traffic sent to a `ClusterIP` or `NodePort` Service may be routed to
any backend address for the Service. Since Kubernetes 1.7 it has been possible
to route "external" traffic to the Pods running on the Node that received the
traffic, but this is not supported for `ClusterIP` Services, and more complex
topologies &mdash; such as routing zonally &mdash; have not been possible. The
_Service Topology_ feature resolves this by allowing the Service creator to
define a policy for routing traffic based upon the Node labels for the
originating and destination Nodes.
>>>
Context after:
By using Node label matching between the source and destination, the operator
may designate groups of Nodes that are "closer" and "farther" from one another,
using whatever metric makes sense for that operator's requirements. For many
operators in public clouds, for example, there is a preference to keep service
traffic within the same zone, because interzonal traffic has a cost associated
with it, while intrazonal traffic does not. Other common needs include being able
to route traffic to a local Pod managed by a DaemonSet, or keeping traffic to
Nodes connected to the same top-of-rack switch 

----- UNIT 24 -----
Page: tasks/service-catalog/install-service-catalog-using-sc.md
Section: Install Service Catalog using SC
Type: paragraph
Context before:
[[glossary_definition length="all" prepend="Service Catalog is" term_id="service-catalog"]]
UNIT TEXT:
<<<
You can use the GCP [Service Catalog Installer](https://github.com/GoogleCloudPlatform/k8s-service-catalog#installation)
tool to easily install or uninstall Service Catalog on your Kubernetes cluster, linking it to
Google Cloud projects.
>>>
Context after:
Service Catalog itself can work with any kind of managed service, not just Google Cloud.

----- UNIT 25 -----
Page: tasks/debug-application-cluster/events-stackdriver.md
Section: Events in Stackdriver > Deployment > Google Kubernetes Engine
Type: paragraph
UNIT TEXT:
<<<
In Google Kubernetes Engine, if cloud logging is enabled, event exporter
is deployed by default to the clusters with master running version 1.7 and
higher. To prevent disturbing your workloads, event exporter does not have
resources set and is in the best effort QOS class, which means that it will
be the first to be killed in the case of resource starvation. If you want
your events to be exported, make sure you have enough resources to facilitate
the event exporter pod. This may vary depending on the workload, but on
average, approximately 100Mb RAM and 100m CPU is needed.
>>>

----- UNIT 26 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Getting started > Add your localization team in GitHub
Type: paragraph
Context before:
For each localization, The `@kubernetes/sig-docs-**-reviews` team automates review assignment for new PRs.
UNIT TEXT:
<<<
Members of `@kubernetes/website-maintainers` can create new development branches to coordinate translation efforts.
>>>
Context after:
Members of `@kubernetes/website-milestone-maintainers` can use the `/milestone` [Prow command](https://prow.k8s.io/command-help) to assign a milestone to issues or PRs.

----- UNIT 27 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Architecture
Type: paragraph
Context before:
It is implemented as an extension API server and a controller, using etcd for storage. It also uses the [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) available in Kubernetes 1.7+ to present its API.
UNIT TEXT:
<<<
<br>
>>>
Context after:
![Service Catalog Architecture](/images/docs/service-catalog-architecture.svg)

----- UNIT 28 -----
Page: concepts/cluster-administration/system-metrics.md
Section: Metrics For Kubernetes System Components > Component metrics > kube-controller-manager metrics
Type: paragraph
Context before:
Controller manager metrics provide important insight into the performance and health of the controller manager.
These metrics include common Go language runtime metrics such as go_routine count and controller specific metrics such as
etcd request latencies or Cloudprovider (AWS, GCE, OpenStack) API latencies that can be used
to gauge the health of a cluster.
UNIT TEXT:
<<<
Starting from Kubernetes 1.7, detailed Cloudprovider metrics are available for storage operations for GCE, AWS, Vsphere and OpenStack.
These metrics can be used to monitor health of persistent volume operations.
>>>
Context after:
For example, for GCE these metrics are called:

----- UNIT 29 -----
Page: tutorials/stateless-application/expose-external-ip-address.md
Section: Exposing an External IP Address to Access an Application in a Cluster > Creating a service for an application running in five pods
Type: list
UNIT TEXT:
<<<
1. Run a Hello World application in your cluster:

   [[codenew file="service/load-balancer-example.yaml"]]

   ```shell
   kubectl apply -f https://k8s.io/examples/service/load-balancer-example.yaml
   ```
   The preceding command creates a
   Deployment
   and an associated
   ReplicaSet.
   The ReplicaSet has five
   Pods
   each of which runs the Hello World application.

1. Display information about the Deployment:

    ```shell
    kubectl get deployments hello-world
    kubectl describe deployments hello-world
    ```

1. Display information about your ReplicaSet objects:

    ```shell
    kubectl get replicasets
    kubectl describe replicasets
    ```

1. Create a Service object that exposes the deployment:

    ```shell
    kubectl expose deployment hello-world --type=LoadBalancer --name=my-service
    ```

1. Display information about the Service:

    ```shell
    kubectl get services my-service
    ```

    The output is similar to:

    ```console
    NAME TYPE CLUSTER-IP EXTERNAL-IP PORT(S) AGE
    my-service LoadBalancer 10.3.245.137 104.198.205.71 8080/TCP 54s
    ```

    Note:

    The `type=LoadBalancer` service is backed by external cloud providers, which is not covered in this example, please refer to [this page](/docs/concepts/services-networking/service/#loadbalancer) for the details.

    Note:

    If the external IP address is shown as \<pending\>, wait for a minute and enter the same command again.

1. Display detailed information about the Service:

    ```shell
    kubectl describe services my-service
    ```

    The output is similar to:

    ```console
    Name: my-service
    Namespace: default
    Labels: app.kubernetes.io/name=load-balancer-example
    Annotations: <none>
    Selector: app.kubernetes.io/name=load-balancer-example
    Type: LoadBalancer
    IP: 10.3.245.137
    LoadBalancer Ingress: 104.198.205.71
    Port: <unset> 8080/TCP
    NodePort: <unset> 32377/TCP
    Endpoints: 10.0.0.6:8080,10.0.1.6:8080,10.0.1.7:8080 + 2 more...
    Session Affinity: None
    Events: <none>
    ```

    Make a note of the external IP address (`LoadBalancer Ingress`) exposed by
    your service. In this example, the external IP address is 104.198.205.71.
    Also note the value of `Port` and `NodePort`. In this example, the `Port`
    is 8080 and the `NodePort` is 32377.

1. In the preceding output, you can see that the service has several endpoints:
   10.0.0.6:8080,10.0.1.6:8080,10.0.1.7:8080 + 2 more. These are internal
   addresses of the pods that are running the Hello World application. To
   verify these are pod addresses, enter this command:

    ```shell
    kubectl get pods --output=wide
    ```

    The output is similar to:

    ```console
    NAME ... IP NODE
    hello-world-2895499144-1jaz9 ... 10.0.1.6 gke-cluster-1-default-pool-e0b8d269-1afc
    hello-world-2895499144-2e5uh ... 10.0.1.8 gke-cluster-1-default-pool-e0b8d269-1afc
    hello-world-2895499144-9m4h1 ... 10.0.0.6 gke-cluster-1-default-pool-e0b8d269-5v7a
    hello-world-2895499144-o4z13 ... 10.0.1.7 gke-cluster-1-default-pool-e0b8d269-1afc
    hello-world-2895499144-segjf ... 10.0.2.5 gke-cluster-1-default-pool-e0b8d269-cpuc
    ```

1. Use the external IP address (`LoadBalancer Ingress`) to access the Hello
   World application:

    ```shell
    curl http://<external-ip>:<port>
    ```

    where `<external-ip>` is the external IP address (`LoadBalancer Ingress`)
    of your Service, and `<port>` is the value of `Port` in your Service
    description.
    If you are using minikube, typing `minikube service my-service` will
    automatically open the Hello World application in a browser.

    The response to a successful request is a hello message:

    ```shell
    Hello Kubernetes!
    ```
>>>

----- UNIT 30 -----
Page: tasks/service-catalog/install-service-catalog-using-sc.md
Section: Install Service Catalog using SC > Before you begin
Type: list
UNIT TEXT:
<<<
* Understand the key concepts of [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/).
* Install [Go 1.6+](https://golang.org/dl/) and set the `GOPATH`.
* Install the [cfssl](https://github.com/cloudflare/cfssl) tool needed for generating SSL artifacts.
* Service Catalog requires Kubernetes version 1.7+.
* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) so that it is configured to connect to a Kubernetes v1.7+ cluster.
* The kubectl user must be bound to the *cluster-admin* role for it to install Service Catalog. To ensure that this is true, run the following command:

        kubectl create clusterrolebinding cluster-admin-binding --clusterrole=cluster-admin --user=<user-name>
>>>

----- UNIT 31 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > What's next
Type: list
UNIT TEXT:
<<<
* If you are familiar with Helm Charts, [install Service Catalog using Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/) into your Kubernetes cluster. Alternatively, you can [install Service Catalog using the SC tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/).
* View [sample service brokers](https://github.com/openservicebrokerapi/servicebroker/blob/master/gettingStarted.md#sample-service-brokers).
* Explore the [kubernetes-sigs/service-catalog](https://github.com/kubernetes-sigs/service-catalog) project.
* View [svc-cat.io](https://svc-cat.io/docs/).
>>>

----- UNIT 32 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Prerequisites
Type: list
Context before:
This example assumes the following:
UNIT TEXT:
<<<
1. You have an [existing Kubernetes cluster](/docs/setup/).
2. You have a basic understanding of Kubernetes Pods, Services, and Deployments.
>>>

----- UNIT 33 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install using native package management
Type: paragraph
UNIT TEXT:
<<<
sudo apt-get update && sudo apt-get install -y apt-transport-https gnupg2 curl
curl -s https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key add -
echo "deb https://apt.kubernetes.io/ kubernetes-xenial main" | sudo tee -a /etc/apt/sources.list.d/kubernetes.list
sudo apt-get update
sudo apt-get install -y kubectl
>>>
Context after:
cat <<EOF > /etc/yum.repos.d/kubernetes.repo
[kubernetes]
name=Kubernetes
baseurl=https://packages.cloud.google.com/yum/repos/kubernetes-el7-x86_64
enabled=1
gpgcheck=1
repo_gpgcheck=1
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
EOF
yum install -y kubectl

----- UNIT 34 -----
Page: tasks/inject-data-application/downward-api-volume-expose-pod-information.md
Section: Expose Pod Information to Containers Through Files > Capabilities of the Downward API
Type: list
Context before:
The following information is available through environment variables:
UNIT TEXT:
<<<
* `status.podIP` - the pod's IP address
* `spec.serviceAccountName` - the pod's service account name, available since v1.4.0-alpha.3
* `spec.nodeName` - the node's name, available since v1.4.0-alpha.3
* `status.hostIP` - the node's IP, available since v1.7.0-alpha.1
>>>
Context after:
Note:
If CPU and memory limits are not specified for a Container, the
Downward API defaults to the node allocatable value for CPU and memory.

----- UNIT 35 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Add the service-catalog Helm repository
Type: paragraph
Context before:
```shell
helm repo add svc-cat https://svc-catalog-charts.storage.googleapis.com
```
UNIT TEXT:
<<<
Check to make sure that it installed successfully by executing the following command:
>>>
Context after:
```shell
helm search repo service-catalog
```

----- UNIT 36 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Architecture
Type: paragraph
Context before:
<br>
UNIT TEXT:
<<<
![Service Catalog Architecture](/images/docs/service-catalog-architecture.svg)
>>>

----- UNIT 37 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Add the service-catalog Helm repository
Type: code_block
Context before:
Once Helm is installed, add the *service-catalog* Helm repository to your local machine by executing the following command:
UNIT TEXT:
<<<
```shell
helm repo add svc-cat https://svc-catalog-charts.storage.googleapis.com
```
>>>
Context after:
Check to make sure that it installed successfully by executing the following command:

----- UNIT 38 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets
Type: paragraph
UNIT TEXT:
<<<
In Kubernetes 1.7 and later, the StatefulSet controller supports automated updates. The
strategy used is determined by the `spec.updateStrategy` field of the
StatefulSet API Object. This feature can be used to upgrade the container
images, resource requests and/or limits, labels, and annotations of the Pods in a
StatefulSet. There are two valid update strategies, `RollingUpdate` and
`OnDelete`.
>>>
Context after:
`RollingUpdate` update strategy is the default for StatefulSets.

----- UNIT 39 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm > etcd pods restart continually
Type: paragraph
Context before:
this issue appears if you run CentOS 7 with Docker 1.13.1.84.
This version of Docker can prevent the kubelet from executing into the etcd container.
UNIT TEXT:
<<<
To work around the issue, choose one of these options:
>>>
Context after:
- Roll back to an earlier version of Docker, such as 1.13.1-75

----- UNIT 40 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Usage
Type: paragraph
UNIT TEXT:
<<<
A cluster operator can use Service Catalog API Resources to provision managed services and make them available within a Kubernetes cluster. The steps involved are:
>>>
Context after:
1. Listing the managed services and Service Plans available from a service broker.
1. Provisioning a new instance of the managed service.
1. Binding to the managed service, which returns the connection credentials.
1. Mapping the connection credentials into the application.

Now answer with 40 JSON lines, n = 1..40.